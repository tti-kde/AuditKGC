#!/bin/bash
# Rule Generation
#
# Usage: $0 <dataset> <train_preds_dir> <model> [samples] [neighbors] [seed]
# Env vars:
#   RELATIONS: optional space-separated list of forward relations to limit
#              generation to (e.g., RELATIONS="result_of causes complicates").
#              Inverses are NOT auto-included — list them explicitly if needed
#              (e.g., RELATIONS="result_of result_of_inv causes causes_inv").
source "$(dirname "$0")/utils.sh"; set -e

DATASET=${1:?Usage: $0 <dataset> <train_preds_dir> <model> [samples] [neighbors] [seed]}
TRAIN_PREDS_DIR=${2:?Usage: $0 <dataset> <train_preds_dir> <model> [samples] [neighbors] [seed]}
MODEL=${3:?Usage: $0 <dataset> <train_preds_dir> <model> [samples] [neighbors] [seed]}
MAX_SAMPLES=${4:-20}
DEFAULT_MAX_NEIGHBORS=$(uv run python -c "from src.core.dataset_config import get_default_max_neighbors; print(get_default_max_neighbors('$DATASET'))") || { echo "Error: Failed to query default max_neighbors. Is the uv environment set up?"; exit 1; }
MAX_NEIGHBORS=${5:-$DEFAULT_MAX_NEIGHBORS}
SEED=${6:-42}

TAG="s${MAX_SAMPLES}_n${MAX_NEIGHBORS}_seed${SEED}"
BASE_DIR="prompts/$DATASET/rules/$MODEL/$TAG"
PROMPTS_FILE="$BASE_DIR/prompts.jsonl"
RESULTS_FILE="$BASE_DIR/results.jsonl"
COST_FILE="$BASE_DIR/cost.json"
RULES_DIR="$BASE_DIR/inference_rules"

# Optional relation filter (space-separated). When unset, all valid relations
# are processed (current default behavior).
RELATIONS_ARGS=()
if [ -n "${RELATIONS:-}" ]; then
    # shellcheck disable=SC2206
    RELATIONS_ARRAY=($RELATIONS)
    RELATIONS_ARGS=(--relations "${RELATIONS_ARRAY[@]}")
    echo "Filtering to relations: ${RELATIONS_ARRAY[*]}"
fi

mkdir -p "$BASE_DIR"
echo "=== Step 1: Rule Generation ($DATASET, seed=$SEED) ==="

echo "[1/3] Creating generation prompts..."
uv run python -m src.tasks.rule_gen.generation \
    --dataset_name "$DATASET" \
    --train_preds_dir "$TRAIN_PREDS_DIR" \
    --output_file "$PROMPTS_FILE" \
    --max_samples "$MAX_SAMPLES" \
    --max_neighbors "$MAX_NEIGHBORS" \
    --seed "$SEED" \
    "${RELATIONS_ARGS[@]}"

echo "[2/3] Running LLM ($MODEL)..."
run_llm "$PROMPTS_FILE" "$RESULTS_FILE" "$MODEL" "$COST_FILE"

echo "[3/3] Saving rules..."
uv run python -m src.tasks.rule_gen.save \
    --results "$RESULTS_FILE" \
    --output-dir "$RULES_DIR" \
    --dataset-name "$DATASET"

echo "SUCCESS: Rules saved to $RULES_DIR"
