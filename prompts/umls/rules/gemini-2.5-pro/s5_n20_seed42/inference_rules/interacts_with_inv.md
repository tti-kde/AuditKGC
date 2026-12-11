# Relation Analysis: `interacts_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity interacts with the Head entity. This implies that a triple `(Tail, interacts_with, Head)` is a valid fact in the knowledge graph.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Existing Forward `interacts_with` Edge

**Signal:** [Negative] — The existence of a forward edge `(Head, interacts_with, Tail)` suggests an asymmetric interaction, where the inverse `(Tail, interacts_with, Head)` is not assumed to be true and is often explicitly false in the dataset.

**Confidence:** [High] — This is a deterministic check against the graph structure. In all sample cases where this pattern fires on a hard negative, it correctly identifies it as an invalid candidate.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge type between the Head and the Tail.

**Verification Query:** Does an `interacts_with` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** An edge `(Head, interacts_with, Tail)` is found.

**Concrete Example:**
- Hard Negative (`human` for head `mammal`): The `mammal` entity's dictionary entry contains the disqualifying forward edge: `- interacts_with -> \`human\`` — Correct answer contrast: For the correct answer `fungus`, the `mammal` entity's dictionary does not contain an edge `- interacts_with -> \`fungus\``.

**Rationale:** The `interacts_with` relation is not always symmetric. If the graph explicitly states `(Head, interacts_with, Tail)`, but does not state the inverse, it's a strong signal that the inverse is not true. The hard negatives consistently demonstrate this pattern, making it a reliable disqualifier.

### Pattern 3.2: Candidate is a Source of Interactions

**Signal:** [Positive] — The query `(Head, interacts_with_inv, Tail)` is equivalent to `(Tail, interacts_with, Head)`. Therefore, a valid Tail must be an entity type that is known to be a source of `interacts_with` relations.

**Confidence:** [Medium] — This is a strong prerequisite for a candidate to be valid, effectively filtering out entire categories of entities that are only ever objects of interactions. However, many hard negatives also satisfy this condition, so it is not sufficient for confirmation on its own.

**Verification Type:** [Deterministic] — This pattern checks for the presence of any outgoing `interacts_with` edges from the candidate Tail.

**Verification Query:** Does the Tail candidate have at least one outgoing `interacts_with` edge to any other entity in the graph?

**Where to Check:** The Tail candidate's list of outgoing neighbors.

**Accept if:** The Tail's neighbor list contains at least one `interacts_with -> ...` edge.

**Concrete Example:**
- Correct answer (`alga` for head `mammal`): `- interacts_with -> \`amphibian\`` — Hard Negative contrast: The `behavior` entity's dictionary entry has no outgoing `interacts_with` edges, making it an implausible source of interaction.

**Rationale:** This pattern establishes a candidate's structural capability to participate as the actor in an `interacts_with` relationship. Entities that are never the source of such an interaction (e.g., concepts, states, behaviors) are correctly filtered out.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Category Consistency

**Signal:** [Positive] — The `interacts_with` relation connects entities within the same broad semantic domain. An organism interacts with another organism, a chemical with another chemical, and a social group with another social group. Interactions between entities from different domains (e.g., an organism and a social group) are not observed.

**Confidence:** [High] — This rule holds true across all sample cases and reflects the fundamental nature of the `interacts_with` relation. It serves as a powerful, high-level filter for plausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and the Tail candidate belong to the same general semantic category (e.g., both are organisms, both are chemicals, or both are social groups)?

**Where to Apply:** Entity names and descriptions to determine their high-level type.

**Accept if:** The Head and Tail can be classified into the same broad domain.

**Concrete Example:**
- Principle: "Entities interact with other entities of a similar fundamental type."
- Correct answer type: For Head `mammal` (an organism), the correct answer `fungus` is also an organism.
- Hard Negative contrast: For Head `mammal` (an organism), the hard negative `behavior` is an action/concept, not an organism. This cross-domain pairing is implausible.

**Rationale:** This pattern captures the ontological constraints on the `interacts_with` relation. It provides a robust way to prune the search space to only include semantically compatible candidates, which is a signal that purely structural or textual patterns might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with an existing forward edge. |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply to ensure the candidate is in the same semantic domain as the head.  |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply as a general filter to ensure the candidate can be a source of interaction. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a high-precision, deterministic rule for disqualifying candidates. Its presence in the hard negatives is a strong indicator of an asymmetric relationship, making it the most reliable signal for exclusion.
- **Pattern 4.1 is ranked second** because it provides a powerful semantic filter that defines the valid space of candidates. Ensuring the head and tail are from the same domain (e.g., both organisms) is a fundamental prerequisite that is more discriminative than just checking for structural capability.
- **Pattern 3.2 is ranked third** because while it is a necessary condition (a valid tail must be able to interact), it is not sufficient. Many plausible but incorrect candidates also satisfy this rule. It serves as a good baseline filter but has lower precision than the other two patterns.