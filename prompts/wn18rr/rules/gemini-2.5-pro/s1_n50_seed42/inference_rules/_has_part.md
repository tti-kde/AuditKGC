# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head entity is a whole object, and the Tail entity is a component or constituent part of that whole.

---

## 2. Textual Patterns

### Pattern 2.1: Incompatible Context in Definition

**Signal:** [Negative] — This pattern identifies candidates that are explicitly defined as parts of a different, incompatible type of object, making them incorrect parts for the Head.

**Confidence:** [High] — An explicit mention of an incompatible whole in the part's definition is a very strong disqualifying signal.

**Verification Type:** [Semantic] — It requires interpreting whether the context mentioned in the Tail's definition (e.g., "boat") is compatible with the Head entity (e.g., "chair").

**Verification Query:** Does the Tail's definition describe it as a part of an object or system that is semantically inconsistent with the Head entity?

**Where to Look:** The Tail's entity definition.

**Accept if:** The Tail's definition contains a word or phrase indicating it belongs to a whole object of a different category than the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__tholepin_NN_1`): "a holder attached to the gunwale of a **boat** that holds the oar in place and acts as a fulcrum for rowing" — Correct answer contrast: The definition for the correct answer `__leg_NN_3` ("one of the supports for a piece of **furniture**") refers to a category ("furniture") that is compatible with the Head `__chair_NN_1`.

**Rationale:** Parts are typically defined by the context of their whole. If a candidate part's definition places it in a context that is clearly different from the Head entity's context (e.g., a boat part for a chair), it cannot be a correct part.

---

## 3. Structural Patterns

### Pattern 3.1: Subtype-Specific Part

**Signal:** [Negative] — This pattern identifies parts that belong to specific subtypes of the Head, but not to the general Head concept itself.

**Confidence:** [High] — If a part is only ever associated with specific hyponyms of the Head, it strongly suggests it's not a part of the general category.

**Verification Type:** [Deterministic] — This pattern checks for a specific structural configuration: a path from the Tail to a hyponym of the Head.

**Verification Query:** Does the candidate Tail have an `_has_part_inv` edge to an entity that is a direct hyponym of the Head (i.e., an entity `E` for which the edge `(E, _hypernym, Head)` exists)?

**Where to Check:** The `_has_part_inv` neighbors of the candidate Tail and the `_hypernym_inv` neighbors of the Head.

**Accept if:** The set of the Tail's `_has_part_inv` neighbors has a non-empty intersection with the set of the Head's `_hypernym_inv` neighbors.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__stave_NN_3`): `- _has_part_inv -> \`\_\_folding_chair_NN_1\`` — Correct answer contrast: The Head `__chair_NN_1` has `__folding_chair_NN_1` as a hyponym (`_hypernym_inv`). The correct answer `__leg_NN_3` has no `_has_part_inv` edges to any of `__chair_NN_1`'s hyponyms.

**Rationale:** In many ontologies, a general concept (e.g., chair) only has its most essential parts. Optional parts or parts that define a subtype (e.g., rockers for a rocking chair) are linked to the subtype, not the general concept. This pattern detects such subtype-specific parts and flags them as incorrect for the general Head.

### Pattern 3.2: Sibling Part Domain Consistency

**Signal:** [Positive] — This pattern suggests that a candidate is a good part if it is also known to be a part of other objects that are similar to the Head.

**Confidence:** [Medium] — This is a strong indicator of semantic coherence, but "semantic similarity" can be broad, and some parts can be used across different domains.

**Verification Type:** [Semantic] — It requires judging the semantic similarity between the Head and the other "wholes" that the candidate Tail is a part of.

**Verification Query:** Does the candidate Tail have existing `_has_part_inv` edges to other entities that belong to the same general semantic category as the Head?

**Where to Check:** The `_has_part_inv` neighbors of the candidate Tail.

**Accept if:** The candidate Tail is a known part of other objects, and those objects are semantically related to the Head (e.g., all are furniture, all are vehicles).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__leg_NN_3`): `- _has_part_inv -> \`\_\_grand_piano_NN_1\`` and `- _has_part_inv -> \`\_\_table_NN_2\`` — Hard Negative contrast: The hard negative `__baluster_NN_1` has `- _has_part_inv -> \`\_\_handrail_NN_1\``. The "wholes" for `__leg_NN_3` (piano, table) are in the "furniture" category, consistent with the Head `__chair_NN_1`. The whole for `__baluster_NN_1` (handrail) is architectural, which is inconsistent.

**Rationale:** Parts often have a consistent functional domain. A part of a piece of furniture is likely to also be a part of other furniture, not a part of a boat. This pattern leverages existing part-whole relationships to infer the candidate's domain and check for consistency with the Head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hypernymy/Meronymy Conflict

**Signal:** [Negative] — This pattern prevents inferring a part-whole relationship when a more appropriate class-subclass relationship exists or is implied.

**Confidence:** [High] — The confusion between "is-a" (hypernymy) and "has-a" (meronymy) is a common modeling error. Explicitly penalizing this confusion is a reliable heuristic.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires reasoning about whether the Head "is a type of" the Tail.

**Verification Query:** Can the Head entity be reasonably considered a specific type of the Tail entity?

**Where to Apply:** The names and definitions of the Head and Tail, and any existing `_hypernym` relations in the graph involving the Head or similar entities.

**Accept if:** There is strong evidence that the Head is a hyponym of the Tail (e.g., Head's definition says it "is a" Tail, or a `_hypernym` link exists between the Head and the Tail or a synonym of the Tail).

**Concrete Example:**
- For `[Negative]`: Principle: "An object cannot simultaneously be a *type of* something and also *have* that same something as a part in a non-recursive way." — Hard Negative type: The hard negative `__seat_NN_4` is problematic because the Head `__chair_NN_1` is defined as "a seat for one person..." and is linked via `_hypernym` to `__seat_NN_3`. This establishes that a chair IS-A seat. Therefore, asserting that a chair HAS-A seat is a conflicting and less precise relationship. — Correct answer contrast: A chair is not a type of leg (`__leg_NN_3`), so there is no conflict.

**Rationale:** Ontologies strive for clarity. If a `chair` is already defined as a type of `seat`, adding a `_has_part` relation between them creates ambiguity. This pattern assumes the ontology prefers the `_hypernym` relation in such cases and treats the `_has_part` candidate as incorrect to avoid this conflict. This specifically addresses the difficult case of `__seat_NN_4`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a strong structural filter for subtype-specific parts. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply; a strong filter based on incompatible definitions.           |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply to filter candidates that create a hypernymy/meronymy conflict.      |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Apply to score remaining candidates based on domain consistency.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, structural rule that is highly precise for filtering out parts that belong only to subtypes, a common source of hard negatives for this relation.
- **Pattern 2.1** is ranked second. It is another high-confidence negative filter that uses explicit, though semantic, evidence from definitions to disqualify candidates from incompatible domains.
- **Pattern 4.1** is ranked third. It is a crucial logical filter that resolves the common and difficult ambiguity between IS-A and HAS-A relationships. It is ranked below the more direct structural/textual evidence but is essential for ontological consistency.
- **Pattern 3.2** is ranked last. It is a positive pattern used for scoring and confirming candidates that have passed the negative filters. Its semantic nature makes it less precise than the negative filters, so it is best used to rank plausible candidates rather than for initial filtering.