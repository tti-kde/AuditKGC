#!/usr/bin/env python3
"""
Shared prompt generation logic for rule generation and reranking tasks.
"""

from pathlib import Path
from typing import Literal

from src.core.models import QueryData
from src.tasks.shared.formatter import (
    collect_unique_entities,
    format_entity_dictionary,
    generate_formatted_prompt,
)

# Constants
PROJECT_ROOT = Path(__file__).resolve().parents[3]


def build_direction_note(relation: str, symmetric: frozenset[str] = frozenset()) -> str:
    """Explain inverse relation logic to the LLM.

    Args:
        relation: Relation name
        symmetric: Set of base relation names that are empirically symmetric.
            Symmetric _inv relations need no direction note.

    Returns:
        Markdown explanation (empty if not inverse or if symmetric)
    """
    if not relation.endswith("_inv"):
        return ""
    if relation[:-4] in symmetric:
        return ""

    base_rel = relation[:-4]
    return (
        f"> **Direction Note:** `{relation}` is an **inverse relation** (the reverse of `{base_rel}`). "
        f"This means the search direction is reversed: instead of finding what the head entity points to, "
        f"you are looking for entities `X` that point **to** the head entity via the base relation — "
        f"i.e., `(X, {base_rel}, head_entity)` holds, and the head entity is the **tail** in the base relation."
    )


def load_templates(
    task_type: Literal["rule_generation", "reranking", "reranking_no_rule"],
    project_root: Path = PROJECT_ROOT,
) -> tuple[str, str]:
    """Load template and system prompt for a task.

    Args:
        task_type: Type of task ("rule_generation", "reranking", "reranking_no_rule")
        project_root: Project root directory

    Returns:
        Tuple of (template_content, system_prompt_content)

    Raises:
        FileNotFoundError: If template or system prompt file doesn't exist
    """
    # Map task types to file paths
    template_files = {
        "rule_generation": "src/tasks/rule_gen/prompts/rule_generation_template.md",
        "reranking": "src/tasks/reranking/prompts/reranking_template.md",
        "reranking_no_rule": "src/tasks/reranking/prompts/reranking_template.md",
    }
    system_files = {
        "rule_generation": "src/tasks/rule_gen/prompts/rule_generation_system_prompt.md",
        "reranking": "src/tasks/reranking/prompts/reranking_system_prompt.md",
        "reranking_no_rule": "src/tasks/reranking/prompts/reranking_system_prompt_no_rule.md",
    }

    template_path = project_root / template_files[task_type]
    system_path = project_root / system_files[task_type]

    # Load template
    if not template_path.exists():
        raise FileNotFoundError(f"Template not found: {template_path}")
    template = template_path.read_text(encoding="utf-8")

    # Load system prompt
    if not system_path.exists():
        raise FileNotFoundError(f"System prompt not found: {system_path}")
    system_prompt = system_path.read_text(encoding="utf-8")

    return template, system_prompt


def generate_prompt_content(
    queries: list[QueryData],
    template: str,
    relation: str,
    is_reranking: bool,
    max_neighbors: int,
    inference_rule: str = "",
    max_desc_chars: int | None = None,
    semantic_only: bool = False,
    symmetric_relations: frozenset[str] = frozenset(),
) -> str:
    """Generate prompt content by combining queries with template.

    This function:
    1. Generates a unified Entity Dictionary across all provided queries.
    2. Formats all queries.
    3. Populates the template.
    """
    # Collect common neighbor IDs across all queries to prioritize them
    common_neighbor_ids: set[str] = set()
    for q in queries:
        h_neighbors = {n.target_id for n in q.head.neighbors}
        for t in q.targets:
            t_neighbors = {n.target_id for n in t.entity.neighbors}
            common_neighbor_ids.update(h_neighbors & t_neighbors)

    # 1. Dictionary generation (Unified across all queries)
    all_unique = collect_unique_entities(queries)

    dictionary = format_entity_dictionary(
        all_unique,
        target_relation=relation,
        max_neighbors=max_neighbors,
        max_desc_chars=max_desc_chars,
        semantic_only=semantic_only,
        symmetric_relations=symmetric_relations,
        common_neighbor_ids=common_neighbor_ids,
    )

    # 2. Format sample_analysis (The core data block)
    sample_analysis = generate_formatted_prompt(
        queries,
        custom_header="## Target Query and Candidates"
        if is_reranking
        else "## Training Sample Cases",
        symmetric_relations=symmetric_relations,
    )

    # 3. Populate template
    # Canonicalize display name: symmetric _inv → base relation
    display_relation = (
        relation[:-4]
        if relation.endswith("_inv") and relation[:-4] in symmetric_relations
        else relation
    )
    template_vars = {
        "relation": display_relation,
        "dictionary": dictionary,
        "sample_analysis": sample_analysis,
        "num_samples": len(queries),
        "inference_rule": inference_rule,
    }
    template_vars["relation_direction_note"] = build_direction_note(
        relation, symmetric_relations
    )
    return template.format(**template_vars)
