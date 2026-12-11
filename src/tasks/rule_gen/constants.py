"""Shared constants for the rule generation pipeline."""

# Relations where (A, rel, B) ⟺ (B, rel, A) holds for ~100% of triples
SYMMETRIC_RELATIONS: dict[str, frozenset[str]] = {
    "wn18rr": frozenset({"_derivationally_related_form", "_similar_to", "_verb_group"}),
    "umls": frozenset({"degree_of"}),
    "yago3-10": frozenset({"hasNeighbor", "isMarriedTo"}),
}
