"""Gemini-specific utilities for batch processing."""

import json
from pathlib import Path
from typing import Any


def normalize_model_name(model_name: str) -> str:
    """Normalize model name to full Vertex AI format if needed."""
    if model_name.startswith("publishers/"):
        return model_name
    return model_name


def create_batch_input_gemini(
    prompts: list[dict[str, Any]],
    batch_input_file: Path,
    enable_thinking: bool = True,
    temperature: float = 0.0,
    max_output_tokens: int = 8192,
) -> None:
    """Create batch input file in JSONL format for Vertex AI Gemini."""
    with batch_input_file.open("w", encoding="utf-8") as f:
        for prompt_data in prompts:
            generation_config: dict[str, Any] = {
                "temperature": temperature,
                "maxOutputTokens": max_output_tokens,
            }
            if enable_thinking:
                generation_config["thinkingConfig"] = {
                    "include_thoughts": True,
                    "thinking_budget": -1,
                }

            case_id = prompt_data["case_id"]
            instruction = prompt_data.get("instruction", "")
            user_input = prompt_data["input"]

            # Construct the batch request
            batch_request: dict[str, Any] = {
                "request": {
                    "contents": [{"role": "user", "parts": [{"text": user_input}]}],
                },
                "case_id": case_id,
            }

            # Add system instruction if provided
            if instruction:
                batch_request["request"]["system_instruction"] = {
                    "parts": [{"text": instruction}]
                }

            if generation_config:
                batch_request["request"]["generationConfig"] = generation_config

            f.write(json.dumps(batch_request, ensure_ascii=False) + "\n")


def parse_gemini_response(
    response_data: dict[str, Any],
) -> tuple[str, str | None, int, int, int]:
    """Parse Gemini response to extract text, thinking, and token counts.

    Returns:
        tuple: (response_text, thinking_str, input_tokens, candidate_tokens, thought_tokens)
    """
    candidates = response_data.get("candidates", [])
    response_text = ""
    thinking_content = []

    if candidates:
        content = candidates[0].get("content", {})
        parts = content.get("parts", [])
        for part in parts:
            if part.get("thought", False):
                thinking_content.append(part.get("text", ""))
            elif "text" in part:
                response_text += part["text"]

    usage = response_data.get("usageMetadata", {})
    input_tokens = usage.get("promptTokenCount") or usage.get("prompt_token_count", 0)
    candidate_tokens = usage.get("candidatesTokenCount") or usage.get(
        "candidates_token_count", 0
    )
    thought_tokens = usage.get("thoughtsTokenCount") or usage.get(
        "thoughts_token_count", 0
    )

    thinking_str = "\n".join(thinking_content) if thinking_content else None

    return response_text, thinking_str, input_tokens, candidate_tokens, thought_tokens
