"""Report the size of induced schemas: |S_r| per relation, with field breakdowns.

Reports the ``|S_r|`` statistic quoted in §3.2 of the paper (mean and range of
patterns per relation), together with the distribution over evidence types,
condition types and confidence levels.

Usage:
    uv run python -m analysis.schema_size_stats \
        --rules-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules \
        --label wn18rr
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

# "### Pattern 2.1: Genus-Differentia Definition" -> section index 2, pattern index 1
PATTERN_RE = re.compile(r"^###\s+Pattern\s+(\d+)\.(\d+)\s*:", re.MULTILINE)
# "## 2. Textual Patterns" -> section index 2, title "Textual Patterns"
SECTION_RE = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$", re.MULTILINE)
# Some induced files wrap the bracketed value in backticks, e.g. **Confidence:** `[High]`.
FIELD_RE = re.compile(
    r"^\*\*(?P<name>[A-Za-z ]+):\*\*\s*`?\[(?P<value>[^\]]+)\]", re.MULTILINE
)

EVIDENCE_TYPE_BY_SECTION_TITLE: dict[str, str] = {
    "Textual Patterns": "T",
    "Structural Patterns": "S",
    "General Knowledge Patterns": "G",
}


@dataclass
class RelationSchema:
    """One relation's induced schema, as parsed from its markdown file."""

    relation: str
    n_patterns: int
    evidence_types: Counter[str] = field(default_factory=Counter)
    condition_types: Counter[str] = field(default_factory=Counter)
    confidences: Counter[str] = field(default_factory=Counter)
    polarities: Counter[str] = field(default_factory=Counter)


def parse_schema(path: Path) -> RelationSchema:
    """Parse one relation schema markdown file into per-pattern field counts."""
    text = path.read_text(encoding="utf-8")

    section_titles: dict[str, str] = {
        m.group(1): m.group(2) for m in SECTION_RE.finditer(text)
    }

    starts: list[tuple[int, str]] = [
        (m.start(), m.group(1)) for m in PATTERN_RE.finditer(text)
    ]
    schema = RelationSchema(relation=path.stem, n_patterns=len(starts))

    for i, (start, section_idx) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        block = text[start:end]

        title = section_titles.get(section_idx, "")
        schema.evidence_types[EVIDENCE_TYPE_BY_SECTION_TITLE.get(title, "?")] += 1

        for m in FIELD_RE.finditer(block):
            name = m.group("name").strip()
            # Values look like "High" or "High] — explanation"; keep the bracketed token.
            value = m.group("value").split("]")[0].strip()
            if name == "Verification Type":
                schema.condition_types[value] += 1
            elif name == "Confidence":
                schema.confidences[value] += 1
            elif name == "Signal":
                schema.polarities[value] += 1

    return schema


def summarize(label: str, schemas: list[RelationSchema]) -> dict[str, object]:
    """Aggregate per-relation schemas into the statistics reported in the paper."""
    sizes = [s.n_patterns for s in schemas]
    evidence: Counter[str] = Counter()
    condition: Counter[str] = Counter()
    confidence: Counter[str] = Counter()
    polarity: Counter[str] = Counter()
    for s in schemas:
        evidence.update(s.evidence_types)
        condition.update(s.condition_types)
        confidence.update(s.confidences)
        polarity.update(s.polarities)

    return {
        "dataset": label,
        "n_relations": len(schemas),
        "n_patterns_total": sum(sizes),
        "mean": round(statistics.mean(sizes), 1),
        "median": statistics.median(sizes),
        "min": min(sizes),
        "max": max(sizes),
        "evidence_types": dict(evidence),
        "condition_types": dict(condition),
        "confidences": dict(confidence),
        "polarities": dict(polarity),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rules-dir", type=Path, required=True, help="inference_rules directory"
    )
    parser.add_argument(
        "--label", type=str, required=True, help="dataset label for the report"
    )
    parser.add_argument(
        "--per-relation", action="store_true", help="also print each relation's size"
    )
    args = parser.parse_args()

    paths = sorted(args.rules_dir.glob("*.md"))
    if not paths:
        raise FileNotFoundError(
            f"No schema markdown files in: {args.rules_dir}\n"
            f"Generate them first with:\n"
            f"  ./scripts/rule_gen.sh {args.label} <train_preds_dir> gemini-2.5-pro <N> <n>"
        )

    schemas = [parse_schema(p) for p in paths]
    if args.per_relation:
        for s in sorted(schemas, key=lambda x: x.n_patterns):
            print(f"  {s.n_patterns:3d}  {s.relation}")
    print(json.dumps(summarize(args.label, schemas), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
