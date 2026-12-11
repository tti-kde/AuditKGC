#!/usr/bin/env python3
"""Compare kgc_rank and training-graph degree between explained and unexplained positive triples."""

import json
import math
import statistics
from pathlib import Path
from typing import Any

_ROOT = Path(__file__).resolve().parents[1]

DATASETS: list[dict[str, Any]] = [
    {
        "name": "WN18RR",
        "results": _ROOT / "analysis/outputs/wn18rr_llm_results.jsonl",
        "entities": _ROOT / "outputs/wn18rr/entities.jsonl",
    },
    {
        "name": "UMLS",
        "results": _ROOT / "analysis/outputs/umls_llm_results.jsonl",
        "entities": _ROOT / "outputs/umls/entities.jsonl",
    },
    {
        "name": "YAGO3-10",
        "results": _ROOT / "analysis/outputs/yago3-10_llm_results.jsonl",
        "entities": _ROOT / "outputs/yago3-10/entities.jsonl",
    },
]


def summary(values: list[float]) -> dict[str, float]:
    if not values:
        return {k: float("nan") for k in ("n", "mean", "median", "p25", "p75", "p90")}
    s = sorted(values)
    n = len(s)
    return {
        "n": float(n),
        "mean": statistics.mean(s),
        "median": statistics.median(s),
        "p25": s[int(n * 0.25)],
        "p75": s[int(n * 0.75)],
        "p90": s[int(n * 0.90)],
    }


def print_comparison(
    label: str,
    e_vals: list[float],
    u_vals: list[float],
) -> None:
    e, u = summary(e_vals), summary(u_vals)
    header = f"  {label:<10} {'Explained':>12} {'Unexplained':>12} {'Diff (E-U)':>12}"
    print(header)
    for key in ("mean", "median", "p25", "p75", "p90"):
        ev, uv = e[key], u[key]
        diff = ev - uv if not (math.isnan(ev) or math.isnan(uv)) else float("nan")
        diff_str = f"{diff:+.1f}" if not math.isnan(diff) else "   nan"
        print(f"  {key:<10} {ev:>12.1f} {uv:>12.1f} {diff_str:>12}")


def analyze(cfg: dict[str, Any]) -> None:
    name: str = str(cfg["name"])
    explained_ranks: list[float] = []
    unexplained_ranks: list[float] = []

    with cfg["results"].open() as f:
        for line in f:
            d = json.loads(line)
            if not d.get("is_positive", False) or d.get("kgc_rank", -1) < 0:
                continue
            rank: int = d["kgc_rank"]
            if d.get("patterns"):
                explained_ranks.append(rank)
            else:
                unexplained_ranks.append(rank)

    total = len(explained_ranks) + len(unexplained_ranks)
    coverage = len(explained_ranks) / total * 100 if total else float("nan")

    sep = "=" * 60
    print(sep)
    print(
        f"  {name}  —  Explained: {len(explained_ranks)}  Unexplained: {len(unexplained_ranks)}"
        f"  Total: {total}  Coverage: {coverage:.1f}%"
    )
    print(sep)
    print_comparison("kgc_rank", explained_ranks, unexplained_ranks)


def main() -> None:
    for cfg in DATASETS:
        analyze(cfg)


if __name__ == "__main__":
    main()
