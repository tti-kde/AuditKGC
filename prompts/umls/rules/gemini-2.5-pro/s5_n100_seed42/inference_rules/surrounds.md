# Relation Analysis: `surrounds`

## 1. Basic Properties

**Core Meaning:** The Head entity is a larger anatomical structure, space, or substance that spatially encloses or is located around the Tail entity, which is typically a smaller constituent part.

---

## 2. Textual Patterns

N/A

**Rationale:** The entity names (e.g., `tissue`, `cell`, `body part organ or organ component`) are labels for concepts. The relationship between them is not determined by textual features like substrings or keywords within their names or definitions, but by their ontological and biological roles. The core logic relies on understanding the hierarchy of these concepts, which is addressed by structural and general knowledge patterns.

---

## 3. Structural Patterns

### Pattern 3.1: `contains` Relation as Proxy

**Signal:** [Positive] — If the Head is explicitly known to contain the Tail, it is very likely that it also surrounds it, as these are semantically overlapping spatial relations.

**Confidence:** [High] — The `contains` relation is a very strong and direct indicator for `surrounds`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does an existing edge `(Head, contains, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `contains` edge pointing to the Tail candidate.

**Accept if:** The triple `(Head, contains, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance` for query `(tissue, surrounds, ?)`): `tissue` dictionary: `- contains -> \`body substance\`` — Hard Negative contrast: For the same query, the hard negative `embryonic structure` is not a target of a `contains` edge from `tissue`. The `tissue` dictionary does not list `contains -> \`embryonic structure\``.

**Rationale:** The `contains` relationship is a strong semantic subset of `surrounds`. If a structure contains a substance, it must, by definition, surround it. This pattern captures explicit containment facts to infer surrounding.

### Pattern 3.2: Inverse `part_of` Relation

**Signal:** [Positive] — If the Tail entity is a known part of the Head entity, it implies the Head is a larger whole that encompasses and thus surrounds the Tail.

**Confidence:** [High] — The part-whole relationship is a fundamental organizing principle in anatomy and directly implies the spatial arrangement of surrounding.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does an existing edge `(Tail, part_of, Head)` exist in the graph?

**Where to Check:** The Tail candidate's neighbor list for an outgoing `part_of` edge pointing to the Head entity.

**Accept if:** The triple `(Tail, part_of, Head)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell` for query `(tissue, surrounds, ?)`): `cell` dictionary: `- part_of -> \`tissue\`` — Hard Negative contrast: For the same query, the hard negative `fully formed anatomical structure` does not have a `part_of -> \`tissue\`` edge in its dictionary entry.

**Rationale:** This pattern leverages the explicit compositional hierarchy in the graph. If B is a part of A, then A (the whole) necessarily surrounds B (the part). This is a core structural inference for spatial relations.

### Pattern 3.3: `developmental_form_of` Relation

**Signal:** [Positive] — If the Tail is a developmental precursor to the Head, it implies a compositional relationship where the mature structure (Head) is formed from and surrounds its formative tissue (Tail).

**Confidence:** [Medium] — This is a more specific biological inference than `part_of`, but when present, it strongly suggests a compositional and spatial relationship. Its confidence is medium because it's an indirect indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does an existing edge `(Tail, developmental_form_of, Head)` exist in the graph?

**Where to Check:** The Tail candidate's neighbor list for an outgoing `developmental_form_of` edge pointing to the Head entity.

**Accept if:** The triple `(Tail, developmental_form_of, Head)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`tissue` for query `(body part organ or organ component, surrounds, ?)`): `tissue` dictionary: `- developmental_form_of -> \`body part organ or organ component\`` — Hard Negative contrast: For the same query, the hard negative `cell` does not have a `developmental_form_of` edge pointing to `body part organ or organ component`.

**Rationale:** This pattern captures a specific type of part-whole relationship rooted in embryology. A structure that develops from another implies that the precursor is a constituent part, and therefore is surrounded by the final structure.

### Pattern 3.4: `interconnects` Relation from a Space

**Signal:** [Positive] — If the Head is a space or junction that interconnects instances of the Tail, it must exist between and around them, which is a form of surrounding.

**Confidence:** [High] — The function of interconnecting objects from a space is semantically equivalent to surrounding them.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does an existing edge `(Head, interconnects, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `interconnects` edge pointing to the Tail candidate.

**Accept if:** The triple `(Head, interconnects, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell` for query `(body space or junction, surrounds, ?)`): `body space or junction` dictionary: `- interconnects -> \`cell\`` — Hard Negative contrast: For the same query, the hard negative `tissue` is not a target of an `interconnects` edge from `body space or junction`.

**Rationale:** This pattern is specific to cases where the Head is a space. For a space to connect a collection of objects (like cells), it must occupy the volume around and between them, which is the definition of surrounding.

### Pattern 3.5: Tail is a Spatial Concept

**Signal:** [Negative] — A physical object cannot surround a conceptual space; rather, the space is defined by the boundaries of physical objects. This indicates an incorrect relationship type.

**Confidence:** [High] — This is a strong ontological constraint. The `surrounds` relation typically applies to one physical entity enclosing another, not a physical entity enclosing a concept.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does the Tail have an `isa -> spatial concept` edge?

**Where to Check:** The Tail candidate's neighbor list for an `isa` edge.

**Accept if:** The triple `(Tail, isa, spatial concept)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction` for query `(body part organ or organ component, surrounds, ?)`): `body space or junction` dictionary: `- isa -> \`spatial concept\`` — Correct answer contrast: The correct answer `tissue` for that query has `isa -> physical object` and `isa -> anatomical structure`, but not `isa -> spatial concept`.

**Rationale:** This pattern acts as a type-checking filter. The `surrounds` relation implies a container (Head) and a physical content (Tail). A `spatial concept` is not physical content and therefore cannot be "surrounded" in this context, making it a reliable negative indicator.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Adjacent Levels in Anatomical Hierarchy

**Signal:** [Positive] — This pattern supports the candidate because the `surrounds` relation in this KG primarily connects entities that are at adjacent levels of biological organization.

**Confidence:** [High] — This is a fundamental principle of how anatomical knowledge is structured and is a very reliable way to reason about this relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail entity a direct constituent part of the Head entity, representing an adjacent lower level in the anatomical hierarchy (e.g., organ -> tissue, tissue -> cell)?

**Where to Apply:** The entity names, which represent levels of biological organization. The hierarchy is generally Organ > Tissue > Cell > Cell Component. Substances and spaces are considered in relation to the structures they are in or around.

**Accept if:** The Head and Tail represent adjacent levels in the hierarchy of scale/composition. For example, an organ surrounds a tissue, but is less likely to have a direct `surrounds` link to a cell (which is two levels down).

**Concrete Example:**
- For `[Positive]`: Principle: "The `surrounds` relation connects entities at adjacent levels of anatomical organization." — Correct answer type: For `(body part organ or organ component, surrounds, tissue)`, organs are directly composed of tissues, making them adjacent levels. — Hard Negative contrast: For the query `(body part organ or organ component, surrounds, ?)`, the candidate `cell` is a hard negative. While an organ contains cells, the relationship is mediated by `tissue`. `organ` and `cell` are not adjacent levels, so a direct `surrounds` link is disfavored.

**Rationale:** This pattern captures the core organizing principle behind the `surrounds` relation in this dataset. The graph appears to model only the most direct `surrounds` relationships, which correspond to adjacent rungs on the ladder of biological composition. This explains why `(organ, surrounds, tissue)` is correct but `(organ, surrounds, cell)` is not, providing a powerful filter that structural patterns alone may not capture. It is essential for cases like Sample 3 (`body substance` surrounds `embryonic structure`), where the relationship is one of immediate environment, which is a form of adjacency.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.5        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are non-physical `spatial concept`s.                     |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Head has a direct `contains` edge to the Tail. This is a near-synonym for `surrounds`.           |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When the Tail has a direct `part_of` edge to the Head. This indicates a direct compositional relationship.  |
| 4    | 3.4        | [Positive] | [High]     | [Deterministic]   | Specifically when the Head is a space; an `interconnects` edge is a strong signal for surrounding.        |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When a `developmental_form_of` edge exists, providing a biological basis for a compositional relationship. |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | As a general rule, especially when no direct structural patterns fire, or to resolve ties between candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.5** is ranked first because it is a high-confidence, deterministic negative filter. Eliminating invalid candidates early is highly efficient.
- **Patterns 3.1, 3.2, and 3.4** are ranked next. They are all high-confidence, deterministic, positive signals based on direct graph evidence. `contains` is ranked highest among them as it is the most semantically similar to `surrounds`.
- **Pattern 3.3** is ranked below the other positive structural patterns because its connection to `surrounds` is slightly more inferential (developmental path implies composition), making it high-precision but perhaps less direct than `part_of` or `contains`.
- **Pattern 4.1** is ranked last. As a `[Semantic]` general knowledge pattern, it is the most powerful in terms of explanatory coverage but the least precise in application. It serves as the essential fallback and theoretical foundation when the more concrete structural patterns do not apply, or to discriminate between multiple candidates that pass the structural checks.