"""Dataset-specific configuration and hyperparameter defaults.

Rationale for max_neighbors values (unified across rule generation and reranking):
- WN18RR  : Sparse graph (p90 degree=8, multiplicity≈1.0x).
             20 slots cover 90%+ of entities completely; no hub-flooding issue.
- YAGO3-10: Moderately sparse (p90 unique out-targets=13, multiplicity≈1.26x).
             50 slots cover all but the most extreme hub entities.
- UMLS    : Dense graph (median degree=58, max=306, multiplicity up to 3.2x).
             50 is a reasonable starting point for hyperparameter sweep.

Rationale for top_m_reranking values:
- WN18RR  : Baseline (SimKGC) MRR ~0.66; correct answer often outside top-10,
             so top-100 gives the LLM sufficient room to rerank effectively.
- YAGO3-10: Similar to WN18RR — large candidate pool needed for meaningful reranking.
- UMLS    : Baseline already strong (MRR ~0.90+); correct answer is almost always
             in top-10, so reranking beyond top-10 adds noise without benefit.
"""

from dataclasses import dataclass

SUPPORTED_DATASETS = ("wn18rr", "umls", "yago3-10")


@dataclass(frozen=True)
class DatasetConfig:
    max_neighbors: int
    top_m_reranking: int


DATASET_CONFIG: dict[str, DatasetConfig] = {
    "wn18rr": DatasetConfig(
        max_neighbors=20,
        top_m_reranking=100,
    ),
    "yago3-10": DatasetConfig(
        max_neighbors=50,
        top_m_reranking=100,
    ),
    "umls": DatasetConfig(
        max_neighbors=50,
        top_m_reranking=10,
    ),
}

_DEFAULT_CONFIG = DatasetConfig(
    max_neighbors=20,
    top_m_reranking=100,
)


def get_default_max_neighbors(dataset_name: str) -> int:
    """Return dataset-specific default max_neighbors (unified for rule gen and reranking)."""
    return DATASET_CONFIG.get(dataset_name, _DEFAULT_CONFIG).max_neighbors


def get_default_top_m_reranking(dataset_name: str) -> int:
    """Return dataset-specific default top_m for reranking."""
    return DATASET_CONFIG.get(dataset_name, _DEFAULT_CONFIG).top_m_reranking
