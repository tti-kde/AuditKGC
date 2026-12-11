#!/bin/bash
# Step 3-B: Reranking Evaluation
source "$(dirname "$0")/utils.sh"; set -e

DATASET=${1:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation]}
PREDS_DIR=${2:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation]}
MODEL=${3:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation]}
RULE_DIR=${4:?Usage: $0 <dataset> <preds_dir> <model> <rule_dir> [top_m] [n_per_relation]}
DEFAULT_TOP_M=$(uv run python -c "from src.core.dataset_config import get_default_top_m_reranking; print(get_default_top_m_reranking('$DATASET'))") || { echo "Error: Failed to query default top_m. Is the uv environment set up?"; exit 1; }
TOP_M=${5:-$DEFAULT_TOP_M}
N_PER_RELATION=$6

# Define workspace based on rule tag
if [ "$RULE_DIR" = "none" ] || [ -z "$RULE_DIR" ]; then
    RULE_TAG="no_rule"
else
    RULE_TAG=$(echo "$RULE_DIR" | sed 's|.*/rules/||; s|/inference_rules||; s|/|_|g')
fi
SPLIT=$(basename "$PREDS_DIR")
N_PART="top$TOP_M${N_PER_RELATION:+"_n$N_PER_RELATION"}"
WORK_DIR="prompts/$DATASET/reranking/$MODEL/rule_$RULE_TAG/$N_PART/$SPLIT"
RESULTS_FILE="$WORK_DIR/results.jsonl"
OUT_DIR="${PREDS_DIR}_reranked_${MODEL}_rule_${RULE_TAG}_$N_PART"
TRUNC_CONFIG_FILE="$WORK_DIR/truncation_config.json"

echo "=== Step 3-B: Reranking Evaluation ($DATASET / $SPLIT) ==="

if [ "$SPLIT" = "valid" ]; then
    echo "[1/3] Tuning k-truncation on validation results..."
    uv run python -m src.evaluation.tune_truncation_k \
        --input "$RESULTS_FILE" \
        --output "$TRUNC_CONFIG_FILE" \
        --kgc-preds-dir "$PREDS_DIR" \
        --data-dir "data/$DATASET"
    TRUNC_OPT=("--truncation-config" "$TRUNC_CONFIG_FILE")
else
    echo "[1/3] Non-validation split — skipping k-truncation tuning."
    VALID_TRUNC_CONFIG="prompts/$DATASET/reranking/$MODEL/rule_$RULE_TAG/$N_PART/valid/truncation_config.json"
    if [ -f "$VALID_TRUNC_CONFIG" ]; then
        echo "  -> Using truncation config from validation: $VALID_TRUNC_CONFIG"
        TRUNC_OPT=("--truncation-config" "$VALID_TRUNC_CONFIG")
    else
        echo "  -> No validation truncation config found; applying reranking without truncation."
        TRUNC_OPT=()
    fi
fi

echo "[2/3] Parsing responses and applying reranking..."
uv run python -m src.tasks.reranking.save \
    --input "$RESULTS_FILE" \
    --output-dir "$OUT_DIR" \
    --kgc-preds-dir "$PREDS_DIR" \
    --data-dir "data/$DATASET" \
    "${TRUNC_OPT[@]}"

echo "[3/3] Evaluating reranked results..."
uv run python -m src.evaluation.eval --path "$OUT_DIR" --data-dir "data/$DATASET"

echo "SUCCESS: Results saved to $OUT_DIR"
