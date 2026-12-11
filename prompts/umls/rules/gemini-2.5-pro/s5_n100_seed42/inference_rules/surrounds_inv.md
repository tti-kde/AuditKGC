# Relation Analysis: `surrounds_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity physically encloses or is located around the Head entity, corresponding to the base relation `(Tail, surrounds, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Part-Of Relationship

**Signal:** [Negative] — If the candidate Tail is a part of the Head, it cannot physically surround the Head.

**Confidence:** [High] — This follows a fundamental principle of mereology (part-whole relations); a part cannot contain the whole it belongs to.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, single edge type.

**Verification Query:** Does an edge `(Tail, part_of, Head)` exist in the knowledge graph?

**Where to Check:** The outgoing `part_of` edges from the Tail candidate entity.

**Accept if:** An edge `(Tail, part_of, Head)` is found.

**Concrete Example:**
- Hard Negative (`cell` for query `(tissue, surrounds_inv, ?)`): `- part_of -> \`tissue\`` — The candidate `cell` has a `part_of` relationship to the head `tissue`. This disqualifies `cell` because a cell is a component of a tissue and cannot surround it.
- Correct answer contrast: The correct answer `body part organ or organ component` does not have a `part_of` edge pointing to `tissue`.

**Rationale:** This pattern captures a clear hierarchical and spatial impossibility. If entity A is a part of entity B, entity A cannot surround entity B. This is a highly reliable negative signal for filtering out incorrect candidates that are compositionally "smaller" than the head.

### Pattern 3.2: Constituent Relationship

**Signal:** [Positive] — If the Head is a constituent part, developmental form, or derivative of the Tail, it is often physically located within and surrounded by the Tail.

**Confidence:** [High] — These part-whole and developmental relationships are strong proxies for physical containment in an anatomical context.

**Verification Type:** [Semantic] — This pattern combines several different relation types that all point to a similar underlying compositional principle.

**Verification Query:** Does an edge `(Head, part_of, Tail)`, `(Head, developmental_form_of, Tail)`, or `(Head, derivative_of, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing `part_of`, `developmental_form_of`, and `derivative_of` edges from the Head entity.

**Accept if:** Any of the specified edges pointing from the Head to the Tail candidate is found.

**Concrete Example:**
- Correct answer (`tissue` for query `(body substance, surrounds_inv, ?)`): The head `body substance` has an existing relation `derivative_of -> tissue`. From the `body substance` dictionary: `- derivative_of -> \`tissue\`` — Hard Negative contrast: For the same query, the hard negative `body location or region` has no such compositional link from `body substance`.

**Rationale:** This pattern identifies cases where the Head is a known component or product of the Tail. In anatomy, such compositional relationships strongly imply that the Tail (the whole) surrounds the Head (the part). This pattern covers multiple sample cases through different but semantically related edge types.

### Pattern 3.3: Spatial Connection

**Signal:** [Positive] — Direct spatial connections like adjacency or interconnection between the Tail and Head are strong indicators that they are in close proximity, with the Tail often forming a boundary or enclosure for the Head.

**Confidence:** [High] — These relations explicitly model the spatial arrangement that is a prerequisite for the `surrounds` relation.

**Verification Type:** [Semantic] — This pattern combines several relation types that describe spatial proximity.

**Verification Query:** Does an edge `(Tail, adjacent_to, Head)`, `(Tail, connected_to, Head)`, or `(Tail, interconnects, Head)` exist in the knowledge graph?

**Where to Check:** The outgoing `adjacent_to`, `connected_to`, and `interconnects` edges from the Tail candidate entity.

**Accept if:** Any of the specified edges pointing from the Tail candidate to the Head is found.

**Concrete Example:**
- Correct answer (`body space or junction` for query `(cell, surrounds_inv, ?)`): From the `body space or junction` dictionary: `- interconnects -> \`cell\`` — Hard Negative contrast: For the same query, the hard negative `body substance` has no `interconnects`, `adjacent_to`, or `connected_to` edge pointing to `cell`.

**Rationale:** While `surrounds` implies enclosure, relations like `adjacent_to`, `connected_to`, and `interconnects` describe the boundary conditions. A structure that is adjacent to or connected with another can also be the one that surrounds it. This pattern captures this spatial logic.

### Pattern 3.4: Inverse Containment

**Signal:** [Positive] — If the Head entity is known to contain the Tail entity, this can, in specific contexts like fluids, indicate that the Tail surrounds the Head.

**Confidence:** [Medium] — This relationship is counter-intuitive (`Head contains Tail` implying `Tail surrounds Head`) and applies only in specific cases, such as a structure being within a substance.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, single edge type.

**Verification Query:** Does an edge `(Head, contains, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing `contains` edges from the Head entity.

**Accept if:** An edge `(Head, contains, Tail)` is found.

**Concrete Example:**
- Correct answer (`body substance` for query `(embryonic structure, surrounds_inv, ?)`): The head `embryonic structure` has an existing relation `contains -> body substance`. From the `embryonic structure` dictionary: `- contains -> \`body substance\`` — Hard Negative contrast: For the same query, the hard negative `tissue` has no `contains` edge from `embryonic structure`.

**Rationale:** This pattern captures a specific scenario where the Head is a structure that also contains a substance (the Tail), which in turn surrounds the Head (e.g., an embryo contains amniotic fluid, which surrounds it). While not broadly applicable, it is a precise signal when it occurs.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Anatomical Scale Hierarchy

**Signal:** [Positive] — The `surrounds` relation typically holds between a larger-scale anatomical structure (Tail) and a smaller-scale one (Head).

**Confidence:** [Medium] — This principle is a strong heuristic in anatomy but can be ambiguous. It is most useful as a tie-breaker when structural patterns are not decisive.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail candidate a structure of a significantly larger organizational scale than the Head entity?

**Where to Apply:** The anatomical concepts of Head and Tail. The typical hierarchy is Organ > Tissue > Cell > Cell Component. A "significant" difference is often more than one level.

**Accept if:** The Tail is at a higher level in the anatomical scale hierarchy than the Head (e.g., Tail is `tissue`, Head is `cell component`), especially if there is at least one intermediate level (e.g., `cell`).

**Concrete Example:**
- Principle: "In anatomy, larger structures are composed of and surround smaller structures."
- Correct answer type: For the query `(cell component, surrounds_inv, ?)`, the candidate `tissue` is a correct answer. A `tissue` is two levels of scale above a `cell component` (Tissue -> Cell -> Cell Component), making it a plausible container.
- Hard Negative contrast: For the same query, the candidate `cell` is a hard negative. A `cell` is only one level of scale above a `cell component`. This relationship is more accurately described as direct composition (`part_of`) rather than the more distant `surrounds` relation.

**Rationale:** This pattern resolves ambiguity found in structural patterns like `(Head, part_of, Tail)`. In Sample 3, both `tissue` and `cell` are `part_of` super-structures for `cell component`. However, `cell` is the immediate container, a relationship better described by `contains` or `part_of`. `tissue` is a larger, aggregate structure that `surrounds` the cell and its components. This scale-based reasoning provides a crucial distinction that purely structural graph patterns may miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a high-precision filter to eliminate compositionally impossible candidates.         |
| 2    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply to find candidates where the Head is a known constituent of the Tail.                               |
| 3    | 3.3        | [Positive] | [High]     | [Semantic]        | Apply to find candidates that have a direct spatial connection to the Head.                               |
| 4    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | Apply to find candidates in the specific case where a structure (Head) contains a substance (Tail).       |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker when structural patterns are ambiguous (e.g., multiple candidates satisfy Pattern 3.2). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-precision negative filter based on an inviolable logical principle (a part cannot surround its whole). It is extremely effective at pruning the search space.
- **Pattern 3.2** is ranked second as it is a strong, positive structural signal that identifies the common case of compositional containment and covers the most sample cases.
- **Pattern 3.3** is ranked third. It is also a strong, positive structural signal, but it captures a different aspect (spatial connection) and covers slightly fewer cases than 3.2 in the provided samples.
- **Pattern 3.4** is ranked fourth because it is highly specific and covers only one observed case. While precise, its low coverage makes it less of a primary pattern.
- **Pattern 4.1** is ranked last because it relies on external domain knowledge rather than explicit graph structure. It is essential for resolving ambiguities that structural patterns alone cannot (as in Sample 3), but it should only be used after exhausting the more direct evidence from the graph.