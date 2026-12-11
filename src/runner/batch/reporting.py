"""Reporting and pricing utilities for batch processing."""

import logging

logger = logging.getLogger(__name__)


def get_pricing(model_name: str) -> tuple[float, float]:
    """Get pricing for the specified model (per million tokens in USD).

    Returns:
        tuple[float, float]: (input_cost_per_million, output_cost_per_million)
    """
    model_lower = model_name.lower()
    costs = None

    # Partner models (OpenAI via Vertex AI)
    if "gpt-oss-120b" in model_lower:
        costs = (0.045, 0.18)
    elif "gpt-oss-20b" in model_lower:
        costs = (0.035, 0.125)
    # Gemini models - Batch processing is discounted by 50%
    elif "gemini-3.1-pro" in model_lower:
        # Regular: 2.00 / 12.00 -> Batch: 1.00 / 6.00
        costs = (1.00, 6.00)
    elif "gemini-3-flash" in model_lower:
        # Regular: 0.50 / 3.00 -> Batch: 0.25 / 1.50
        costs = (0.25, 1.50)
    elif "gemini-2.5-pro" in model_lower:
        # Regular: 1.25 / 10.00 -> Batch: 0.625 / 5.00
        costs = (0.625, 5.00)
    elif "gemini-2.5-flash-lite" in model_lower:
        # Regular: 0.10 / 0.40 -> Batch: 0.05 / 0.20
        costs = (0.05, 0.20)
    elif "gemini-2.5-flash" in model_lower:
        # Regular: 0.30 / 2.50 -> Batch: 0.15 / 1.25 (output incl. thinking tokens)
        costs = (0.15, 1.25)

    if costs is not None:
        return costs

    # Default fallback
    logger.warning(
        f"Unknown model '{model_name}': using default pricing (0.05/0.20 per M tokens). "
        "Add this model to get_pricing() for accurate cost reporting."
    )
    return 0.05, 0.20


def create_cost_report(
    progress: dict[str, int], model_name: str
) -> dict[str, str | dict[str, int | str | float]]:
    """Create cost report from progress data."""
    total_input_tokens = progress.get("total_input_tokens", 0)
    total_output_tokens = progress.get("total_output_tokens", 0)

    input_token_cost_per_million, output_token_cost_per_million = get_pricing(
        model_name
    )
    input_token_cost = total_input_tokens * (input_token_cost_per_million / 1_000_000)
    output_token_cost = total_output_tokens * (
        output_token_cost_per_million / 1_000_000
    )
    total_cost = input_token_cost + output_token_cost

    return {
        "model": model_name,
        "pricing": {
            "input_token_cost_per_million": input_token_cost_per_million,
            "output_token_cost_per_million": output_token_cost_per_million,
            "currency": "USD",
        },
        "usage": {
            "total_requests": progress.get("processed_count", 0),
            "successful_requests": progress.get("successful_requests", 0),
            "total_input_tokens": total_input_tokens,
            "total_output_tokens": total_output_tokens,
            "total_candidate_tokens": progress.get("total_candidate_tokens", 0),
            "total_thinking_tokens": progress.get("total_thinking_tokens", 0),
            "total_tokens": total_input_tokens + total_output_tokens,
        },
        "cost": {
            "input_cost_usd": round(input_token_cost, 6),
            "output_cost_usd": round(output_token_cost, 6),
            "total_cost_usd": round(total_cost, 6),
        },
    }


def print_summary(progress: dict[str, int], model_name: str) -> None:
    """Print summary of API execution."""
    cost_report = create_cost_report(progress, model_name)
    usage = cost_report["usage"]
    cost = cost_report["cost"]

    if not isinstance(usage, dict):
        raise TypeError(f"Expected 'usage' to be dict, got {type(usage)}")
    if not isinstance(cost, dict):
        raise TypeError(f"Expected 'cost' to be dict, got {type(cost)}")

    print(f"\n{'=' * 50}")
    print(f"Done! Processed {progress.get('processed_count', 0)} prompts.")
    print(f"Model: {model_name}")
    print("\nToken Usage:")
    print(f"  Input tokens:     {usage['total_input_tokens']:,}")
    print(f"  Output tokens:    {usage['total_output_tokens']:,}")
    if float(usage.get("total_thinking_tokens", 0)) > 0:
        print(f"    - Candidates:   {usage.get('total_candidate_tokens', 0):,}")
        print(f"    - Thinking:     {usage.get('total_thinking_tokens', 0):,}")
    print(f"  Total tokens:     {usage['total_tokens']:,}")
    print("\nEstimated Cost:")
    print(f"  Input cost:  ${cost['input_cost_usd']:.6f}")
    print(f"  Output cost: ${cost['output_cost_usd']:.6f}")
    print(f"  Total cost:  ${cost['total_cost_usd']:.6f}")
    print(f"{'=' * 50}")
