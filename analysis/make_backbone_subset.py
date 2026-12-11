"""Restrict a backbone's predictions to the queries of an existing subset.

Used to run a second backbone (Knowformer) on exactly the per-relation-balanced
WN18RR validation subset that the SimKGC experiments use, so that the two
backbones are compared on identical ``(h, r)`` queries. Files are matched by
relation name and queries by head id; every line is streamed.

Usage:
    uv run python -m analysis.make_backbone_subset \
        --source outputs/knowformer_baseline/wn18rr/valid \
        --reference outputs/simkgc_subset/wn18rr/valid \
        --output outputs/knowformer_subset/wn18rr/valid_kf
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def reference_heads(path: Path) -> set[str]:
    """Collect the head ids of one reference relation file."""
    with path.open() as f:
        return {json.loads(line)["h"] for line in f}


def filter_file(source: Path, heads: set[str], destination: Path) -> int:
    """Copy the lines of ``source`` whose head is in ``heads``; return the count."""
    kept = 0
    with source.open() as f_in, destination.open("w") as f_out:
        for line in f_in:
            if json.loads(line)["h"] in heads:
                f_out.write(line)
                kept += 1
    return kept


def build_subset(
    source_dir: Path, reference_dir: Path, output_dir: Path
) -> tuple[int, int]:
    """Write the subset and return (reference queries, written queries)."""
    reference_files = sorted(reference_dir.glob("*.jsonl"))
    if not reference_files:
        raise FileNotFoundError(f"No reference prediction files in {reference_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    n_reference = n_written = 0
    for ref_file in reference_files:
        source_file = source_dir / ref_file.name
        if not source_file.exists():
            raise FileNotFoundError(
                f"Source predictions missing for relation {ref_file.stem}: {source_file}\n"
                "Run the backbone's run_prediction.py on this split first."
            )
        heads = reference_heads(ref_file)
        kept = filter_file(source_file, heads, output_dir / ref_file.name)
        if kept != len(heads):
            print(
                f"WARNING {ref_file.name}: {kept}/{len(heads)} reference queries found in source"
            )
        n_reference += len(heads)
        n_written += kept
    return n_reference, n_written


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help="full predictions of the new backbone",
    )
    parser.add_argument(
        "--reference",
        type=Path,
        required=True,
        help="subset predictions defining the queries",
    )
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    """Build the subset and report the counts."""
    args = parse_args()
    n_reference, n_written = build_subset(args.source, args.reference, args.output)
    print(f"reference queries {n_reference}, written {n_written} -> {args.output}")


if __name__ == "__main__":
    main()
