#!/usr/bin/env python3
"""
Generate rule generation prompts from training data.
"""

import argparse
import random
import sys
from pathlib import Path
from typing import Protocol, cast

from src.core.data_loader import load_training_adjacency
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
from src.tasks.shared.core import generate_prompt_content, load_templates

# Project Root for local file paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Injected into system prompt only for non-symmetric (asymmetric) relations
_PROHIBITED_PATTERNS = """\
**Prohibited Structural Patterns (do not generate these — do not include this text verbatim in the output):**
The following patterns check for edges that are structurally absent from the graph at inference time:

1. **Direct query edge** — checking whether `(Head, {relation}, Candidate_Tail)` exists. This triple is held out by definition and cannot be observed.
2. **Direct inverse edge** — checking whether `(Candidate_Tail, {relation}_inv, Head)` exists, when this `_inv` edge is derived **solely** from the held-out query triple. For asymmetric relations, the inverse of the query triple is always absent at inference time.

All other structural signals are valid, including edges of other relation types."""

# Configuration Constants
MAX_SAMPLES = 20  # Default number of (h, r, [t]) sample cases per relation
MAX_NEIGHBORS = 50  # Default max neighbors to show in entity dictionary
MAX_CORRECT_ANSWERS = 20  # Max correct answers to show per sample
MAX_NEGATIVES = 5  # Top-N KGE hard negatives per sample
MAX_GRAPH_NEGATIVES = 3  # Max 1-hop structural hard negatives per sample


def _collect_graph_negatives(
    correct_tails: list[str],
    relation: str,
    training_adj: dict[str, list[tuple[str, str]]],
    exclude_ids: set[str],
    max_count: int,
) -> list[str]:
    """Collect structurally-adjacent hard negatives via 1-hop traversal.

    Args:
        correct_tails: Ground-truth tail entity IDs for the query.
        relation: Relation name
        training_adj: Training graph adjacency list (entity → [(rel, target), …]).
        exclude_ids: Entity IDs to exclude (head + correct tails + KGE negatives
            already selected).
        max_count: Maximum number of graph-structural negatives to return.

    Returns:
        List of entity IDs (length ≤ max_count) not present in *exclude_ids*.
    """
    rel_norm = normalize_relation_name(relation)
    candidates: list[str] = []
    seen = set(exclude_ids)

    for tail_id in correct_tails:
        for r, neighbor_id in training_adj.get(tail_id, []):
            if r == rel_norm and neighbor_id not in seen:
                candidates.append(neighbor_id)
                seen.add(neighbor_id)
                if len(candidates) >= max_count:
                    return candidates

    return candidates


def prepare_rule_generation_queries(
    relation: str,
    predictions: dict[str, KGCPrediction],
    training_adj: dict[str, list[tuple[str, str]]],
    repository: EntityRepository,
    dataset_name: str,
    n_samples: int = MAX_SAMPLES,
    max_correct: int = MAX_CORRECT_ANSWERS,
    max_negatives: int = MAX_NEGATIVES,
    max_graph_negatives: int = MAX_GRAPH_NEGATIVES,
) -> list[QueryData]:
    """Prepare training queries for rule generation.

    Args:
        relation: Relation to generate rules for
        predictions: head_id → KGCPrediction mapping for this relation
        training_adj: Training graph adjacency list
        repository: EntityRepository for fetching entities
        dataset_name: Dataset name
        n_samples: Max number of samples
        max_correct: Max correct answers to show per sample
        max_negatives: Max KGE-based hard negatives per sample
        max_graph_negatives: Max graph-structural hard negatives per sample

    Returns:
        List of QueryData objects
    """
    rel_norm = normalize_relation_name(relation)

    # Collect training triples for this relation
    head_to_tails: dict[str, list[str]] = {}
    for h, edges in training_adj.items():
        for r, t in edges:
            if normalize_relation_name(r) == rel_norm:
                head_to_tails.setdefault(h, []).append(t)

    available_heads = sorted(h for h in head_to_tails if h in predictions)
    sampled_heads = (
        available_heads
        if len(available_heads) <= n_samples
        else random.sample(available_heads, n_samples)
    )

    # Build QueryData for each sample
    queries: list[QueryData] = []
    for head_id in sampled_heads:
        correct_tails = head_to_tails[head_id]  # training tails
        pred = predictions[head_id]

        # 1. KGE hard negatives — top model predictions that are wrong
        kge_negatives: list[str] = []
        correct_set = set(correct_tails)
        for cand in pred.candidates:
            if cand.entity_id in correct_set:
                continue
            kge_negatives.append(cand.entity_id)
            if len(kge_negatives) >= max_negatives:
                break

        # 2. Graph-structural hard negatives — 1-hop from correct tails via
        exclude_for_graph = correct_set | {head_id} | set(kge_negatives)
        graph_negatives = _collect_graph_negatives(
            correct_tails=correct_tails,
            relation=relation,
            training_adj=training_adj,
            exclude_ids=exclude_for_graph,
            max_count=max_graph_negatives,
        )

        hard_negatives = kge_negatives + graph_negatives

        # Combine: GT + HN
        selected_gold_ids = correct_tails[:max_correct]
        target_ids = selected_gold_ids + hard_negatives
        target_roles = [TargetRole.GROUND_TRUTH] * len(selected_gold_ids) + [
            TargetRole.HARD_NEGATIVE
        ] * len(hard_negatives)

        # Exclude triples for leakage prevention
        exclude_triples = [(head_id, relation, t) for t in correct_tails]

        # Build QueryData
        query = build_query_from_ids(
            head_id=head_id,
            relation=relation,
            target_ids=target_ids,
            target_roles=target_roles,
            entity_fetcher=repository.get,
            exclude_triples=exclude_triples,
            dataset_name=dataset_name,
        )
        # Add total count of correct answers to metadata for the formatter
        query.metadata["total_correct"] = len(correct_tails)
        queries.append(query)

    return queries


def generate_rule_generation_prompts(
    dataset_name: str,
    train_preds_dir: Path,
    output_file: Path,
    n_samples: int = MAX_SAMPLES,
    max_neighbors: int = MAX_NEIGHBORS,
    relations: list[str] | None = None,
) -> None:
    """Main orchestrator for rule generation prompt generation.

    Args:
        dataset_name: Dataset name
        train_preds_dir: Directory with training predictions
        output_file: Output JSONL file path
        n_samples: Max number of samples per relation
        max_neighbors: Max neighbors to show in dictionary
        relations: Optional list of relations to process
    """
    # 1. Load templates
    template, system_prompt = load_templates("rule_generation", PROJECT_ROOT)

    # 2. Load EntityRepository
    entities_file = PROJECT_ROOT / "outputs" / dataset_name / "entities.jsonl"
    if not entities_file.exists():
        print(f"Error: Precomputed entities not found: {entities_file}")
        print(f"Run: python src/setup/precompute_entities.py --dataset {dataset_name}")
        sys.exit(1)

    repository = EntityRepository(entities_file)
    symmetric = SYMMETRIC_RELATIONS.get(dataset_name, frozenset())

    # 3. Load training adjacency list
    data_dir = PROJECT_ROOT / "data" / dataset_name
    train_file = data_dir / "train.txt"
    training_adj = load_training_adjacency(train_file)

    # 4. Process each relation's prediction file one by one to save memory
    pred_files_dict = {f.stem: f for f in train_preds_dir.glob("*.jsonl")}
    target_relations = [
        f.stem
        for f in train_preds_dir.with_name("valid").glob("*.jsonl")
        if not f.stem.endswith("_inv") or f.stem[:-4] not in symmetric
    ]

    # 5. Filter relations if specified
    relation_filter = set(relations) if relations else None

    # 6. Generate prompts for each relation
    output_file.parent.mkdir(parents=True, exist_ok=True)

    processed_count = 0
    with output_file.open("w", encoding="utf-8") as out_f:
        for relation in target_relations:
            if relation_filter and relation not in relation_filter:
                continue

            if relation not in pred_files_dict:
                print(f"  Warning: No training predictions for '{relation}', skipping.")
                continue

            # Load only this relation's predictions
            head_to_pred: dict[str, KGCPrediction] = {}
            for data in stream_jsonl(pred_files_dict[relation]):
                pred = KGCPrediction.model_validate(data)
                head_to_pred[pred.head_id] = pred

            # Prepare samples
            queries = prepare_rule_generation_queries(
                relation=relation,
                predictions=head_to_pred,
                training_adj=training_adj,
                repository=repository,
                dataset_name=dataset_name,
                n_samples=n_samples,
            )

            # Generate prompt content
            prompt_content = generate_prompt_content(
                queries=queries,
                template=template,
                relation=relation,
                is_reranking=False,
                max_neighbors=max_neighbors,
                max_desc_chars=200,
                symmetric_relations=symmetric,
            )

            # Symmetric relations: inverse edges are always observable (independent triples),
            # so prohibited-pattern restrictions do not apply.
            prohibited = "" if relation in symmetric else f"\n\n{_PROHIBITED_PATTERNS}"
            instruction = system_prompt.replace(
                "{prohibited_structural_patterns}", prohibited.strip()
            )

            # Create PromptData
            prompt_obj = PromptData(
                case_id=f"{dataset_name}_{relation}",
                instruction=instruction,
                input=prompt_content,
                metadata={"relation": relation, "dataset": dataset_name},
            )

            # Write to JSONL
            out_f.write(prompt_obj.model_dump_json(exclude_none=True) + "\n")

            print(f"  {relation}: {len(queries)} samples")
            processed_count += 1

    print(
        f"\nSUCCESS: Generated prompts for {processed_count} relations -> {output_file}"
    )
    if output_file.exists() and output_file.stat().st_size == 0:
        print(
            f"Warning: The generated file {output_file} is empty. Check if '{train_preds_dir}' contains valid .jsonl prediction files."
        )


class Args(Protocol):
    """Protocol for CLI arguments."""

    dataset_name: str
    train_preds_dir: Path
    output_file: Path
    max_samples: int
    max_neighbors: int
    relations: list[str] | None
    seed: int


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Generate rule generation prompts.")
    parser.add_argument(
        "--dataset_name",
        type=str,
        required=True,
        choices=SUPPORTED_DATASETS,
        help="Dataset name",
    )
    parser.add_argument(
        "--train_preds_dir",
        type=Path,
        required=True,
        help="Training predictions directory",
    )
    parser.add_argument(
        "--output_file", type=Path, required=True, help="Output JSONL path"
    )
    parser.add_argument(
        "--max_samples",
        type=int,
        default=MAX_SAMPLES,
        help=f"Max samples per relation (default: {MAX_SAMPLES})",
    )
    # Resolve dataset-specific default before full parse
    _pre, _ = parser.parse_known_args()
    _default_max_neighbors = get_default_max_neighbors(_pre.dataset_name)
    parser.add_argument(
        "--max_neighbors",
        type=int,
        default=_default_max_neighbors,
        help=f"Max neighbors in dictionary (default: dataset-specific, {_default_max_neighbors} for this dataset)",
    )
    parser.add_argument("--relations", type=str, nargs="+", help="Specific relations")
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for sample selection (default: 42)",
    )

    args = cast(Args, parser.parse_args())
    random.seed(args.seed)

    generate_rule_generation_prompts(
        dataset_name=args.dataset_name,
        train_preds_dir=args.train_preds_dir,
        output_file=args.output_file,
        n_samples=args.max_samples,
        max_neighbors=args.max_neighbors,
        relations=args.relations,
    )


if __name__ == "__main__":
    main()
