#!/bin/bash
# Step 3-A: Reranking Inference
source "$(dirname "$0")/utils.sh"; set -e

DATASET=${1:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation] [relation_filter...]}
PREDS_DIR=${2:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation] [relation_filter...]}
MODEL=${3:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation] [relation_filter...]}
RULE_DIR=${4:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation] [relation_filter...]}
DEFAULT_TOP_M=$(uv run python -c "from src.core.dataset_config import get_default_top_m_reranking; print(get_default_top_m_reranking('$DATASET'))") || { echo "Error: Failed to query default top_m. Is the uv environment set up?"; exit 1; }
TOP_M=${5:-$DEFAULT_TOP_M}
N_PER_RELATION=$6
shift 6 || shift $#
RELATION_FILTER=("$@")  # remaining args are relation names to filter

# Extract rule tag and define workspace
if [ "$RULE_DIR" = "none" ] || [ -z "$RULE_DIR" ]; then
    RULE_TAG="no_rule"
    RULES_ARGS=()
else
    RULE_TAG=$(echo "$RULE_DIR" | sed 's|.*/rules/||; s|/inference_rules||; s|/|_|g')
    RULES_ARGS=("--rules_dir" "$RULE_DIR")
fi
SPLIT=$(basename "$PREDS_DIR")
N_PART="top$TOP_M${N_PER_RELATION:+"_n$N_PER_RELATION"}"
WORK_DIR="prompts/$DATASET/reranking/$MODEL/rule_$RULE_TAG/$N_PART/$SPLIT"
PROMPTS_FILE="$WORK_DIR/prompts.jsonl"
RESULTS_FILE="$WORK_DIR/results.jsonl"

_RULE_DERIVED_N=$(echo "$RULE_TAG" | grep -oP '(?<=_n)\d+' | head -1)
if [ -n "$_RULE_DERIVED_N" ]; then
    DEFAULT_MAX_NEIGHBORS=$_RULE_DERIVED_N
else
    DEFAULT_MAX_NEIGHBORS=$(uv run python -c "from src.core.dataset_config import get_default_max_neighbors; print(get_default_max_neighbors('$DATASET'))") || { echo "Error: Failed to query default max_neighbors. Is the uv environment set up?"; exit 1; }
fi
MAX_NEIGHBORS=${MAX_NEIGHBORS:-$DEFAULT_MAX_NEIGHBORS}

mkdir -p "$WORK_DIR"
echo "=== Step 3-A: Reranking Inference ($DATASET / $SPLIT, top_m=$TOP_M, max_neighbors=$MAX_NEIGHBORS) ==="

echo "[1/2] Creating reranking prompts..."
uv run python -m src.tasks.reranking.engine \
    --dataset_name "$DATASET" \
    --preds_dir "$PREDS_DIR" \
    --output_file "$PROMPTS_FILE" \
    --top_m "$TOP_M" \
    "${RULES_ARGS[@]}" \
    ${N_PER_RELATION:+--n_per_relation "$N_PER_RELATION"} \
    ${MAX_DESC_CHARS:+--max_desc_chars "$MAX_DESC_CHARS"} \
    --max_neighbors "$MAX_NEIGHBORS" \
    ${RELATION_FILTER:+--relation-filter "${RELATION_FILTER[@]}"}

echo "[2/2] Running LLM ($MODEL)..."
run_llm "$PROMPTS_FILE" "$RESULTS_FILE" "$MODEL" "$WORK_DIR/cost.json"

echo "SUCCESS: Results saved to $RESULTS_FILE"
