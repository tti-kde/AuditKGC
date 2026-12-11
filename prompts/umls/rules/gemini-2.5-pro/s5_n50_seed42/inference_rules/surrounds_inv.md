# Relation Analysis: `surrounds_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an anatomical structure, space, or substance that physically encloses or is located around the Head entity. This is the inverse of the `surrounds` relation, so `(Head, surrounds_inv, Tail)` is equivalent to `(Tail, surrounds, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Head Surrounds Candidate

**Signal:** [Negative] — This pattern identifies a relationship that is the inverse of the one being sought, and the `surrounds` relation is asymmetric (if A surrounds B, B cannot surround A).

**Confidence:** [High] — This is a strong logical exclusion based on the asymmetry of the physical `surrounds` relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does an edge `(Head, surrounds, Candidate_Tail)` exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an outgoing `surrounds` edge pointing to the Candidate_Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell` in Sample 5): Head is `tissue`. The dictionary for `tissue` shows: `- surrounds -> \`\_\_cell\`` — Correct answer contrast: For the correct answer `body part organ or organ component`, the edge `(tissue, surrounds, body part organ or organ component)` does not exist.

**Rationale:** This pattern enforces the asymmetry of the `surrounds` relation. If the Head is known to surround the candidate, the candidate cannot surround the Head. This is a highly reliable filter for incorrect candidates.

### Pattern 3.2: Head is part_of Candidate

**Signal:** [Positive] — If the Head entity is a constituent part of the Tail candidate, the Tail is a larger structure that likely contains and surrounds the Head.

**Confidence:** [Medium] — This is a strong indicator of containment, but it can sometimes fire for hard negatives that are part of the same hierarchy (e.g., a `cell component` is part of a `cell`, which is part of a `tissue`; both `cell` and `tissue` could be candidates).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `part_of` edge.

**Verification Query:** Does an edge `(Head, part_of, Candidate_Tail)` exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an outgoing `part_of` edge pointing to the Candidate_Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`tissue` in Sample 2): Head is `cell`. The dictionary for `cell` shows: `- part_of -> \`\_\_tissue\`` — Hard Negative contrast: For the hard negative `body substance`, the edge `(cell, part_of, body substance)` does not exist.

**Rationale:** In anatomy, the `part_of` relationship is a primary way to define composition. If a smaller structure is part of a larger one, the larger one physically contains it, making it a strong candidate for the `surrounds` relation.

### Pattern 3.3: Candidate is Spatially Adjacent to Head

**Signal:** [Positive] — Direct spatial relationships like adjacency, connection, or interconnection are strong evidence that the two entities are in close physical proximity, which is a precondition for one surrounding the other.

**Confidence:** [Low] — While this signal correctly identifies some answers, it can also fire for hard negatives that are merely adjacent to the Head but do not surround it. It is less precise than `part_of` and often requires other signals for confirmation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edge types between the Head and the candidate.

**Verification Query:** Does an edge `(Candidate_Tail, R, Head)` exist, where R is one of `adjacent_to`, `connected_to`, or `interconnects`?

**Where to Check:** The outgoing edges from the Candidate_Tail or the corresponding inverse incoming edges to the Head.

**Accept if:** An edge of type `adjacent_to`, `connected_to`, or `interconnects` exists from the Candidate_Tail to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component` in Sample 5): Head is `tissue`. The dictionary for `body part organ or organ component` shows: `- adjacent_to -> \`\_\_tissue\`` — Hard Negative contrast: For the hard negative `body substance`, there is no `adjacent_to`, `connected_to`, or `interconnects` edge from it to `tissue`.

**Rationale:** This pattern captures several types of direct physical contact or linkage. These relationships are semantically close to `surrounds` and can identify correct candidates when a `part_of` link is not present. However, its lower precision means it's best used as a secondary signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Anatomical Scale Hierarchy

**Signal:** [Positive] — This pattern favors candidates that are at a higher level of anatomical organization than the head, reflecting the natural containment hierarchy in biology.

**Confidence:** [Medium] — This is a strong organizing principle in anatomy but can be ambiguous when comparing disparate types (e.g., a substance vs. a structure). It is most effective when comparing entities within a clear compositional hierarchy (component -> cell -> tissue -> organ).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general anatomical knowledge, is the Candidate_Tail a structure of a larger or enclosing scale relative to the Head entity?

**Where to Apply:** The entity types of the Head and Candidate_Tail.

**Accept if:** The Candidate_Tail represents a higher level of biological organization than the Head (e.g., Tail is a tissue, Head is a cell) or serves as a natural container for the Head (e.g., Tail is a body space, Head is a cell).

**Concrete Example:**
- For `[Positive]`: Principle: "Anatomical structures are hierarchical: organs are made of tissues, tissues are made of cells, and cells are made of cell components." — Correct answer type: In Sample 3, for Head `cell component`, the correct Tail `tissue` is at a higher organizational scale. — Hard Negative contrast: The hard negative `cell` is also at a higher scale than `cell component`, but `tissue` is at an even higher scale. This principle helps disambiguate between multiple valid containers by often preferring the more encompassing one specified in the training data.

**Rationale:** The `surrounds` relation is fundamentally about scale and containment. This pattern uses the core principle of anatomical organization to infer this relationship, especially when structural graph patterns are ambiguous or fire for multiple candidates at different scales (e.g., both a cell and a tissue surround a cell component, but the KG may only encode the latter).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a high-precision filter to veto incorrect candidates.                               |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As the primary positive structural signal. A `part_of` relationship is strong evidence for surrounding.     |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To resolve ambiguity when structural patterns are absent or fire for multiple candidates (e.g., a close vs. distant container). |
| 4    | 3.3        | [Positive] | [Low]      | [Deterministic]   | As a lower-confidence signal for spatial proximity when stronger `part_of` evidence is not available.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a definitive negative filter based on logical asymmetry. If it fires, the candidate should be rejected.
- **Pattern 3.2** is ranked second as it checks for the `part_of` relation, which is the strongest and most direct positive structural evidence for containment and surrounding in an anatomical context.
- **Pattern 4.1** is ranked third to provide crucial semantic context. It helps resolve ambiguities inherent in structural patterns, such as when multiple `part_of` or `adjacent_to` candidates exist, by applying the domain principle of organizational scale.
- **Pattern 3.3** is ranked last because the spatial relations it covers (`adjacent_to`, etc.) are weaker and less precise indicators of `surrounds` than `part_of`. It is useful for generating candidates but has a higher risk of firing on hard negatives, requiring confirmation from higher-ranked patterns like 4.1.