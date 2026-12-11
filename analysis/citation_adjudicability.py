"""Measure what share of all pattern citations the programmatic verifier adjudicates.

The citation-precision figures reported in the paper are computed only over
citations the verifier can adjudicate: positive-polarity citations of
``Deterministic`` patterns, on the 10 most frequent relations, for which a
verifier is implemented and returns a verdict. This script reports the size of
that subset as a fraction of *all* citations in the Stage-2 outputs, broken down
by condition type and by exclusion reason, and re-derives the precision so the
denominator can be checked against the reported value.

Usage:
    uv run python -m analysis.citation_adjudicability \
        --dataset wn18rr \
        --results prompts/wn18rr/reranking/.../test/results.jsonl \
        --rules-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules \
        --data-dir data/wn18rr
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from analysis.verify_deterministic_patterns import (
    CITATION_RE,
    TARGET_RELATIONS,
    VERIFIERS,
    _parse_md_flexible,
    load_full_adjacency,
)
from src.core.utils import load_entity_metadata, stream_jsonl

# Exclusion reasons, in the order the verifier applies them.
REASON_ADJUDICATED = "adjudicated"
REASON_RELATION_OUT_OF_SCOPE = "relation_not_in_top10"
REASON_UNKNOWN_PATTERN = "pattern_id_not_in_schema"
REASON_SEMANTIC = "condition_type_semantic"
REASON_NEGATIVE_POLARITY = "negative_polarity_citation"
REASON_NO_VERIFIER = "no_verifier_implemented"
REASON_VERIFIER_ABSTAINED = "verifier_returned_na"


@dataclass
class PatternMeta:
    """The schema fields of one pattern, as declared in its priority summary row."""

    condition_type: str
    signal: str


def load_pattern_meta(rules_dir: Path) -> dict[str, dict[str, PatternMeta]]:
    """Map relation -> pattern id -> declared fields, for every relation."""
    meta: dict[str, dict[str, PatternMeta]] = {}
    for md_file in sorted(rules_dir.glob("*.md")):
        rows = _parse_md_flexible(md_file)
        if not rows:
            continue
        meta[md_file.stem] = {
            row["pattern_id"]: PatternMeta(
                condition_type=row["verification_type"].lower(),
                signal=row["signal"].lower(),
            )
            for row in rows
        }
    return meta


def classify(
    dataset: str,
    results_path: Path,
    pattern_meta: dict[str, dict[str, PatternMeta]],
    id_to_name: dict[str, str],
    name_to_id: dict[str, str],
    id_to_desc: dict[str, str],
    adj: dict[str, list[tuple[str, str]]],
) -> tuple[Counter[str], Counter[str], int, int]:
    """Classify every citation by why it is or is not adjudicated.

    Returns (reason counts, condition-type counts of all citations,
    adjudicated count, adjudicated-and-correct count).
    """
    reasons: Counter[str] = Counter()
    by_condition: Counter[str] = Counter()
    n_adjudicated = 0
    n_correct = 0

    target = TARGET_RELATIONS[dataset]
    verifiers = VERIFIERS[dataset]

    for record in stream_jsonl(results_path):
        meta = record.get("metadata", {})
        head_id: str = meta.get("head", "")
        relation: str = meta.get("relation", "")
        candidates: list[str] = meta.get("candidates", [])
        rel_patterns = pattern_meta.get(relation, {})

        head_name = id_to_name.get(head_id, head_id.replace("_", " "))
        local_name_to_id: dict[str, str] = {
            id_to_name.get(eid, eid.replace("_", " ")): eid for eid in candidates
        }
        seen: set[tuple[str, str, str]] = set()

        for resp_line in record.get("llm_response", "").split("\n"):
            if " | " not in resp_line and not CITATION_RE.search(resp_line):
                continue
            cand_name = resp_line.split(" | ")[0].strip() if " | " in resp_line else ""
            tail_id = (
                local_name_to_id.get(cand_name)
                or name_to_id.get(cand_name)
                or name_to_id.get(cand_name.replace(" ", "_"))
                or ""
            )
            if not tail_id:
                continue
            tail_name = id_to_name.get(tail_id, tail_id.replace("_", " "))

            for m in CITATION_RE.finditer(resp_line):
                pid, direction = m.group(1), m.group(2)
                key = (tail_id, pid, direction)
                if key in seen:
                    continue
                seen.add(key)

                pat = rel_patterns.get(pid)
                by_condition[pat.condition_type if pat else "unknown"] += 1

                if relation not in target:
                    reasons[REASON_RELATION_OUT_OF_SCOPE] += 1
                    continue
                if pat is None:
                    reasons[REASON_UNKNOWN_PATTERN] += 1
                    continue
                if pat.condition_type != "deterministic":
                    reasons[REASON_SEMANTIC] += 1
                    continue
                if direction != "+":
                    reasons[REASON_NEGATIVE_POLARITY] += 1
                    continue
                verifier = verifiers.get((relation, pid, direction))
                if verifier is None:
                    reasons[REASON_NO_VERIFIER] += 1
                    continue
                verdict = verifier(
                    head_id, tail_id, head_name, tail_name, adj, id_to_desc
                )
                if verdict is None:
                    reasons[REASON_VERIFIER_ABSTAINED] += 1
                    continue

                reasons[REASON_ADJUDICATED] += 1
                n_adjudicated += 1
                if verdict:
                    n_correct += 1

    return reasons, by_condition, n_adjudicated, n_correct


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset", required=True, choices=["wn18rr", "umls", "yago3-10"]
    )
    parser.add_argument(
        "--results", required=True, type=Path, help="Stage-2 results.jsonl"
    )
    parser.add_argument("--rules-dir", required=True, type=Path)
    parser.add_argument("--data-dir", required=True, type=Path)
    parser.add_argument(
        "--out", type=Path, default=None, help="write the report as JSON"
    )
    args = parser.parse_args()

    if not args.results.exists():
        raise FileNotFoundError(
            f"Stage-2 results not found: {args.results}\n"
            f"Run reranking first with:\n"
            f"  ./scripts/rerank_infer.sh {args.dataset} <candidates_dir> <model> {args.rules_dir}"
        )

    adj = load_full_adjacency(args.data_dir)
    id_to_name, id_to_desc = load_entity_metadata(args.dataset, args.data_dir)
    for eid in list(adj.keys()):
        id_to_name.setdefault(eid, eid.replace("_", " "))
        id_to_desc.setdefault(eid, "")
    name_to_id = {v: k for k, v in id_to_name.items()}

    pattern_meta = load_pattern_meta(args.rules_dir)
    reasons, by_condition, n_adjudicated, n_correct = classify(
        args.dataset,
        args.results,
        pattern_meta,
        id_to_name,
        name_to_id,
        id_to_desc,
        adj,
    )

    total = sum(reasons.values())
    report: dict[str, object] = {
        "dataset": args.dataset,
        "citations_total": total,
        "citations_adjudicated": n_adjudicated,
        "adjudicated_share": round(100.0 * n_adjudicated / total, 1) if total else 0.0,
        "precision_on_adjudicated": (
            round(100.0 * n_correct / n_adjudicated, 1) if n_adjudicated else 0.0
        ),
        "by_condition_type": {
            k: {"n": v, "share": round(100.0 * v / total, 1)}
            for k, v in by_condition.items()
        },
        "by_reason": {
            k: {"n": v, "share": round(100.0 * v / total, 1)}
            for k, v in reasons.most_common()
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
