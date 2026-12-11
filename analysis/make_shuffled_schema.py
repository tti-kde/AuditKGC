"""Build a shuffled-schema rule directory for the mismatched-schema control.

Relations are sorted by name and each relation ``r`` receives the schema of
the relation ``shift`` positions later in that cyclic order (its donor). With
the default shift of 2 no relation receives its own schema or that of its
inverse on WN18RR, and an ``(r, r_inv)`` pair receives a ``(d, d_inv)`` pair.

Two variants are supported:

* default: the donor file is copied unchanged, so the schema header still
  names the donor relation (the setting reported in the paper);
* ``--rename-header``: the first line is rewritten to name the query relation,
  presenting the donor schema as if it belonged to ``r`` (setting (a)).

Usage:
    uv run python -m analysis.make_shuffled_schema \
        --rules-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules \
        --output-dir prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42_shuffledraw/inference_rules
"""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_SHIFT = 2
INVERSE_SUFFIX = "_inv"
HEADER_PREFIX = "# Relation Analysis: "


def inverse_of(relation: str) -> str:
    """Return the inverse relation name under the ``_inv`` convention."""
    if relation.endswith(INVERSE_SUFFIX):
        return relation[: -len(INVERSE_SUFFIX)]
    return relation + INVERSE_SUFFIX


def donor_mapping(relations: list[str], shift: int) -> dict[str, str]:
    """Map every relation to its donor under a cyclic shift of the sorted names."""
    ordered = sorted(relations)
    mapping = {r: ordered[(i + shift) % len(ordered)] for i, r in enumerate(ordered)}
    clashes = [r for r, d in mapping.items() if d in (r, inverse_of(r))]
    if clashes:
        raise ValueError(
            f"Shift {shift} maps these relations to themselves or their inverse: {clashes}\n"
            "Choose a different --shift."
        )
    return mapping


def shuffled_text(donor_file: Path, relation: str, rename_header: bool) -> str:
    """Return the donor schema text, optionally re-headed for ``relation``."""
    text = donor_file.read_text()
    if not rename_header:
        return text
    first, newline, rest = text.partition("\n")
    if not first.startswith(HEADER_PREFIX):
        raise ValueError(f"{donor_file}: first line is not a schema header: {first!r}")
    return f"{HEADER_PREFIX}`{relation}`{newline}{rest}"


def write_shuffled(
    rules_dir: Path, output_dir: Path, shift: int, rename_header: bool
) -> dict[str, str]:
    """Write one shuffled schema file per relation and return the donor mapping."""
    files = {p.stem: p for p in rules_dir.glob("*.md")}
    if not files:
        raise FileNotFoundError(f"No schema files (*.md) in {rules_dir}")
    mapping = donor_mapping(list(files), shift)
    output_dir.mkdir(parents=True, exist_ok=True)
    for relation, donor in mapping.items():
        (output_dir / f"{relation}.md").write_text(
            shuffled_text(files[donor], relation, rename_header)
        )
    return mapping


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rules-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--shift", type=int, default=DEFAULT_SHIFT)
    parser.add_argument(
        "--rename-header",
        action="store_true",
        help="rewrite the header line to the query relation (setting (a)); default keeps the donor file unchanged (setting (b))",
    )
    return parser.parse_args()


def main() -> None:
    """Write the shuffled schemas and print the mapping."""
    args = parse_args()
    mapping = write_shuffled(
        args.rules_dir, args.output_dir, args.shift, args.rename_header
    )
    for relation, donor in mapping.items():
        print(f"{relation:36s} <- {donor}")
    print(f"{len(mapping)} schemas written to {args.output_dir}")


if __name__ == "__main__":
    main()
