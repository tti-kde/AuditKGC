#!/bin/bash
# Shared utilities for shell scripts

# List of model keywords that indicate a local LLM (vLLM) should be used.
LOCAL_LLM_KEYWORDS=(
    "Qwen"
    "DeepSeek"
    "gemma"
)

# Function to check if a model name refers to a local LLM runner
is_local_llm() {
    local model_name="$1"
    for kw in "${LOCAL_LLM_KEYWORDS[@]}"; do
        if echo "$model_name" | grep -iq "$kw"; then
            return 0 # True
        fi
    done
    return 1 # False
}

# Helper to run LLM (decides between local vLLM or batch API based on model name)
run_llm() {
    local input_file="$1"
    local output_file="$2"
    local model_name="$3"
    local report_path="$4"

    if is_local_llm "$model_name"; then
        uv run python -m src.runner.run_local_llm \
            --input "$input_file" \
            --output "$output_file" \
            --model "$model_name" \
            --run-report "$report_path"
    else
        uv run python -m src.runner.run_batch \
            --input "$input_file" \
            --output "$output_file" \
            --model "$model_name" \
            --cost-report "$report_path"
    fi
}
