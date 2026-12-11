#!/usr/bin/env python3
"""Compute the ratio of positive triples in LLM prompt that have at least one pattern."""

import argparse
import json
import logging
import math
from collections import defaultdict
from pathlib import Path
from typing import Protocol, cast

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


class Args(Protocol):
    input: Path


def mean(values: list[int]) -> float:
    if not values:
        return float("nan")
    return sum(values) / len(values)


def parse_args() -> Args:
    parser = argparse.ArgumentParser(
        description="Compute pattern coverage ratio on positive triples from count_patterns output."
    )
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        required=True,
        help="JSONL file produced by count_patterns.py.",
    )
    return cast(Args, parser.parse_args())


def main() -> None:
    args = parse_args()

    if not args.input.exists():
        raise FileNotFoundError(
            f"Input file not found: {args.input}\n"
            "Generate it first with:\n"
            "  uv run python -m analysis.count_patterns --input <results.jsonl> "
            "--entities <entities.jsonl> --output <output.jsonl>"
        )

    explained_ranks: list[int] = []
    unexplained_ranks: list[int] = []
    t_ranks: list[int] = []
    s_ranks: list[int] = []
    k_ranks: list[int] = []
    by_rel: defaultdict[str, dict[str, list[int]]] = defaultdict(
        lambda: {"explained": [], "unexplained": [], "t": [], "s": [], "k": []}
    )

    logger.info(f"Processing {args.input} ...")
    with args.input.open() as f:
        for line in f:
            d = json.loads(line)
            if not d.get("is_positive", False) or d.get("kgc_rank", -1) < 0:
                continue

            rel: str = d["relation"]
            kgc_rank: int = d["kgc_rank"]
            patterns: list[str] = d.get("patterns", [])

            if patterns:
                explained_ranks.append(kgc_rank)
                by_rel[rel]["explained"].append(kgc_rank)

                has_t = any("Pattern 2" in p for p in patterns)
                has_s = any("Pattern 3" in p for p in patterns)
                has_k = any("Pattern 4" in p for p in patterns)

                if has_t:
                    t_ranks.append(kgc_rank)
                    by_rel[rel]["t"].append(kgc_rank)
                if has_s:
                    s_ranks.append(kgc_rank)
                    by_rel[rel]["s"].append(kgc_rank)
                if has_k:
                    k_ranks.append(kgc_rank)
                    by_rel[rel]["k"].append(kgc_rank)
            else:
                unexplained_ranks.append(kgc_rank)
                by_rel[rel]["unexplained"].append(kgc_rank)

    in_prompt = len(explained_ranks) + len(unexplained_ranks)
    ratio = len(explained_ranks) / in_prompt if in_prompt else 0.0
    print(f"Positive triples in prompt : {in_prompt}")
    print(f"  with >= 1 pattern        : {len(explained_ranks)}")
    print(f"  ratio                    : {ratio:.4f} ({ratio * 100:.2f}%)")
    mean_explained = mean(explained_ranks)
    mean_unexplained = mean(unexplained_ranks)
    print(
        f"  kgc_rank mean (explained)    : {mean_explained:.1f}"
        if not math.isnan(mean_explained)
        else "  kgc_rank mean (explained)    : —"
    )
    print(
        f"  kgc_rank mean (unexplained)  : {mean_unexplained:.1f}"
        if not math.isnan(mean_unexplained)
        else "  kgc_rank mean (unexplained)  : —"
    )
    print(
        f"    - [T] Textual (2.x)    : count={len(t_ranks):4d}, mean={mean(t_ranks):.1f}"
    )
    print(
        f"    - [S] Structural (3.x) : count={len(s_ranks):4d}, mean={mean(s_ranks):.1f}"
    )
    print(
        f"    - [K] Knowledge (4.x)  : count={len(k_ranks):4d}, mean={mean(k_ranks):.1f}"
    )

    print("\n" + "=" * 80)
    print("Per-Relation Analysis")
    print(
        f"{'Relation':<32} | {'Total':>5} | {'Expl%':>6} | {'T':>5} | {'S':>5} | {'K':>5} | {'Mean(Expl)':>10} | {'Mean(Unexpl)':>12}"
    )
    print("-" * 80)
    for rel in sorted(by_rel.keys()):
        st = by_rel[rel]
        n_explained = len(st["explained"])
        n_unexplained = len(st["unexplained"])
        tot = n_explained + n_unexplained
        ratio_rel = (n_explained / tot * 100) if tot else 0.0
        n_t = len(st["t"])
        n_s = len(st["s"])
        n_k = len(st["k"])
        mean_explained_rel = mean(st["explained"])
        mean_unexplained_rel = mean(st["unexplained"])

        print(
            f"{rel:<32} | {tot:5d} | {ratio_rel:5.1f}% | {n_t:5d} | {n_s:5d} | {n_k:5d} | {mean_explained_rel:10.1f} | {mean_unexplained_rel:12.1f}"
        )


if __name__ == "__main__":
    main()
