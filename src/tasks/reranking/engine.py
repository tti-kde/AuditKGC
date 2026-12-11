#!/usr/bin/env python3
"""
Generate reranking prompts for validation/test data.

This script creates prompts for Step 2 (reranking) by:
1. Loading validation/test predictions and entities
2. Preparing single-query reranking tasks
3. Including inference rules and additional context
4. Writing to JSONL for batch LLM inference
"""

import argparse
import random
import sys
from pathlib import Path
from typing import Literal, Protocol, cast

from src.core.data_loader import (
    load_training_adjacency,
)
from src.core.dataset_config import (
    SUPPORTED_DATASETS,
    get_default_max_neighbors,
)
from src.core.models import (
    KGCPrediction,
    PromptData,
    QueryData,
    TargetRole,
)
from src.core.query_data_collector import build_query_from_ids
from src.core.repository import EntityRepository
from src.core.utils import normalize_relation_name, stream_jsonl
from src.tasks.rule_gen.constants import SYMMETRIC_RELATIONS
from src.tasks.shared.core import (
    generate_prompt_content,
    load_templates,
)

# Project Root for local file paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Configuration Constants
DEFAULT_UNLIMITED_PROMPTS = 1_000_000_000
MAX_CORRECT_ANSWERS = 5  # Max correct answers to show per sample


def prepare_reranking_query(
    head_id: str,
    relation: str,
    prediction: KGCPrediction,
    training_adj: dict[str, list[tuple[str, str]]],
    repository: EntityRepository,
    dataset_name: str,
    top_m: int,
    max_correct: int = MAX_CORRECT_ANSWERS,
) -> QueryData:
    """Prepare single query for reranking.

    Args:
        head_id: Head entity ID
        relation: Relation name
        prediction: KGCPrediction for this query
        training_adj: Training graph adjacency list
        repository: EntityRepository for fetching entities
        dataset_name: Dataset name
        top_m: Max candidates to include
        max_correct: Max correct answers to show per sample

    Returns:
        QueryData
    """
    rel_norm = normalize_relation_name(relation)

    # 1. Get training known tails (Training Gold Answers)
    train_known_tails = []
    for r, t in training_adj.get(head_id, []):
        if normalize_relation_name(r) == rel_norm:
            train_known_tails.append(t)

    # 2. Select top-m candidates excluding ALL training GT
    candidate_ids = []
    train_known_tails_set = set(train_known_tails)
    for cand in prediction.candidates:
        if cand.entity_id in train_known_tails_set:
            continue
        candidate_ids.append(cand.entity_id)
        if len(candidate_ids) >= top_m:
            break

    # 3. Combine targets: Gold Training Answers (GT) + Candidates (CANDIDATE)
    selected_gold_ids = [
        tid for tid in train_known_tails[:max_correct] if repository.has_entity(tid)
    ]
    target_ids = selected_gold_ids + candidate_ids
    target_roles = [TargetRole.GROUND_TRUTH] * len(selected_gold_ids) + [
        TargetRole.CANDIDATE
    ] * len(candidate_ids)

    # Build QueryData
    query = build_query_from_ids(
        head_id=head_id,
        relation=relation,
        target_ids=target_ids,
        target_roles=target_roles,
        entity_fetcher=repository.get,
        exclude_triples=[],  # allow including GT triples in the prompt
        dataset_name=dataset_name,
    )
    # Metadata for formatter
    query.metadata["total_correct"] = len(train_known_tails)
    return query


def generate_reranking_prompts(
    dataset_name: str,
    preds_dir: Path,
    output_file: Path,
    top_m: int = 100,
    max_neighbors: int | None = None,
    n_per_relation: int | None = None,
    rules_dir: Path | None = None,
    max_desc_chars: int | None = None,
    relation_filter: list[str] | None = None,
) -> None:
    """Main orchestrator for reranking prompt generation.

    Args:
        dataset_name: Dataset name ("wn18rr", "umls", or "yago3-10")
        preds_dir: Directory with validation/test predictions
        output_file: Output JSONL file path
        top_m: Max candidates per query
        max_neighbors: Max neighbors to show in dictionary (None = dataset-specific default)
        n_per_relation: Max prompts per relation (None = unlimited)
        rules_dir: Directory with inference rules
        relation_filter: If set, only process these relation names
    """
    resolved_max_neighbors = (
        max_neighbors
        if max_neighbors is not None
        else get_default_max_neighbors(dataset_name)
    )
    n_per_relation = (
        n_per_relation if n_per_relation is not None else DEFAULT_UNLIMITED_PROMPTS
    )

    # 1. Load templates — use no-rule variant when rules_dir is not specified
    _task_type: Literal["reranking", "reranking_no_rule"] = (
        "reranking" if rules_dir is not None else "reranking_no_rule"
    )
    template, system_prompt = load_templates(_task_type, PROJECT_ROOT)

    # 2. Load EntityRepository
    entities_file = PROJECT_ROOT / "outputs" / dataset_name / "entities.jsonl"
    if not entities_file.exists():
        print(f"Error: Precomputed entities not found: {entities_file}")
        print(f"Run: python src/setup/precompute_entities.py --dataset {dataset_name}")
        sys.exit(1)

    repository = EntityRepository(entities_file)

    # 3. Load training adjacency list
    data_dir = PROJECT_ROOT / "data" / dataset_name
    train_file = data_dir / "train.txt"
    if not train_file.exists():
        print(f"Error: Training data not found: {train_file}")
        sys.exit(1)

    training_adj = load_training_adjacency(train_file)
    symmetric = SYMMETRIC_RELATIONS.get(dataset_name, frozenset())

    # 4. Process each relation's prediction file one by one to save memory
    pred_files = sorted(preds_dir.glob("*.jsonl"))

    # 5. Locate inference rules
    rules_dir = rules_dir or (
        PROJECT_ROOT / "prompts" / dataset_name / "inference_rules"
    )
    if not rules_dir.exists():
        print(
            f"Warning: Rules directory {rules_dir} not found. "
            f"Ensure Step 1 is completed."
        )
        rules_dir.mkdir(parents=True, exist_ok=True)

    # 6. Generate prompts for each relation
    output_file.parent.mkdir(parents=True, exist_ok=True)
    total_generated = 0

    with output_file.open("w", encoding="utf-8") as out_f:
        for pred_file in pred_files:
            relation = pred_file.stem
            if relation_filter is not None and relation not in relation_filter:
                continue

            # Load only this relation's predictions
            head_to_pred: dict[str, KGCPrediction] = {}
            for data in stream_jsonl(pred_file):
                if top_m is not None:
                    # Fetch extra candidates as a buffer: training GT answers are
                    # filtered out in prepare_reranking_query(), so loading
                    # top_m + 500 ensures at least top_m candidates remain after filtering.
                    _raw_cands = data.get("kgc_candidates") or data.get(
                        "candidates", []
                    )
                    data["kgc_candidates"] = _raw_cands[: top_m + 500]
                pred = KGCPrediction.model_validate(data)
                head_to_pred[pred.head_id] = pred

            # Load inference rule
            rule_path = rules_dir / f"{relation}.md"
            if not rule_path.exists():
                print(f"  Warning: No rule found for {relation}, using placeholder.")
                inference_rule = (
                    "*Follow general knowledge graph reasoning principles.*"
                )
            else:
                inference_rule = rule_path.read_text(encoding="utf-8")

            # Sample heads
            target_heads = sorted(head_to_pred.keys())
            if len(target_heads) > n_per_relation:
                target_heads = random.sample(target_heads, n_per_relation)

            # Generate prompts for each head
            rel_count = 0
            for head_id in target_heads:
                pred = head_to_pred[head_id]

                # Prepare integrated query (Gold answers + Candidates)
                query = prepare_reranking_query(
                    head_id=head_id,
                    relation=relation,
                    prediction=pred,
                    training_adj=training_adj,
                    repository=repository,
                    dataset_name=dataset_name,
                    top_m=top_m,
                )

                # Generate unified prompt content
                prompt_content = generate_prompt_content(
                    queries=[query],
                    template=template,
                    relation=relation,
                    is_reranking=True,
                    max_neighbors=resolved_max_neighbors,
                    inference_rule=inference_rule,
                    max_desc_chars=max_desc_chars,
                    symmetric_relations=symmetric,
                )

                # Create PromptData
                prompt_obj = PromptData(
                    case_id=f"{relation}_{head_id}",
                    instruction=system_prompt,
                    input=prompt_content,
                    metadata={
                        "head": head_id,
                        "relation": relation,
                        "correct_ts": pred.correct_ts,
                        "candidates": [t.entity.id for t in query.targets],
                    },
                )

                # Write to JSONL
                out_f.write(prompt_obj.model_dump_json(exclude_none=True) + "\n")
                rel_count += 1

            total_generated += rel_count
            print(f"  {relation}: {rel_count} prompts generated.")

    print(f"\nSUCCESS: Generated {total_generated} reranking prompts -> {output_file}")


class Args(Protocol):
    """Protocol for CLI arguments."""

    dataset_name: str
    preds_dir: Path
    output_file: Path
    n_per_relation: int | None
    top_m: int
    max_neighbors: int
    rules_dir: Path | None
    max_desc_chars: int | None
    relation_filter: list[str] | None


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Generate reranking prompts.")
    parser.add_argument(
        "--dataset_name",
        type=str,
        required=True,
        choices=SUPPORTED_DATASETS,
        help="Dataset name",
    )
    parser.add_argument(
        "--preds_dir", type=Path, required=True, help="Predictions directory"
    )
    parser.add_argument(
        "--output_file", type=Path, required=True, help="Output JSONL path"
    )
    parser.add_argument("--top_m", type=int, default=100, help="Max candidates")
    _pre, _ = parser.parse_known_args()
    _default_max_neighbors = get_default_max_neighbors(_pre.dataset_name)
    parser.add_argument(
        "--max_neighbors",
        type=int,
        default=_default_max_neighbors,
        help=f"Max neighbors in dictionary (default: dataset-specific, {_default_max_neighbors} for this dataset)",
    )
    parser.add_argument(
        "--n_per_relation", type=int, default=None, help="Max prompts per relation"
    )
    parser.add_argument("--rules_dir", type=Path, default=None, help="Rules directory")
    parser.add_argument(
        "--max_desc_chars",
        type=int,
        default=200,
        help="Max characters for entity description in dictionary (None = unlimited)",
    )
    parser.add_argument(
        "--relation-filter",
        nargs="+",
        default=None,
        dest="relation_filter",
        help="Only process these relation names (e.g. --relation-filter contraindication indication)",
    )

    args = cast(Args, parser.parse_args())
    random.seed(42)

    generate_reranking_prompts(
        dataset_name=args.dataset_name,
        preds_dir=args.preds_dir,
        output_file=args.output_file,
        top_m=args.top_m,
        max_neighbors=args.max_neighbors,
        n_per_relation=args.n_per_relation,
        rules_dir=args.rules_dir,
        max_desc_chars=args.max_desc_chars,
        relation_filter=args.relation_filter,
    )


if __name__ == "__main__":
    main()
