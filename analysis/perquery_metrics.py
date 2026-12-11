"""Cache per-query reciprocal-rank sums for paired bootstrap resampling.

For every ``(h, r)`` query in a directory of query-level prediction files
this writes ``{"h|r": [sum_rr, sum_hits1, n_targets]}`` under the same
filtered protocol as ``src.evaluation.eval``. Relation files are processed
in parallel because the YAGO3-10 prediction directories are 50-65 GB, so a
single pass takes hours while the cache is a few hundred kilobytes.

Usage:
    uv run python -m analysis.perquery_metrics \
        --data-dir data/wn18rr \
        --preds-dir outputs/simkgc_baseline/wn18rr/test \
        --output analysis/outputs/perquery/pq_wn18rr_backbone.json
"""

from __future__ import annotations

import argparse
import json
from multiprocessing import Pool
from pathlib import Path

from src.core.models import KGCPrediction
from src.core.utils import stream_jsonl
from src.evaluation.eval import SimpleTripletDict, calc_metrics

PerQueryCache = dict[str, list[float]]

DEFAULT_WORKERS = 24

# Worker-process state, filled by ``_init_worker``.
_WORKER_STATE: dict[str, SimpleTripletDict] = {}


def query_metrics(pred: KGCPrediction, triplets: SimpleTripletDict) -> list[float]:
    """Return ``[sum_rr, sum_hits1, n_targets]`` for one query under filtering."""
    ranked = [c.entity_id for c in pred.candidates]
    known = triplets.get_neighbors(pred.head_id, pred.relation.replace("/", "_"))
    sum_rr = 0.0
    sum_hits1 = 0.0
    for tail in pred.correct_ts:
        metrics = calc_metrics(ranked, tail, known - {tail})
        sum_rr += metrics["mrr"]
        sum_hits1 += metrics["hits@1"]
    return [sum_rr, sum_hits1, float(len(pred.correct_ts))]


def _init_worker(data_dir: Path) -> None:
    _WORKER_STATE["triplets"] = SimpleTripletDict(data_dir)


def _process_file(path: Path) -> PerQueryCache:
    triplets = _WORKER_STATE["triplets"]
    cache: PerQueryCache = {}
    for item in stream_jsonl(path):
        pred = KGCPrediction.model_validate(item)
        cache[f"{pred.head_id}|{pred.relation}"] = query_metrics(pred, triplets)
    return cache


def build_cache(data_dir: Path, preds_dir: Path, workers: int) -> PerQueryCache:
    """Compute the per-query cache for every ``*.jsonl`` file in ``preds_dir``."""
    files = sorted(preds_dir.glob("*.jsonl"))
    if not files:
        raise FileNotFoundError(
            f"No prediction files in {preds_dir}\n"
            "Expected query-level JSONL files, one per relation, e.g. "
            "outputs/simkgc_baseline/wn18rr/test/_hypernym.jsonl"
        )
    cache: PerQueryCache = {}
    with Pool(
        min(workers, len(files)), initializer=_init_worker, initargs=(data_dir,)
    ) as pool:
        for part in pool.imap_unordered(_process_file, files):
            cache.update(part)
    return cache


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--preds-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS)
    return parser.parse_args()


def main() -> None:
    """Build the cache and write it as JSON."""
    args = parse_args()
    cache = build_cache(args.data_dir, args.preds_dir, args.workers)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(cache))
    print(f"{args.output}: {len(cache)} queries")


if __name__ == "__main__":
    main()
