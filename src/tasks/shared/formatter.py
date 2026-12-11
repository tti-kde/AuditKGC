#!/usr/bin/env python3
"""
Shared prompt formatter that converts integrated QueryData into highly optimized
Markdown for LLM inputs (inference rules & reranking).
"""

from pathlib import Path

from src.core.models import Entity, PairwiseStats, QueryData, TargetRole
from src.core.utils import normalize_relation_name

# Project Root for local file paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]


def _canonical_rel(relation: str, symmetric: frozenset[str]) -> str:
    """Return the canonical display name for a relation.

    For symmetric relations, their ``_inv`` variant is semantically identical
    to the base relation, so we display it without the ``_inv`` suffix.

    Args:
        relation: Raw relation name (may end with ``_inv``).
        symmetric: Set of base relation names that are empirically symmetric.

    Returns:
        Canonical relation name for LLM display.
    """
    if relation.endswith("_inv") and relation[:-4] in symmetric:
        return relation[:-4]
    return relation


def collect_unique_entities(queries: list[QueryData]) -> list[Entity]:
    """Collect all unique Entity objects from a list of queries.

    Deduplicates heads and targets across multi-query inputs.

    Args:
        queries: List of QueryData objects.

    Returns:
        Sorted list of unique Entity objects
    """
    unique_entities: dict[str, Entity] = {}

    for q in queries:
        # Add head
        if q.head.id not in unique_entities:
            unique_entities[q.head.id] = q.head

        # Add targets
        for target_ctx in q.targets:
            if target_ctx.entity.id not in unique_entities:
                unique_entities[target_ctx.entity.id] = target_ctx.entity

    # Sort alphabetically by name for consistent markdown output
    return sorted(unique_entities.values(), key=lambda e: e.name.lower())


def format_entity_dictionary(
    entities: list[Entity],
    target_relation: str,
    max_neighbors: int,
    max_desc_chars: int | None = None,
    semantic_only: bool = False,
    symmetric_relations: frozenset[str] = frozenset(),
    common_neighbor_ids: set[str] | None = None,
) -> str:
    """Format a list of unique entities into a concise Markdown dictionary.

    Args:
        entities: List of unique Entity objects
        target_relation: Relation name
        max_neighbors: Max number of neighbors to display per entity
        max_desc_chars: Max characters for entity description (None = unlimited)
        semantic_only: If True, omit graph properties and neighbors (name + description only).
            Useful for large candidate lists where structural context would exceed token limits.
        symmetric_relations: Relations whose ``_inv`` variant is displayed as the base
            relation name (no directional distinction in the LLM prompt).
        common_neighbor_ids: Set of neighbor IDs that are shared between head and tail.
            These are prioritized above all other relations.

    Returns:
        Markdown string for the '## Entity Dictionary' section
    """
    lines = ["## Entity Dictionary", ""]
    lines.append(
        "Refer to this dictionary for definitions and graph context of entities mentioned in the samples below."
    )
    lines.append("")

    for e in entities:
        lines.append(f"### `{e.name}`")
        if e.description:
            desc = e.description
            if max_desc_chars is not None and len(desc) > max_desc_chars:
                desc = desc[:max_desc_chars].rsplit(" ", 1)[0] + "..."
            lines.append(f"**Description:** {desc}")

        if not semantic_only:
            # Merge symmetric _inv counts into base relation before ranking
            merged_degrees: dict[str, int] = {}
            for r, cnt in e.out_degree_by_relation.items():
                canonical = _canonical_rel(r, symmetric_relations)
                merged_degrees[canonical] = merged_degrees.get(canonical, 0) + cnt
            top_rels = sorted(merged_degrees.items(), key=lambda x: x[1], reverse=True)[
                :5
            ]
            rel_summary = ", ".join([f"{r}({cnt})" for r, cnt in top_rels])
            unique_neighbor_count = len({n.target_id for n in e.neighbors})
            lines.append(
                f"**Graph Property:** Unique neighbors: {unique_neighbor_count} | Top relations: {rel_summary or 'None'}"
            )

            # Neighbor list - show top neighbors (prioritizing target_relation and its inverse)
            if e.neighbors:
                inv_relation = (
                    target_relation[:-4]
                    if target_relation.endswith("_inv")
                    else target_relation + "_inv"
                )
                # Selection priority (within each bucket: descending PPR score):
                #   0 - target/inv relation (direct evidence for the query relation)
                #   1 - common neighbors (shared structural context)
                #   2 - everything else
                target_rels = (target_relation, inv_relation)
                prioritized = sorted(
                    e.neighbors,
                    key=lambda x: (
                        0
                        if x.relation in target_rels
                        else 1
                        if common_neighbor_ids and x.target_id in common_neighbor_ids
                        else 2,
                        -x.ppr_score,
                    ),
                )
                selected_top = prioritized[:max_neighbors]

                # 2. Display: Final display order is simple alphabetical order
                top_neighbors = sorted(
                    selected_top, key=lambda x: (x.relation, x.target_name)
                )
                ns_lines = [
                    f"- {_canonical_rel(normalize_relation_name(n.relation), symmetric_relations)} -> `{n.target_name}`"
                    for n in top_neighbors
                ]
                lines.append("**Neighbors:**")
                lines.append("\n".join(ns_lines))
            else:
                lines.append("*No neighbors in the current training subgraph.*")

        lines.append("")

    return "\n".join(lines)


def format_query_analysis(
    query: QueryData,
    sample_index: int | None = None,
    max_cands_to_display: int = 1000,
    symmetric_relations: frozenset[str] = frozenset(),
) -> str:
    """
    Formats a single QueryData into a sample case with role grouping and pairwise stats.

    Args:
        query: Integrated data for a single query (h, r, ?).
        sample_index: If provided, adds index to the header (e.g., '### Sample 1').
        max_cands_to_display: Limit for candidates to show.

    Returns:
        Markdown string for the case analysis.
    """
    header = f"### Sample Case {sample_index}" if sample_index else "### Query Case"
    lines = [
        header,
        f"**Query:** (`{query.head.name}`, `{_canonical_rel(query.relation, symmetric_relations)}`, ?)",
        "",
    ]

    # --- Helper to format pairwise stats ---
    def _format_stats(stats: PairwiseStats) -> list[str]:
        items = []

        if stats.jaccard_overlap > 0:
            items.append(
                f"  - Common Neighbor Overlap (Jaccard): {stats.jaccard_overlap:.3f}"
            )
            if stats.common_neighbors:
                neighbors_str = ", ".join(sorted(stats.common_neighbors))
                items.append(f"  - Common Neighbors: [{neighbors_str}]")
        else:
            items.append("  - No common neighbors.")

        items.append(f"  - Degree Ratio (Head vs Cand): {stats.degree_ratio}")

        if stats.direct_relations:
            rels_str = ", ".join(
                _canonical_rel(r, symmetric_relations) for r in stats.direct_relations
            )
            items.append(f"  - Existing relations with Head: [{rels_str}]")

        return items

    # --- Grouped Targets by Role ---
    gt_targets = [t for t in query.targets if t.role == TargetRole.GROUND_TRUTH]
    hn_targets = [t for t in query.targets if t.role == TargetRole.HARD_NEGATIVE]
    cand_targets = [t for t in query.targets if t.role == TargetRole.CANDIDATE][
        :max_cands_to_display
    ]

    # Group 1: Known Examples / Training Gold Answers
    if gt_targets:
        total_correct = query.metadata["total_correct"]
        shown_count = len(gt_targets)

        # Clearer count info: " - Showing 5 of 41 total" if truncated
        if total_correct > shown_count:
            count_info = f" - Showing {shown_count} of {total_correct} total"
        elif total_correct > 0:
            count_info = f" - {total_correct} total"
        else:
            count_info = ""

        lines.append(f"#### [[ Known Correct Answers{count_info} ]]")
        for i, target_ctx in enumerate(gt_targets, 1):
            lines.append(f"{i}. `{target_ctx.entity.name}`")
            lines.extend(_format_stats(target_ctx.relationship_to_head))
        lines.append("")

    # Group 2: Hard Negatives (For rule generation)
    if hn_targets:
        lines.append("#### [[ Candidates (Hard Negatives) ]]")
        for i, target_ctx in enumerate(hn_targets, 1):
            lines.append(f"{i}. `{target_ctx.entity.name}`")
            lines.extend(_format_stats(target_ctx.relationship_to_head))
        lines.append("")

    # Group 3: Candidates (For reranking)
    if cand_targets:
        lines.append("#### [[ Candidates ]]")
        for i, target_ctx in enumerate(cand_targets, 1):
            lines.append(f"{i}. `{target_ctx.entity.name}`")
            lines.extend(_format_stats(target_ctx.relationship_to_head))
        lines.append("")

    return "\n".join(lines)


def generate_formatted_prompt(
    queries: list[QueryData],
    custom_header: str,
    symmetric_relations: frozenset[str] = frozenset(),
) -> str:
    """Orchestrates the analysis sections into one complete Markdown block."""
    prompt_blocks = [custom_header]

    for i, q in enumerate(queries, 1):
        prompt_blocks.append(
            format_query_analysis(
                q,
                sample_index=i if len(queries) > 1 else None,
                symmetric_relations=symmetric_relations,
            )
        )

    return "\n\n".join(prompt_blocks)
