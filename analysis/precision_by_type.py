"""Split verifier-adjudicated citation precision by evidence type.

Input is the per-citation output of ``analysis.verify_deterministic_patterns``
(``analysis/outputs/det_verification_<tag>.jsonl``). The leading number of a
pattern identifier encodes its evidence type in every induced schema
(2 = Textual [T], 3 = Structural [S], 4 = General [G]). Rows whose
``verified`` field is null were not adjudicated and are excluded, which
reproduces the adjudicated counts of Appendix F.

Usage:
    uv run python -m analysis.precision_by_type \
        --input analysis/outputs/det_verification_wn18rr_s10_n50_seed42.jsonl
"""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from src.core.utils import stream_jsonl

TYPE_BY_LEADING_NUMBER = {"2": "[T]", "3": "[S]", "4": "[G]"}
TYPE_ORDER = ("[T]", "[S]", "[G]")


def evidence_type(pattern_id: str) -> str:
    """Map a pattern identifier such as ``3.2`` to its evidence type."""
    return TYPE_BY_LEADING_NUMBER.get(pattern_id.split(".")[0], "other")


def count_by_type(path: Path) -> tuple[Counter[str], Counter[str], int]:
    """Return (adjudicated per type, verified per type, unadjudicated rows)."""
    adjudicated: Counter[str] = Counter()
    verified: Counter[str] = Counter()
    skipped = 0
    for row in stream_jsonl(path):
        verdict = row.get("verified")
        if verdict is None:
            skipped += 1
            continue
        kind = evidence_type(str(row["pattern_id"]))
        adjudicated[kind] += 1
        verified[kind] += int(bool(verdict))
    return adjudicated, verified, skipped


def report(path: Path) -> None:
    """Print the per-type split for one verification file."""
    adjudicated, verified, skipped = count_by_type(path)
    total = sum(adjudicated.values())
    print(f"{path.name}: adjudicated={total} (unadjudicated rows skipped: {skipped})")
    for kind in TYPE_ORDER:
        n = adjudicated[kind]
        if n == 0:
            print(f"  {kind} n=0")
            continue
        print(
            f"  {kind} n={n:6d} ({n / total:5.1%} of adjudicated)  precision={verified[kind] / n:.1%}"
        )
    if total:
        print(f"  overall precision={sum(verified.values()) / total:.1%}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, nargs="+", required=True)
    return parser.parse_args()


def main() -> None:
    """Report every input file."""
    for path in parse_args().input:
        if not path.exists():
            raise FileNotFoundError(
                f"Verification file not found: {path}\n"
                "Generate it with analysis.verify_deterministic_patterns (see analysis/README.md)."
            )
        report(path)


if __name__ == "__main__":
    main()
