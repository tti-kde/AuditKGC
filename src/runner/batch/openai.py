"""OpenAI-specific utilities for batch processing on Vertex AI."""

import json
from pathlib import Path
from typing import Any


def is_openai_model(model_name: str) -> bool:
    """Check if the model is an OpenAI partner model."""
    return "gpt-oss" in model_name.lower() or "openai" in model_name.lower()


def normalize_model_name(model_name: str, for_batch_prediction: bool = False) -> str:
    """Normalize model name to full Vertex AI format for OpenAI models."""
    if model_name.startswith("publishers/"):
        return model_name

    if is_openai_model(model_name):
        base_name = model_name
        if for_batch_prediction and not base_name.endswith("-maas"):
            base_name = f"{base_name}-maas"
        return f"publishers/openai/models/{base_name}"

    return model_name


def create_batch_input_openai(
    prompts: list[dict[str, Any]],
    batch_input_file: Path,
    model_name: str,
    temperature: float = 0.0,
    max_output_tokens: int = 8192,
) -> None:
    """Create batch input file in OpenAI API schema format for Vertex AI."""
    with batch_input_file.open("w", encoding="utf-8") as f:
        for prompt_data in prompts:
            case_id = prompt_data["case_id"]
            instruction = prompt_data.get("instruction", "")
            user_input = prompt_data["input"]

            messages = []
            if instruction:
                messages.append({"role": "system", "content": instruction})
            messages.append({"role": "user", "content": user_input})

            # OpenAI API schema format
            batch_request = {
                "custom_id": case_id,
                "method": "POST",
                "url": "/v1/chat/completions",
                "body": {
                    "model": model_name,
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_output_tokens,
                },
            }

            f.write(json.dumps(batch_request, ensure_ascii=False) + "\n")
