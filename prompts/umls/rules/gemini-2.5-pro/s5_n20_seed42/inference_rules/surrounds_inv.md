# Relation Analysis: `surrounds_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is physically located within and enclosed by the Tail entity. This is an inverse spatial relation, meaning the underlying fact is `(Tail, surrounds, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Symmetrical Exclusion

**Signal:** [Negative] — The `surrounds` relation is asymmetric; if the Head surrounds the Tail, it is highly improbable that the Tail also surrounds the Head.

**Confidence:** [High] — This is based on the fundamental, near-universal asymmetry of physical surrounding.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does a `surrounds` edge exist from the Head to the Tail candidate?

**Where to Check:** The outgoing `surrounds` edges from the Head entity.

**Accept if:** An edge `(Head, surrounds, Tail)` is found.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell` for query on `tissue`): In Sample 5, `cell` is a hard negative for the query `(tissue, surrounds_inv, ?)`. The `tissue` entity dictionary shows the disqualifying feature: `- surrounds -> \`cell\`` — Correct answer contrast: The correct answer `body part organ or organ component` has no such `(tissue, surrounds, ...)` edge.

**Rationale:** This pattern identifies candidates that have an inverse spatial relationship with the Head. If the Head is already known to surround the candidate, the candidate cannot also surround the Head. This is a very reliable exclusion criterion.

### Pattern 3.2: Tail's Surrounding Propensity

**Signal:** [Positive] — If a candidate Tail is known to surround entities of the same type as the Head, it is a very strong candidate.

**Confidence:** [High] — This pattern directly verifies the Tail's capability to perform the `surrounds` action on the Head entity type, making it a highly precise indicator.

**Verification Type:** [Deterministic] — This pattern checks for a specific outgoing edge from the candidate Tail.

**Verification Query:** Does the Tail candidate have an outgoing `surrounds` edge to an entity that is identical to, or of the same type as, the Head?

**Where to Check:** The outgoing `surrounds` edges from the candidate Tail entity's dictionary entry.

**Accept if:** An edge `(Tail, surrounds, Head)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`tissue` for query on `cell`): For the query `(cell, surrounds_inv, ?)`, `tissue` is a correct answer. The entity dictionary for `tissue` shows: `- surrounds -> \`cell\`` — Hard Negative contrast: The hard negative `body substance` for the same query has `- surrounds -> \`embryonic structure\``, which does not match the head `cell`.

**Rationale:** This pattern essentially confirms the base relation `(Tail, surrounds, Head)` is a known fact or a common pattern in the graph. It is the most direct and reliable positive structural signal available.

### Pattern 3.3: Part-Of Relationship

**Signal:** [Positive] — If the Head is a component or part of the Tail, the Tail often surrounds the Head as part of its structure.

**Confidence:** [Medium] — This is a strong indicator for compositional hierarchies (e.g., tissues are made of cells), but `part_of` does not always imply surrounding, and this signal is less reliable for non-solid components or at the micro-level where `contains` is more appropriate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `part_of` edge.

**Verification Query:** Does a `part_of` edge exist from the Head to the Tail candidate?

**Where to Check:** The existing relations between the Head and the candidate Tail.

**Accept if:** An edge `(Head, part_of, Tail)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`tissue` for query on `cell`): In Sample 2, for the query `(cell, surrounds_inv, ?)`, `tissue` is a correct answer and has an existing `part_of` relation with the head, indicating `(cell, part_of, tissue)`. — Hard Negative contrast: The hard negative `body substance` for the same query does not have a `part_of` relation with the head `cell`.

**Rationale:** The `part_of` relation is a common proxy for anatomical containment. A whole (`Tail`) is composed of its parts (`Head`) and therefore often physically surrounds them. This pattern captures this common structural encoding.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Scale

**Signal:** [Positive] — This pattern leverages the domain knowledge that anatomical structures are organized in a hierarchy of scale.

**Confidence:** [Medium] — This principle is very reliable in biology, but applying it requires correct identification of the entities' levels in the hierarchy, which can sometimes be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, does the Tail entity represent a higher level of organization that typically contains the Head entity?

**Where to Apply:** Entity names and their general biological meaning. Compare the scale of organization (e.g., molecular, cellular, tissue, organ).

**Accept if:** The Tail is a larger-scale structure than the Head in the standard biological hierarchy (e.g., organ > tissue > cell > cell component).

**Concrete Example:**
- For `[Positive]`: Principle: "Anatomical structures are organized hierarchically by scale." — Correct answer type: For a query `(head=tissue, ...)`, a correct Tail like `body part organ or organ component` is at a higher level of organization. — Hard Negative contrast: A candidate like `cell` would be incorrect because it is at a lower level of organization and cannot surround a tissue.

**Rationale:** This pattern captures the fundamental principle of biological organization that governs this spatial relationship. It is crucial for resolving ambiguities where structural signals are sparse or conflicting (e.g., distinguishing `surrounds` from `contains` at the cellular level) and provides a robust fallback when direct graph evidence is missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates in an inverse relationship.    |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Primary positive pattern; check if the Tail is known to surround the Head. |
| 3    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Apply if 3.2 fails; checks for a `part_of` compositional relationship.     |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback for sparse data or to resolve ambiguity between similar candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 (Symmetrical Exclusion)** is ranked first because it is a high-confidence, deterministic negative filter based on a logical principle of asymmetry. It is the most effective way to prune incorrect candidates.
- **Pattern 3.2 (Tail's Surrounding Propensity)** is ranked second as it is the most direct and reliable positive evidence, checking for a known `(Tail, surrounds, Head)` pattern in the graph.
- **Pattern 3.3 (Part-Of Relationship)** is ranked third. It is a strong positive signal but is less direct than 3.2. The `part_of` relation is a proxy for containment, which is a precondition for surrounding, but it's not as precise as `surrounds` itself.
- **Pattern 4.1 (Hierarchical Scale)** is ranked last. As a general knowledge pattern, it is used to reason about the relationship when direct structural evidence is missing or ambiguous. It reflects the underlying semantics of the domain and is crucial as a fallback or for tie-breaking, but observable graph patterns are preferred when available.