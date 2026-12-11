#!/usr/bin/env python3
"""Parse LLM reranking responses and save as KGCPrediction for evaluation.

The LLM selects which candidates are most relevant. Selected candidates are
placed at the top, but their relative order follows the original baseline scores.
This hybrid approach leverages LLM's candidate selection while preserving
baseline's scoring reliability.

Candidates beyond top-M retain their original ranking from the KGC predictions.
"""

import argparse
import json
import logging
from pathlib import Path
from typing import Protocol, TextIO, cast

from tqdm import tqdm

from src.core.models import KGCCandidate, KGCPrediction
from src.core.utils import normalize_relation_name
from src.evaluation.eval import SimpleTripletDict
from src.runner.shared import (
    EntityManager,
    KGCPredictionsManager,
    parse_entity_list,
)

# Project Root for local file paths
_root = Path(__file__).resolve().parents[3]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


class Args(Protocol):
    input: Path
    output_dir: Path
    kgc_preds_dir: Path
    data_dir: Path
    truncation_config: Path | None


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse LLM reranking responses and save as KGCPrediction"
    )
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Input JSONL file containing LLM results (with metadata)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Output directory for reranked KGCPrediction files (per relation)",
    )
    parser.add_argument(
        "--kgc-preds-dir",
        type=Path,
        required=True,
        help="Directory containing original KGC prediction JSONL files (per relation)",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="Directory containing entity mapping files (definitions/mid2name)",
    )
    parser.add_argument(
        "--truncation-config",
        type=Path,
        default=None,
        help=(
            "JSON file mapping relation -> k (top-k valid LLM predictions used for "
            "reranking). Use '__default__' key for a global fallback. "
            "Omit to use all LLM predictions (current behavior)."
        ),
    )

    args = cast(Args, parser.parse_args())

    # Load original KGC predictions for full candidate lists
    kgc_manager = KGCPredictionsManager(args.kgc_preds_dir)

    # Load entity mapping if data_dir provided
    entity_manager = EntityManager(args.data_dir)

    # Load triplets for evaluating/excluding known facts
    triplets = SimpleTripletDict(args.data_dir)

    # Load optional per-relation k-truncation config
    truncation_map: dict[str, int | None] = {}
    if args.truncation_config is not None:
        with args.truncation_config.open(encoding="utf-8") as f_cfg:
            truncation_map = json.load(f_cfg)
        logger.info(f"Loaded truncation config from {args.truncation_config} ")

    logger.info(f"Processing {args.input}...")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    total = 0
    skipped = 0
    processed_count = 0

    # Track open file handles per relation
    relation_files: dict[str, TextIO] = {}
    relation_counts: dict[str, int] = {}

    try:
        with args.input.open(encoding="utf-8") as f_in:
            for line_idx, line in tqdm(enumerate(f_in)):
                total += 1
                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    logger.warning(f"Skipping invalid JSON at line {line_idx + 1}")
                    skipped += 1
                    continue

                metadata = data.get("metadata")
                case_id = data.get("case_id")

                if not metadata:
                    logger.warning(
                        f"Missing metadata for line {line_idx + 1} (case_id: {case_id}). Skipping."
                    )
                    skipped += 1
                    continue

                head_id: str = metadata["head"]
                relation: str = metadata["relation"]
                correct_ts: list[str] = metadata.get("correct_ts", [])
                top_candidates: list[str] = metadata.get("candidates", [])

                top_candidates_set = set(top_candidates)
                gt_set = triplets.get_neighbors(head_id, relation)
                exclude_ids = gt_set - set(correct_ts)

                # Parse LLM response
                llm_response: str = data["llm_response"]
                predicted_entities = parse_entity_list(llm_response)

                # Determine k-truncation for this relation
                k: int | None = truncation_map.get(
                    relation, truncation_map.get("__default__")
                )

                # Build set of LLM-selected candidates (with optional k-truncation).
                # Counts only entities that resolve to a valid candidate ID; LLM
                # predictions that cannot be mapped, are in exclude_ids (known facts),
                # or are outside top_candidates_set do not consume a slot in the k budget.
                llm_selected: set[str] = set()
                valid_count = 0
                for name in predicted_entities:
                    if k is not None and valid_count >= k:
                        break
                    eid = entity_manager.get_id(name)
                    if eid in exclude_ids:
                        continue
                    if eid is not None and eid in top_candidates_set:
                        llm_selected.add(eid)
                        valid_count += 1

                # Rerank: LLM-selected first (in original order), then rest (in original order)
                reranked_top: list[str] = []
                seen: set[str] = set()

                # First pass: Add LLM-selected candidates in original baseline order
                for cid in top_candidates:
                    if cid in llm_selected and cid not in seen:
                        reranked_top.append(cid)
                        seen.add(cid)

                # Second pass: Add remaining candidates in original baseline order
                for cid in top_candidates:
                    if cid not in seen:
                        reranked_top.append(cid)
                        seen.add(cid)

                # Merge with full original ranking:
                #   reranked top-M + original candidates beyond top-M
                full_original = kgc_manager.get_candidates(head_id, relation)

                # Assertion to verify top-M candidates consistency
                # Iterate through full original list and append any not yet seen
                full_reranked: list[str] = list(reranked_top)
                for c in full_original:
                    if c.entity_id not in seen:
                        full_reranked.append(c.entity_id)
                        seen.add(c.entity_id)

                # Assign descending scores based on final rank position
                n = len(full_reranked)
                kgc_candidates = [
                    KGCCandidate(entity_id=eid, score=float(n - i))
                    for i, eid in enumerate(full_reranked)
                ]

                result = KGCPrediction(
                    h=head_id,
                    r=relation,
                    kgc_candidates=kgc_candidates,
                    correct_ts=correct_ts,
                )

                # Open file for this relation if not already open
                if relation not in relation_files:
                    rel_filename = normalize_relation_name(relation)
                    rel_path = args.output_dir / f"{rel_filename}.jsonl"
                    relation_files[relation] = rel_path.open("w", encoding="utf-8")
                    relation_counts[relation] = 0

                # Write to relation-specific file
                relation_files[relation].write(
                    result.model_dump_json(by_alias=True) + "\n"
                )
                relation_counts[relation] += 1
                processed_count += 1
    finally:
        # Close all open files
        for f in relation_files.values():
            f.close()

    logger.info(
        f"Processed {total} lines. Skipped {skipped}. "
        f"Output {processed_count} KGCPredictions to {args.output_dir}"
    )
    logger.info(f"Created {len(relation_files)} relation files:")
    for rel, count in sorted(relation_counts.items()):
        logger.info(f"  {rel}: {count} queries")


if __name__ == "__main__":
    main()
