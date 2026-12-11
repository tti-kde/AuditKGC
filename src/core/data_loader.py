#!/usr/bin/env python3
"""
Shared data loading utilities for knowledge graph prompts.
"""

from pathlib import Path

from src.core.utils import normalize_relation_name


def load_seen_tails(train_file: Path) -> dict[str, set[str]]:
    """Build per-relation seen-tail sets from training data.

    For each relation r, returns the set of entity IDs that appeared as a
    tail entity in train.txt.  Used for Seen-Tails statistical filtering:
    candidate e is "type-compatible" with relation r iff e ∈ seen_tails[r].

    Args:
        train_file: Path to train.txt (TSV format: h\\tr\\tt)

    Returns:
        relation (normalised) → set of tail entity IDs
    """
    seen: dict[str, set[str]] = {}

    with train_file.open(encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) != 3:
                continue
            _h, r, t = parts
            r_norm = normalize_relation_name(r)
            seen.setdefault(r_norm, set()).add(t)
            # Also build inverse: head appears as tail of r_inv
            seen.setdefault(f"{r_norm}_inv", set()).add(_h)

    return seen


def load_known_tails(
    split_files: list[Path],
) -> dict[tuple[str, str], set[str]]:
    """Build (head, relation) → known tail set from one or more split files.

    Loads TSV triples (h\\tr\\tt) and indexes them by (head_id, normalised_relation).
    Also adds inverse triples so that (t, r_inv) → h is covered.

    Args:
        split_files: List of split files (e.g. [train.txt, valid.txt])

    Returns:
        Mapping (head_id, normalised_relation) → set of known tail entity IDs
    """
    known: dict[tuple[str, str], set[str]] = {}

    for path in split_files:
        with path.open(encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) != 3:
                    continue
                h, r, t = parts
                r_norm = normalize_relation_name(r)
                known.setdefault((h, r_norm), set()).add(t)
                known.setdefault((t, f"{r_norm}_inv"), set()).add(h)

    return known


def load_training_adjacency(train_file: Path) -> dict[str, list[tuple[str, str]]]:
    """Load training graph as adjacency list.

    Args:
        train_file: Path to train.txt (TSV format: h\tr\tt)

    Returns:
        Adjacency list: entity_id → [(relation, target_id), ...]
    """
    adj: dict[str, list[tuple[str, str]]] = {}

    with train_file.open(encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) != 3:
                raise ValueError(
                    f"Expected 3 tab-separated fields in {train_file}, "
                    f"got {len(parts)}: {line!r}"
                )

            h, r, t = parts
            r_norm = normalize_relation_name(r)

            # Forward edge
            adj.setdefault(h, []).append((r_norm, t))

            # Inverse edge
            r_inv = f"{r_norm}_inv"
            adj.setdefault(t, []).append((r_inv, h))

    return adj
