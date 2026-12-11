# Relation Analysis: `surrounds`

## 1. Basic Properties

**Core Meaning:** The Head entity is an anatomical structure, space, or substance that physically encloses or is situated all around the Tail entity.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Hierarchical Containment (Part-Of)

**Signal:** [Positive] — If the Tail is a constituent part of the Head, the Head must physically surround it.

**Confidence:** [High] — The `part_of` relation in anatomy is a strong indicator of physical composition, which implies a surrounding relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, explicit edge in the graph.

**Verification Query:** Does an edge `(Tail, part_of, Head)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** The Tail has a `part_of` edge pointing to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell`): `- part_of -> \`tissue\`` — Hard Negative contrast: For the query `(tissue, surrounds, ?)`, the hard negative `embryonic_structure` does not have a `part_of` edge to `tissue`.

**Rationale:** This pattern captures the fundamental principle of anatomical organization where a larger structure (Head) is composed of smaller structures (Tail). For example, a `tissue` (Head) is made of `cell`s (Tail), so the tissue surrounds the cells.

### Pattern 3.2: Direct Containment (Contains)

**Signal:** [Positive] — The `contains` relation is semantically very close to `surrounds`, often used interchangeably for physical inclusion.

**Confidence:** [High] — If the graph explicitly states that the Head contains the Tail, it is very strong evidence that the Head surrounds the Tail.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, explicit edge in the graph.

**Verification Query:** Does an edge `(Head, contains, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has a `contains` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): In the context of query `(tissue, surrounds, ?)`, the `tissue` entity dictionary shows: `- contains -> \`body substance\`` — Hard Negative contrast: For the same query, `tissue` has no `contains` edge to the hard negative `fully formed anatomical structure`.

**Rationale:** This pattern identifies cases where the surrounding relationship is already encoded using the `contains` predicate. For example, a `tissue` (Head) contains `body substance` (Tail, e.g., interstitial fluid), which means it surrounds it.

### Pattern 3.3: Inverse Containment Exclusion

**Signal:** [Negative] — If the Tail contains the Head, it is logically impossible for the Head to surround the Tail.

**Confidence:** [High] — This is a strong logical constraint. The `contains` relationship is asymmetric and implies a specific container/contained direction that opposes `surrounds`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, explicit edge that disqualifies the candidate.

**Verification Query:** Does an edge `(Tail, contains, Head)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** The Tail has a `contains` edge pointing to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): For query `(tissue, surrounds, ?)`, the `body space or junction` dictionary shows: `- contains -> \`tissue\`` — Correct answer contrast: The correct answer `cell` does not have a `contains` edge pointing to `tissue`.

**Rationale:** This pattern acts as a powerful filter. For example, if a `body space or junction` (Tail) is known to contain a `tissue` (Head), then the tissue cannot surround the space.

### Pattern 3.4: Adjacency Exclusion

**Signal:** [Negative] — The `adjacent_to` relation implies being "next to" or "beside," which is distinct from and often mutually exclusive with "surrounding."

**Confidence:** [High] — An entity that is adjacent to another is touching it at a boundary, not enclosing it. This is a strong disqualifying signal.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge that indicates a non-surrounding spatial relationship.

**Verification Query:** Does an edge `(Head, adjacent_to, Tail)` or `(Tail, adjacent_to, Head)` exist in the knowledge graph?

**Where to Check:** The outgoing `adjacent_to` edges from both the Head and the Tail candidate.

**Accept if:** An `adjacent_to` edge exists in either direction between the Head and the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): For query `(body part organ or organ component, surrounds, ?)`, the `body part organ or organ component` dictionary shows: `- adjacent_to -> \`body space or junction\`` — Correct answer contrast: The correct answer `tissue` has no `adjacent_to` relationship with `body part organ or organ component`.

**Rationale:** This pattern leverages a competing spatial relation. If two anatomical structures are merely adjacent, one does not surround the other. This effectively prunes candidates that are neighbors but not in a containment relationship.

### Pattern 3.5: Spatial Interconnection

**Signal:** [Positive] — If a Head (typically a space) interconnects a collection of Tails (typically cells), it must exist in the space around and between them.

**Confidence:** [Medium] — This is a specific but reliable pattern for spaces and junctions. `interconnects` strongly implies a surrounding or "in-between" configuration.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, explicit edge in the graph.

**Verification Query:** Does an edge `(Head, interconnects, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an `interconnects` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell`): For query `(body space or junction, surrounds, ?)`, the `body space or junction` dictionary shows: `- interconnects -> \`cell\`` — Hard Negative contrast: For the same query, `body space or junction` has no `interconnects` edge to the hard negative `tissue`.

**Rationale:** This pattern is crucial for relationships involving spaces. For example, an intercellular `body space or junction` (Head) interconnects `cell`s (Tail), meaning it occupies the space surrounding them.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Principle of Anatomical Hierarchy

**Signal:** [Positive] — This pattern is based on the biological principle that complex structures are composed of simpler, smaller components which they necessarily surround.

**Confidence:** [Medium] — This principle is broadly true in anatomy but can be ambiguous without explicit `part_of` edges. It serves as a good semantic fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Head entity at a higher level of anatomical organization than the Tail entity?

**Where to Apply:** Entity names and types. Compare the scale and complexity of the Head and Tail concepts.

**Accept if:** The Head represents a higher-order structure (e.g., organ, tissue) and the Tail represents a constituent component (e.g., tissue, cell, cell component).

**Concrete Example:**
- For `[Positive]`: Principle: "In anatomy, composite structures surround their constituent parts." — Correct answer type: A `tissue` is a known constituent part of a `body part organ or organ component`. — Hard Negative contrast: A `body space or junction` is typically adjacent to or within an organ, not a constituent part of its structure in the same way a tissue is.

**Rationale:** This pattern generalizes the structural `part_of` rule. When an explicit `part_of` edge is missing, a human can still infer that an organ surrounds tissue, or a tissue surrounds cells, based on the definition of these anatomical terms.

### Pattern 4.2: Principle of Physical Plausibility

**Signal:** [Positive] — This pattern relies on basic physical reasoning about what can contain what.

**Confidence:** [Low] — This is a highly semantic and potentially subjective judgment, but it can resolve cases not covered by strict hierarchies, such as a fluid surrounding a solid structure.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the physical properties of the entities, is it plausible for the Head to physically envelop the Tail?

**Where to Apply:** Entity names and types. Reason about the likely physical state (solid, liquid, space) and relative configuration of the Head and Tail.

**Accept if:** The Head is a structure, space, or fluid that can plausibly act as a container or matrix for the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "A fluid substance can surround a solid anatomical structure during development." — Correct answer type: A `body substance` like amniotic fluid is known to surround an `embryonic structure`. — Hard Negative contrast: It is not physically plausible for a `body substance` to surround a `gene or genome` directly; genes are contained within cells, which are within tissues. The scale and mechanism of containment are incorrect.

**Rationale:** This pattern handles cases that defy simple `part_of` logic, like `(body substance, surrounds, embryonic structure)`. It allows for reasoning based on the physical nature of the entities (fluid surrounding a solid) rather than just their place in an organizational hierarchy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates where the containment is reversed. |
| 2    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply to disqualify candidates that are merely adjacent, not surrounding. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Tail is a known `part_of` the Head.                               |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | When the Head is known to `contain` the Tail.                              |
| 5    | 3.5        | [Positive] | [Medium]   | [Deterministic]   | For queries where the Head is a space/junction.                            |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | When no high-confidence structural patterns fire; check for hierarchy.     |
| 7    | 4.2        | [Positive] | [Low]      | [Semantic]        | As a final check for physical plausibility, especially for non-solid Heads. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.3, 3.4):** The negative, deterministic patterns (`Inverse Containment`, `Adjacency Exclusion`) are ranked highest because they are based on strong logical or semantic oppositions. They provide highly precise, unambiguous disqualifications and should be checked first to prune the candidate set.
- **Rank 3 & 4 (3.1, 3.2):** The core positive structural patterns (`Hierarchical Containment`, `Direct Containment`) are next. `part_of` and `contains` are fundamental to the meaning of `surrounds` and are extremely reliable signals.
- **Rank 5 (3.5):** `Spatial Interconnection` is also a high-confidence structural pattern but is more specialized for certain entity types (spaces/junctions), so it is ranked just below the more general containment patterns.
- **Rank 6 (4.1):** The `Anatomical Hierarchy` GK pattern is the first fallback. It generalizes the logic of Pattern 3.1 (`part_of`) to cases where the edge is not explicit but the hierarchy is clear from domain knowledge. It is less precise than a direct structural link.
- **Rank 7 (4.2):** The `Physical Plausibility` GK pattern is the final fallback. It is the most abstract and requires the most semantic reasoning, making it lower confidence but useful for catching valid cases (like fluid surrounding a structure) that don't fit a neat hierarchical model.