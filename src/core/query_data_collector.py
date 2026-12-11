from collections.abc import Callable
from typing import Any

from src.core.models import (
    Entity,
    PairwiseStats,
    QueryData,
    TargetContext,
    TargetRole,
)
from src.core.utils import normalize_relation_name


def _augment_exclude_set(
    exclude_triples: list[tuple[str, str, str]],
) -> set[tuple[str, str, str]]:
    """Augment exclude set with inverse relations to prevent information leakage.

    Args:
        exclude_triples: Triples to exclude for leakage prevention

    Returns:
        Set containing both original triples and their inverse relations
    """
    exclude_set = set()
    for h, r_raw, t in exclude_triples:
        r = normalize_relation_name(r_raw)
        exclude_set.add((h, r, t))
        # Register inverse relation
        r_inv = r[:-4] if r.endswith("_inv") else f"{r}_inv"
        exclude_set.add((t, r_inv, h))
    return exclude_set


def compute_pairwise_stats_from_entities(head: Entity, target: Entity) -> PairwiseStats:
    """Compute structural features from entity neighbor information only.

    Args:
        head: Head entity with pre-filtered neighbor information
        target: Target entity with pre-filtered neighbor information

    Returns:
        PairwiseStats containing structural features between head and target
    """
    # 1. Use pre-filtered neighbors
    h_neighbor_ids = {n.target_id for n in head.neighbors}
    t_neighbor_ids = {n.target_id for n in target.neighbors}

    # 2. Direct relations (since ground truth is filtered, this only contains other relations)
    direct_relations = [n.relation for n in head.neighbors if n.target_id == target.id]

    # 3. Common neighbors and Jaccard coefficient
    common_ids = h_neighbor_ids & t_neighbor_ids
    union_size = len(h_neighbor_ids | t_neighbor_ids)
    jaccard = len(common_ids) / union_size if union_size > 0 else 0.0

    common_neighbors_set: set[str] = set()

    for n in head.neighbors:
        if n.target_id in common_ids:
            common_neighbors_set.add(n.target_name)
            if len(common_neighbors_set) >= 5:
                break

    # 4. Degree ratio
    degree_ratio = f"{len(h_neighbor_ids)} vs {len(t_neighbor_ids)}"

    return PairwiseStats(
        jaccard_overlap=jaccard,
        common_neighbors=list(common_neighbors_set),
        degree_ratio=degree_ratio,
        direct_relations=direct_relations,
    )


def build_query_data(
    head: Entity,
    relation: str,
    targets: list[Entity],
    target_roles: list[TargetRole],
    exclude_triples: list[tuple[str, str, str]],
    metadata: dict[str, Any],
) -> QueryData:
    """Build QueryData for LLM prompts from (h, r, ?) query and target entities.

    Args:
        head: Head entity
        relation: Relation name
        targets: List of target entities
        target_roles: List of roles for targets
        exclude_triples: Triples to exclude for leakage prevention
        metadata: Additional metadata

    Returns:
        QueryData object for LLM prompt generation

    Raises:
        ValueError: If targets and target_roles lengths don't match
    """
    exclude_set = _augment_exclude_set(exclude_triples)

    if len(targets) != len(target_roles):
        raise ValueError(
            f"Length mismatch: targets ({len(targets)}) vs target_roles ({len(target_roles)})"
        )

    # 1. Filter Head entity neighbors to prevent leakage in Entity Dictionary
    filtered_head_neighbors = [
        n
        for n in head.neighbors
        if (head.id, n.relation, n.target_id) not in exclude_set
    ]
    safe_head = head.model_copy()
    safe_head.neighbors = filtered_head_neighbors

    # 2. Build TargetContext list with filtered Target entity neighbors
    target_contexts: list[TargetContext] = []
    for target, role in zip(targets, target_roles, strict=True):
        filtered_target_neighbors = [
            n
            for n in target.neighbors
            if (target.id, n.relation, n.target_id) not in exclude_set
        ]
        safe_target = target.model_copy()
        safe_target.neighbors = filtered_target_neighbors

        # Compute features using the safely filtered Head and Target entities
        stats = compute_pairwise_stats_from_entities(safe_head, safe_target)

        target_contexts.append(
            TargetContext(entity=safe_target, relationship_to_head=stats, role=role)
        )

    return QueryData(
        head=safe_head, relation=relation, targets=target_contexts, metadata=metadata
    )


def build_query_from_ids(
    head_id: str,
    relation: str,
    target_ids: list[str],
    target_roles: list[TargetRole],
    entity_fetcher: Callable[[str], Entity],
    exclude_triples: list[tuple[str, str, str]],
    dataset_name: str,
) -> QueryData:
    """Build QueryData from entity IDs and roles.

    This is the unified entry point for both rule generation and reranking.
    It fetches Entity objects via entity_fetcher and constructs QueryData.

    Args:
        head_id: Head entity ID
        relation: Relation name
        target_ids: List of target entity IDs
        target_roles: Role for each target (GT, HN, or CANDIDATE)
        entity_fetcher: Function that returns Entity from ID (e.g., repository.get)
        exclude_triples: Triples to exclude for leakage prevention
        dataset_name: Name of the dataset

    Returns:
        QueryData object for LLM prompt generation
    """
    # 1. Fetch head entity
    head_entity = entity_fetcher(head_id)

    # 2. Fetch target entities
    target_entities = [entity_fetcher(tid) for tid in target_ids]

    # 3. Build QueryData using existing pure function
    return build_query_data(
        head=head_entity,
        relation=relation,
        targets=target_entities,
        target_roles=target_roles,
        exclude_triples=exclude_triples or [],
        metadata={"dataset": dataset_name},
    )
