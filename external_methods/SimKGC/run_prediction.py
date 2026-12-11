"""
This wrapper runs SimKGC inference.
"""

import argparse
import logging
import sys
from collections import defaultdict
from pathlib import Path

import torch
import tqdm

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.append(str(SCRIPT_DIR.parent))

from prediction_utils import QueryPredictionWriter, sample_by_relation  # noqa: E402

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def setup_path() -> None:
    """Add current directory to sys.path to allow importing SimKGC modules."""
    sys.path.append(str(Path.cwd()))


def setup_simkgc_imports() -> tuple:
    """
    Import SimKGC modules with special handling for config.py.
    """
    # Save original argv
    original_argv = sys.argv.copy()

    # Pre-parse to get data paths (ignore unknown arguments from our wrapper)
    temp_parser = argparse.ArgumentParser(add_help=False)
    temp_parser.add_argument("--task", type=str)
    temp_parser.add_argument("--data-dir", type=str)
    temp_args, _ = temp_parser.parse_known_args(original_argv[1:])

    # Validate we got the required paths
    if not temp_args.task or not temp_args.data_dir:
        logging.error("--task and --data-dir are required arguments")
        sys.exit(1)

    # Build paths that SimKGC expects
    data_dir = Path(temp_args.data_dir)
    train_path = str(data_dir / "train.txt.json")
    valid_path = str(data_dir / "valid.txt.json")

    # Verify these paths exist (required for SimKGC's initialization)
    if not Path(train_path).exists():
        logging.error(
            f"Training data not found: {train_path}\n"
            f"Preprocess data first with: bash scripts/preprocess.sh {temp_args.task}"
        )
        sys.exit(1)

    if not Path(valid_path).exists():
        logging.error(
            f"Validation data not found: {valid_path}\n"
            f"Preprocess data first with: bash scripts/preprocess.sh {temp_args.task}"
        )
        sys.exit(1)

    # Replace sys.argv with valid arguments for SimKGC's import-time parsing
    sys.argv = [
        "run_prediction.py",
        "--task",
        temp_args.task,
        "--train-path",
        train_path,
        "--valid-path",
        valid_path,
        "--model-dir",
        "/tmp",
        "--is-test",
    ]

    try:
        import config  # noqa: PLC0415
        from dict_hub import get_entity_dict, get_link_graph  # noqa: PLC0415
        from doc import load_data  # noqa: PLC0415
        from predict import BertPredictor  # noqa: PLC0415

        return (
            config,
            get_entity_dict,
            get_link_graph,
            load_data,
            BertPredictor,
        )
    except ImportError as e:
        logging.error(f"Failed to import SimKGC modules: {e}")
        sys.exit(1)
    finally:
        # Restore original argv so we can parse wrapper arguments
        sys.argv = original_argv


setup_path()
(
    config,
    get_entity_dict,
    get_link_graph,
    load_data,
    BertPredictor,
) = setup_simkgc_imports()


def construct_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SimKGC Prediction Wrapper")
    parser.add_argument(
        "--task",
        type=str,
        required=True,
        choices=["WN18RR"],
        help="Dataset name",
    )
    parser.add_argument(
        "--checkpoint",
        type=Path,
        required=True,
        help="Path to trained model checkpoint (.mdl file)",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        required=True,
        help="Directory containing preprocessed data (*.txt.json files)",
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
        "--neighbor-weight",
        type=float,
        default=0.05,
        help="Weight for graph reranking neighbors",
    )
    parser.add_argument(
        "--rerank-n-hop",
        type=int,
        default=5,
        help="N-hop neighbors for reranking",
    )
    parser.add_argument(
        "--batch-size", type=int, default=256, help="Batch size for prediction"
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
    return parser.parse_args()


def configure_simkgc(
    args: argparse.Namespace, train_path: Path, valid_path: Path
) -> None:
    """Inject args into SimKGC's global config module."""
    config.args.task = args.task
    config.args.eval_model_path = args.checkpoint
    config.args.train_path = str(train_path)
    config.args.valid_path = str(valid_path)
    config.args.is_test = True
    config.args.neighbor_weight = args.neighbor_weight
    config.args.rerank_n_hop = args.rerank_n_hop
    config.args.batch_size = args.batch_size


def denormalize_relation(relation: str) -> str:
    """Convert SimKGC's normalized relation name back to original format."""
    if relation.startswith("inverse "):
        return "_" + relation[8:].replace(" ", "_") + "_inv"
    return "_" + relation.replace(" ", "_")


_n_hop_cache = {}


def fast_rerank_by_graph(
    batch_score: torch.Tensor, examples: list, entity_dict
) -> None:
    """Optimized reranking with BFS graph traversal caching."""
    if config.args.neighbor_weight < 1e-6:
        return

    link_graph = get_link_graph()
    device = batch_score.device

    for idx in range(batch_score.size(0)):
        cur_ex = examples[idx]

        # Cache N-hop entity indices to avoid redundant BFS
        if cur_ex.head_id not in _n_hop_cache:
            n_hop_indices = link_graph.get_n_hop_entity_indices(
                cur_ex.head_id, entity_dict=entity_dict, n_hop=config.args.rerank_n_hop
            )
            _n_hop_cache[cur_ex.head_id] = torch.LongTensor(list(n_hop_indices))

        n_hop_indices_tensor = _n_hop_cache[cur_ex.head_id].to(device)

        if len(n_hop_indices_tensor) > 0:
            delta = torch.full(
                (len(n_hop_indices_tensor),), config.args.neighbor_weight, device=device
            )
            batch_score[idx].index_add_(0, n_hop_indices_tensor, delta)


def main() -> None:
    args = construct_args()

    # Validate paths
    if not args.checkpoint.exists():
        raise FileNotFoundError(f"Checkpoint not found: {args.checkpoint}\n")

    train_path = args.data_dir / "train.txt.json"
    valid_path = args.data_dir / "valid.txt.json"
    target_path = args.data_dir / f"{args.split}.txt.json"

    if not target_path.exists():
        raise FileNotFoundError(f"{args.split} data not found: {target_path}")

    logging.info(f"Loading SimKGC model from {args.checkpoint}")

    configure_simkgc(args, train_path, valid_path)

    logging.info(
        f"Task: {args.task}, Split: {args.split}, Top-K: {args.top_k}, Rerank N-hop: {config.args.rerank_n_hop}"
    )

    # Load model
    predictor = BertPredictor()
    predictor.load(args.checkpoint, use_data_parallel=torch.cuda.device_count() > 1)

    # Load target data (both forward and backward directions)
    examples = load_data(
        str(target_path), add_forward_triplet=True, add_backward_triplet=True
    )
    logging.info(
        f"Loaded {len(examples)} examples (forward + backward) from {args.split}"
    )

    # Group examples by (h, r) to collect ground truth tails
    hr2examples = defaultdict(list)
    hr2tails = defaultdict(set)
    for ex in examples:
        hr2examples[(ex.head_id, ex.relation)].append(ex)
        hr2tails[(ex.head_id, ex.relation)].add(ex.tail_id)

    # Create unique queries
    unique_examples = []
    for (_h, _r), group_examples in hr2examples.items():
        unique_examples.append(group_examples[0])

    if args.split == "train":
        unique_examples = sample_by_relation(
            unique_examples,
            relation_fn=lambda ex: ex.relation,
            limit=args.train_sample_limit,
            sample_seed=args.sample_seed,
        )

    logging.info(f"Unique (h, r) queries: {len(unique_examples)}")

    # Get entity dictionary and triplet dictionary (for filtering)
    entity_dict = get_entity_dict()
    logging.info(f"Entity dictionary size: {len(entity_dict)}")

    # Encode all entities once
    logging.info("Encoding all entities...")
    entity_tensor = predictor.predict_by_entities(entity_dict.entity_exs)

    # Encode all (h, r) pairs
    logging.info("Encoding all (head, relation) pairs...")
    hr_tensor, _ = predictor.predict_by_examples(unique_examples)

    entity_cnt = entity_tensor.size(0)
    k = entity_cnt if args.top_k is None else min(args.top_k, entity_cnt)
    logging.info(f"Computing rankings with k={k}")

    # Pre-extract all entity IDs once to avoid slow method calls inside the inner loop
    logging.info("Pre-extracting all entity IDs for fast JSON building...")
    all_entity_ids = [
        entity_dict.get_entity_by_idx(i).entity_id for i in range(len(entity_dict))
    ]

    writer = QueryPredictionWriter(save_path=args.save_path)

    for start in tqdm.tqdm(
        range(0, len(unique_examples), args.batch_size), desc="Inference"
    ):
        end = min(start + args.batch_size, len(unique_examples))
        batch_hr = hr_tensor[start:end]  # (B, D)

        # Compute cosine similarity between (h,r) and all entities
        batch_score = torch.mm(batch_hr, entity_tensor.t())  # (B, entity_cnt)
        batch_examples = unique_examples[start:end]

        # re-ranking based on graph structure with cache
        fast_rerank_by_graph(batch_score, batch_examples, entity_dict=entity_dict)

        top_scores, top_indices = torch.topk(batch_score, k=k, dim=1)
        top_scores = top_scores.cpu().tolist()
        top_indices = top_indices.cpu().tolist()

        for i, ex in enumerate(batch_examples):
            norm_rel = denormalize_relation(ex.relation)
            candidates = [
                {"entity_id": all_entity_ids[idx], "score": sc}
                for idx, sc in zip(top_indices[i], top_scores[i], strict=True)
            ]
            writer.write(
                {
                    "h": ex.head_id,
                    "r": norm_rel,
                    "kgc_candidates": candidates,
                    "correct_ts": sorted(hr2tails[(ex.head_id, ex.relation)]),
                }
            )

    writer.close()

    logging.info(f"Predictions saved to {args.save_path}")


if __name__ == "__main__":
    main()
