#!/usr/bin/env python3
"""
Shared data models for Knowledge Graph Completion.
"""

from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class NeighborInfo(BaseModel):
    """Information about a connected entity in the graph."""

    target_id: str = Field(..., description="ID of the neighboring entity.")
    target_name: str = Field("", description="Human-readable name of the entity.")
    relation: str = Field(default="", description="Relation connecting directly")
    ppr_score: float = Field(
        default=0.0,
        description="Personalized PageRank score from the source to this entity.",
    )


class Entity(BaseModel):
    """Standalone representation of a Knowledge Graph entity.

    Ego-graph fields (neighbors) are optional to save memory when used as a candidate.
    """

    id: str = Field(..., description="Unique entity ID.")
    name: str = Field(..., description="Human-readable name.")
    description: str = Field("", description="Entity definition or description.")

    num_edges: int = Field(
        0,
        description=(
            "Total number of edges in the augmented bidirectional training graph "
            "(= len(neighbors)). May exceed unique neighbor count when multiple "
            "relation types exist between the same entity pair."
        ),
    )
    out_degree_by_relation: dict[str, int] = Field(
        default_factory=dict,
        description="Edge count per relation type in the augmented training graph.",
    )

    neighbors: list[NeighborInfo] = Field(
        default_factory=list,
        description="Related entities with relation type and PPR score.",
    )


class TargetRole(str, Enum):
    """Role/label status of a target entity in the current pipeline phase."""

    GROUND_TRUTH = "ground_truth"  # Known positive (Rule Generation)
    HARD_NEGATIVE = "hard_negative"  # Hard negative (Rule Generation)
    CANDIDATE = "candidate"  # Unknown label (Reranking)


class PairwiseStats(BaseModel):
    """Structural features between head entity and a candidate/target."""

    jaccard_overlap: float = Field(
        default=0.0, description="Jaccard similarity of 1-hop neighbor sets."
    )
    common_neighbors: list[str] = Field(
        default_factory=list, description="Common neighbor entity names."
    )
    degree_ratio: str = Field("", description="e.g., '15 vs 340'.")
    direct_relations: list[str] = Field(
        default_factory=list,
        description="Direct relation types from head to candidate.",
    )


class TargetContext(BaseModel):
    """Target (tail) entity paired with its structural context relative to the head."""

    entity: Entity = Field(..., description="Core information of the target entity.")
    relationship_to_head: PairwiseStats = Field(
        ..., description="Structural features between this target and the head entity."
    )
    role: TargetRole = Field(
        default=TargetRole.CANDIDATE,
        description="Role/label of this target (ground truth / hard negative / candidate).",
    )


class QueryData(BaseModel):
    """Master container for a single KGC task: (Head, Relation, ?)."""

    head: Entity = Field(...)
    relation: str = Field(...)
    targets: list[TargetContext] = Field(
        ..., description="Target entities to be evaluated."
    )
    metadata: dict[str, Any] = Field(default_factory=dict)


class PromptData(BaseModel):
    """Structure for LLM prompt with metadata for batch inference."""

    case_id: str
    instruction: str = ""
    input: str
    output: str = ""
    metadata: dict[str, Any] = Field(default_factory=dict)


class KGCCandidate(BaseModel):
    """Candidate entity with its score from a KGC model (e.g., SimKGC or NBFNet)."""

    entity_id: str
    score: float


class KGCPrediction(BaseModel):
    """Query-level prediction result from a KGC model.

    This represents predictions for a single query (h, r, ?) containing:
    - The top-k candidate entities with their scores
    - The ground truth tail entities (can be multiple for a query)
    """

    model_config = ConfigDict(populate_by_name=True)
    head_id: str = Field(..., alias="h")
    relation: str = Field(..., alias="r")
    candidates: list[KGCCandidate] = Field(..., alias="kgc_candidates")
    correct_ts: list[str] = Field(
        default_factory=list, description="Ground truth tail entities"
    )
