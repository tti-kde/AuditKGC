"""Shared helpers for checking pattern citations in Stage-2 outputs.

Thin wrappers over ``analysis.verify_deterministic_patterns`` so that the
control analyses in this package parse output lines and call the
programmatic verifiers in exactly the way Appendix F does.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from analysis.verify_deterministic_patterns import (
    CITATION_RE,
    TARGET_RELATIONS,
    VERIFIERS,
    Adj,
    load_deterministic_pattern_ids,
    load_full_adjacency,
)
from src.core.utils import load_entity_metadata

LINE_SEPARATOR = " | "
POSITIVE = "+"


@dataclass(frozen=True)
class VerificationContext:
    """Everything needed to adjudicate a citation on one dataset."""

    dataset: str
    deterministic: dict[str, dict[str, str]]
    adjacency: Adj
    id_to_name: dict[str, str]
    id_to_desc: dict[str, str]
    name_to_id: dict[str, str]

    @property
    def target_relations(self) -> set[str]:
        """Relations for which verifiers exist (the 10 most frequent)."""
        return set(TARGET_RELATIONS[self.dataset])

    def has_verifiers(self, relation: str) -> bool:
        """Whether ``relation`` has Deterministic patterns with verifiers."""
        return relation in self.target_relations and relation in self.deterministic

    def name(self, entity_id: str) -> str:
        """Human-readable name, falling back to the id."""
        return self.id_to_name.get(entity_id, entity_id)

    def verdict(
        self, schema_relation: str, pattern_id: str, head: str, tail: str
    ) -> bool | None:
        """Adjudicate a positive citation of ``pattern_id`` from ``schema_relation``.

        Returns None when the citation is not checkable (pattern not
        Deterministic, no verifier, or the verifier abstains).
        """
        patterns = self.deterministic.get(schema_relation)
        if not patterns or pattern_id not in patterns:
            return None
        verifier = VERIFIERS[self.dataset].get((schema_relation, pattern_id, POSITIVE))
        if verifier is None:
            return None
        return verifier(
            head,
            tail,
            self.name(head),
            self.name(tail),
            self.adjacency,
            self.id_to_desc,
        )


def load_context(dataset: str, rules_dir: Path, data_dir: Path) -> VerificationContext:
    """Load schemas, graph and entity text for ``dataset``."""
    if not rules_dir.exists():
        raise FileNotFoundError(f"Schema directory not found: {rules_dir}")
    deterministic = load_deterministic_pattern_ids(rules_dir, dataset)
    adjacency = load_full_adjacency(data_dir)
    id_to_name, id_to_desc = load_entity_metadata(dataset, data_dir)
    for entity_id in adjacency:
        id_to_name.setdefault(entity_id, entity_id)
        id_to_desc.setdefault(entity_id, "")
    name_to_id = {name: entity_id for entity_id, name in id_to_name.items()}
    return VerificationContext(
        dataset, deterministic, adjacency, id_to_name, id_to_desc, name_to_id
    )


def output_lines(response: str) -> list[str]:
    """Return the ranked candidate lines (``name | explanation``) of an LLM response."""
    return [line for line in response.split("\n") if LINE_SEPARATOR in line]


def line_candidate(line: str, name_to_id: dict[str, str]) -> str | None:
    """Resolve the candidate id named at the start of an output line."""
    return name_to_id.get(line.split(LINE_SEPARATOR)[0].strip())


def positive_citations(line: str) -> Iterator[str]:
    """Yield the pattern ids cited with (+) polarity on one output line."""
    for match in CITATION_RE.finditer(line):
        if match.group(2) == POSITIVE:
            yield match.group(1)


def candidate_names(ctx: VerificationContext, candidates: list[str]) -> dict[str, str]:
    """Map the display names of the prompt candidates back to their ids."""
    return {ctx.name(entity_id): entity_id for entity_id in candidates}
