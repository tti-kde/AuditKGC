# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a constituent part of the Tail (the Tail is the "whole" that contains the Head).

---

## 2. Textual Patterns

### Pattern 2.1: Implicit or Explicit Component Identification

**Signal:** [Positive] — The Head's definition identifies it as a component, segment, or substance belonging to the Tail.

**Confidence:** [High] — Definitions in structured knowledge bases frequently encode the part-whole relationship through descriptive membership.

**Verification Type:** [Semantic] — Requires interpreting whether the Head's description logically places it inside the Tail.

**Verification Query:** Does the Head's definition contain words or phrases that characterize it as a constituent, member, or substance of the Tail?

**Where to Look:** Examine the `Description` field of the Head entity.

**Accept if:** The Head's definition uses language such as "part of [Tail]", "substance of a [Tail]", "extension of [Tail]", or describes the Head as a specific item produced by the Tail.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__horseshoe_falls_NN_1`): "a part of Niagara Falls" — Hard Negative contrast: `__niagara_river_NN_1` does not describe itself as a part of the falls.
- For `[Positive]`: Correct answer (`__chromatin_granule_NN_1`): "the readily stainable substance of a cell nucleus" — Hard Negative contrast: `__cytoplasm_NN_1` is defined by what it *excludes* (the nucleus).

**Rationale:** This is a highly reliable signal because the `_has_part` (and its inverse) relation is fundamentally a semantic meronymy that is often explicitly stated in natural language definitions.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Domain Context

**Signal:** [Positive] — The Head and the Tail are linked by a shared neighboring entity that defines their common domain.

**Confidence:** [Medium] — While common in organized hierarchies (geology, systems), it is not universal across all biological or geographical entries.

**Verification Type:** [Semantic] — Requires checking for the existence of a shared neighbor in the graph.

**Verification Query:** Do the Head and the Candidate share at least one common neighbor in the entity dictionary?

**Where to Check:** Compare the `Neighbors` lists of the Head and the Candidate.

**Accept if:** There is at least one entity ID present in the neighbor list of both the Head and the Candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__sea_NN_1` and `__hydrosphere_NN_1`): `- _hypernym -> \`__water_NN_2\`` and `- _has_part -> \`__water_NN_2\`` — Hard Negative contrast: `__lithosphere_NN_1` shares no neighbors with `__sea_NN_1`.
- For `[Positive]`: Correct answer (`__period_NN_4` and `__geological_era_NN_1`): `- _hypernym -> \`__geological_time_NN_1\`` — Hard Negative contrast: `__phanerozoic_eon_NN_1` does not share this neighbor.

**Rationale:** Entities within the same hierarchical branch (e.g., various geological divisions or parts of a technical system) often share a common hypernym or a common categorical anchor in the graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Immediate Hierarchical Step

**Signal:** [Positive] — The Tail represents the immediate superordinate unit in a standard hierarchical scale.

**Confidence:** [High] — In taxonomies, geological scales, and organizational structures, the "whole" is almost always the next discrete level of granularity above the "part."

**Verification Type:** [Semantic] — Requires applying domain reasoning to determine the relative rank of the entities.

**Verification Query:** Is the Tail the logical immediate container (the "parent" unit) of the Head in a standard professional or scientific classification?

**Where to Apply:** Consider the entity types (e.g., geological time units, anatomical structures, political geography) and apply the principle of discrete hierarchical levels.

**Accept if:** The Tail is the immediate level of aggregation for the Head (e.g., Era > Period, State > Valley, Year > Decade), and the Tail is not a "grandparent" unit or a lateral sibling/type.

**Concrete Example:**
- For `[Positive]`: Principle: "Geological time is organized into a strict hierarchy of Eon $\rightarrow$ Era $\rightarrow$ Period." — Correct answer type: "A Period is contained within an Era." — Hard Negative contrast: "An Eon is a higher-order unit that contains the Era, making it a 'grandparent' rather than the immediate container."
- For `[Positive]`: Principle: "Biological nerves are collections of fibers." — Correct answer type: "A nerve fiber is part of a nervous bundle (nervus)." — Hard Negative contrast: "A sensory nerve is a specific subtype of nerve, not the container of the fiber."

**Rationale:** This pattern is crucial for disambiguating between correct answers and "graph-structural" hard negatives that are either too high in the hierarchy (grandparents) or represent specialized subtypes (siblings/hyponyms) rather than containers.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.1 | [Positive] | [High] | [Semantic] | Primary discriminator: use whenever the Head's definition is available. |
| 2 | 4.1 | [Positive] | [High] | [Semantic] | Use to refine candidates and eliminate "grandparent" or "subtype" errors. |
| 3 | 3.1 | [Positive] | [Medium] | [Semantic] | Use as confirmation when textual signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- Pattern 2.1 is ranked first because explicit part-whole language in a definition is the most direct and unambiguous evidence of the `_has_part_inv` relation.
- Pattern 4.1 is ranked second because it provides a powerful logical constraint that effectively filters out the most common types of hard negatives (hierarchical jumps and category mismatches) when textual evidence is thin.
- Pattern 3.1 is ranked third because while structurally useful, it is less universally applicable and requires careful interpretation to avoid false positives among co-hyponyms.