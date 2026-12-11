#!/usr/bin/env python3
"""Save LLM results as inference rule files."""

import argparse
import logging
import shutil
from pathlib import Path
from typing import Any, Protocol, cast

from src.core.utils import load_jsonl, normalize_relation_name
from src.tasks.rule_gen.constants import SYMMETRIC_RELATIONS

# Project Root for local file paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def _copy_symmetric_rules(output_dir: Path, dataset_name: str) -> None:
    """Copy base rule files to their _inv counterparts for symmetric relations.

    For symmetric relations (e.g., _also_see), the _inv variant carries
    identical semantics, so we reuse the base rule rather than generating it
    separately.

    Args:
        output_dir: Directory containing the saved inference rule .md files
        dataset_name: Dataset name used to look up SYMMETRIC_RELATIONS
    """
    symmetric = SYMMETRIC_RELATIONS.get(dataset_name, frozenset())
    copied = 0
    for rel in sorted(symmetric):
        base_path = output_dir / f"{rel}.md"
        inv_path = output_dir / f"{rel}_inv.md"
        if base_path.exists() and not inv_path.exists():
            shutil.copy2(base_path, inv_path)
            logger.info(f"Copied {rel}.md → {rel}_inv.md (symmetric relation)")
            copied += 1
        elif not base_path.exists():
            logger.warning(
                f"Base rule {base_path.name} not found; cannot copy to {inv_path.name}"
            )
    if copied:
        logger.info(f"Copied {copied} symmetric _inv rule(s)")


def save_results(results_file: Path, output_dir: Path, dataset_name: str = "") -> None:
    """Save LLM results as inference rule markdown files.

    After saving, copies base rules to _inv for symmetric relations when
    dataset_name is provided.

    Args:
        results_file: Path to JSONL file containing LLM results
        output_dir: Directory where inference rule .md files will be saved
        dataset_name: Dataset name for symmetric relation handling (optional)
    """
    data: list[dict[str, Any]] = load_jsonl(results_file)
    output_dir.mkdir(parents=True, exist_ok=True)

    saved_count = 0
    skipped_count = 0

    for entry in data:
        # Extract relation and content
        relation: str = entry["metadata"]["relation"]
        content: str = entry.get("llm_response", "")
        if not content:
            logger.warning(f"Skipping entry with empty content: {entry.get('case_id')}")
            skipped_count += 1
            continue
        content = content.strip()

        safe_relation = normalize_relation_name(relation)
        output_path = output_dir / f"{safe_relation}.md"
        output_path.write_text(content, encoding="utf-8")
        saved_count += 1

    logger.info(
        f"Successfully saved {saved_count} inference rules to {output_dir}"
        + (f" (skipped {skipped_count} entries)" if skipped_count > 0 else "")
    )

    if dataset_name:
        _copy_symmetric_rules(output_dir, dataset_name)


class Args(Protocol):
    results: Path
    output_dir: Path
    dataset_name: str


def main() -> None:
    """Main entry point for saving inference rules from LLM results."""
    parser = argparse.ArgumentParser(
        description="Save LLM results as inference rule text files."
    )
    parser.add_argument(
        "--results", type=Path, required=True, help="Results JSONL from LLM inference"
    )
    parser.add_argument(
        "--output-dir", type=Path, required=True, help="Inference rules directory"
    )
    parser.add_argument(
        "--dataset-name",
        type=str,
        default="",
        dest="dataset_name",
        help="Dataset name for symmetric relation handling (e.g., wn18rr)",
    )
    args = cast(Args, parser.parse_args())

    save_results(args.results, args.output_dir, args.dataset_name)


if __name__ == "__main__":
    main()
