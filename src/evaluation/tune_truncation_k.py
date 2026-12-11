#!/usr/bin/env python3
"""Tune per-relation k-truncation for LLM reranking on validation data.

Sweeps k from 1 to --max-k (plus k=None for "no truncation") and identifies
the k value that maximises per-relation MRR.
"""

import argparse
import json
import logging
from collections import defaultdict
from pathlib import Path
from typing import Any, Protocol, cast

from tqdm import tqdm

from src.core.utils import load_jsonl
from src.evaluation.eval import SimpleTripletDict, calc_metrics
from src.runner.shared import (
    EntityManager,
    KGCPredictionsManager,
    parse_entity_list,
)

# Project Root for local file paths
_root = Path(__file__).resolve().parents[2]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


class Args(Protocol):
    input: Path
    kgc_preds_dir: Path
    data_dir: Path
    output: Path
    max_k: int


def parse_args() -> Args:
    parser = argparse.ArgumentParser(description="Tune per-relation k-truncation")
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Input JSONL file containing reranking results.",
    )
    parser.add_argument(
        "--kgc-preds-dir",
        type=Path,
        required=True,
        help="Directory containing the original KGC prediction JSONL files.",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="Dataset directory (e.g., data/wn18rr).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Output path to save the best k tuning config JSON file.",
    )
    parser.add_argument(
        "--max-k", type=int, default=20, help="Maximum k value to tune."
    )
    return cast(Args, parser.parse_args())


def get_valid_llm_ids(
    names: list[str], entity_manager: EntityManager, cand_set: set[str]
) -> list[str]:
    """Extract and validate entity IDs from LLM response names."""
    valid_ids: list[str] = []
    seen: set[str] = set()
    for name in names:
        eid = entity_manager.get_id(name)
        if eid and eid in cand_set and eid not in seen:
            valid_ids.append(eid)
            seen.add(eid)
    return valid_ids


def calculate_reranked_mrr(
    target: str,
    candidates: list[str],
    sel: set[str],
    exclude: set[str],
    baseline_idx: dict[str, int],
) -> float:
    """Calculates MRR when selected entities are moved to the front."""
    target_idx = baseline_idx[target]
    if target in sel:
        # Target moved to front: rank is its position among selected filtered elements
        rank = 1 + sum(
            1 for c in candidates[:target_idx] if c in sel and c not in exclude
        )
    else:
        # Target NOT moved to front: rank is |selected items| + position among non-selected filtered elements
        s1_size = sum(1 for c in candidates if c in sel and c not in exclude)
        rank = (
            1
            + s1_size
            + sum(
                1 for c in candidates[:target_idx] if c not in sel and c not in exclude
            )
        )
    return 1.0 / rank


def process_query(
    data: dict[str, Any],
    k_vals: list[int | None],
    entity_manager: EntityManager,
    kgc_manager: KGCPredictionsManager,
    triplets: SimpleTripletDict,
) -> dict[int | None, list[float]]:
    """Process a single query to calculate MRR for all k-values."""
    meta = data["metadata"]
    head, rel = meta["head"], meta["relation"]
    gts, candidates = list(meta["correct_ts"]), list(meta["candidates"])

    names = parse_entity_list(data["llm_response"])
    full_cids = [c.entity_id for c in kgc_manager.get_candidates(head, rel)]
    gt_all = triplets.get_neighbors(head, rel)
    cand_set = set(candidates)
    baseline_idx = {cid: i for i, cid in enumerate(candidates)}

    valid_ids = get_valid_llm_ids(names, entity_manager, cand_set)

    # Initialize score dictionary with all k values (+ 1 for default baseline)
    scores: dict[int | None, list[float]] = {k: [] for k in [0, *k_vals]}

    for target in gts:
        exclude = gt_all - {target}

        # Baseline MRR (k=0)
        b_metrics = calc_metrics(full_cids, target, exclude)
        scores[0].append(b_metrics["mrr"])

        # Sweep k values
        for k in k_vals:
            sel = set(valid_ids[:k]) if k is not None else set(valid_ids)

            # Optimized MRR calculation
            if target not in cand_set:
                mrr = b_metrics["mrr"]
            else:
                mrr = calculate_reranked_mrr(
                    target, candidates, sel, exclude, baseline_idx
                )
            scores[k].append(mrr)

    return scores


def save_tuning_results(
    results: defaultdict[str, defaultdict[int | None, list[float]]],
    output_path: Path,
) -> None:
    """Aggregate per-relation results and save to file."""
    best_config: dict[str, int | None] = {}
    sweep_details = {}

    for rel in sorted(results):
        rel_results = results[rel]
        avg_mrrs = {k: sum(v) / len(v) for k, v in rel_results.items() if v}
        if not avg_mrrs:
            continue
        best_k = max(avg_mrrs, key=lambda k: avg_mrrs[k])
        best_config[rel] = best_k

        sweep_details[rel] = {
            ("null" if k is None else str(k)): round(m, 6) for k, m in avg_mrrs.items()
        }
        logger.info(f"{rel}: best_k={best_k} MRR={avg_mrrs[best_k]:.4f}")

    # Save to disk
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(best_config, f, indent=2, ensure_ascii=False)

    sweep_path = output_path.with_stem(output_path.stem + "_sweep")
    with sweep_path.open("w", encoding="utf-8") as f:
        json.dump(sweep_details, f, indent=2, ensure_ascii=False)

    logger.info(f"Saved config to {output_path} and details to {sweep_path}")


def main() -> None:
    args = parse_args()

    # Shared Dependencies
    entity_manager = EntityManager(args.data_dir)
    kgc_manager = KGCPredictionsManager(args.kgc_preds_dir)
    triplets = SimpleTripletDict(args.data_dir)
    all_data = load_jsonl(args.input)

    if not all_data:
        logger.error("No data found in input file.")
        return

    # Tuning Setup
    logger.info("Tuning k for each relation. k=0: baseline, k=None: no truncation")
    results: defaultdict[str, defaultdict[int | None, list[float]]] = defaultdict(
        lambda: defaultdict(list)
    )
    k_vals = [*list(range(1, args.max_k + 1)), None]

    # Process all queries linearly
    for data in tqdm(all_data, desc="Tuning"):
        rel = data["metadata"]["relation"]
        query_scores = process_query(
            data, k_vals, entity_manager, kgc_manager, triplets
        )

        for k, scores in query_scores.items():
            results[rel][k].extend(scores)

    if not results:
        logger.error("No valid queries to tune.")
        return

    save_tuning_results(results, args.output)


if __name__ == "__main__":
    main()
