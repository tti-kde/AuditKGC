"""Paired bootstrap over queries from two per-query metric caches.

Both caches come from ``perquery_metrics`` and must cover the same queries.
Queries are resampled with replacement ``n_boot`` times; for each resample the
MRR and Hits@1 of both systems are recomputed over the same queries and the
difference ``treatment - baseline`` is recorded. The 95% interval is the
2.5th-97.5th percentile of those differences. Optionally a query-clustered
bootstrap of explanation coverage (Table 1 definition, same as
``analysis.analyze_pattern_coverage``) is computed from a ``count_patterns``
output file.

Usage:
    uv run python -m analysis.paired_bootstrap \
        --baseline analysis/outputs/perquery/pq_wn18rr_backbone.json \
        --treatment analysis/outputs/perquery/pq_wn18rr_auditkgc.json \
        --coverage-file analysis/outputs/wn18rr_llm_results.jsonl
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

from src.core.utils import stream_jsonl

FloatArray = NDArray[np.float64]

DEFAULT_N_BOOT = 10_000
DEFAULT_SEED = 42
CI_PERCENTILES = (2.5, 97.5)

COL_RR = 0
COL_HITS1 = 1
COL_TARGETS = 2


@dataclass(frozen=True)
class Interval:
    """A point estimate with its bootstrap 95% interval."""

    point: float
    low: float
    high: float

    def fmt(self, digits: int = 3, signed: bool = False) -> str:
        """Format as ``point [low, high]``."""
        spec = f"{'+' if signed else ''}.{digits}f"
        return f"{self.point:{spec}} [{self.low:{spec}}, {self.high:{spec}}]"


@dataclass(frozen=True)
class PairedResult:
    """Bootstrap summary for one metric of a paired comparison."""

    baseline: Interval
    treatment: Interval
    delta: Interval
    p_delta_le_zero: float


def load_cache(path: Path) -> dict[str, list[float]]:
    """Load a per-query cache written by ``perquery_metrics``."""
    if not path.exists():
        raise FileNotFoundError(
            f"Per-query cache not found: {path}\n"
            "Build it first with:\n"
            "  uv run python -m analysis.perquery_metrics "
            "--data-dir data/<ds> --preds-dir <preds dir> --output <path>"
        )
    cache: dict[str, list[float]] = json.loads(path.read_text())
    return cache


def align(
    a: dict[str, list[float]], b: dict[str, list[float]]
) -> tuple[FloatArray, FloatArray]:
    """Return both caches as arrays over the same sorted query keys."""
    keys = sorted(set(a) & set(b))
    if not (len(keys) == len(a) == len(b)):
        raise ValueError(
            f"Caches cover different queries: {len(a)} vs {len(b)} entries, {len(keys)} shared.\n"
            "Both caches must be built from prediction directories over the same (h, r) set."
        )
    return np.array([a[k] for k in keys]), np.array([b[k] for k in keys])


def _interval(point: float, samples: FloatArray) -> Interval:
    low, high = np.percentile(samples, CI_PERCENTILES)
    return Interval(point, float(low), float(high))


def paired_bootstrap(
    base: FloatArray,
    treat: FloatArray,
    column: int,
    n_boot: int,
    rng: np.random.Generator,
) -> PairedResult:
    """Paired bootstrap of ``sum(column) / sum(targets)`` for two aligned caches."""
    n_targets = base[:, COL_TARGETS].sum()
    point_base = float(base[:, column].sum() / n_targets)
    point_treat = float(treat[:, column].sum() / n_targets)
    idx = rng.integers(0, len(base), size=(n_boot, len(base)))
    counts = base[:, COL_TARGETS][idx].sum(axis=1)
    samples_base = base[:, column][idx].sum(axis=1) / counts
    samples_treat = treat[:, column][idx].sum(axis=1) / counts
    deltas = samples_treat - samples_base
    return PairedResult(
        baseline=_interval(point_base, samples_base),
        treatment=_interval(point_treat, samples_treat),
        delta=_interval(point_treat - point_base, deltas),
        p_delta_le_zero=float(np.mean(deltas <= 0)),
    )


def coverage_bootstrap(
    path: Path, n_boot: int, rng: np.random.Generator
) -> tuple[Interval, int, int, int]:
    """Query-clustered bootstrap of coverage from a ``count_patterns`` output file.

    A candidate counts as a positive in the prompt when ``is_positive`` is true
    and ``kgc_rank >= 0``; it is explained when ``patterns`` is non-empty.
    Returns the interval plus (explained, total, n_queries).
    """
    per_query: dict[tuple[str, str], list[int]] = defaultdict(list)
    for row in stream_jsonl(path):
        if not row.get("is_positive", False) or row.get("kgc_rank", -1) < 0:
            continue
        per_query[(row["head"], row["relation"])].append(int(bool(row.get("patterns"))))
    explained = np.array([sum(v) for v in per_query.values()], dtype=np.float64)
    totals = np.array([len(v) for v in per_query.values()], dtype=np.float64)
    idx = rng.integers(0, len(totals), size=(n_boot, len(totals)))
    samples = explained[idx].sum(axis=1) / totals[idx].sum(axis=1)
    point = float(explained.sum() / totals.sum())
    return (
        _interval(point, samples),
        int(explained.sum()),
        int(totals.sum()),
        len(totals),
    )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--baseline",
        type=Path,
        required=True,
        help="per-query cache of the reference system",
    )
    parser.add_argument(
        "--treatment",
        type=Path,
        required=True,
        help="per-query cache of the compared system",
    )
    parser.add_argument(
        "--coverage-file",
        type=Path,
        default=None,
        help="count_patterns output for a coverage interval",
    )
    parser.add_argument("--n-boot", type=int, default=DEFAULT_N_BOOT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    return parser.parse_args()


def main() -> None:
    """Run the paired bootstrap and print the intervals."""
    args = parse_args()
    rng = np.random.default_rng(args.seed)
    base, treat = align(load_cache(args.baseline), load_cache(args.treatment))
    print(
        f"queries={len(base)} targets={int(base[:, COL_TARGETS].sum())} n_boot={args.n_boot} seed={args.seed}"
    )
    for name, column in (("MRR", COL_RR), ("Hits@1", COL_HITS1)):
        res = paired_bootstrap(base, treat, column, args.n_boot, rng)
        print(
            f"  {name:6s} baseline {res.baseline.fmt()}  treatment {res.treatment.fmt()}  "
            f"paired delta {res.delta.fmt(signed=True)}  P(delta<=0)={res.p_delta_le_zero:.4f}"
        )
    if args.coverage_file is not None:
        interval, explained, total, n_queries = coverage_bootstrap(
            args.coverage_file, args.n_boot, rng
        )
        print(
            f"  Coverage {explained}/{total} = {interval.point:.1%}  "
            f"95% CI [{interval.low:.1%}, {interval.high:.1%}]  (queries with positives={n_queries})"
        )


if __name__ == "__main__":
    main()
