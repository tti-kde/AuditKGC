#!/bin/bash
# Step 3: Reranking Pipeline (Inference + Evaluation)
source "$(dirname "$0")/utils.sh"; set -e
SCRIPT_DIR="$(dirname "$0")"

# Pass all arguments to infer (including optional relation filter at $7+)
# Pass only the first 6 to eval (it does not accept a relation filter)
echo "=== Beginning Full Reranking Pipeline ==="
"$SCRIPT_DIR/rerank_infer.sh" "$@"
"$SCRIPT_DIR/rerank_eval.sh" "${@:1:6}"

echo "=== Pipeline Complete ==="
