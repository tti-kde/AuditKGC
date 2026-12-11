"""Programmatic verification of Deterministic pattern citations.

Verifies whether the underlying KG condition is satisfied at full dataset
scale using objective, graph-based ground truth.
"""

from __future__ import annotations

import argparse
import json
import logging
import re
from collections import defaultdict
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple, Protocol, cast

from src.core.data_loader import load_training_adjacency
from src.core.utils import load_entity_metadata, stream_jsonl

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

OUTPUTS_DIR = Path(__file__).parent / "outputs"

# ── Types ─────────────────────────────────────────────────────────────────────
Adj = dict[str, list[tuple[str, str]]]
Verifier = Callable[[str, str, str, str, Adj, dict[str, str]], bool | None]

CITATION_RE = re.compile(r"Pattern ([\d.]+[a-zA-Z]*) \(([+-])\)")
_ADMIN_SUFFIXES = re.compile(
    r"\s+(Province|District|County|Prefecture|Department|Oblast|Region"
    r"|Governorate|State|Territory|Municipality|Arrondissement)$",
    re.IGNORECASE,
)
POS_RE = re.compile(r"_(NN|VB|JJ|RB|IN)_")
BASE_RE = re.compile(r"^__(.+?)_(?:NN|VB|JJ|RB|IN)_")
LEMMA_RE = re.compile(r"^__(.+?)_VB_\d+$")

_ROW_RE = re.compile(
    r"^\|\s*\d+\s*\|"
    r"\s*([\d.]+[a-zA-Z]*)\s*\|"
    r"\s*\[?(\w+)\]?\s*\|"
    r"\s*\[?(\w+)\]?\s*\|"
    r"\s*\[?(\w+(?:\s+\w+)*)\]?\s*\|",
)


class CitationResult(NamedTuple):
    relation: str
    pattern_id: str
    direction: str
    head_id: str
    tail_id: str
    verified: bool | None
    impl: bool


class Args(Protocol):
    dataset: str
    results: Path
    rules_dir: Path
    data_dir: Path
    out: Path | None


def load_full_adjacency(data_dir: Path) -> Adj:
    adj: Adj = {}
    for split in ("train.txt", "valid.txt", "test.txt"):
        split_path = data_dir / split
        if not split_path.exists():
            continue
        for entity, edges in load_training_adjacency(split_path).items():
            adj.setdefault(entity, []).extend(edges)
    return adj


# ── Helpers ───────────────────────────────────────────────────────────────────
def _pos_tag(name: str) -> str | None:
    m = POS_RE.search(name)
    return m.group(1) if m else None


def _base_word(name: str) -> str:
    m = BASE_RE.match(name)
    return m.group(1).lower() if m else name.lower()


def _base_lemma(name: str) -> str | None:
    m = LEMMA_RE.match(name)
    return m.group(1).lower() if m else None


# ── Verifier factories ────────────────────────────────────────────────────────
def make_symmetric_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(t == head_id for r, t in adj.get(tail_id, []) if r == relation)

    return _v


def make_negated_verifier(verifier: Verifier) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        head_name: str,
        tail_name: str,
        adj: Adj,
        id_to_desc: dict[str, str],
    ) -> bool | None:
        result = verifier(head_id, tail_id, head_name, tail_name, adj, id_to_desc)
        return None if result is None else not result

    return _v


def make_forward_edge_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(t == tail_id for r, t in adj.get(head_id, []) if r == relation)

    return _v


def make_hub_verifier(relation: str, threshold: int) -> Verifier:
    def _v(
        _head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return sum(1 for r, _ in adj.get(tail_id, []) if r == relation) > threshold

    return _v


def make_shared_neighbor_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        h_nb = {t for r, t in adj.get(head_id, []) if r == relation}
        t_nb = {t for r, t in adj.get(tail_id, []) if r == relation}
        return bool(h_nb & t_nb)

    return _v


def make_no_shared_neighbor_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        h_nb = {t for r, t in adj.get(head_id, []) if r == relation}
        t_nb = {t for r, t in adj.get(tail_id, []) if r == relation}
        return not bool(h_nb & t_nb)

    return _v


def make_edge_exists_verifier(*relations: str) -> Verifier:
    rel_set = frozenset(relations)

    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        for r, t in adj.get(head_id, []):
            if t == tail_id and r in rel_set:
                return True
        return any(t == head_id and r in rel_set for r, t in adj.get(tail_id, []))

    return _v


def make_two_hop_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        for r, z in adj.get(head_id, []):
            if r != relation:
                continue
            if any(t == tail_id for rr, t in adj.get(z, []) if rr == relation):
                return True
        return False

    return _v


def make_tail_has_outgoing_verifier(relation: str) -> Verifier:
    def _v(
        head_id: str,
        tail_id: str,
        _head_name: str,
        _tail_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(r == relation for r, _ in adj.get(tail_id, []))

    return _v


# ── Standalone verifiers ───────────────────────────────────────────────────────
def verify_pos_same(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h, t = _pos_tag(head_name), _pos_tag(tail_name)
    return (h == t) if (h and t) else None


def verify_pos_different(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    result = verify_pos_same(head_id, tail_id, head_name, tail_name, adj, id_to_desc)
    return (not result) if result is not None else None


def verify_self_reference(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    return head_id == tail_id


def verify_not_self_reference(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    return head_id != tail_id


def verify_name_stem_overlap(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h, t = _base_word(head_name), _base_word(tail_name)
    if not h or not t:
        return None
    return h in t or t in h or (len(h) >= 4 and len(t) >= 4 and h[:4] == t[:4])


# Kept as an alias: the shared-stem check that `_derivationally_related_form`
# Pattern 2.1 cites is the same condition.
verify_drf_stem = verify_name_stem_overlap


def verify_same_base_word(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h_m, t_m = BASE_RE.match(head_name), BASE_RE.match(tail_name)
    if not h_m or not t_m:
        return None
    return h_m.group(1).lower() == t_m.group(1).lower()


def verify_same_base_lemma(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h, t = _base_lemma(head_name), _base_lemma(tail_name)
    return (h == t) if (h and t) else None


def verify_phrasal_verb(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h_m, t_m = BASE_RE.match(head_name), BASE_RE.match(tail_name)
    if not h_m or not t_m:
        return None
    h_base = h_m.group(1).lower()
    t_base = t_m.group(1).lower()
    return h_base.startswith(t_base + "_") or t_base.startswith(h_base + "_")


def verify_name_prefix(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h_m, t_m = BASE_RE.match(head_name), BASE_RE.match(tail_name)
    if not h_m or not t_m:
        return None
    return t_m.group(1).lower().startswith(h_m.group(1).lower())


def verify_disqualifying_edge_hypernym(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    if any(t == tail_id and "_hypernym" not in r for r, t in adj.get(head_id, [])):
        return True
    return any(t == head_id and "_hypernym" not in r for r, t in adj.get(tail_id, []))


def verify_umls_isa_name_suffix(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    h = head_name.lower().strip()
    t = tail_name.lower().strip()
    if not h or not t or len(t) >= len(h):
        return False
    return h.endswith(" " + t)


def verify_capital_name_match(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    stripped = _ADMIN_SUFFIXES.sub("", head_name).strip()
    return stripped.lower() == tail_name.lower()


def verify_composite_location_name(
    h_id: str,
    t_id: str,
    h_name: str,
    t_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    if ", " in h_name:
        parts = h_name.split(", ", 1)
        return parts[1] == t_name
    return False


def verify_inlaw_exclusion(
    head_id: str,
    tail_id: str,
    head_name: str,
    tail_name: str,
    adj: Adj,
    id_to_desc: dict[str, str],
) -> bool | None:
    for r, x in adj.get(head_id, []):
        if r == "hasChild" and any(
            t == tail_id for rr, t in adj.get(x, []) if rr == "isMarriedTo"
        ):
            return True
    return False


def verify_tail_def_contains_head_name(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    desc = id_to_desc.get(t_id, "").lower()
    h = _base_word(h_name).replace("_", " ")
    return h in desc if h else False


def verify_head_def_contains_tail_name(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    desc = id_to_desc.get(h_id, "").lower()
    t = _base_word(t_name).replace("_", " ")
    return t in desc if t else False


def verify_tail_outgoing_to_other_than_head(relation: str) -> Verifier:
    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(x != h and r == relation for r, x in adj.get(t, []))

    return _v


def verify_tail_rel1_to_x_rel2_to_head(rel1: str, rel2: str) -> Verifier:
    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        for r, x in adj.get(t, []):
            if r == rel1 and any(
                x_r == rel2 and x_t == h for x_r, x_t in adj.get(x, [])
            ):
                return True
        return False

    return _v


def verify_head_rel1_x_tail_rel2_x(rel1: str, rel2: str) -> Verifier:
    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        h_x = {x for r, x in adj.get(h, []) if r == rel1}
        t_x = {x for r, x in adj.get(t, []) if r == rel2}
        return bool(h_x & t_x)

    return _v


def verify_head_def_starts_with_tail_domain(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    desc = id_to_desc.get(h_id, "").strip()
    t_base = _base_word(t_name).replace("_", " ")
    if desc.startswith("("):
        paren_content = desc[1:].split(")")[0].lower()
        return t_base in paren_content
    return False


def verify_head_to_tail_edge_exists_except(*relations: str) -> Verifier:
    rel_set = frozenset(relations)

    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(x == t and r not in rel_set for r, x in adj.get(h, []))

    return _v


def verify_tail_pos_is_vb(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return _pos_tag(t_name) == "VB"


def verify_tail_def_contains_head_name_paren(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    desc = id_to_desc.get(t_id, "").strip()
    h = _base_word(h_name).replace("_", " ")
    return f"({h})" in desc.lower() if h else False


def make_tail_to_head_edge_verifier(*relations: str) -> Verifier:
    rel_set = frozenset(relations)

    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(x == h and r in rel_set for r, x in adj.get(t, []))

    return _v


def make_forward_edge_verifier_multi(*relations: str) -> Verifier:
    rel_set = frozenset(relations)

    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        return any(x == t and r in rel_set for r, x in adj.get(h, []))

    return _v


def verify_tail_name_contains_group(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return "group" in t_name.lower()


def verify_tail_name_contains_pathological(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    kws = [
        "abnormality",
        "dysfunction",
        "pathologic",
        "disease",
        "syndrome",
        "neoplastic",
        "injury",
        "poisoning",
    ]
    t = t_name.lower()
    return any(k in t for k in kws)


def verify_both_contain_group(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return "group" in h_name.lower() and "group" in t_name.lower()


def verify_tail_name_contains_procedure(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return "procedure" in t_name.lower()


def verify_tail_occupation_discipline(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return "occupation or discipline" in t_name.lower()


def verify_tail_produces_inv_same_type_as_head(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return None  # Requires type matching logic not present


def verify_tail_produces_inv_social_group(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return None


def verify_tail_gender(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    t = t_name.lower().strip()
    return t in {"male", "female"}


def verify_tail_has_any_outgoing(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return len(adj.get(t_id, [])) > 0


def verify_head_rels_x_tail_rel_x(h_rels: list[str], t_rel: str) -> Verifier:
    h_set = frozenset(h_rels)

    def _v(
        h: str,
        t: str,
        _h_name: str,
        _t_name: str,
        adj: Adj,
        _id_to_desc: dict[str, str],
    ) -> bool | None:
        h_x = {x for r, x in adj.get(h, []) if r in h_set}
        t_x = {x for r, x in adj.get(t, []) if r == t_rel}
        return bool(h_x & t_x)

    return _v


def verify_tail_film_suffix(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    t = t_name.lower().strip()
    return (
        "(film)" in t
        or "(tv miniseries)" in t
        or re.search(r"\(\d{4} film\)", t) is not None
    )


def verify_tail_airport(
    h_id: str, t_id: str, h_name: str, t_name: str, adj: Adj, id_to_desc: dict[str, str]
) -> bool | None:
    return "airport" in t_name.lower()


# ── TARGET_RELATIONS ──────────────────────────────────────────────────────────
TARGET_RELATIONS = {
    "wn18rr": {
        "_hypernym",
        "_derivationally_related_form",
        "_member_meronym",
        "_has_part",
        "_synset_domain_topic_of",
        "_instance_hypernym",
        "_also_see",
        "_verb_group",
        "_member_of_domain_region",
        "_member_of_domain_usage",
    },
    "umls": {
        "affects",
        "result_of",
        "isa",
        "process_of",
        "interacts_with",
        "causes",
        "location_of",
        "issue_in",
        "produces",
        "complicates",
    },
    "yago3-10": {
        "isAffiliatedTo",
        "playsFor",
        "isLocatedIn",
        "hasGender",
        "wasBornIn",
        "actedIn",
        "isConnectedTo",
        "hasWonPrize",
        "influences",
        "diedIn",
    },
}

# ── VERIFIERS registry ────────────────────────────────────────────────────────
VERIFIERS: dict[str, dict[tuple[str, str, str], Verifier]] = {
    "wn18rr": {},
    "umls": {},
    "yago3-10": {},
}

### wn18rr Verifiers
VERIFIERS["wn18rr"][("_hypernym", "3.1", "+")] = make_hub_verifier("_hypernym_inv", 10)
VERIFIERS["wn18rr"][("_hypernym", "3.2", "+")] = make_negated_verifier(
    verify_head_to_tail_edge_exists_except("_hypernym", "_hypernym_inv")
)
VERIFIERS["wn18rr"][("_hypernym", "2.1", "+")] = verify_pos_same
VERIFIERS["wn18rr"][("_derivationally_related_form", "3.1", "+")] = (
    make_symmetric_verifier("_derivationally_related_form")
)
VERIFIERS["wn18rr"][("_derivationally_related_form", "2.1", "+")] = verify_drf_stem
VERIFIERS["wn18rr"][("_derivationally_related_form", "2.2", "+")] = (
    verify_tail_def_contains_head_name
)
VERIFIERS["wn18rr"][("_derivationally_related_form", "2.3", "+")] = (
    verify_head_def_contains_tail_name
)
VERIFIERS["wn18rr"][("_member_meronym", "2.1", "+")] = (
    verify_tail_def_contains_head_name
)
VERIFIERS["wn18rr"][("_member_meronym", "3.1", "+")] = make_negated_verifier(
    make_shared_neighbor_verifier("_member_meronym_inv")
)
VERIFIERS["wn18rr"][("_has_part", "2.1", "+")] = verify_head_def_contains_tail_name
VERIFIERS["wn18rr"][("_has_part", "2.3", "+")] = verify_same_base_word
VERIFIERS["wn18rr"][("_has_part", "3.2", "+")] = verify_tail_rel1_to_x_rel2_to_head(
    "_has_part_inv", "_hypernym"
)
VERIFIERS["wn18rr"][("_synset_domain_topic_of", "3.1", "+")] = make_hub_verifier(
    "_synset_domain_topic_of_inv", 15
)
VERIFIERS["wn18rr"][("_synset_domain_topic_of", "2.1", "+")] = (
    verify_head_def_starts_with_tail_domain
)
VERIFIERS["wn18rr"][("_instance_hypernym", "2.2", "+")] = verify_pos_same
VERIFIERS["wn18rr"][("_instance_hypernym", "3.1", "+")] = make_negated_verifier(
    make_tail_has_outgoing_verifier("_instance_hypernym")
)
VERIFIERS["wn18rr"][("_instance_hypernym", "3.2", "+")] = make_hub_verifier(
    "_instance_hypernym_inv", 5
)
VERIFIERS["wn18rr"][("_instance_hypernym", "3.3", "+")] = make_negated_verifier(
    make_edge_exists_verifier(
        "_has_part", "_has_part_inv", "_member_meronym", "_member_meronym_inv"
    )
)
VERIFIERS["wn18rr"][("_also_see", "2.1", "+")] = verify_pos_same
VERIFIERS["wn18rr"][("_also_see", "3.1", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("_hypernym")
)
VERIFIERS["wn18rr"][("_verb_group", "2.1", "+")] = verify_same_base_lemma
VERIFIERS["wn18rr"][("_verb_group", "3.1", "+")] = make_tail_to_head_edge_verifier(
    "_verb_group"
)
VERIFIERS["wn18rr"][("_verb_group", "3.2", "+")] = make_shared_neighbor_verifier(
    "_derivationally_related_form"
)
VERIFIERS["wn18rr"][("_verb_group", "3.3", "+")] = make_negated_verifier(
    make_forward_edge_verifier_multi("_hypernym", "_hypernym_inv", "_also_see")
)
VERIFIERS["wn18rr"][("_verb_group", "2.3", "+")] = verify_same_base_lemma
# Adjectival forms of the Head's name share its stem, so stem overlap reads the
# "Tail name contains a form of the Head name" condition programmatically.
VERIFIERS["wn18rr"][("_member_of_domain_region", "2.3", "+")] = verify_name_stem_overlap
VERIFIERS["wn18rr"][("_member_of_domain_region", "3.1", "+")] = make_negated_verifier(
    make_forward_edge_verifier_multi("_has_part", "_member_meronym")
)
VERIFIERS["wn18rr"][("_member_of_domain_region", "3.2", "+")] = make_negated_verifier(
    verify_head_rel1_x_tail_rel2_x("_has_part_inv", "_member_of_domain_region_inv")
)
VERIFIERS["wn18rr"][("_member_of_domain_usage", "2.1", "+")] = (
    verify_head_def_contains_tail_name
)
VERIFIERS["wn18rr"][("_member_of_domain_usage", "3.1", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("_hypernym")
)
VERIFIERS["wn18rr"][("_member_of_domain_usage", "3.2", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("_member_of_domain_region")
)

# Added missing WN18RR Verifiers
VERIFIERS["wn18rr"][("_also_see", "2.4", "+")] = make_negated_verifier(
    verify_self_reference
)
VERIFIERS["wn18rr"][("_also_see", "3.2", "+")] = make_forward_edge_verifier(
    "_also_see_inv"
)
VERIFIERS["wn18rr"][("_derivationally_related_form", "3.2", "+")] = (
    make_no_shared_neighbor_verifier("_derivationally_related_form")
)
VERIFIERS["wn18rr"][("_has_part", "2.2", "+")] = verify_head_def_contains_tail_name
VERIFIERS["wn18rr"][("_hypernym", "2.3", "+")] = verify_phrasal_verb
VERIFIERS["wn18rr"][("_hypernym", "2.4", "+")] = verify_pos_same
VERIFIERS["wn18rr"][("_hypernym", "3.3", "+")] = make_negated_verifier(
    make_shared_neighbor_verifier("_member_meronym_inv")
)
VERIFIERS["wn18rr"][("_member_meronym", "2.3", "+")] = verify_name_prefix
VERIFIERS["wn18rr"][("_member_meronym", "2.4", "+")] = make_negated_verifier(
    verify_self_reference
)
VERIFIERS["wn18rr"][("_member_of_domain_region", "2.2", "+")] = (
    verify_tail_def_contains_head_name_paren
)
VERIFIERS["wn18rr"][("_synset_domain_topic_of", "3.3", "+")] = make_negated_verifier(
    make_forward_edge_verifier_multi("_hypernym", "_has_part_inv")
)

### umls Verifiers
VERIFIERS["umls"][("affects", "3.1", "+")] = make_forward_edge_verifier_multi(
    "causes", "complicates", "disrupts", "associated_with"
)
VERIFIERS["umls"][("affects", "2.2", "+")] = make_negated_verifier(
    verify_tail_name_contains_group
)
VERIFIERS["umls"][("affects", "3.2", "+")] = make_hub_verifier("affects_inv", 10)
VERIFIERS["umls"][("result_of", "3.1", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("manifestation_of")
)
VERIFIERS["umls"][("result_of", "3.2", "+")] = make_forward_edge_verifier("location_of")
VERIFIERS["umls"][("result_of", "2.1", "+")] = verify_tail_name_contains_pathological
VERIFIERS["umls"][("isa", "3.1", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("isa")
)
VERIFIERS["umls"][("isa", "3.2", "+")] = make_two_hop_verifier("isa")
VERIFIERS["umls"][("isa", "3.3", "+")] = make_hub_verifier("isa_inv", 2)
VERIFIERS["umls"][("isa", "2.3", "+")] = verify_umls_isa_name_suffix
VERIFIERS["umls"][("process_of", "3.2", "+")] = make_negated_verifier(
    verify_self_reference
)
VERIFIERS["umls"][("process_of", "3.1", "+")] = make_tail_has_outgoing_verifier(
    "process_of_inv"
)
VERIFIERS["umls"][("interacts_with", "2.1", "+")] = make_negated_verifier(
    verify_self_reference
)
VERIFIERS["umls"][("interacts_with", "3.1", "+")] = make_negated_verifier(
    make_forward_edge_verifier("interacts_with_inv")
)
VERIFIERS["umls"][("interacts_with", "3.2", "+")] = make_negated_verifier(
    make_forward_edge_verifier("isa")
)
VERIFIERS["umls"][("interacts_with", "2.2", "+")] = verify_both_contain_group
VERIFIERS["umls"][("causes", "3.3", "+")] = make_negated_verifier(
    make_tail_to_head_edge_verifier("measures", "analyzes", "assesses_effect_of")
)
VERIFIERS["umls"][("causes", "2.2", "+")] = make_negated_verifier(
    verify_tail_name_contains_procedure
)
VERIFIERS["umls"][("causes", "3.2", "+")] = make_forward_edge_verifier("affects")
VERIFIERS["umls"][("location_of", "3.3", "+")] = make_negated_verifier(
    make_edge_exists_verifier("adjacent_to")
)
VERIFIERS["umls"][("location_of", "3.2", "+")] = make_forward_edge_verifier(
    "carries_out"
)
VERIFIERS["umls"][("location_of", "3.1", "+")] = verify_head_rel1_x_tail_rel2_x(
    "location_of_inv", "location_of_inv"
)
VERIFIERS["umls"][("issue_in", "2.1", "+")] = verify_tail_occupation_discipline
VERIFIERS["umls"][("produces", "3.1", "+")] = verify_tail_produces_inv_same_type_as_head
VERIFIERS["umls"][("produces", "3.2", "+")] = make_negated_verifier(
    verify_tail_produces_inv_social_group
)
VERIFIERS["umls"][("complicates", "2.2", "+")] = make_negated_verifier(
    verify_self_reference
)
VERIFIERS["umls"][("complicates", "3.1", "+")] = make_tail_to_head_edge_verifier(
    "complicates"
)

### yago3-10 Verifiers
VERIFIERS["yago3-10"][("isAffiliatedTo", "3.1", "+")] = make_forward_edge_verifier(
    "playsFor"
)
VERIFIERS["yago3-10"][("playsFor", "3.1", "+")] = make_forward_edge_verifier(
    "isAffiliatedTo"
)
VERIFIERS["yago3-10"][("isLocatedIn", "3.2", "+")] = make_negated_verifier(
    make_forward_edge_verifier("isLocatedIn_inv")
)
VERIFIERS["yago3-10"][("isLocatedIn", "2.1", "+")] = verify_composite_location_name
VERIFIERS["yago3-10"][("isLocatedIn", "3.1", "+")] = verify_head_rel1_x_tail_rel2_x(
    "isLocatedIn_inv", "isLocatedIn_inv"
)
VERIFIERS["yago3-10"][("hasGender", "2.1", "+")] = verify_tail_gender
VERIFIERS["yago3-10"][("hasGender", "3.2", "+")] = make_negated_verifier(
    verify_tail_has_any_outgoing
)
VERIFIERS["yago3-10"][("wasBornIn", "3.1", "+")] = verify_head_rels_x_tail_rel_x(
    ["isAffiliatedTo", "playsFor", "graduatedFrom"], "isLocatedIn_inv"
)
VERIFIERS["yago3-10"][("actedIn", "3.1", "+")] = make_negated_verifier(
    verify_head_rel1_x_tail_rel2_x("isMarriedTo", "actedIn_inv")
)
VERIFIERS["yago3-10"][("actedIn", "3.2", "+")] = make_tail_has_outgoing_verifier(
    "actedIn_inv"
)
VERIFIERS["yago3-10"][("actedIn", "2.1", "+")] = verify_tail_film_suffix
VERIFIERS["yago3-10"][("isConnectedTo", "3.1", "+")] = make_tail_to_head_edge_verifier(
    "isConnectedTo"
)
VERIFIERS["yago3-10"][("isConnectedTo", "3.2", "+")] = verify_head_rel1_x_tail_rel2_x(
    "isConnectedTo_inv", "isConnectedTo_inv"
)
VERIFIERS["yago3-10"][("isConnectedTo", "2.1", "+")] = verify_tail_airport
VERIFIERS["yago3-10"][("influences", "3.1", "+")] = make_negated_verifier(
    make_forward_edge_verifier("influences_inv")
)
VERIFIERS["yago3-10"][("influences", "3.3", "+")] = make_two_hop_verifier("influences")
VERIFIERS["yago3-10"][("influences", "3.2", "+")] = verify_head_rel1_x_tail_rel2_x(
    "influences_inv", "influences_inv"
)
VERIFIERS["yago3-10"][("diedIn", "3.2", "+")] = make_negated_verifier(
    make_forward_edge_verifier("wasBornIn")
)
VERIFIERS["yago3-10"][("diedIn", "3.1", "+")] = verify_head_rels_x_tail_rel_x(
    ["worksAt", "playsFor", "isAffiliatedTo"], "isLocatedIn_inv"
)


# ── Parsing & Output ───────────────────────────────────────────────────────────
def _parse_md_flexible(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    in_table = False
    for line in path.read_text().splitlines():
        if "Pattern Priority Summary" in line:
            in_table = True
            continue
        if not in_table:
            continue
        m = _ROW_RE.match(line)
        if m:
            rows.append(
                {
                    "pattern_id": m.group(1),
                    "signal": m.group(2),
                    "confidence": m.group(3),
                    "verification_type": m.group(4).replace(" ", ""),
                }
            )
    return rows


def load_deterministic_pattern_ids(
    rules_dir: Path, dataset: str
) -> dict[str, dict[str, str]]:
    det: dict[str, dict[str, str]] = {}
    for md_file in sorted(rules_dir.glob("*.md")):
        if md_file.stem not in TARGET_RELATIONS[dataset]:
            continue
        pats = {
            row["pattern_id"]: row["signal"]
            for row in _parse_md_flexible(md_file)
            if row["verification_type"].lower() == "deterministic"
        }
        if pats:
            det[md_file.stem] = pats
    return det


def parse_and_verify(
    dataset: str,
    results_path: Path,
    det_patterns: dict[str, dict[str, str]],
    id_to_name: dict[str, str],
    name_to_id: dict[str, str],
    id_to_desc: dict[str, str],
    adj: Adj,
) -> list[CitationResult]:
    results: list[CitationResult] = []
    for record in stream_jsonl(results_path):
        meta = record.get("metadata", {})
        head_id: str = meta.get("head", "")
        relation: str = meta.get("relation", "")
        candidates: list[str] = meta.get("candidates", [])
        det_ids = det_patterns.get(relation, {})
        if not det_ids:
            continue

        head_name = id_to_name.get(head_id, head_id.replace("_", " "))
        local_name_to_id: dict[str, str] = {
            id_to_name.get(eid, eid.replace("_", " ")): eid for eid in candidates
        }

        seen_citations_in_record = set()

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
                if direction != "+":
                    continue
                if pid not in det_ids:
                    continue

                citation_key = (tail_id, pid, direction)
                if citation_key in seen_citations_in_record:
                    continue
                seen_citations_in_record.add(citation_key)

                verifier = VERIFIERS[dataset].get((relation, pid, direction))
                impl = verifier is not None
                verified: bool | None = (
                    verifier(head_id, tail_id, head_name, tail_name, adj, id_to_desc)
                    if verifier
                    else None
                )
                results.append(
                    CitationResult(
                        relation, pid, direction, head_id, tail_id, verified, impl
                    )
                )
    return results


def print_summary(dataset: str, results: list[CitationResult]) -> None:
    total: dict[tuple[str, str, str], int] = defaultdict(int)
    n_ok: dict[tuple[str, str, str], int] = defaultdict(int)
    has_verifier: dict[tuple[str, str, str], bool] = {}

    for r in results:
        key = (r.relation, r.pattern_id, r.direction)
        if r.impl:
            has_verifier[key] = True
            if r.verified is not None:
                total[key] += 1
                if r.verified:
                    n_ok[key] += 1
        else:
            total[key] += 1
            has_verifier.setdefault(key, False)

    hdr = f"{'Relation':<35} {'Pat':>5} {'Dir':>3}  {'N':>5}  {'Verified':>8}  {'Precision':>10}"
    print(f"\n=== {dataset.upper()} — Precision per (relation, pattern, direction) ===")
    print(hdr)
    print("─" * len(hdr))

    for key in sorted(total):
        rel, pid, direction = key
        n = total[key]
        v = n_ok[key]
        impl = has_verifier.get(key, False)
        prec = f"{v / n:.1%}" if impl and n > 0 else "  N/A"
        marker = "" if impl else "  ·"
        print(f"{rel:<35} {pid:>5} {direction:>3}  {n:>5}  {v:>8}  {prec:>10}{marker}")

    impl_results = [r for r in results if r.verified is not None]
    if impl_results:
        n_all = len(impl_results)
        n_good = sum(1 for r in impl_results if r.verified)
        print("─" * len(hdr))
        print(
            f"{'Overall (implemented verifiers)':<49}  {n_all:>5}  {n_good:>8}  {n_good / n_all:.1%}"
        )

    no_verifier = sum(1 for r in results if not r.impl)
    none_result = sum(1 for r in results if r.impl and r.verified is None)
    skipped = no_verifier + none_result
    if skipped:
        print(
            f"\n  (· = {no_verifier} no verifier; {none_result} verifier returned N/A)"
        )


def compute_recall(
    dataset: str,
    results_path: Path,
    det_patterns: dict[str, dict[str, str]],
    id_to_name: dict[str, str],
    name_to_id: dict[str, str],
    id_to_desc: dict[str, str],
    adj: Adj,
) -> None:
    cited: set[tuple[str, str, str, str, str]] = set()
    for record in stream_jsonl(results_path):
        meta = record.get("metadata", {})
        head_id: str = meta.get("head", "")
        relation: str = meta.get("relation", "")
        candidates: list[str] = meta.get("candidates", [])
        local_name_to_id: dict[str, str] = {
            id_to_name.get(eid, eid.replace("_", " ")): eid for eid in candidates
        }
        for resp_line in record.get("llm_response", "").split("\n"):
            cand_name = resp_line.split(" | ")[0].strip() if " | " in resp_line else ""
            tail_id = (
                local_name_to_id.get(cand_name)
                or name_to_id.get(cand_name)
                or name_to_id.get(cand_name.replace(" ", "_"))
                or ""
            )
            if not tail_id:
                continue
            for m in CITATION_RE.finditer(resp_line):
                cited.add((head_id, tail_id, relation, m.group(1), m.group(2)))

    should_cite: dict[tuple[str, str, str], int] = defaultdict(int)
    did_cite: dict[tuple[str, str, str], int] = defaultdict(int)

    for record in stream_jsonl(results_path):
        meta = record.get("metadata", {})
        head_id = meta.get("head", "")
        relation = meta.get("relation", "")
        candidates = meta.get("candidates", [])
        det_ids = det_patterns.get(relation, {})
        if not det_ids:
            continue
        head_name = id_to_name.get(head_id, head_id.replace("_", " "))

        for tail_id in candidates:
            tail_name = id_to_name.get(tail_id, tail_id.replace("_", " "))
            for pid, signal in det_ids.items():
                if "Positive" not in signal:
                    continue

                expected_dir = "+"
                verifier = VERIFIERS[dataset].get((relation, pid, expected_dir))
                if verifier is None:
                    continue
                if (
                    verifier(head_id, tail_id, head_name, tail_name, adj, id_to_desc)
                    is not True
                ):
                    continue
                key = (relation, pid, expected_dir)
                should_cite[key] += 1
                if (head_id, tail_id, relation, pid, expected_dir) in cited:
                    did_cite[key] += 1

    hdr = f"{'Relation':<35} {'Pat':>5} {'Dir':>3}  {'Should':>7}  {'Cited':>6}  {'Recall':>8}"
    print("\n--- Recall (KG condition holds → did VeriSchema cite it?) ---")
    print(hdr)
    print("─" * len(hdr))

    total_should = total_did = 0
    for key in sorted(should_cite):
        rel, pid, direction = key
        s = should_cite[key]
        d = did_cite[key]
        total_should += s
        total_did += d
        print(f"{rel:<35} {pid:>5} {direction:>3}  {s:>7}  {d:>6}  {d / s:.1%}")

    if total_should:
        print("─" * len(hdr))
        print(
            f"{'Overall':<49}  {total_should:>7}  {total_did:>6}  {total_did / total_should:.1%}"
        )


def parse_args() -> Args:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset", required=True, choices=["wn18rr", "umls", "yago3-10"]
    )
    parser.add_argument("--results", required=True, type=Path)
    parser.add_argument("--rules-dir", required=True, type=Path)
    parser.add_argument("--data-dir", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=None)
    return cast(Args, parser.parse_args())


def main() -> None:
    args = parse_args()

    if not args.results.exists():
        raise FileNotFoundError(f"Results file not found: {args.results}")
    if not args.rules_dir.is_dir():
        raise NotADirectoryError(f"Rules directory not found: {args.rules_dir}")

    logger.info("Dataset  : %s", args.dataset)
    logger.info("Relations: %s", sorted(TARGET_RELATIONS[args.dataset]))

    logger.info("Loading KG adjacency (train + valid + test) ...")
    adj = load_full_adjacency(args.data_dir)

    logger.info("Loading entity metadata ...")
    id_to_name, id_to_desc = load_entity_metadata(args.dataset, args.data_dir)
    for eid in list(adj.keys()):
        id_to_name.setdefault(eid, eid.replace("_", " "))
        id_to_desc.setdefault(eid, "")
    name_to_id: dict[str, str] = {v: k for k, v in id_to_name.items()}

    logger.info("Identifying Deterministic patterns ...")
    det_patterns = load_deterministic_pattern_ids(args.rules_dir, args.dataset)
    n_det = sum(len(v) for v in det_patterns.values())
    logger.info(
        "  %d relations, %d Deterministic pattern IDs total", len(det_patterns), n_det
    )

    logger.info("Parsing and verifying citations ...")
    results = parse_and_verify(
        args.dataset,
        args.results,
        det_patterns,
        id_to_name,
        name_to_id,
        id_to_desc,
        adj,
    )
    logger.info("  Total Deterministic citations found: %d", len(results))

    print_summary(args.dataset, results)

    logger.info("Computing recall ...")
    compute_recall(
        args.dataset,
        args.results,
        det_patterns,
        id_to_name,
        name_to_id,
        id_to_desc,
        adj,
    )

    tag = args.rules_dir.parent.name
    out_path = args.out or OUTPUTS_DIR / f"det_verification_{args.dataset}_{tag}.jsonl"
    OUTPUTS_DIR.mkdir(exist_ok=True)
    with out_path.open("w") as f:
        for r in results:
            f.write(
                json.dumps(
                    {
                        "relation": r.relation,
                        "pattern_id": r.pattern_id,
                        "direction": r.direction,
                        "head_id": r.head_id,
                        "tail_id": r.tail_id,
                        "verified": r.verified,
                    }
                )
                + "\n"
            )
    logger.info("Saved: %s", out_path)


if __name__ == "__main__":
    main()
