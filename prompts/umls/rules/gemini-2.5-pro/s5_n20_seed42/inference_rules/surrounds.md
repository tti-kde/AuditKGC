# Relation Analysis: `surrounds`

## 1. Basic Properties

**Core Meaning:** The Head entity is physically located around the perimeter of, or encloses, the Tail entity in a biological context.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — This is a definitional pattern; the existence of the inverse edge directly confirms the relationship.

**Confidence:** [High] — This is the most reliable structural signal, as it represents the same fact from the perspective of the Tail entity.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have a `surrounds_inv` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** An edge of type `surrounds_inv` from the Tail to the Head is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell` for query `(body space or junction, surrounds, ?)`): `- surrounds_inv -> \`body space or junction\`` — Hard Negative contrast: The hard negative `tissue` does not have a `surrounds_inv -> \`body space or junction\`` edge in its neighbor list.

**Rationale:** The `surrounds_inv` relation is the explicit inverse of `surrounds`. If `(Tail, surrounds_inv, Head)` exists, then `(Head, surrounds, Tail)` must be true by definition. This is the strongest possible structural evidence.

### Pattern 3.2: Tail is Part of Head

**Signal:** [Positive] — If the Tail is a component part of the Head, it is often physically located within and thus surrounded by the Head structure.

**Confidence:** [High] — In anatomical contexts, composition often implies a surrounding relationship. For example, a tissue is composed of cells and surrounds those cells.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a `part_of` relationship, which is a discrete edge in the graph.

**Verification Query:** Does the Tail have a `part_of` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity (or for a `part_of_inv` edge from the Head to the Tail).

**Accept if:** An edge `(Tail, part_of, Head)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell` for query `(tissue, surrounds, ?)`): The sample data for this query shows an existing relation `part_of_inv` from `tissue` to `cell`, which corresponds to the edge `(cell, part_of, tissue)`. — Hard Negative contrast: The hard negative `fully formed anatomical structure` is not a `part_of` `tissue`; typically, the reverse is true (tissue is part of a structure).

**Rationale:** This pattern captures the compositional hierarchy common in biology. Structures are made of smaller parts, and the larger structure (Head) often encapsulates or surrounds its constituent parts (Tail). This is a very strong heuristic for spatial relationships.

### Pattern 3.3: Tail Contains Head

**Signal:** [Negative] — If the Tail entity contains the Head entity, it is logically and physically impossible for the Head to simultaneously surround the Tail.

**Confidence:** [High] — The `contains` relation describes an "inside-out" relationship that is mutually exclusive with `surrounds`. This provides a strong basis for disqualification.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a `contains` edge from the Tail to the Head.

**Verification Query:** Does the Tail have a `contains` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** An edge of type `contains` from the Tail to the Head is found.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction` for query `(tissue, surrounds, ?)`): `- contains -> \`tissue\`` — Correct answer contrast: The correct answer `cell` does not have a `contains -> \`tissue\`` edge; in fact, the reverse is true (tissue contains cells).

**Rationale:** This pattern identifies a logical contradiction. One entity cannot both contain and be surrounded by another. Finding that the candidate (Tail) contains the Head is a reliable reason to reject the candidate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Principle of Anatomical Scale

**Signal:** [Positive] — This pattern favors candidates that are at a smaller anatomical scale or lower level of organization than the head entity.

**Confidence:** [Medium] — While a strong general principle, there can be exceptions or cases where scale is ambiguous (e.g., a substance surrounding a structure). It is less precise than a direct structural link.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on biological principles, is the Head entity at a larger anatomical scale or a higher level of organization than the Tail entity?

**Where to Apply:** The entity types of the Head and Tail. This requires general knowledge of anatomical organization (e.g., cells < tissues < organs < organ systems).

**Accept if:** The Tail entity represents a component or structure that is known to be smaller or at a lower level of organization than the Head entity.

**Concrete Example:**
- For `[Positive]`: Principle: "In anatomy, surrounding structures are generally larger or more organizationally complex than the structures they surround." — Correct answer type: For `(tissue, surrounds, cell)`, a tissue is a higher level of organization composed of many cells. — Hard Negative contrast: For `(tissue, surrounds, body location or region)`, a "body location or region" (e.g., abdomen) is a much larger-scale concept than a "tissue" (e.g., muscle tissue). The scale relationship is inverted, making it an invalid candidate.

**Rationale:** The `surrounds` relation inherently implies a difference in scale or scope. This pattern uses domain knowledge to enforce this fundamental constraint, which is particularly useful for discriminating between candidates when direct structural evidence is sparse or absent. It helps filter out candidates that are "too big" to be surrounded by the head entity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is definitional evidence.                         |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter to disqualify logically impossible candidates. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a strong positive signal when the `part_of` relationship exists.  |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when structural signals are absent or ambiguous.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because the existence of the `surrounds_inv` edge is definitional and provides the most certain confirmation possible from the graph structure.
- **Pattern 3.3 is ranked second** because it is a high-confidence negative filter based on a logical impossibility. Disqualifying invalid candidates early is highly efficient.
- **Pattern 3.2 is ranked third** as it is another high-confidence positive pattern based on the strong `part_of` compositional heuristic in anatomy. It is ranked below the negative filter because confirming a positive is slightly less decisive than definitively ruling one out.
- **Pattern 4.1 is ranked last** because it relies on semantic interpretation (general knowledge) rather than discrete graph structure. While useful for capturing the overall semantics of the relation and handling cases without direct structural links, it is less precise and more open to interpretation than the deterministic structural patterns.