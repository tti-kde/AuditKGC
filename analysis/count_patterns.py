#!/usr/bin/env python3
"""Build a mapping from (head, relation, candidate) to patterns from LLM reranking output."""

import argparse
import json
import logging
import re
from pathlib import Path
from typing import Protocol, cast

from src.core.repository import EntityRepository

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

PATTERN_RE = re.compile(r"Pattern [\d./x]+[a-zA-Z]* \([+-]\)")


class Args(Protocol):
    input: Path
    entities: Path
    output: Path
    data_dir: Path | None


def load_all_triplets(data_dir: Path) -> dict[tuple[str, str], set[str]]:
    """Load all train/valid/test triplets into {(h_id, r): set(t_ids)}.

    Used for the filtered evaluation setting: when computing rank for a target,
    other known correct tails are excluded from the ranked list.
    """
    hr2tails: dict[tuple[str, str], set[str]] = {}
    for split in ("train", "valid", "test"):
        path = data_dir / f"{split}.txt"
        if not path.exists():
            continue
        with path.open() as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) != 3:
                    continue
                h, r, t = parts
                r = r.replace("/", "_")
                hr2tails.setdefault((h, r), set()).add(t)
                hr2tails.setdefault((t, r + "_inv"), set()).add(h)
    return hr2tails


def filtered_rank(
    candidates: list[str],
    target: str,
    exclude: set[str],
) -> int:
    """Return the filtered rank of *target* in *candidates*, skipping *exclude*."""
    cur_rank = 1
    for c in candidates:
        if c == target:
            return cur_rank
        if c not in exclude:
            cur_rank += 1
    return -1  # target not found in candidate list


def build_triple_pattern_dict(
    results_path: Path,
    repo: EntityRepository,
    all_triplets: dict[tuple[str, str], set[str]] | None,
    strict_target_only: bool = False,
) -> dict[tuple[str, str, str], tuple[bool, int, int, int, int, list[str], str]]:
    """Build a mapping from (head_name, relation, candidate_name) to pattern info.

    Args:
        results_path: Path to the reranking results.jsonl file.
        repo: Entity repository for name resolution.
        all_triplets: Full triplet dict for filtered ranking. If None, filtered == raw.

    Returns:
        Dict keyed by (head_name, relation, candidate_name) with values
        (is_positive, llm_rank, kgc_rank, filtered_llm_rank, filtered_kgc_rank,
         patterns, explanation).

        llm_rank / kgc_rank      : raw position in LLM output / KGC candidate list.
        filtered_llm_rank /       : filtered rank for positive candidates (other correct
        filtered_kgc_rank           answers excluded); equals raw rank for negatives and
                                    when all_triplets is None.

    Use llm_rank for Top-1 accuracy analysis; use filtered_* for delta-rank computation.
    """
    result: dict[
        tuple[str, str, str], tuple[bool, int, int, int, int, list[str], str]
    ] = {}
    with results_path.open() as f:
        for raw in f:
            d = json.loads(raw)
            meta = d.get("metadata", {})
            head_id = meta.get("head", "")
            head_name = repo.get(head_id).name if repo.has_entity(head_id) else head_id
            relation = meta.get("relation", "")
            candidates = meta.get("candidates", [])
            correct_ts = set(meta.get("correct_ts", []))
            all_correct_ts = correct_ts.copy()
            if all_triplets is not None and not strict_target_only:
                all_correct_ts.update(all_triplets.get((head_id, relation), set()))

            raw_kgc: dict[str, int] = {eid: i + 1 for i, eid in enumerate(candidates)}

            def get_filtered_kgc(
                entity_id: str,
                is_positive: bool,
                head_id: str = head_id,
                relation: str = relation,
                candidates: list[str] = candidates,
                raw_kgc: dict[str, int] = raw_kgc,
            ) -> int:
                if is_positive and all_triplets is not None:
                    all_correct = all_triplets.get((head_id, relation), set())
                    return filtered_rank(
                        candidates, entity_id, all_correct - {entity_id}
                    )
                return raw_kgc.get(entity_id, -1)

            name_to_id = {
                repo.get(eid).name: eid for eid in candidates if repo.has_entity(eid)
            }
            raw_lines = [
                line.strip()
                for line in d.get("llm_response", "").split("\n")
                if " | " in line
            ]
            resp_lines = [
                stripped
                for line in raw_lines
                if " | " in (stripped := re.sub(r"^[-*•\d\.]+\s+", "", line))
            ]

            llm_parsed: list[
                tuple[str, str, str]
            ] = []  # (entity_id, candidate_name, rest)
            for resp_line in resp_lines:
                cand_name, _, rest = resp_line.partition(" | ")
                cand_name = cand_name.strip()
                eid = name_to_id.get(cand_name, "")
                llm_parsed.append((eid, cand_name, rest))
            llm_entity_order = [eid for eid, _, _ in llm_parsed]

            def get_filtered_llm(
                entity_id: str,
                is_positive: bool,
                head_id: str = head_id,
                relation: str = relation,
                llm_entity_order: list[str] = llm_entity_order,
            ) -> int:
                if is_positive and all_triplets is not None:
                    all_correct = all_triplets.get((head_id, relation), set())
                    return filtered_rank(
                        llm_entity_order, entity_id, all_correct - {entity_id}
                    )
                try:
                    return llm_entity_order.index(entity_id) + 1
                except ValueError:
                    return -1

            seen_ids: set[str] = set()
            for entity_id, candidate, rest in llm_parsed:
                seen_ids.add(entity_id)
                is_positive = entity_id in all_correct_ts
                raw_llm = llm_entity_order.index(entity_id) + 1
                patterns = [m.group() for m in PATTERN_RE.finditer(rest)]
                result[(head_name, relation, candidate)] = (
                    is_positive,
                    raw_llm,
                    raw_kgc.get(entity_id, -1),
                    get_filtered_llm(entity_id, is_positive),
                    get_filtered_kgc(entity_id, is_positive),
                    patterns,
                    rest.strip(),
                )
            for entity_id in correct_ts - seen_ids:
                candidate_name = (
                    repo.get(entity_id).name
                    if repo.has_entity(entity_id)
                    else entity_id
                )
                result[(head_name, relation, candidate_name)] = (
                    True,
                    -1,
                    raw_kgc.get(entity_id, -1),
                    -1,
                    get_filtered_kgc(entity_id, True),
                    [],
                    "",
                )
    return result


def parse_args() -> Args:
    parser = argparse.ArgumentParser(
        description="Extract patterns from LLM reranking output into a JSONL mapping."
    )
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        required=True,
        help="Reranking results JSONL file (e.g., prompts/.../results.jsonl).",
    )
    parser.add_argument(
        "--entities",
        "-e",
        type=Path,
        required=True,
        help="Entity repository JSONL file (e.g., outputs/wn18rr/entities.jsonl).",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        required=True,
        help="Output JSONL file path.",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=None,
        help=(
            "Dataset directory containing train/valid/test.txt for filtered ranking "
            "(e.g., data/wn18rr). If omitted, raw KGC rank is used."
        ),
    )
    parser.add_argument(
        "--strict-target-only",
        action="store_true",
        help="Only count the exact target triples as positive, ignoring other valid triplets from train/valid/test.",
    )
    return cast(Args, parser.parse_args())


def main() -> None:
    args = parse_args()

    if not args.input.exists():
        raise FileNotFoundError(
            f"Input file not found: {args.input}\n"
            "Run reranking inference first to generate results.jsonl."
        )
    if not args.entities.exists():
        raise FileNotFoundError(
            f"Entities file not found: {args.entities}\n"
            "Run entity pre-computation first with:\n"
            "  uv run python -m src.setup.precompute_entities"
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)

    logger.info(f"Loading entities from {args.entities} ...")
    repo = EntityRepository(args.entities)

    all_triplets: dict[tuple[str, str], set[str]] | None = None
    if args.data_dir is not None:
        if not args.data_dir.is_dir():
            raise NotADirectoryError(f"data-dir not found: {args.data_dir}")
        logger.info(
            f"Loading all triplets from {args.data_dir} for filtered ranking ..."
        )
        all_triplets = load_all_triplets(args.data_dir)

    logger.info(f"Processing {args.input} ...")
    triple_dict = build_triple_pattern_dict(
        args.input,
        repo,
        all_triplets,
        strict_target_only=getattr(args, "strict_target_only", False),
    )

    logger.info(f"Writing {len(triple_dict)} records to {args.output} ...")
    with args.output.open("w") as out:
        for (head, relation, candidate), (
            is_positive,
            llm_rank,
            kgc_rank,
            filtered_llm_rank,
            filtered_kgc_rank,
            patterns,
            explanation,
        ) in triple_dict.items():
            out.write(
                json.dumps(
                    {
                        "head": head,
                        "relation": relation,
                        "candidate": candidate,
                        "is_positive": is_positive,
                        "llm_rank": llm_rank,
                        "kgc_rank": kgc_rank,
                        "filtered_llm_rank": filtered_llm_rank,
                        "filtered_kgc_rank": filtered_kgc_rank,
                        "patterns": patterns,
                        "explanation": explanation,
                    }
                )
                + "\n"
            )

    logger.info(f"Done. Output saved to {args.output}")


if __name__ == "__main__":
    main()
