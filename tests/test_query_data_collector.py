import pytest

from src.core.models import (
    Entity,
    NeighborInfo,
    QueryData,
    TargetRole,
)
from src.core.query_data_collector import (
    build_query_data,
    build_query_from_ids,
    compute_pairwise_stats_from_entities,
)


def test_build_query_data() -> None:
    # 1. Prepare head entity with some neighbors
    head = Entity(
        id="h1",
        name="Entity H1",
        description="Head description",
        num_edges=2,
        neighbors=[
            NeighborInfo(
                target_id="t1", target_name="Entity T1", relation="r1", ppr_score=0.8
            ),
            NeighborInfo(
                target_id="t2", target_name="Entity T2", relation="r2", ppr_score=0.4
            ),
        ],
    )

    # 2. Prepare target entities
    t1 = Entity(
        id="t1", name="Entity T1", description="Target 1 description", num_edges=0
    )
    t2 = Entity(
        id="t2", name="Entity T2", description="Target 2 description", num_edges=0
    )

    # 3. Call build_query_data
    query_data = build_query_data(
        head=head,
        relation="r1",
        targets=[t1, t2],
        target_roles=[TargetRole.GROUND_TRUTH, TargetRole.CANDIDATE],
        exclude_triples=[],
        metadata={"dataset": "wn18rr"},
    )

    # 4. Assertions
    assert isinstance(query_data, QueryData)
    assert query_data.head.id == "h1"
    assert len(query_data.targets) == 2

    # Check Target 1 (Ground Truth)
    target_ctx1 = query_data.targets[0]
    assert target_ctx1.entity.id == "t1"
    assert target_ctx1.role == TargetRole.GROUND_TRUTH
    assert "r1" in target_ctx1.relationship_to_head.direct_relations

    # Check Target 2 (Candidate)
    target_ctx2 = query_data.targets[1]
    assert target_ctx2.entity.id == "t2"
    assert target_ctx2.role == TargetRole.CANDIDATE
    assert "r2" in target_ctx2.relationship_to_head.direct_relations


def test_build_query_data_exclusion() -> None:
    # Test that excluding a triple affects distance/features
    head = Entity(
        id="h1",
        name="Entity H1",
        description="",
        num_edges=1,
        neighbors=[
            NeighborInfo(
                target_id="t1", target_name="Entity T1", relation="r1", ppr_score=0.8
            ),
        ],
    )
    t1 = Entity(id="t1", name="Entity T1", description="", num_edges=0)

    # 1. No exclusion
    q1 = build_query_data(
        head=head,
        relation="r1",
        targets=[t1],
        target_roles=[TargetRole.GROUND_TRUTH],
        exclude_triples=[],
        metadata={},
    )
    assert "r1" in q1.targets[0].relationship_to_head.direct_relations

    # 2. With exclusion: (h1, r1, t1)
    q2 = build_query_data(
        head=head,
        relation="r1",
        targets=[t1],
        target_roles=[TargetRole.GROUND_TRUTH],
        exclude_triples=[("h1", "r1", "t1")],
        metadata={},
    )
    assert "r1" not in q2.targets[0].relationship_to_head.direct_relations


def test_build_query_from_ids() -> None:
    # Mock data
    def mock_fetcher(entity_id: str) -> Entity:
        return Entity(
            id=entity_id, name=f"Name {entity_id}", description="", num_edges=0
        )

    query = build_query_from_ids(
        head_id="h1",
        relation="r1",
        target_ids=["t1", "t2"],
        target_roles=[TargetRole.GROUND_TRUTH, TargetRole.CANDIDATE],
        entity_fetcher=mock_fetcher,
        exclude_triples=[],
        dataset_name="wn18rr",
    )

    assert query.head.id == "h1"
    assert len(query.targets) == 2
    assert query.targets[0].role == TargetRole.GROUND_TRUTH
    assert query.targets[1].role == TargetRole.CANDIDATE


def test_compute_pairwise_stats_complex_structure() -> None:
    # Test with realistic structure including 2-hop distance and common parent
    # Berlin (/m/0156q)
    berlin = Entity(
        id="/m/0156q",
        name="Berlin",
        description="Berlin is the capital of Germany.",
        num_edges=3,
        neighbors=[
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_location_contains_inv",
                ppr_score=0.5,
            ),
            NeighborInfo(
                target_id="/m/03hrz",
                target_name="Hamburg",
                relation="_location_adjoins",
                ppr_score=0.3,
            ),
            NeighborInfo(
                target_id="/m/0g7pm",
                target_name="Kiel",
                relation="_location_adjoins",
                ppr_score=0.1,
            ),
        ],
    )

    # Munich (/m/02px3)
    # Munich has a common parent (Germany) with Berlin, but is not directly adjacent (distance 2)
    munich = Entity(
        id="/m/02px3",
        name="Munich",
        description="Munich is the capital of Bavaria.",
        num_edges=2,
        neighbors=[
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_location_contains_inv",
                ppr_score=0.0,
            ),
            NeighborInfo(
                target_id="/m/04p2b",
                target_name="Bavaria",
                relation="_location_contains",
                ppr_score=0.2,
            ),
        ],
    )

    stats = compute_pairwise_stats_from_entities(berlin, munich)

    # Validation: Should have Germany as common neighbor
    assert len(stats.common_neighbors) == 1
    assert stats.common_neighbors[0] == "Germany"
    # Jaccard = |{Germany}| / |{Germany, Hamburg, Kiel, Bavaria}| = 1 / 4 = 0.25
    assert stats.jaccard_overlap == pytest.approx(0.25)


def test_leakage_prevention_inverse_auto_exclusion() -> None:
    # Verify that inverse relation (t, r_inv, h) is also excluded when (h, r, t) is specified
    # Head: Germany, contains Target: Berlin
    germany = Entity(
        id="germany",
        name="Germany",
        description="",
        num_edges=1,
        neighbors=[
            NeighborInfo(
                target_id="berlin",
                target_name="Berlin",
                relation="_location_contains",
                ppr_score=1.0,
            )
        ],
    )
    # Target: Berlin, contained_by Head: Germany
    berlin = Entity(
        id="berlin",
        name="Berlin",
        description="",
        num_edges=1,
        neighbors=[
            NeighborInfo(
                target_id="germany",
                target_name="Germany",
                relation="_location_contains_inv",
                ppr_score=1.0,
            )
        ],
    )

    # 1. Specify exclusion for only one direction
    exclude = [("germany", "_location_contains", "berlin")]

    q_data = build_query_data(
        head=germany,
        relation="any",
        targets=[berlin],
        target_roles=[TargetRole.GROUND_TRUTH],
        exclude_triples=exclude,
        metadata={},
    )

    # Direct relationship should be gone
    assert (
        "_location_contains_inv"
        not in q_data.targets[0].relationship_to_head.direct_relations
    )


def test_pairwise_stats_common_neighbors_limit() -> None:
    # Verify the limit (5) for common neighbors list
    h_neighbors = [
        NeighborInfo(
            target_id=f"c{i}", target_name=f"Common {i}", relation="r", ppr_score=0.1
        )
        for i in range(10)
    ]
    head = Entity(id="h", name="H", description="", num_edges=10, neighbors=h_neighbors)
    target = Entity(
        id="t", name="T", description="", num_edges=10, neighbors=h_neighbors
    )

    stats = compute_pairwise_stats_from_entities(head, target)

    # The neighbor list should be limited to 5 items
    assert len(stats.common_neighbors) == 5
    # However, Jaccard should be calculated using all nodes (10 / 10 = 1.0)
    assert stats.jaccard_overlap == 1.0
