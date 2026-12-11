#!/usr/bin/env python3
"""
Entity Precomputation for Knowledge Graphs.
Computes PPR scores and assembles complete Entity records for all entities in a dataset.
"""

import argparse
import logging
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, NamedTuple, Protocol, cast

import jsonlines
import numpy as np
import pandas as pd
import scipy.sparse as sp
from sknetwork.ranking import PageRank
from tqdm import tqdm

from src.core.dataset_config import SUPPORTED_DATASETS
from src.core.models import Entity, NeighborInfo
from src.core.utils import load_entity_metadata, normalize_relation_name

# Project Root for local file paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# --- Constants ---

# --- Logging Configuration ---
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# --- Global State for Parallel Workers ---
# G_M is set once in workers and reused for all PageRank computations.
G_M: Any | None = (
    None  # Using Any to avoid SciPy version-specific type errors (csr_matrix vs csr_array)
)


class WorkerArgs(NamedTuple):
    """Arguments for PPR worker thread."""

    node_idx: int
    num_entities: int
    alpha: float
    tolerance: float
    max_iter: int
    threshold: float


def init_worker(matrix: sp.csr_matrix) -> None:
    """
    Initialize the worker process by setting the global transition matrix.

    Args:
        matrix: The transition matrix M.
    """
    global G_M  # noqa: PLW0603
    G_M = matrix


def assemble_entity_record(
    entity_id: str,
    ppr_dict: dict[int, float],
    id_map: dict[str, int],
    adjacency: dict[str, dict[str, list[str]]],
    names: dict[str, str],
    descriptions: dict[str, str],
) -> Entity:
    """
    Assemble complete Entity record by merging PPR scores, neighbors, and metadata.

    Args:
        entity_id: ID of the central entity.
        ppr_dict: Dictionary of PPR scores from the worker result.
        id_map: Entity-to-index mapping.
        adjacency: Precomputed adjacency list (neighbor_id -> list[relations]).
        names: Metadata mapping (entity_id -> name).
        descriptions: Metadata mapping (entity_id -> description).

    Returns:
        A fully populated Entity object.
    """
    # Format 1-hop neighbor list (augmented with PPR scores and metadata)
    neighbor_list: list[NeighborInfo] = []
    out_degree_by_relation: dict[str, int] = {}

    for neighbor_id, relations in adjacency.get(entity_id, {}).items():
        neighbor_idx = id_map.get(neighbor_id)
        score = ppr_dict.get(neighbor_idx, 0.0) if neighbor_idx is not None else 0.0
        for rel in relations:
            out_degree_by_relation[rel] = out_degree_by_relation.get(rel, 0) + 1
            neighbor_list.append(
                NeighborInfo(
                    target_id=neighbor_id,
                    target_name=names.get(neighbor_id, neighbor_id),
                    relation=rel,
                    ppr_score=score,
                )
            )

    # Sort neighbors by PPR score (descending) then by name for stability
    neighbor_list.sort(key=lambda x: (-x.ppr_score, x.target_name))

    return Entity(
        id=entity_id,
        name=names.get(entity_id, entity_id),
        description=descriptions.get(entity_id, ""),
        num_edges=len(neighbor_list),
        out_degree_by_relation=out_degree_by_relation,
        neighbors=neighbor_list,
    )


def compute_ppr_worker(args: WorkerArgs) -> tuple[int, dict[int, float]]:
    """
    Worker function for computing Personalized PageRank (PPR) for a single node.

    Uses scikit-network for safe and fast sparse matrix computations.

    Args:
        args: NamedTuple containing node_idx, num_entities, alpha, tolerance, max_iter, and threshold.

    Returns:
        A tuple of (node_index, ppr_scores_dict) where the dictionary maps
        neighbor indices to PPR scores (rounded to 6 decimal places).

    Raises:
        RuntimeError: If the global transition matrix G_M is not initialized.
    """
    node_idx, _num_entities, alpha, tol, max_iter, threshold = args

    if G_M is None:
        raise RuntimeError("Transition matrix G_M not initialized in worker process.")

    pagerank = PageRank(damping_factor=1.0 - alpha, n_iter=max_iter, tol=tol)
    scores = pagerank.fit_predict(G_M, weights={node_idx: 1.0})
    indices = np.where(scores > threshold)[0]
    return node_idx, {int(idx): round(float(scores[idx]), 6) for idx in indices}


class EntityPrecomputePipeline:
    """
    Pipeline for precomputing PPR scores and entity metadata for knowledge graphs.
    """

    def __init__(
        self,
        dataset_name: str,
        workers: int = 8,
        alpha: float = 0.15,
        threshold: float = 1e-5,
        output_path: Path | None = None,
    ) -> None:
        """
        Initialize the pipeline.

        Args:
            dataset_name: Name of the dataset (e.g., 'wn18rr', 'umls', 'yago3-10').
            workers: Number of parallel worker processes.
            alpha: Restart probability for PPR. Defaults to 0.15.
            threshold: Minimum PPR score for an entity to be included in output.
            output_path: Optional override for the output JSONL file path.
        """
        self.dataset_name = dataset_name
        self.workers = workers
        self.alpha = alpha
        self.threshold = threshold

        # Standalone path resolution
        self.data_dir = PROJECT_ROOT / "data" / dataset_name
        self.output_path = output_path or (
            PROJECT_ROOT / "outputs" / dataset_name / "entities.jsonl"
        )

    def _load_graph_data(self) -> tuple[pd.DataFrame, list[str], dict[str, int]]:
        """
        Load triples and create training graph.
        Entities are gathered from all sets (train, valid, test) to ensure full coverage.

        Returns:
            Tuple of (DataFrame of training graph, List of all entities, Mapping from entity to index).
        """
        logger.info(f"Loading triples for {self.dataset_name}...")

        # Load all entity occurrences from all files for full coverage
        all_entities: set[str] = set()
        for filename in ["train.txt", "valid.txt", "test.txt"]:
            path = self.data_dir / filename
            if path.exists():
                tmp_df = pd.read_csv(path, sep="\t", names=["h", "r", "t"], dtype=str)
                all_entities.update(tmp_df["h"].unique())
                all_entities.update(tmp_df["t"].unique())

        # Load specifically the training set for graph building
        train_path = self.data_dir / "train.txt"
        if not train_path.exists():
            raise FileNotFoundError(f"Training data not found at: {train_path}")

        df = pd.read_csv(train_path, sep="\t", names=["h", "r", "t"], dtype=str)
        # Normalize relation names (slashes -> underscores) for FB15k-237
        df["r"] = df["r"].apply(normalize_relation_name)

        # Create training graph with inverse relations
        df_inv = df.rename(columns={"h": "t", "t": "h"}).copy()
        df_inv["r"] = df_inv["r"] + "_inv"
        full_df = pd.concat([df, df_inv], ignore_index=True)

        # Map entities to indices
        entities = sorted(all_entities)
        id_map = {entity: i for i, entity in enumerate(entities)}

        return full_df, entities, id_map

    def _build_transition_matrix(
        self, full_df: pd.DataFrame, num_entities: int, id_map: dict[str, int]
    ) -> Any:
        """
        Build sparse adjacency matrix using log-degree penalty for scikit-network.
        Returns Any (typically sp.csr_matrix or sp.csr_array) to avoid SciPy version-specific type errors.

        Args:
            full_df: DataFrame containing the full training graph.
            num_entities: Total number of unique entities.
            id_map: Entity-to-index mapping.

        Returns:
            Sparse CSR adjacency matrix.
        """
        logger.info("Building sparse adjacency matrix with log-degree penalty...")
        target_indices = np.asarray(full_df["t"].map(id_map).values, dtype=int)
        source_indices = np.asarray(full_df["h"].map(id_map).values, dtype=int)

        # Calculate in-degree (total incoming weight) in the extended graph
        degrees = np.bincount(target_indices, minlength=num_entities)

        # Standard log-degree penalty calculation
        target_degrees = degrees[cast(Any, target_indices)]
        weights = [1.0 / (1.0 + math.log1p(int(deg))) for deg in target_degrees]

        # Construct sparse adjacency matrix in (source, target) format for scikit-network.
        m_coo = sp.coo_matrix(
            (weights, (source_indices, target_indices)),
            shape=(num_entities, num_entities),
        )
        return m_coo.tocsr()

    def _load_metadata(self) -> tuple[dict[str, str], dict[str, str]]:
        """Load entity names and descriptions using shared utility."""
        return load_entity_metadata(self.dataset_name, self.data_dir)

    def run(self) -> None:
        """
        Execute the precomputation pipeline: load data, build matrix, and compute PPR.
        """
        full_df, entities, id_map = self._load_graph_data()
        num_entities = len(entities)

        # Build output directory if needed
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        to_compute_indices = list(range(num_entities))
        transition_matrix = self._build_transition_matrix(full_df, num_entities, id_map)

        # Load Metadata (Names & Definitions)
        logger.info("Loading entity metadata...")
        entity_names, entity_descriptions = self._load_metadata()

        # Precompute adjacency list for fast neighbor retrieval after worker results
        adjacency: dict[str, dict[str, list[str]]] = {}
        for h, r, t in zip(full_df["h"], full_df["r"], full_df["t"], strict=True):
            if h not in adjacency:
                adjacency[h] = {}
            if t not in adjacency[h]:
                adjacency[h][t] = []
            adjacency[h][t].append(r)

        logger.info(
            f"Parallel PPR computation for {num_entities} entities using {self.workers} workers..."
        )
        # Prepare task arguments
        tasks = [
            WorkerArgs(idx, num_entities, self.alpha, 1e-6, 30, self.threshold)
            for idx in to_compute_indices
        ]

        with (
            jsonlines.open(self.output_path, mode="w") as writer,
            ProcessPoolExecutor(
                max_workers=self.workers,
                initializer=init_worker,
                initargs=(transition_matrix,),
            ) as executor,
        ):
            # Process results as they complete from workers
            for idx, ppr_dict in tqdm(
                executor.map(compute_ppr_worker, tasks),
                total=len(to_compute_indices),
                desc=self.dataset_name,
            ):
                entity_id = entities[idx]

                record = assemble_entity_record(
                    entity_id=entity_id,
                    ppr_dict=ppr_dict,
                    id_map=id_map,
                    adjacency=adjacency,
                    names=entity_names,
                    descriptions=entity_descriptions,
                )
                writer.write(record.model_dump())

        logger.info(f"Precomputation complete. Results saved to {self.output_path}")


class Args(Protocol):
    """Protocol for CLI arguments."""

    dataset: str
    workers: int
    alpha: float
    threshold: float
    output: Path | None


def main() -> None:
    """CLI entry point for the entity precomputation utility."""
    parser = argparse.ArgumentParser(
        description="Precompute Entity records with PPR scores and metadata."
    )
    parser.add_argument(
        "--dataset",
        type=str,
        required=True,
        choices=SUPPORTED_DATASETS,
        help="Dataset name",
    )
    parser.add_argument(
        "--workers", type=int, default=8, help="Number of parallel worker processes"
    )
    parser.add_argument(
        "--alpha", type=float, default=0.15, help="Restart probability for PPR"
    )
    parser.add_argument(
        "--threshold", type=float, default=1e-5, help="Minimum PPR score threshold"
    )
    parser.add_argument(
        "--output", type=Path, help="Override default output JSONL path"
    )
    args = cast(Args, parser.parse_args())

    pipeline = EntityPrecomputePipeline(
        dataset_name=args.dataset,
        workers=args.workers,
        alpha=args.alpha,
        threshold=args.threshold,
        output_path=args.output,
    )
    pipeline.run()


if __name__ == "__main__":
    main()
