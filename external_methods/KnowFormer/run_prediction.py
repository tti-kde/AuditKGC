"""
This wrapper runs KnowFormer inference.
"""

import argparse
import logging
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import pytorch_lightning as pl
import torch
from tqdm import tqdm

os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":16:8"

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.append(str(SCRIPT_DIR.parent))

from prediction_utils import QueryPredictionWriter, sample_by_relation  # noqa: E402

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def setup_path() -> None:
    """Add the 'repo' directory to sys.path."""
    script_dir = Path(__file__).resolve().parent
    repo_dir = script_dir / "repo"
    if repo_dir.exists():
        sys.path.append(str(repo_dir))
    else:
        sys.path.append(str(script_dir))


setup_path()

try:
    from lightning import (
        InductiveDataModule,
        KnowformerLightningModule,
        TransductiveDataModule,
    )
except ImportError as e:
    logging.error(f"Failed to import KnowFormer modules: {e}")
    sys.exit(1)


def construct_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="KnowFormer Prediction Wrapper for AuditKGC"
    )
    parser.add_argument(
        "--checkpoint",
        type=Path,
        required=True,
        help="Path to trained model checkpoint (.ckpt file)",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="Directory containing preprocessed data",
    )
    parser.add_argument(
        "--save-path",
        type=Path,
        required=True,
        help="Directory path for predictions",
    )
    parser.add_argument(
        "--split",
        type=str,
        default="test",
        choices=["train", "valid", "test"],
        help="Dataset split to predict on",
    )
    parser.add_argument(
        "--top-k", type=int, default=None, help="Number of top candidates to return"
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=32,
        help="Batch size for prediction",
    )
    parser.add_argument(
        "--num-workers",
        type=int,
        default=4,
        help="Number of data loading workers",
    )
    parser.add_argument(
        "--dataset-type",
        type=str,
        choices=["transductive", "inductive"],
        default="transductive",
        help="Dataset type (transductive or inductive)",
    )
    parser.add_argument(
        "--train-sample-limit",
        type=int,
        default=100,
        help="Max queries to save per relation for the train split",
    )
    parser.add_argument(
        "--sample-seed",
        type=int,
        default=42,
        help="Random seed for train-split sampling",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=2023,
        help="Random seed for model stochasticity",
    )
    return parser.parse_args()


def denormalize_relation(relation: str) -> str:
    """Convert Knowformer's relation name to AuditKGC's convention.

    Knowformer uses `-r` to denote the inverse of `r`. AuditKGC uses the
    `r_inv` suffix instead. Forward slashes (FB15k-237) become underscores.
    """
    if relation.startswith("-"):
        return relation[1:].replace("/", "_") + "_inv"
    return relation.replace("/", "_")


def _select_split_data(
    kg: Any, split: str
) -> tuple[Any, defaultdict[tuple[int, int], set[int]]]:
    """Return (graph, answers) for the requested split.

    `answers[(h, r)]` is the set of correct tails for this query in the split.
    """
    if split == "train":
        return kg.train_graph, kg.train_answers
    if split == "valid":
        return kg.valid_graph, kg.valid_answers
    return kg.test_graph, kg.test_answers


def run_prediction(args: argparse.Namespace) -> None:
    """Run prediction and save query-level results."""
    # 0. Set seed and deterministic behavior
    pl.seed_everything(args.seed, workers=True)
    torch.use_deterministic_algorithms(True)

    # 1. Build datamodule to get access to the underlying knowledge graph object.
    logging.info(f"Loading dataset from {args.data_dir}")
    if args.dataset_type == "inductive":
        datamodule = InductiveDataModule(
            data_path=str(args.data_dir),
            num_workers=args.num_workers,
            batch_size=args.batch_size,
            test_batch_size=args.batch_size,
        )
    else:
        datamodule = TransductiveDataModule(
            data_path=str(args.data_dir),
            num_workers=args.num_workers,
            batch_size=args.batch_size,
            test_batch_size=args.batch_size,
        )
    kg = datamodule.data_object

    # 2. Load model.
    logging.info(f"Loading KnowFormer model from {args.checkpoint}")
    model = KnowformerLightningModule.load_from_checkpoint(args.checkpoint)
    model.eval()
    if torch.cuda.is_available():
        model = model.cuda()
    device = next(model.parameters()).device

    # 3. Pick split-specific data.
    graph, answers = _select_split_data(kg, args.split)
    graph = graph.to(device)

    id2entity: dict[int, str] = kg.id2entity
    id2relation: dict[int, str] = kg.id2relation
    num_entities: int = kg.num_entity

    # 4. Build unique (h, r) queries from the split's ground-truth answers.
    unique_queries: list[tuple[int, int]] = sorted(answers.keys())
    if args.split == "train":
        unique_queries = sample_by_relation(
            unique_queries,
            relation_fn=lambda query: id2relation[query[1]],
            limit=args.train_sample_limit,
            sample_seed=args.sample_seed,
        )
    logging.info(
        f"Task: KnowFormer, Split: {args.split}, Top-K: {args.top_k}, "
        f"Dataset Type: {args.dataset_type}, Unique queries: {len(unique_queries)}"
    )

    k = num_entities if args.top_k is None else min(args.top_k, num_entities)
    writer = QueryPredictionWriter(save_path=args.save_path)

    # 5. Run inference in batches over unique queries.
    batch_size = args.batch_size
    with torch.no_grad():
        for batch_start in tqdm(
            range(0, len(unique_queries), batch_size), desc="Inference"
        ):
            batch_qs = unique_queries[batch_start : batch_start + batch_size]
            h_index = torch.tensor(
                [q[0] for q in batch_qs], dtype=torch.long, device=device
            )
            r_index = torch.tensor(
                [q[1] for q in batch_qs], dtype=torch.long, device=device
            )
            # `t_index` is unused by Knowformer's forward pass but kept for
            # interface compatibility.
            t_index = torch.zeros_like(h_index)

            batch_data = {
                "h_index": h_index,
                "r_index": r_index,
                "t_index": t_index,
                "graph": graph,
            }
            scores = model.model(batch_data)  # (B, num_entities)

            # 6. Take top-k from the raw ranking and serialize.
            top_scores, top_indices = torch.topk(scores, k=k, dim=1)
            top_scores_cpu = top_scores.cpu().tolist()
            top_indices_cpu = top_indices.cpu().tolist()

            for i, (h_idx, r_idx) in enumerate(batch_qs):
                h_name = id2entity[h_idx]
                r_name = id2relation[r_idx]
                norm_rel = denormalize_relation(r_name)

                candidates = [
                    {"entity_id": id2entity[idx], "score": float(sc)}
                    for idx, sc in zip(
                        top_indices_cpu[i], top_scores_cpu[i], strict=True
                    )
                ]
                correct_ts = [id2entity[t] for t in sorted(answers[(h_idx, r_idx)])]

                out_obj = {
                    "h": h_name,
                    "r": norm_rel,
                    "kgc_candidates": candidates,
                    "correct_ts": correct_ts,
                }
                writer.write(out_obj)

    writer.close()
    logging.info(f"Predictions saved to {args.save_path}")


def main() -> None:
    """Main entry point."""
    args = construct_args()
    run_prediction(args)


if __name__ == "__main__":
    main()
