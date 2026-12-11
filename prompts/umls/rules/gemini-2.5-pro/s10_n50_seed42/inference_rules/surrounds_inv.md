# Relation Analysis: `surrounds_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an anatomical structure that physically encloses or is located around the Head entity. This is the inverse of the `surrounds` relation, so `(Head, surrounds_inv, Tail)` is equivalent to `(Tail, surrounds, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Part-Of Relationship

**Signal:** [Positive] — This pattern suggests the Head is a constituent of the Tail, which is a common arrangement when one object surrounds another (e.g., cells are part of a tissue that surrounds them).

**Confidence:** [Medium] — While this hierarchical relationship is a good indicator, it's not sufficient on its own. An entity can be part of another without being surrounded by it in all contexts, and some hard negatives also exhibit this pattern.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does an edge `(Head, part_of, Tail)` exist in the graph?

**Where to Check:** The existing relations between the Head and the candidate Tail.

**Accept if:** The candidate Tail is a destination of a `part_of` edge originating from the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`tissue` for query `(cell, surrounds_inv, ?)`): "Existing relations with Head: [part_of]" — Hard Negative contrast: The hard negative `gene or genome` has an existing relation `part_of_inv`, which corresponds to `(gene or genome, part_of, cell)`, the wrong direction for this pattern.

**Rationale:** This pattern captures the common anatomical principle that a larger structure (Tail) which surrounds a smaller one (Head) often has the smaller one as a `part_of` it. For example, a `tissue` surrounds a `cell`, and a `cell` is `part_of` a `tissue`.

### Pattern 3.2: Inverse Part-Of Relationship (Disqualifier)

**Signal:** [Negative] — If the Tail is a part of the Head, it is physically impossible for the Tail to surround the Head.

**Confidence:** [High] — This pattern identifies a fundamental contradiction in the physical relationship between the two entities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does an edge `(Tail, part_of, Head)` exist in the graph?

**Where to Check:** The existing relations between the Head and the candidate Tail. Look for a `part_of_inv` relation from the perspective of the Head.

**Accept if:** The candidate Tail is the source of a `part_of` edge pointing to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`gene or genome` for query `(cell, surrounds_inv, ?)`): "Existing relations with Head: [part_of_inv]" (This corresponds to the edge `(gene or genome, part_of, cell)`) — Correct answer contrast: The correct answer `tissue` has the relation `part_of`, which corresponds to `(cell, part_of, tissue)`, the opposite direction.

**Rationale:** This pattern acts as a strong disqualifier. An object cannot surround something of which it is a component part. For example, a `gene` is part of a `cell`, so a `gene` cannot surround a `cell`.

### Pattern 3.3: Spatial Proximity Relations

**Signal:** [Positive] — The existence of relations like `contains`, `adjacent_to`, or `connected_to` indicates a close physical arrangement that is semantically very similar to or a prerequisite for the `surrounds` relation.

**Confidence:** [High] — These relations are strong evidence of the kind of direct physical interaction implied by `surrounds`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific set of edge types, which is a binary condition.

**Verification Query:** Does an edge `(Tail, R, Head)` exist in the graph, where R is one of `contains`, `adjacent_to`, or `connected_to`?

**Where to Check:** The existing relations between the Head and the candidate Tail. Look for `contains_inv`, `adjacent_to_inv`, or `connected_to_inv` from the perspective of the Head.

**Accept if:** The candidate Tail is the source of a `contains`, `adjacent_to`, or `connected_to` edge pointing to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component` for query `(tissue, surrounds_inv, ?)`): "Existing relations with Head: [developmental_form_of, adjacent_to_inv, connected_to_inv]" (The latter two correspond to `(body part organ or organ component, adjacent_to, tissue)` and `(body part organ or organ component, connected_to, tissue)`) — Hard Negative contrast: The hard negative `cell` has relations `surrounds` and `part_of_inv`, neither of which match this pattern's criteria.

**Rationale:** The `surrounds` relation describes a specific type of spatial configuration. Other spatial relations pointing from the Tail to the Head, such as `(Tail, contains, Head)` or `(Tail, adjacent_to, Head)`, make it highly probable that `(Tail, surrounds, Head)` is also true.

### Pattern 3.4: Inverse `surrounds` Relationship (Disqualifier)

**Signal:** [Negative] — If the Head is known to surround the Tail, it is logically impossible for the Tail to also surround the Head (unless they are identical, which is not the case in this KG).

**Confidence:** [High] — This is a direct logical exclusion based on the asymmetry of the `surrounds` relation for distinct entities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge, which is a binary condition.

**Verification Query:** Does an edge `(Head, surrounds, Tail)` exist in the graph?

**Where to Check:** The existing relations between the Head and the candidate Tail.

**Accept if:** The candidate Tail is the destination of a `surrounds` edge originating from the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell` for query `(tissue, surrounds_inv, ?)`): "Existing relations with Head: [surrounds, part_of_inv]" (The `surrounds` relation corresponds to the edge `(tissue, surrounds, cell)`) — Correct answer contrast: The correct answer `body part organ or organ component` does not have an existing `surrounds` relation with the head `tissue`.

**Rationale:** This pattern prevents the model from predicting a relation that is the direct inverse of an already existing one. If `(Head, surrounds, Tail)` is true, then `(Tail, surrounds, Head)` must be false.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Anatomical Scale Hierarchy

**Signal:** [Positive] — This pattern leverages the domain knowledge that anatomical structures are organized in a hierarchy of scale, and the `surrounds` relation typically respects this hierarchy.

**Confidence:** [Medium] — This is a strong guiding principle, but "scale" can sometimes be ambiguous (e.g., a `body substance` like blood is pervasive and exists at multiple scales). It is most reliable when comparing discrete structures like organs, tissues, and cells.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail entity a structure of a larger anatomical scale that can plausibly contain or enclose the Head entity?

**Where to Apply:** The entity types of the Head and Tail. Apply the principle that larger structures surround smaller ones (e.g., Organ > Tissue > Cell > Cell Component).

**Accept if:** The Tail represents a higher level of anatomical organization than the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Anatomical structures that surround others are typically of a larger scale or higher level of organization." — Correct answer type: For a query with Head=`tissue`, a correct Tail like `body part organ or organ component` is at a higher level of organization (organs are made of tissues). — Hard Negative contrast: For the same query, a candidate like `cell` is at a lower level of organization (tissues are made of cells) and therefore cannot surround a `tissue`.

**Rationale:** This pattern captures the fundamental organizing principle of anatomy. It provides a robust signal when direct structural edges are missing or ambiguous. It helps filter out candidates that are ontologically at the wrong level of scale to be a "surrounder".

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with an inverse `surrounds` link. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply to disqualify candidates that are a `part_of` the Head.       |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply to find strong positive evidence from other spatial relations.       |
| 4    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply as a positive signal when the Head is a `part_of` the Tail.          |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or confirmation based on anatomical scale.               |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.4, 3.2) should be used first to prune the candidate list. Then, the high-confidence positive pattern (3.3) can identify the most likely candidates. The medium-confidence patterns (3.1, 4.1) are useful for scoring remaining candidates or breaking ties, especially when stronger signals are absent.

**Priority rationale:**

- **Pattern 3.4** is ranked first because it identifies a direct logical contradiction (`(Head, surrounds, Tail)` exists), making it the most precise negative signal.
- **Pattern 3.2** is ranked second as it also identifies a strong physical impossibility (`(Tail, part_of, Head)`). It is slightly less direct than 3.4 but extremely reliable.
- **Pattern 3.3** is ranked third because relations like `contains` and `adjacent_to` are semantically very close to `surrounds`, providing strong positive evidence.
- **Pattern 3.1** is ranked fourth. The `(Head, part_of, Tail)` relationship is a good heuristic but less precise than the spatial relations in 3.3, as it can have false positives.
- **Pattern 4.1** is ranked last. As a General Knowledge pattern, it is less precise than direct structural evidence and serves as a valuable fallback when KG signals are sparse or to provide additional confirmation.