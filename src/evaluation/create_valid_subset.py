#!/usr/bin/env python3
"""
Create a stratified validation subset for fast hyperparameter sweeps.

For each relation file in preds_dir, sample up to --max-per-relation queries.
This lets hyperparameter sensitivity experiments run on a small, representative
slice of the validation set instead of the full split.

Usage:
    uv run python -m src.evaluation.create_valid_subset \
        --preds-dir outputs/simkgc_baseline/wn18rr/valid \
        --output-dir outputs/simkgc_baseline/wn18rr/valid_hparam \
        --max-per-relation 50 \
        --seed 42
"""

import argparse
import json
import random
from pathlib import Path


def create_subset(
    preds_dir: Path,
    output_dir: Path,
    max_per_relation: int,
    seed: int,
) -> None:
    """Sample up to max_per_relation queries per relation file."""
    pred_files = sorted(preds_dir.glob("*.jsonl"))
    if not pred_files:
        raise FileNotFoundError(f"No .jsonl files found in {preds_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)

    total_in = 0
    total_out = 0
    for pred_file in pred_files:
        lines = pred_file.read_text(encoding="utf-8").splitlines()
        lines = [ln for ln in lines if ln.strip()]
        total_in += len(lines)

        if len(lines) > max_per_relation:
            lines = rng.sample(lines, max_per_relation)

        out_file = output_dir / pred_file.name
        out_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        total_out += len(lines)
        print(f"  {pred_file.stem}: {len(lines)} queries")

    print(
        f"\nTotal: {total_in} → {total_out} queries across {len(pred_files)} relations"
    )
    print(f"Subset written to: {output_dir}")

    # Write a metadata file for reference
    meta = {
        "source": str(preds_dir),
        "max_per_relation": max_per_relation,
        "seed": seed,
        "n_relations": len(pred_files),
        "n_queries_total": total_out,
    }
    (output_dir / "_subset_meta.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a stratified validation subset for hyperparameter sweeps."
    )
    parser.add_argument(
        "--preds-dir",
        type=Path,
        required=True,
        help="Directory of per-relation prediction JSONL files (e.g. .../valid/)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Output directory for the subset",
    )
    parser.add_argument(
        "--max-per-relation",
        type=int,
        default=50,
        help="Maximum number of queries to keep per relation (default: 50)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible sampling (default: 42)",
    )
    args = parser.parse_args()

    if not args.preds_dir.exists():
        raise FileNotFoundError(f"Predictions directory not found: {args.preds_dir}")

    create_subset(
        preds_dir=args.preds_dir,
        output_dir=args.output_dir,
        max_per_relation=args.max_per_relation,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()
