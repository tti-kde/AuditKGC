import pandas as pd
import pytest
import scipy.sparse as sp

from src.setup.precompute_entities import (
    EntityPrecomputePipeline,
    WorkerArgs,
    assemble_entity_record,
    compute_ppr_worker,
    init_worker,
)


@pytest.fixture
def sample_graph_df() -> pd.DataFrame:
    # Mini graph with enough nodes
    # r1: h1->t1, h2->t2, h3->t1
    return pd.DataFrame(
        [
            {"h": "h1", "r": "r1", "t": "t1"},
            {"h": "h2", "r": "r1", "t": "t2"},
            {"h": "h3", "r": "r1", "t": "t1"},
            {"h": "t1", "r": "r1_inv", "t": "h1"},
            {"h": "t2", "r": "r1_inv", "t": "h2"},
            {"h": "t1", "r": "r1_inv", "t": "h3"},
        ]
    )


def test_build_transition_matrix(sample_graph_df: pd.DataFrame) -> None:
    pipeline = EntityPrecomputePipeline("dummy_dataset")
    entities = sorted(set(sample_graph_df["h"]) | set(sample_graph_df["t"]))
    id_map = {ent: i for i, ent in enumerate(entities)}

    matrix = pipeline._build_transition_matrix(
        sample_graph_df, num_entities=len(entities), id_map=id_map
    )

    assert isinstance(matrix, sp.csr_matrix)


def test_assemble_entity_record() -> None:
    entities = ["h1", "t1", "t2"]
    id_map = {ent: i for i, ent in enumerate(entities)}
    # Use indices from id_map for ppr_dict
    ppr_dict = {id_map["t1"]: 0.8, id_map["t2"]: 0.4}
    adjacency = {"h1": {"t1": ["r1"], "t2": ["r2"]}}
    names = {"h1": "Head 1", "t1": "Tail 1"}
    descriptions = {"h1": "Description of H1"}

    record = assemble_entity_record(
        entity_id="h1",
        ppr_dict=ppr_dict,
        id_map=id_map,
        adjacency=adjacency,
        names=names,
        descriptions=descriptions,
    )

    assert record.id == "h1"
    assert record.name == "Head 1"
    assert record.description == "Description of H1"
    assert len(record.neighbors) == 2
    # Sorted by PPR score
    assert record.neighbors[0].target_id == "t1"
    assert record.neighbors[0].ppr_score == 0.8
    assert record.neighbors[0].target_name == "Tail 1"
    assert record.neighbors[1].target_id == "t2"
    assert record.neighbors[1].ppr_score == 0.4


def test_compute_ppr_worker() -> None:
    # Create simple 2x2 matrix: [0 1; 1 0]
    m = sp.csr_matrix([[0.0, 1.0], [1.0, 0.0]])
    init_worker(m)

    # PPR from node 0
    args = WorkerArgs(
        node_idx=0,
        num_entities=2,
        alpha=0.15,
        tolerance=1e-6,
        max_iter=100,
        threshold=1e-5,
    )

    node_idx, ppr_scores = compute_ppr_worker(args)
    assert node_idx == 0
    assert 1 in ppr_scores
    # node 0 itself might not be in ppr_scores if threshold=1e-5 and the matrix doesn't allow self-loops
    # but in PPR (PageRank with restart) it should be there.
    assert 0 in ppr_scores
