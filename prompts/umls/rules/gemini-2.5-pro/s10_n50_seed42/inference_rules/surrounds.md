# Relation Analysis: `surrounds`

## 1. Basic Properties

**Core Meaning:** The Head entity is an anatomical structure, space, or substance that physically encloses or is located around the Tail entity.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — The existence of the explicit inverse relation `surrounds_inv` is the strongest possible confirmation that the relationship is known to the graph.

**Confidence:** [High] — This is a direct lookup of a pre-computed inverse edge, making it highly reliable if present.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, non-ambiguous edge in the graph.

**Verification Query:** Does the Tail have a `surrounds_inv` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list for an outgoing `surrounds_inv` edge to the Head.

**Accept if:** The edge `(Tail, surrounds_inv, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell`): `- surrounds_inv -> \`body space or junction\`` — Hard Negative contrast: In Sample 2, the hard negative `tissue` does not have a `surrounds_inv` edge to `body space or junction`. Its dictionary entry shows `surrounds -> body substance`, `surrounds -> cell`, `surrounds -> cell component`, but not the required inverse.

**Rationale:** The `surrounds` and `surrounds_inv` relations are logical inverses. If the graph contains `(Tail, surrounds_inv, Head)`, it is direct and explicit evidence for the query `(Head, surrounds, Tail)`. This pattern is highly precise, though it may not have complete coverage if inverse relations are not exhaustively materialized.

### Pattern 3.2: Direct Composition

**Signal:** [Positive] — If the Tail is a known part of the Head, it is very likely to be surrounded by it, as composition implies colocation and enclosure.

**Confidence:** [High] — The `part_of` relation is a fundamental hierarchical relationship in anatomy that strongly correlates with the spatial concept of `surrounds`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `part_of` edge.

**Verification Query:** Does the Tail have a `part_of` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list for an outgoing `part_of` edge to the Head.

**Accept if:** The edge `(Tail, part_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell`): `- part_of -> \`tissue\`` — Hard Negative contrast: In Sample 4, the hard negative `embryonic structure` does not have a `part_of` edge to `tissue`. Its dictionary entry shows `part_of` edges to organisms like `animal` and `human`, but not to `tissue`.

**Rationale:** In anatomy, if entity Y is `part_of` entity X, X often physically surrounds Y. For example, a tissue (X) surrounds its constituent cells (Y). This pattern captures this core compositional principle.

### Pattern 3.3: Direct Containment

**Signal:** [Positive] — The `contains` relation is a very close semantic relative of `surrounds`, often representing the same underlying physical reality.

**Confidence:** [High] — If the Head is explicitly known to contain the Tail, it is strong evidence that it also surrounds it.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `contains` edge.

**Verification Query:** Does the Head have a `contains` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list for an outgoing `contains` edge to the Tail.

**Accept if:** The edge `(Head, contains, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): In the `tissue` dictionary: `- contains -> \`body substance\`` — Hard Negative contrast: In Sample 4, the hard negative `body space or junction` is not the target of a `contains` edge from `tissue`. The `tissue` dictionary does not list `contains -> body space or junction`.

**Rationale:** The `contains` relation directly expresses the idea of one entity being inside another. This is semantically almost identical to `surrounds`, making it a highly reliable positive signal.

### Pattern 3.4: Disqualifying `location_of` Relationship

**Signal:** [Negative] — The `location_of` relation is a more general and less specific spatial relationship than `surrounds`, and its presence appears to be mutually exclusive in the sample data.

**Confidence:** [Medium] — This pattern reliably identifies hard negatives in the samples, but the mutual exclusivity might not be a universal rule. It's a strong heuristic.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `location_of` edge.

**Verification Query:** Does the Head have a `location_of` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list for an outgoing `location_of` edge to the Head.

**Accept if:** The edge `(Head, location_of, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): In the `body part organ or organ component` dictionary: `- location_of -> \`body space or junction\`` — Correct answer contrast: In Sample 1, the correct answer `tissue` is not the target of a `location_of` edge from `body part organ or organ component`.

**Rationale:** The `location_of` relation implies that the Tail is found *at* or *in* the Head, but `surrounds` implies a more specific configuration of physical enclosure. In the provided data, if the weaker `location_of` is asserted, the stronger `surrounds` is not. This makes `location_of` a useful negative signal to prune candidates that are merely co-located rather than surrounded.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Consistent Developmental Stage

**Signal:** [Positive] — This pattern leverages the domain knowledge that anatomical relationships are typically described within a consistent biological context, such as during embryonic development or in a mature organism.

**Confidence:** [Medium] — This is a strong ontological principle, but requires some interpretation of entity names (e.g., recognizing "embryonic" as a stage marker). It's most useful when structural signals are absent or ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, do the Head and Tail entities belong to the same developmental stage (e.g., both embryonic, or both part of a mature structure)?

**Where to Apply:** Entity names and definitions, to determine if they refer to embryonic/developmental stages or mature/fully-formed structures.

**Accept if:** The Head and Tail are both components of a mature anatomy (e.g., organ, tissue, cell), OR both are components of an embryonic anatomy. A mix of mature and embryonic is a negative indicator.

**Concrete Example:**
- For `[Positive]`: Principle: "Anatomical relationships are stage-specific." — Correct answer type: In `(body part organ or organ component, surrounds, tissue)`, both entities are parts of a mature organism. In `(body substance, surrounds, embryonic structure)`, both can be part of the same embryonic context (e.g., amniotic fluid surrounding an embryo). — Hard Negative contrast: For the query `(body part organ or organ component, surrounds, ?)`, the candidate `embryonic structure` is a poor fit because a mature organ does not surround an embryonic structure; rather, it develops from one. The developmental stages are inconsistent.

**Rationale:** This pattern addresses cases not covered by direct structural links, like Sample 1. The structural signal `(tissue, developmental_form_of, organ)` is ambiguous because `embryonic structure` also has it. By reasoning about the life stages, we can infer that a mature organ `surrounds` its constituent `tissue` but does not surround its own `embryonic structure` precursor. This provides a crucial semantic filter.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; most direct evidence.                                  |
| 2    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | Apply early to prune candidates with a weaker spatial relationship.        |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1 fails; `part_of` is a strong proxy for `surrounds`.           |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1/3.2 fail; `contains` is a strong proxy for `surrounds`.       |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or tie-breaker when structural signals are missing/ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the existence of the explicit `surrounds_inv` edge is the most direct and unambiguous evidence possible.
- **Pattern 3.4** is ranked second as a high-precision negative filter. Eliminating unlikely candidates early is efficient. Its medium confidence reflects that it's a heuristic, but a valuable one.
- **Patterns 3.2 and 3.3** are ranked next. They are both high-confidence positive signals based on closely related compositional (`part_of`) and spatial (`contains`) relations. They are extremely reliable when present.
- **Pattern 4.1** is ranked last because it relies on semantic interpretation rather than deterministic graph edges. It is a powerful tool for resolving ambiguity (as in Sample 1) but should be used as a fallback when more direct structural evidence is unavailable.