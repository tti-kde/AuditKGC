from unittest.mock import MagicMock

from src.core.models import Entity, KGCCandidate, KGCPrediction, QueryData, TargetRole
from src.core.repository import EntityRepository
from src.tasks.rule_gen.generation import prepare_rule_generation_queries


def test_prepare_rule_generation_samples() -> None:
    # 1. Setup mock data
    relation = "_hypernym"

    # Mock predictions: head_id -> KGCPrediction
    head_id = "h1"
    pred = KGCPrediction(
        h=head_id,
        r=relation,
        kgc_candidates=[
            KGCCandidate(entity_id="t1", score=1.0),  # Correct (GT)
            KGCCandidate(entity_id="t2", score=0.9),  # Correct (GT)
            KGCCandidate(entity_id="n1", score=0.8),  # Negative (HN)
            KGCCandidate(entity_id="n2", score=0.7),  # Negative (HN)
        ],
        correct_ts=["t1", "t2"],
    )
    predictions = {head_id: pred}

    # Mock training adjacency: head_id -> [(relation, tail_id)]
    training_adj = {head_id: [(relation, "t1"), (relation, "t2")]}

    # Mock repository
    repository = MagicMock(spec=EntityRepository)
    repository.get.side_effect = lambda eid: Entity(
        id=eid, name=f"Name {eid}", description="", num_edges=0
    )

    # 2. Call prepare_rule_generation_queries
    samples = prepare_rule_generation_queries(
        dataset_name="wn18rr",
        relation=relation,
        predictions=predictions,
        training_adj=training_adj,
        repository=repository,
        n_samples=1,
        max_correct=5,
        max_negatives=5,
    )

    # 3. Assertions
    assert len(samples) == 1
    sample = samples[0]
    assert isinstance(sample, QueryData)
    assert sample.head.id == head_id
    assert sample.relation == relation
    assert len(sample.targets) == 4  # 2 GT + 2 HN

    # Check roles
    roles = [t.role for t in sample.targets]
    assert roles.count(TargetRole.GROUND_TRUTH) == 2
    assert roles.count(TargetRole.HARD_NEGATIVE) == 2
