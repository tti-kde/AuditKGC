import argparse
import json
import logging
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Protocol, cast

from tqdm import tqdm

from src.core.models import KGCPrediction
from src.core.utils import stream_jsonl

# Project Root for local file paths
_root = Path(__file__).resolve().parents[2]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# Constants
METRICS = [
    "mrr",
    "hits@1",
    "hits@3",
    "hits@10",
    "hits@50",
    "hits@100",
    "hits@300",
    "hits@500",
    "hits@1000",
    "hits@3000",
    "hits@5000",
    "hits@10000",
]
HITS_THRESHOLDS = [1, 3, 10, 50, 100, 300, 500, 1000, 3000, 5000, 10000]
MISSING_RANK_CONSERVATIVE = 1_000_000  # Conservative rank if not in top-k

# Global variable for worker processes
GLOBAL_TRIPLETS: "SimpleTripletDict | None" = None


class SimpleTripletDict:
    def __init__(self, data_dir: Path):
        self.hr2tails: dict[tuple[str, str], set[str]] = {}
        for split in ["train", "valid", "test"]:
            path = data_dir / f"{split}.txt"
            if path.exists():
                self._load(path)

    def _load(self, path: Path) -> None:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) != 3:
                    raise ValueError(
                        f"Expected 3 tab-separated fields in {path}, "
                        f"got {len(parts)}: {line!r}"
                    )
                h, r, t = parts
                # Normalize relation: FB15k-237 uses "/" separators (e.g. /film/film/genre)
                # while the pipeline stores relations with "_" (e.g. _film_film_genre).
                r = r.replace("/", "_")
                # Add original triplet
                self._add(h, r, t)
                # Add inverse triplet
                self._add(t, r + "_inv", h)

    def _add(self, h: str, r: str, t: str) -> None:
        key = (h, r)
        if key not in self.hr2tails:
            self.hr2tails[key] = set()
        self.hr2tails[key].add(t)

    def get_neighbors(self, h: str, r: str) -> set[str]:
        return self.hr2tails.get((h, r), set())


def calc_metrics(ranked: list[str], gt: str, exclude: set[str]) -> dict[str, float]:
    """Calculate evaluation metrics for a single prediction.

    Args:
        ranked: List of ranked entity IDs (candidates)
        gt: Ground truth entity ID
        exclude: Set of entity IDs to exclude from ranking

    Returns:
        Dictionary containing MRR and Hits@K metrics
    """
    rank = None
    cur_rank = 1
    for c in ranked:
        if c == gt:
            rank = cur_rank
            break
        if c not in exclude:
            cur_rank += 1

    if rank is None:
        rank = MISSING_RANK_CONSERVATIVE
    return {
        "mrr": 1 / rank,
        "hits@1": float(rank <= 1),
        "hits@3": float(rank <= 3),
        "hits@10": float(rank <= 10),
        "hits@50": float(rank <= 50),
        "hits@100": float(rank <= 100),
        "hits@300": float(rank <= 300),
        "hits@500": float(rank <= 500),
        "hits@1000": float(rank <= 1000),
        "hits@3000": float(rank <= 3000),
        "hits@5000": float(rank <= 5000),
        "hits@10000": float(rank <= 10000),
    }


def process_one_file(file_path: Path) -> tuple[dict, dict]:
    global GLOBAL_TRIPLETS  # noqa: PLW0602
    if GLOBAL_TRIPLETS is None:
        raise RuntimeError("GLOBAL_TRIPLETS is not initialized")

    all_triplets = GLOBAL_TRIPLETS
    rel_stats = {}
    rel_counts = {}

    def update_stats(rel: str, metrics: dict[str, float]) -> None:
        if rel not in rel_stats:
            rel_stats[rel] = dict.fromkeys(METRICS, 0.0)
            rel_counts[rel] = 0
        for k in METRICS:
            rel_stats[rel][k] += metrics[k]
        rel_counts[rel] += 1

    # Stream JSONL to save memory
    count = 0
    for item in stream_jsonl(file_path):
        res = KGCPrediction.model_validate(item)
        ranked = [c.entity_id for c in res.candidates]
        gt_set = all_triplets.get_neighbors(res.head_id, res.relation.replace("/", "_"))
        for target in res.correct_ts:
            m = calc_metrics(ranked, target, gt_set - {target})
            update_stats(res.relation, m)
        count += 1

    if count == 0:
        return {}, {}

    return rel_stats, rel_counts


def run_eval_on_files(
    paths: list[Path], data_dir: Path, max_workers: int | None = None
) -> tuple[dict, dict]:
    """Helper to run evaluation logic on a set of files."""
    # Initialize global triplets for workers
    global GLOBAL_TRIPLETS  # noqa: PLW0603
    GLOBAL_TRIPLETS = SimpleTripletDict(data_dir)

    all_rel_stats = {}
    all_rel_counts = {}

    def merge_results(
        file_rel_stats: dict[str, dict[str, float]], file_rel_counts: dict[str, int]
    ) -> None:
        for rel, stats in file_rel_stats.items():
            if rel not in all_rel_stats:
                all_rel_stats[rel] = dict.fromkeys(METRICS, 0.0)
                all_rel_counts[rel] = 0
            for k in METRICS:
                all_rel_stats[rel][k] += stats[k]
            all_rel_counts[rel] += file_rel_counts[rel]

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        results = executor.map(process_one_file, paths)
        results = tqdm(results, total=len(paths), desc="Evaluating", leave=False)
        for s, c in results:
            merge_results(s, c)

    return all_rel_stats, all_rel_counts


def _calculate_overall_metrics(
    rel_stats: dict[str, dict[str, float]], rel_counts: dict[str, int]
) -> tuple[dict[str, float], int]:
    """Calculate overall metrics from per-relation statistics.

    Args:
        rel_stats: Per-relation metric sums
        rel_counts: Per-relation query counts

    Returns:
        Tuple of (overall_sums, total_count)
    """
    total_count = sum(rel_counts.values())
    overall_sums = dict.fromkeys(METRICS, 0.0)
    for stats in rel_stats.values():
        for m in METRICS:
            overall_sums[m] += stats[m]
    return overall_sums, total_count


def _calculate_per_relation_metrics(
    rel_stats: dict[str, dict[str, float]], rel_counts: dict[str, int]
) -> dict[str, dict[str, float]]:
    """Calculate per-relation average metrics.

    Args:
        rel_stats: Per-relation metric sums
        rel_counts: Per-relation query counts

    Returns:
        Dictionary mapping relation to averaged metrics
    """
    per_relation: dict[str, dict[str, float]] = {}
    for rel, count in rel_counts.items():
        per_relation[rel] = {m: rel_stats[rel][m] / count for m in METRICS}
    return per_relation


def _print_evaluation_summary(
    overall_sums: dict[str, float], total_count: int, rel_count: int
) -> None:
    """Print evaluation results to console.

    Args:
        overall_sums: Overall metric sums
        total_count: Total number of queries evaluated
        rel_count: Number of unique relations
    """
    logger.info("\n" + "=" * 50)
    logger.info("EVALUATION RESULTS")
    logger.info("=" * 50)
    logger.info(f"\nTotal queries: {total_count}")
    logger.info(f"Relations: {rel_count}\n")

    logger.info(f"{'Metric':<12} | {'Value':<10}")
    logger.info("-" * 25)
    for m in METRICS:
        avg = overall_sums[m] / total_count
        logger.info(f"{m.upper():<12} | {avg:<10.4f}")


def _print_per_relation_metrics(
    per_relation: dict[str, dict[str, float]], rel_counts: dict[str, int]
) -> None:
    """Print per-relation metrics to console.

    Args:
        per_relation: Per-relation averaged metrics
        rel_counts: Per-relation query counts
    """
    logger.info("\n" + "=" * 50)
    logger.info("PER-RELATION RESULTS")
    logger.info("=" * 50)

    # Sort relations by relation name
    sorted_relations = sorted(per_relation.items(), key=lambda x: x[0])

    logger.info(f"{'Relation':<40} | {'Count':<8} | {'MRR':<10}")
    logger.info("-" * 65)
    for rel, metrics in sorted_relations:
        count = rel_counts[rel]
        mrr = metrics["mrr"]
        logger.info(f"{rel:<40} | {count:<8} | {mrr:<10.4f}")


def _save_metrics_to_json(
    output_path: Path,
    overall_sums: dict[str, float],
    per_relation: dict[str, dict[str, float]],
    total_count: int,
    rel_counts: dict[str, int],
) -> None:
    """Save evaluation metrics to JSON file.

    Args:
        output_path: Path to save metrics JSON
        overall_sums: Overall metric sums
        per_relation: Per-relation averaged metrics
        total_count: Total number of queries
        rel_counts: Per-relation query counts
    """
    result_data = {
        "overall": {m: overall_sums[m] / total_count for m in METRICS},
        "per_relation": per_relation,
        "total_count": total_count,
        "per_relation_counts": dict(rel_counts),
    }

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(result_data, f, indent=2)
    logger.info(f"\nResults saved to {output_path}")


def evaluate(paths: list[Path], data_dir: Path, max_workers: int | None = None) -> None:
    """Evaluate predictions and save metrics to JSON.

    Args:
        paths: List of JSONL files containing KGC predictions
        data_dir: Directory containing train/valid/test triplet files
        max_workers: Maximum number of parallel workers

    Raises:
        ValueError: If no valid queries are found in the input files
    """
    # Run evaluation
    rel_stats, rel_counts = run_eval_on_files(paths, data_dir, max_workers)

    if not rel_counts:
        raise ValueError(
            "No valid queries found in the input files.\n"
            "Please ensure the JSONL files contain valid KGCPrediction entries."
        )

    # Calculate metrics
    overall_sums, total_count = _calculate_overall_metrics(rel_stats, rel_counts)
    per_relation = _calculate_per_relation_metrics(rel_stats, rel_counts)

    # Print summary
    _print_evaluation_summary(overall_sums, total_count, len(rel_counts))
    _print_per_relation_metrics(per_relation, rel_counts)

    # Save to JSON
    output_path = paths[0].parent / "metrics.json"
    _save_metrics_to_json(
        output_path, overall_sums, per_relation, total_count, rel_counts
    )


class Args(Protocol):
    path: Path
    data_dir: Path
    max_workers: int | None


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate KGC predictions and save metrics to JSON"
    )
    parser.add_argument(
        "--path",
        type=Path,
        required=True,
        help="Path to directory containing jsonl results",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="Path to data directory for filtered metrics",
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=None,
        help="Maximum number of parallel workers (to limit memory usage)",
    )
    args = cast(Args, parser.parse_args())

    def get_files(p: Path) -> list[Path]:
        return sorted(p.glob("*.jsonl"))

    input_files = get_files(args.path)
    if not input_files:
        raise FileNotFoundError(
            f"No JSONL files found at {args.path}\n"
            f"Please ensure the directory contains prediction files."
        )

    logger.info(f"Evaluating {len(input_files)} files from {args.path}")
    evaluate(input_files, args.data_dir, args.max_workers)


if __name__ == "__main__":
    main()
