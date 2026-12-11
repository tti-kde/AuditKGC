"""Coverage, Wrong rate and citation polarity from Stage-2 ``results.jsonl`` files.

Reproduces the Table 1 quantities for a single run without going through
``count_patterns``: a candidate is *covered* when the LLM output line for it
carries at least one pattern citation. The polarity split ((+) only,
(-) only) and the number of output lines per query were used to check whether
the prompt's "always output at least one candidate" rule drives coverage.

Usage:
    uv run python -m analysis.coverage_wrong_rate \
        --entities outputs/wn18rr/entities.jsonl \
        prompts/wn18rr/reranking/Qwen/Qwen3.6-35B-A3B-FP8/rule_gemini-2.5-pro_s10_n50_seed42/top100/valid/results.jsonl \
        prompts/wn18rr/reranking/Qwen/Qwen3.6-35B-A3B-FP8/rule_gemini-2.5-pro_s10_n50_seed42_shuffledraw/top100/valid/results.jsonl
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path

from src.core.repository import EntityRepository
from src.core.utils import stream_jsonl

PATTERN_RE = re.compile(r"Pattern [\d./x]+[a-zA-Z]* \(([+-])\)")
LIST_MARKER_RE = re.compile(r"^[-*•\d.]+\s+")
LINE_SEPARATOR = " | "
INSUFFICIENT_RE = re.compile(
    r"insufficient|no positive pattern|lack.{0,20}support", re.IGNORECASE
)


@dataclass
class RunStats:
    """Counts accumulated over one results file."""

    queries: int = 0
    output_lines: int = 0
    single_output_queries: int = 0
    insufficient_queries: int = 0
    positives: int = 0
    covered_any: int = 0
    covered_positive: int = 0
    covered_negative_only: int = 0
    negatives: int = 0
    wrong_any: int = 0
    wrong_positive: int = 0
    polarity: dict[str, set[str]] = field(default_factory=dict, repr=False)


def cited_polarities(
    response: str, name_to_id: dict[str, str]
) -> tuple[dict[str, set[str]], int]:
    """Map each cited candidate id to the set of citation polarities on its line."""
    polarity: dict[str, set[str]] = {}
    n_lines = 0
    for raw in response.split("\n"):
        line = LIST_MARKER_RE.sub("", raw.strip())
        if LINE_SEPARATOR not in line:
            continue
        n_lines += 1
        name, _, rest = line.partition(LINE_SEPARATOR)
        entity_id = name_to_id.get(name.strip())
        if entity_id is not None:
            polarity[entity_id] = set(PATTERN_RE.findall(rest))
    return polarity, n_lines


def accumulate(
    stats: RunStats, record: dict[str, object], repo: EntityRepository
) -> None:
    """Update ``stats`` with one Stage-2 record."""
    meta = record["metadata"]
    assert isinstance(meta, dict)
    candidates: list[str] = meta["candidates"]
    correct = set(meta["correct_ts"])
    response = str(record.get("llm_response", ""))
    name_to_id = {repo.get(e).name: e for e in candidates if repo.has_entity(e)}
    polarity, n_lines = cited_polarities(response, name_to_id)
    stats.queries += 1
    stats.output_lines += n_lines
    stats.single_output_queries += n_lines == 1
    stats.insufficient_queries += bool(INSUFFICIENT_RE.search(response))
    for entity_id in candidates:
        cited = polarity.get(entity_id)
        has_positive = bool(cited and "+" in cited)
        if entity_id in correct:
            stats.positives += 1
            stats.covered_any += bool(cited)
            stats.covered_positive += has_positive
            stats.covered_negative_only += bool(cited) and not has_positive
        else:
            stats.negatives += 1
            stats.wrong_any += bool(cited)
            stats.wrong_positive += has_positive


def summarise(path: Path, repo: EntityRepository) -> RunStats:
    """Compute the statistics for one results file."""
    stats = RunStats()
    for record in stream_jsonl(path):
        accumulate(stats, record, repo)
    return stats


def print_stats(path: Path, s: RunStats) -> None:
    """Print one block per results file."""
    print(f"{path}")
    print(
        f"  queries={s.queries} outputs/query={s.output_lines / s.queries:.2f} "
        f"single-output queries={s.single_output_queries} insufficient-type text in {s.insufficient_queries} queries"
    )
    print(
        f"  correct answers {s.positives}: coverage(any citation)={s.covered_any}/{s.positives}={s.covered_any / s.positives:.1%}  "
        f"(+) cited={s.covered_positive / s.positives:.1%}  (-) only={s.covered_negative_only / s.positives:.1%}"
    )
    print(
        f"  incorrect {s.negatives}: Wrong(any citation)={s.wrong_any}/{s.negatives}={s.wrong_any / s.negatives:.1%}  "
        f"(+) cited={s.wrong_positive / s.negatives:.1%}"
    )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--entities", type=Path, required=True, help="outputs/<dataset>/entities.jsonl"
    )
    parser.add_argument(
        "results", type=Path, nargs="+", help="Stage-2 results.jsonl files"
    )
    return parser.parse_args()


def main() -> None:
    """Report every results file."""
    args = parse_args()
    repo = EntityRepository(args.entities)
    for path in args.results:
        print_stats(path, summarise(path, repo))


if __name__ == "__main__":
    main()
