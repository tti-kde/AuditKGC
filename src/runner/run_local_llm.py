#!/usr/bin/env python3
"""
Local LLM inference using vLLM — drop-in replacement for run_batch.py.

Reads the same input JSONL format (case_id, instruction, input, metadata)
and writes the same output format (case_id, metadata, thinking, llm_response,
input_tokens, candidate_tokens, thinking_tokens, output_tokens).

Supports checkpoint-based resume: results are flushed to disk every
--chunk-size prompts. If the run is interrupted, re-running with the same
--output path will automatically skip already-completed prompts.
"""

import argparse
import json
import logging
import os
import re
import socket
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol, cast

# Disable vLLM's custom all-reduce kernel before importing vLLM
# to prevent CUDA IPC errors in Singularity/Docker containers.
os.environ["VLLM_CUSTOM_ALL_REDUCE"] = "0"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

DEFAULT_MODEL = "Qwen/Qwen3.6-35B-A3B-FP8"
DEFAULT_TEMPERATURE = 1.0
DEFAULT_TOP_P = 0.95
DEFAULT_TOP_K = 20
DEFAULT_PRESENCE_PENALTY = 1.5
DEFAULT_MAX_OUTPUT_TOKENS = 32768
DEFAULT_MAX_MODEL_LEN = 262144
AUTO_MAX_LEN_BUFFER = 1024
DEFAULT_GPU_MEMORY_UTILIZATION = 0.85  # Changed for stability
DEFAULT_TENSOR_PARALLEL_SIZE = 4
DEFAULT_PIPELINE_PARALLEL_SIZE = 1
DEFAULT_PRESERVE_FIELDS = ["metadata"]
DEFAULT_CHUNK_SIZE = 500

# Stability Defaults
DEFAULT_MAX_NUM_SEQS = 256
DEFAULT_MAX_NUM_BATCHED_TOKENS = 4096
DEFAULT_SWAP_SPACE = 32


def load_prompts(input_file: Path) -> list[dict[str, Any]]:
    prompts = []
    skipped = 0
    with input_file.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            data = json.loads(line)
            if data.get("metadata", {}).get("skip_llm", False):
                skipped += 1
                continue
            prompts.append(data)

    if skipped > 0:
        logger.info(f"Skipped {skipped} prompts natively due to 'skip_llm' flag.")

    return prompts


def parse_thinking(text: str) -> tuple[str | None, str]:
    """Parse thinking content from vLLM output.

    Handles Qwen3 (<think>…</think>) and Gemma 4 (<|channel>thought…<channel|>)
    thinking formats. For Gemma 4, requires SamplingParams(skip_special_tokens=False)
    so boundary tokens are preserved in decoded text (vLLM PR #39027 approach).

    Returns:
        (thinking_content, response_text)
        thinking_content is None if no thinking tags are present.
    """
    # Standard form: <think>...</think>  (Qwen3)
    match = re.search(r"<think>(.*?)</think>(.*)", text, re.DOTALL)
    if match:
        thinking = match.group(1).strip()
        response = match.group(2).strip()
        return thinking or None, response

    # vLLM form: output starts with thinking content, ends with </think>  (Qwen3)
    match = re.search(r"(.*?)</think>(.*)", text, re.DOTALL)
    if match:
        thinking = match.group(1).strip()
        response = match.group(2).strip()
        return thinking or None, response

    # Gemma 4 form: <|channel>thought\n[reasoning]<channel|>\n[answer]
    # Visible only when skip_special_tokens=False is set in SamplingParams.
    match = re.search(r"<\|channel>thought\n?(.*?)<channel\|>(.*)", text, re.DOTALL)
    if match:
        thinking = match.group(1).strip()
        response = match.group(2).strip()
        return thinking or None, response

    return None, text.strip()


def _load_checkpoint(checkpoint_path: Path) -> set[str]:
    """Load completed case_ids from a checkpoint file."""
    if not checkpoint_path.exists():
        return set()
    try:
        with checkpoint_path.open(encoding="utf-8") as f:
            data = json.load(f)
        completed: set[str] = set(data.get("completed_case_ids", []))
        logger.info(
            f"Checkpoint found: {len(completed)} case(s) already completed — "
            f"will resume from checkpoint ({checkpoint_path})"
        )
        return completed
    except Exception as e:
        logger.warning(f"Could not read checkpoint file {checkpoint_path}: {e}")
        return set()


def _save_checkpoint(checkpoint_path: Path, completed_ids: set[str]) -> None:
    """Atomically save completed case_ids to a checkpoint file."""
    tmp = checkpoint_path.with_suffix(".tmp")
    try:
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(
                {"completed_case_ids": sorted(completed_ids)}, f, ensure_ascii=False
            )
        tmp.replace(checkpoint_path)
    except Exception as e:
        logger.warning(f"Failed to save checkpoint: {e}")


def run_local_llm(
    input_file: Path,
    output_file: Path,
    model_name: str = DEFAULT_MODEL,
    tensor_parallel_size: int = DEFAULT_TENSOR_PARALLEL_SIZE,
    pipeline_parallel_size: int = DEFAULT_PIPELINE_PARALLEL_SIZE,
    gpu_memory_utilization: float = DEFAULT_GPU_MEMORY_UTILIZATION,
    max_model_len: int = DEFAULT_MAX_MODEL_LEN,
    temperature: float = DEFAULT_TEMPERATURE,
    max_output_tokens: int = DEFAULT_MAX_OUTPUT_TOKENS,
    enable_thinking: bool = True,
    enforce_eager: bool = False,
    preserve_fields: list[str] | None = None,
    run_report_file: Path | None = None,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    max_num_seqs: int = DEFAULT_MAX_NUM_SEQS,
    max_num_batched_tokens: int = DEFAULT_MAX_NUM_BATCHED_TOKENS,
    swap_space: int = DEFAULT_SWAP_SPACE,
) -> None:
    """Run vLLM inference on prompts and write results in JSONL format.

    Prompts are processed in chunks of `chunk_size`.  After each chunk the
    results are flushed to `output_file` and a checkpoint is updated so that
    a re-run can skip already-finished prompts.
    """
    try:
        from transformers import (  # noqa: PLC0415
            AutoTokenizer,  # pyright: ignore[reportMissingImports]
        )
        from vllm import (  # pyright: ignore[reportMissingImports]  # noqa: PLC0415
            LLM,
            SamplingParams,
        )
    except ImportError as e:
        logger.error(f"Required package not found: {e}")
        logger.error("Install with: uv pip install 'vllm>=0.9.0' transformers")
        sys.exit(1)

    if preserve_fields is None:
        preserve_fields = DEFAULT_PRESERVE_FIELDS

    start_time = time.monotonic()
    start_dt = datetime.now(timezone.utc)

    prompts = load_prompts(input_file)
    logger.info(f"Loaded {len(prompts)} prompts from {input_file}")

    # ── Checkpoint: skip already-completed prompts ──────────────────────────
    output_file.parent.mkdir(parents=True, exist_ok=True)
    checkpoint_path = output_file.with_suffix(".checkpoint.json")
    completed_ids = _load_checkpoint(checkpoint_path)
    if completed_ids:
        original_count = len(prompts)
        prompts = [p for p in prompts if p["case_id"] not in completed_ids]
        logger.info(
            f"Resuming: {len(completed_ids)}/{original_count} already done, "
            f"{len(prompts)} remaining."
        )

    logger.info(f"Loading tokenizer: {model_name}")
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)

    # Extract the token ID for </think> to accurately count thinking tokens later
    try:
        think_end_token_id = tokenizer.encode("</think>", add_special_tokens=False)[-1]
    except Exception:
        think_end_token_id = None
        logger.warning("Could not determine </think> token ID for strict counting.")

    # Gemma 4 uses <channel|> as its thinking-end marker. Unlike Qwen3, Gemma's
    # special tokens must be preserved in the decoded text so parse_thinking() can
    # detect the boundary as a literal string — matching the approach in vLLM PR #39027
    # (Gemma4ReasoningParser sets skip_special_tokens=False via adjust_request()).
    is_gemma = "gemma" in model_name.lower()

    # Phase 1: Pre-scan all prompts to measure token lengths and determine optimal max_model_len
    logger.info(
        f"Pre-scanning {len(prompts)} prompts to compute optimal context length..."
    )
    max_detected_input = 0
    pre_formatted: list[tuple[str, int]] = []  # (formatted_text, token_count)
    for p in prompts:
        instruction = p.get("instruction", "")
        input_text = p.get("input", "")
        # Use proper system/user role separation (matches Gemini/OpenAI batch API behavior).
        # Merging instruction into user content causes local models to echo the system prompt
        # or fail to distinguish input context from expected output.
        messages: list[dict[str, str]] = []
        if instruction:
            messages.append({"role": "system", "content": instruction})
        messages.append({"role": "user", "content": input_text})
        text: str = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            enable_thinking=enable_thinking,
        )
        token_count: int = len(tokenizer.encode(text, add_special_tokens=False))
        pre_formatted.append((text, token_count))
        max_detected_input = max(max_detected_input, token_count)

    # Phase 2: Compute optimal max_model_len (capped at user-specified upper bound)
    suggested_len = max_detected_input + max_output_tokens + AUTO_MAX_LEN_BUFFER
    final_max_len = min(suggested_len, max_model_len)
    logger.info(
        f"Dynamic context optimization: "
        f"max_detected_input={max_detected_input}, "
        f"suggested={suggested_len}, "
        f"final_max_model_len={final_max_len} (user limit={max_model_len})"
    )

    # Phase 3: Initialize vLLM with the computed context length
    logger.info(
        f"Initializing vLLM: model={model_name}, "
        f"tp={tensor_parallel_size}, max_model_len={final_max_len}"
    )
    llm = LLM(
        model=model_name,
        tensor_parallel_size=tensor_parallel_size,
        pipeline_parallel_size=pipeline_parallel_size,
        gpu_memory_utilization=gpu_memory_utilization,
        trust_remote_code=True,
        max_model_len=final_max_len,
        dtype="auto",
        enforce_eager=enforce_eager,
        enable_prefix_caching=True,
        max_num_seqs=max_num_seqs,
        max_num_batched_tokens=max_num_batched_tokens,
        swap_space=swap_space,
    )

    sampling_params = SamplingParams(
        temperature=temperature,
        top_p=DEFAULT_TOP_P,
        top_k=DEFAULT_TOP_K,
        presence_penalty=DEFAULT_PRESENCE_PENALTY,
        max_tokens=max_output_tokens,
        # Keep special tokens in decoded text for Gemma 4 so that parse_thinking()
        # can locate the <channel|> boundary. For all other models the default
        # (skip_special_tokens=True) is used.
        skip_special_tokens=not (is_gemma and enable_thinking),
    )

    # Filter prompts that exceed the final context limit
    max_input_tokens = final_max_len - max_output_tokens
    formatted_prompts: list[str] = []
    skipped_indices: set[int] = set()
    for i, (p, (text, token_count)) in enumerate(
        zip(prompts, pre_formatted, strict=True)
    ):
        if token_count > max_input_tokens:
            logger.warning(
                f"Skipping prompt {p.get('case_id', i)}: "
                f"{token_count} input tokens exceeds limit of {max_input_tokens} "
                f"(final_max_model_len={final_max_len} - max_output_tokens={max_output_tokens})"
            )
            skipped_indices.add(i)
        else:
            formatted_prompts.append(text)

    if skipped_indices:
        logger.warning(
            f"Skipped {len(skipped_indices)} prompts due to context length overflow."
        )

    valid_prompts = [p for i, p in enumerate(prompts) if i not in skipped_indices]
    # formatted_prompts is already the filtered list (only non-skipped entries
    # were appended), so it directly serves as valid_formatted.
    valid_formatted = formatted_prompts

    stats: dict[str, int] = {
        "processed": 0,
        "failed": 0,
        "skipped": len(skipped_indices),
        "total_input_tokens": 0,
        "total_output_tokens": 0,
        "total_thinking_tokens": 0,
    }

    # ── Write skipped-prompt placeholders (append-friendly: only on first run) ─
    # Use append mode so chunks from a resumed run add to existing output.
    # On a fresh run the file doesn't exist yet, so "a" and "w" are equivalent.
    write_mode = "a" if completed_ids else "w"
    with output_file.open(write_mode, encoding="utf-8") as f:
        for i in sorted(skipped_indices):
            skipped_data = prompts[i]
            skipped_result: dict[str, Any] = {"case_id": skipped_data["case_id"]}
            for field in preserve_fields:
                if field in skipped_data:
                    skipped_result[field] = skipped_data[field]
            skipped_result.update(
                {
                    "thinking": None,
                    "llm_response": None,
                    "error": "context_length_exceeded",
                    "input_tokens": 0,
                    "candidate_tokens": 0,
                    "thinking_tokens": 0,
                    "output_tokens": 0,
                }
            )
            f.write(json.dumps(skipped_result, ensure_ascii=False) + "\n")

    # ── Chunked inference with periodic flush ──────────────────────────────
    total_valid = len(valid_prompts)
    logger.info(
        f"Running vLLM inference on {total_valid} prompts in chunks of {chunk_size}..."
    )

    for chunk_start in range(0, total_valid, chunk_size):
        chunk_end = min(chunk_start + chunk_size, total_valid)
        chunk_prompts = valid_prompts[chunk_start:chunk_end]
        chunk_formatted = valid_formatted[chunk_start:chunk_end]

        logger.info(
            f"Chunk {chunk_start // chunk_size + 1}: "
            f"prompts {chunk_start + 1}-{chunk_end} / {total_valid}"
        )
        outputs = llm.generate(chunk_formatted, sampling_params)

        with output_file.open("a", encoding="utf-8") as f:
            for prompt_data, output in zip(chunk_prompts, outputs, strict=True):
                case_id: str = prompt_data["case_id"]

                raw_text: str = output.outputs[0].text
                token_ids: list[int] = list(output.outputs[0].token_ids)

                input_tokens: int = len(output.prompt_token_ids or [])
                output_tokens: int = len(token_ids)

                thinking_tokens = 0
                if enable_thinking:
                    thinking, response = parse_thinking(raw_text)

                    # Fast and strictly accurate token counting via IDs
                    if think_end_token_id and think_end_token_id in token_ids:
                        thinking_tokens = token_ids.index(think_end_token_id) + 1
                    elif thinking is not None:
                        # Fallback: Hit max_tokens before </think> was generated
                        thinking_tokens = output_tokens
                else:
                    thinking, response = None, raw_text.strip()

                candidate_tokens = max(0, output_tokens - thinking_tokens)

                result: dict[str, Any] = {"case_id": case_id}
                for field in preserve_fields:
                    if field in prompt_data:
                        result[field] = prompt_data[field]

                result.update(
                    {
                        "thinking": thinking,
                        "llm_response": response,
                        "input_tokens": input_tokens,
                        "candidate_tokens": candidate_tokens,
                        "thinking_tokens": thinking_tokens,
                        "output_tokens": output_tokens,
                    }
                )

                f.write(json.dumps(result, ensure_ascii=False) + "\n")
                stats["processed"] += 1
                stats["total_input_tokens"] += input_tokens
                stats["total_output_tokens"] += output_tokens
                stats["total_thinking_tokens"] += thinking_tokens
                completed_ids.add(case_id)

        # Flush checkpoint after each chunk
        _save_checkpoint(checkpoint_path, completed_ids)
        logger.info(
            f"Chunk done — {stats['processed']}/{total_valid} processed, "
            f"checkpoint saved."
        )

    # Remove checkpoint file on successful completion
    if checkpoint_path.exists():
        try:
            checkpoint_path.unlink()
            logger.info(f"Checkpoint removed: {checkpoint_path}")
        except Exception as e:
            logger.warning(f"Could not remove checkpoint: {e}")

    elapsed = time.monotonic() - start_time
    end_dt = datetime.now(timezone.utc)

    logger.info(
        f"Done: {stats['processed']} processed, {stats['failed']} failed, {stats['skipped']} skipped"
    )
    logger.info(
        f"Tokens - input: {stats['total_input_tokens']:,}, "
        f"output: {stats['total_output_tokens']:,}, "
        f"thinking: {stats['total_thinking_tokens']:,}"
    )
    logger.info(f"Elapsed: {elapsed:.1f}s ({elapsed / 60:.1f}min)")
    logger.info(f"Results saved to: {output_file}")

    # Save run report
    report_path = run_report_file or output_file.with_suffix(".run.json")

    gpu_info: list[dict[str, str | int]] = []
    try:
        import subprocess  # noqa: PLC0415

        smi = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total,driver_version",
                "--format=csv,noheader",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if smi.returncode == 0:
            for i, line in enumerate(smi.stdout.strip().splitlines()):
                parts = [p.strip() for p in line.split(",")]
                gpu_info.append(
                    {
                        "index": i,
                        "name": parts[0],
                        "memory": parts[1],
                        "driver": parts[2],
                    }
                )
    except FileNotFoundError:
        pass

    report: dict[str, Any] = {
        "start_time": start_dt.isoformat(),
        "end_time": end_dt.isoformat(),
        "elapsed_seconds": round(elapsed, 2),
        "hostname": socket.gethostname(),
        "config": {
            "model": model_name,
            "tensor_parallel_size": tensor_parallel_size,
            "gpu_memory_utilization": gpu_memory_utilization,
            "max_model_len": max_model_len,
            "final_max_model_len": final_max_len,
            "detected_max_input_tokens": max_detected_input,
            "temperature": temperature,
            "top_p": DEFAULT_TOP_P,
            "top_k": DEFAULT_TOP_K,
            "presence_penalty": DEFAULT_PRESENCE_PENALTY,
            "max_output_tokens": max_output_tokens,
            "enable_thinking": enable_thinking,
            "enforce_eager": enforce_eager,
        },
        "gpus": gpu_info,
        "stats": {
            "num_prompts": len(prompts),
            "processed": stats["processed"],
            "failed": stats["failed"],
            "skipped": stats["skipped"],
            "total_input_tokens": stats["total_input_tokens"],
            "total_output_tokens": stats["total_output_tokens"],
            "total_thinking_tokens": stats["total_thinking_tokens"],
        },
        "input_file": str(input_file),
        "output_file": str(output_file),
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    with report_path.open("w", encoding="utf-8") as rf:
        json.dump(report, rf, indent=2, ensure_ascii=False)
    logger.info(f"Run report saved to: {report_path}")


class Args(Protocol):
    """Protocol for CLI arguments."""

    input: Path
    output: Path
    model: str
    tensor_parallel_size: int
    pipeline_parallel_size: int
    gpu_memory_utilization: float
    max_model_len: int
    temperature: float
    max_output_tokens: int
    disable_thinking: bool
    enforce_eager: bool
    preserve_fields: list[str]
    run_report: Path | None
    chunk_size: int
    max_num_seqs: int
    max_num_batched_tokens: int
    swap_space: int


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Local LLM inference using vLLM (Qwen3.6) — replaces run_batch.py"
    )
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Input JSONL file (case_id, instruction, input, metadata)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Output JSONL file (same format as run_batch.py results)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help=f"HuggingFace model ID (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--tensor-parallel-size",
        type=int,
        default=DEFAULT_TENSOR_PARALLEL_SIZE,
        help=f"Number of GPUs for tensor parallelism (default: {DEFAULT_TENSOR_PARALLEL_SIZE})",
    )
    parser.add_argument(
        "--pipeline-parallel-size",
        type=int,
        default=DEFAULT_PIPELINE_PARALLEL_SIZE,
        help=f"Number of pipeline stages (default: {DEFAULT_PIPELINE_PARALLEL_SIZE}). "
        "Use TP=4 PP=2 to spread across 8 GPUs with FP8 block-quantized MoE models.",
    )
    parser.add_argument(
        "--gpu-memory-utilization",
        type=float,
        default=DEFAULT_GPU_MEMORY_UTILIZATION,
        help=f"GPU memory utilization 0.0-1.0 (default: {DEFAULT_GPU_MEMORY_UTILIZATION})",
    )
    parser.add_argument(
        "--max-model-len",
        type=int,
        default=DEFAULT_MAX_MODEL_LEN,
        help=f"Maximum context length (default: {DEFAULT_MAX_MODEL_LEN})",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=DEFAULT_TEMPERATURE,
        help=f"Sampling temperature (default: {DEFAULT_TEMPERATURE}, recommended for thinking mode)",
    )
    parser.add_argument(
        "--max-output-tokens",
        type=int,
        default=DEFAULT_MAX_OUTPUT_TOKENS,
        help=f"Maximum output tokens (default: {DEFAULT_MAX_OUTPUT_TOKENS})",
    )
    parser.add_argument(
        "--disable-thinking",
        action="store_true",
        help="Disable Qwen3 thinking mode (enabled by default)",
    )
    parser.add_argument(
        "--enforce-eager",
        action="store_true",
        help="Disable CUDA graph compilation (slower but avoids IPC issues in containers)",
    )
    parser.add_argument(
        "--preserve-fields",
        nargs="+",
        default=DEFAULT_PRESERVE_FIELDS,
        help=f"Fields to carry over from input to output (default: {DEFAULT_PRESERVE_FIELDS})",
    )
    parser.add_argument(
        "--run-report",
        type=Path,
        help="Path to save run report JSON with env/timing info (default: <output>.run.json)",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=DEFAULT_CHUNK_SIZE,
        help=(
            f"Number of prompts per vLLM generate() call (default: {DEFAULT_CHUNK_SIZE}). "
            "Results are flushed to disk and checkpointed after each chunk. "
            "Re-running with the same --output will resume from the last checkpoint."
        ),
    )
    parser.add_argument("--max-num-seqs", type=int, default=DEFAULT_MAX_NUM_SEQS)
    parser.add_argument(
        "--max-num-batched-tokens", type=int, default=DEFAULT_MAX_NUM_BATCHED_TOKENS
    )
    parser.add_argument("--swap-space", type=int, default=DEFAULT_SWAP_SPACE)

    args = cast(Args, parser.parse_args())

    run_local_llm(
        input_file=args.input,
        output_file=args.output,
        model_name=args.model,
        tensor_parallel_size=args.tensor_parallel_size,
        pipeline_parallel_size=args.pipeline_parallel_size,
        gpu_memory_utilization=args.gpu_memory_utilization,
        max_model_len=args.max_model_len,
        temperature=args.temperature,
        max_output_tokens=args.max_output_tokens,
        enable_thinking=not args.disable_thinking,
        enforce_eager=args.enforce_eager,
        preserve_fields=args.preserve_fields,
        run_report_file=args.run_report,
        chunk_size=args.chunk_size,
        max_num_seqs=args.max_num_seqs,
        max_num_batched_tokens=args.max_num_batched_tokens,
        swap_space=args.swap_space,
    )


if __name__ == "__main__":
    main()
