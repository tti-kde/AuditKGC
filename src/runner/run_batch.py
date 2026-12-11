#!/usr/bin/env python3
"""Unified batch API execution script for Vertex AI (Gemini and OpenAI models)."""

import argparse
import logging
import sys
from pathlib import Path
from typing import Protocol, cast

from src.runner.batch import execute_batch

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# Constants
PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "outputs"
DEFAULT_MODEL_NAME = "gemini-2.5-flash-lite"
DEFAULT_TEMPERATURE = 0.0
DEFAULT_MAX_OUTPUT_TOKENS = 60000
DEFAULT_PRESERVE_FIELDS = ["metadata"]
EXPENSIVE_MODELS = ["gemini-2.5-pro", "gemini-3.1-pro", "gpt-4o"]


class Args(Protocol):
    input: Path
    output: Path | None
    model: str
    temperature: float
    max_output_tokens: int
    preserve_fields: list[str]
    cost_report: Path | None
    disable_thinking: bool
    yes: bool


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Execute Batch API (Vertex AI / OpenAI)"
    )
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Input JSONL file containing prompts (must have 'case_id' and 'input' fields)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Output JSONL file for results (default: auto-generated in outputs/)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL_NAME,
        help=f"Model name (default: {DEFAULT_MODEL_NAME})",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=DEFAULT_TEMPERATURE,
        help=f"Temperature for generation (default: {DEFAULT_TEMPERATURE})",
    )
    parser.add_argument(
        "--max-output-tokens",
        type=int,
        default=DEFAULT_MAX_OUTPUT_TOKENS,
        help=f"Maximum output tokens (default: {DEFAULT_MAX_OUTPUT_TOKENS})",
    )
    parser.add_argument(
        "--preserve-fields",
        nargs="+",
        default=DEFAULT_PRESERVE_FIELDS,
        help=f"List of fields to preserve from input to output (default: {DEFAULT_PRESERVE_FIELDS})",
    )
    parser.add_argument(
        "--cost-report",
        type=Path,
        help="Path to save cost report JSON (optional)",
    )
    parser.add_argument(
        "--disable-thinking",
        action="store_true",
        help="Disable thinking mode (Gemini only)",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Skip confirmation prompt for expensive models",
    )

    args = cast(Args, parser.parse_args())

    # Cost Guard
    if any(m in args.model.lower() for m in EXPENSIVE_MODELS) and not args.yes:
        logger.warning(f"The model '{args.model}' is potentially expensive.")
        try:
            confirm = input(
                f"Are you sure you want to proceed with a batch job for '{args.model}'? (yes/no): "
            )
            if confirm.lower() != "yes":
                logger.info("Aborted by user.")
                sys.exit(1)
        except EOFError:
            logger.error(
                "Non-interactive environment detected and --yes not provided. Aborting for safety."
            )
            sys.exit(1)

    # Determine output path if not specified
    if args.output:
        output_file = args.output
    else:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        # Unified naming logic
        if "pro" in args.model.lower():
            # Match the legacy gemini_2_5_pro_batch_runner.py style for pro models
            output_file = (
                args.input.parent / f"llm_results_{args.model}_{args.input.stem}.jsonl"
            )
        else:
            # Match the legacy batch_api.py style for others
            base_name = args.input.stem
            if "prompts" in base_name:
                base_name = base_name.replace("prompts", "results")
            else:
                base_name = f"results_{base_name}"
            output_file = OUTPUT_DIR / f"{base_name}.jsonl"

    # Determine cost report path if not specified
    cost_report_file = args.cost_report or output_file.with_suffix(".cost.json")

    logger.info(f"Executing batch for {args.model}...")
    logger.info(f"Output will be saved to: {output_file}")
    logger.info(f"Cost report will be saved to: {cost_report_file}")

    execute_batch(
        input_file=args.input,
        output_file=output_file,
        output_dir=OUTPUT_DIR,
        cost_report_file=cost_report_file,
        model_name=args.model,
        enable_thinking=not args.disable_thinking,
        preserve_fields=args.preserve_fields,
        temperature=args.temperature,
        max_output_tokens=args.max_output_tokens,
    )


if __name__ == "__main__":
    main()
