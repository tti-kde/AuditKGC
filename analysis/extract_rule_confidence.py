"""Extract per-pattern confidence and verification type from inference rule markdown files."""

import json
import re
import sys
from pathlib import Path

OUTPUTS_DIR = Path(__file__).parent / "outputs"

# Matches a data row in the Priority Summary table:
# | Rank | Pattern ID | [Signal] | [Confidence] | [VerificationType] | ... |
# Brackets around Signal/Confidence/VerificationType are optional to handle
# inconsistently formatted files (e.g. "High" vs "[High]").
ROW_RE = re.compile(
    r"^\|\s*\d+\s*\|"  # | Rank |
    r"\s*([\d.]+[a-zA-Z]*)\s*\|"  # | Pattern ID |
    r"\s*\[?(\w+)\]?\s*\|"  # | [Signal] or Signal |
    r"\s*\[?(\w+)\]?\s*\|"  # | [Confidence] or Confidence |
    r"\s*\[?(\w+)\]?\s*\|"  # | [VerificationType] or VerificationType |
)


def parse_md(path: Path) -> list[dict[str, str]]:
    """Extract pattern rows from the Priority Summary table."""
    rows: list[dict[str, str]] = []
    in_table = False
    for line in path.read_text().splitlines():
        if "Pattern Priority Summary" in line:
            in_table = True
            continue
        if not in_table:
            continue
        m = ROW_RE.match(line)
        if m:
            rows.append(
                {
                    "pattern_id": m.group(1),
                    "signal": m.group(2),
                    "confidence": m.group(3),
                    "verification_type": m.group(4),
                }
            )
    return rows


def main() -> None:
    if len(sys.argv) < 2:
        print(
            "Usage: uv run python -m analysis.extract_rule_confidence <inference_rules_dir>"
        )
        sys.exit(1)

    rules_dir = Path(sys.argv[1])
    if not rules_dir.is_dir():
        raise NotADirectoryError(f"Not a directory: {rules_dir}")

    # Derive dataset and tag from path: prompts/{dataset}/rules/{model}/{tag}/inference_rules
    parts = rules_dir.parts
    try:
        rules_idx = parts.index("inference_rules")
        tag = parts[rules_idx - 1]  # e.g. "s10_n50_seed42"
        dataset = parts[rules_idx - 4]  # e.g. "wn18rr"
    except (ValueError, IndexError):
        tag = rules_dir.parent.name
        dataset = "unknown"
    out_path = OUTPUTS_DIR / f"{dataset}_{tag}_rule_confidence.jsonl"

    count = 0
    with out_path.open("w") as out:
        for md_file in sorted(rules_dir.glob("*.md")):
            relation = md_file.stem
            for row in parse_md(md_file):
                out.write(json.dumps({"relation": relation, **row}) + "\n")
                count += 1

    print(f"Saved: {out_path} ({count} records)")


if __name__ == "__main__":
    main()
