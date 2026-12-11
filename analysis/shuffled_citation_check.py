"""Citation precision and verified coverage under a correct or mismatched schema.

Two measurements on one Stage-2 ``results.jsonl`` of the WN18RR validation
subset, both restricted to relations that have programmatic verifiers:

* **citation precision**: share of checkable (+) citations whose condition
  holds, adjudicated with the verifier of the schema the model was actually
  shown (the donor relation when ``--shift`` is non-zero), one verdict per
  (candidate, pattern) pair per query;
* **verified coverage**: share of correct answers that received a (+)
  citation, a checkable citation, and a citation the verifier confirms. The
  query set is fixed by the *query* relation so both conditions are compared
  on the same correct answers.

Usage:
    # correct schema
    uv run python -m analysis.shuffled_citation_check \
        --results prompts/wn18rr/reranking/Qwen/Qwen3.6-35B-A3B-FP8/rule_gemini-2.5-pro_s10_n50_seed42/top100/valid/results.jsonl \
        --rules-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules \
        --data-dir data/wn18rr --dataset wn18rr --shift 0
    # mismatched schema, setting (b)
    uv run python -m analysis.shuffled_citation_check \
        --results prompts/wn18rr/reranking/Qwen/Qwen3.6-35B-A3B-FP8/rule_gemini-2.5-pro_s10_n50_seed42_shuffledraw/top100/valid/results.jsonl \
        --rules-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules \
        --data-dir data/wn18rr --dataset wn18rr --shift 2
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from analysis.citation_utils import (
    VerificationContext,
    candidate_names,
    line_candidate,
    load_context,
    output_lines,
    positive_citations,
)
from analysis.make_shuffled_schema import donor_mapping
from src.core.utils import stream_jsonl


@dataclass
class PrecisionStats:
    """Checkable citations and confirmed conditions, overall and per schema."""

    adjudicated: int = 0
    confirmed: int = 0
    abstained: int = 0
    per_schema: dict[str, list[int]] = field(
        default_factory=lambda: defaultdict(lambda: [0, 0])
    )


@dataclass
class CoverageStats:
    """Correct answers by citation status on the fixed query set."""

    correct: int = 0
    covered: int = 0
    checkable: int = 0
    verified: int = 0


def schema_shown(rules_dir: Path, shift: int) -> dict[str, str]:
    """Map each query relation to the relation whose schema it was shown."""
    relations = [p.stem for p in rules_dir.glob("*.md")]
    if shift == 0:
        return {r: r for r in relations}
    return donor_mapping(relations, shift)


def update_precision(
    stats: PrecisionStats,
    ctx: VerificationContext,
    schema: str,
    head: str,
    lines: list[str],
    name_to_id: dict[str, str],
) -> None:
    """Adjudicate every checkable (+) citation of one query."""
    seen: set[tuple[str, str]] = set()
    for line in lines:
        tail = line_candidate(line, name_to_id) or line_candidate(line, ctx.name_to_id)
        if tail is None:
            continue
        for pattern_id in positive_citations(line):
            if (tail, pattern_id) in seen:
                continue
            seen.add((tail, pattern_id))
            verdict = ctx.verdict(schema, pattern_id, head, tail)
            if verdict is None:
                stats.abstained += pattern_id in ctx.deterministic.get(schema, {})
                continue
            stats.adjudicated += 1
            stats.confirmed += verdict
            stats.per_schema[schema][0] += 1
            stats.per_schema[schema][1] += verdict


def update_coverage(
    stats: CoverageStats,
    ctx: VerificationContext,
    schema: str,
    head: str,
    correct: set[str],
    lines: list[str],
    name_to_id: dict[str, str],
) -> None:
    """Classify every correct answer of one query by its citation status."""
    status: dict[str, list[bool]] = {}
    for line in lines:
        tail = line_candidate(line, name_to_id)
        if tail is None:
            continue
        flags = status.setdefault(tail, [False, False, False])
        for pattern_id in positive_citations(line):
            flags[0] = True
            verdict = ctx.verdict(schema, pattern_id, head, tail)
            if verdict is None:
                continue
            flags[1] = True
            flags[2] = flags[2] or verdict
    for tail in correct:
        stats.correct += 1
        found = status.get(tail)
        if found:
            stats.covered += found[0]
            stats.checkable += found[1]
            stats.verified += found[2]


def run(
    results: Path, ctx: VerificationContext, shown: dict[str, str]
) -> tuple[PrecisionStats, CoverageStats]:
    """Accumulate both statistics over one results file."""
    precision = PrecisionStats()
    coverage = CoverageStats()
    for record in stream_jsonl(results):
        meta = record["metadata"]
        relation: str = meta["relation"]
        schema = shown[relation]
        head: str = meta["head"]
        lines = output_lines(str(record.get("llm_response", "")))
        name_to_id = candidate_names(ctx, meta["candidates"])
        if ctx.has_verifiers(schema):
            update_precision(precision, ctx, schema, head, lines, name_to_id)
        if relation in ctx.target_relations:
            update_coverage(
                coverage, ctx, schema, head, set(meta["correct_ts"]), lines, name_to_id
            )
    return precision, coverage


def print_report(
    results: Path, precision: PrecisionStats, coverage: CoverageStats
) -> None:
    """Print both statistics."""
    print(results)
    if precision.adjudicated:
        print(
            f"  citation precision: {precision.confirmed}/{precision.adjudicated} = "
            f"{precision.confirmed / precision.adjudicated:.1%} (verifier abstained on {precision.abstained})"
        )
        for schema, (n, ok) in sorted(precision.per_schema.items()):
            print(f"    schema {schema:32s} n={n:4d} precision={ok / n:.1%}")
    c = coverage
    print(
        f"  correct answers on target relations={c.correct}  covered(+)={c.covered / c.correct:.1%}  "
        f"with checkable citation={c.checkable / c.correct:.1%}  verified coverage={c.verified / c.correct:.1%}  "
        f"(verified/checkable={c.verified / c.checkable:.1%})"
    )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument(
        "--rules-dir",
        type=Path,
        required=True,
        help="the ORIGINAL (correct) schema directory",
    )
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--dataset", default="wn18rr")
    parser.add_argument(
        "--shift",
        type=int,
        default=0,
        help="cyclic shift used to build the shuffled schemas (0 = correct schema)",
    )
    return parser.parse_args()


def main() -> None:
    """Run both measurements on one results file."""
    args = parse_args()
    ctx = load_context(args.dataset, args.rules_dir, args.data_dir)
    shown = schema_shown(args.rules_dir, args.shift)
    precision, coverage = run(args.results, ctx, shown)
    print_report(args.results, precision, coverage)


if __name__ == "__main__":
    main()
