# Relation Analysis: `part_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a component, constituent, or substructure of the Tail entity, or a condition that occurs within the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Abnormality in Organism

**Signal:** [Positive] — This pattern captures the usage of `part_of` to mean "occurs in" or "is a condition of", where an abnormality is linked to the organism type it affects.

**Confidence:** [High] — This is a very consistent pattern across samples involving abnormalities, which form a distinct class of Head entities.

**Verification Type:** [Semantic] — It requires identifying the Head as an "abnormality" and the Tail as an "organism", which are semantic categories.

**Verification Query:** Does the Head entity's name contain the word "abnormality" and does the Tail entity's name refer to a type of organism?

**Where to Look:** Head entity name for the keyword "abnormality". Tail entity name for keywords like "organism", "animal", "human", "plant", "fungus", "reptile", etc.

**Accept if:** The Head's name contains "abnormality" and the Tail's name corresponds to a biological organism.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human` for query `(congenital abnormality, part_of, ?)`): Head name "congenital abnormality" contains "abnormality". Tail name "human" is a type of organism. — Hard Negative contrast: For the query `(body space or junction, part_of, ?)` with hard negative `bird`, the head "body space or junction" does not contain "abnormality".

**Rationale:** In this knowledge graph, conditions like abnormalities are modeled as being `part_of` the organisms they affect. This pattern reliably identifies this specific sense of the `part_of` relation, which is distinct from simple physical composition.

### Pattern 2.2: Incompatible Tail Type

**Signal:** [Negative] — This pattern disqualifies candidates that are abstract concepts, as a physical part cannot be a component of an abstract whole.

**Confidence:** [High] — The `part_of` relation implies physical or spatial containment. An abstract concept cannot be a "whole" in this sense, making this a strong disqualifier.

**Verification Type:** [Semantic] — Determining if an entity is "abstract" requires interpreting its name and description.

**Verification Query:** Is the Head a physical entity while the Tail is an abstract concept like a test, result, procedure, or attribute?

**Where to Look:** Tail entity name and description for keywords indicating abstract concepts (e.g., "result", "test", "procedure", "attribute", "function", "dysfunction").

**Accept if:** The Head appears to be a physical object (e.g., "structure", "cell", "tissue") and the Tail's name or description identifies it as a non-physical concept.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result` for query `(anatomical structure, part_of, ?)`): The Tail's name "laboratory or test result" indicates it is an abstract result, not a physical container for the Head "anatomical structure". — Correct answer contrast: For the correct answer `organism`, the Tail is a physical entity capable of containing an anatomical structure.

**Rationale:** This pattern enforces the fundamental constraint of meronymy: the "whole" (Tail) must be of a type that can contain the "part" (Head). Abstract concepts fail this test, providing a reliable negative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Hypernym with Sibling Part

**Signal:** [Positive] — This pattern suggests the Head is a plausible type of part for the Tail by comparing it to other known parts of the Tail.

**Confidence:** [Medium] — When it fires, it's a good indicator, but its effectiveness depends on the completeness of `isa` and `part_of_inv` edges in the graph.

**Verification Type:** [Semantic] — This pattern relies on the semantic grouping provided by the `isa` relation, not just a deterministic path.

**Verification Query:** Does the Tail have a `part_of_inv` edge to any entity `X` that shares a common direct hypernym (via an `isa` edge) with the Head?

**Where to Check:** The Tail's neighbors for `part_of_inv` edges. The `isa` parents of both the Head and the entity `X` found via the `part_of_inv` edge.

**Accept if:** An entity `X` and a hypernym `Y` exist such that `(Tail, part_of_inv, X)`, `(Head, isa, Y)`, and `(X, isa, Y)` are all true.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell` for query `(cell component, part_of, ?)`): The Tail `cell` has a neighbor `- part_of_inv -> \`gene or genome\``. The Head `cell component` has an `isa` parent `fully formed anatomical structure`. The entity `gene or genome` also has `fully formed anatomical structure` as an `isa` parent (evidenced by `- isa_inv -> \`gene or genome\`` on the `fully formed anatomical structure` entity). — Hard Negative contrast: For the hard negative `body part organ or organ component`, it has a part `body substance` (`- part_of_inv -> \`body substance\``). However, `body substance` (`isa -> physical object`) does not share the same `isa` parent as the head `cell component` (`isa -> fully formed anatomical structure`).

**Rationale:** If a candidate Tail is known to have parts of type `Y`, and the Head is also of type `Y`, it is plausible that the Head is also a part of the Tail. This pattern formalizes this "type consistency" check using the graph structure.

### Pattern 3.2: Inverted `isa` Hierarchy

**Signal:** [Negative] — This pattern identifies a logical contradiction where the proposed "whole" (Tail) is actually a subtype of the proposed "part" (Head).

**Confidence:** [High] — A class of things cannot be a part of one of its instances or subclasses. This is a fundamental ontological error.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does the Tail have an `isa` edge pointing to the Head?

**Where to Check:** The Tail's neighbors for an outgoing `isa` edge that points directly to the Head entity.

**Accept if:** The edge `(Tail, isa, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`tissue` for query `(anatomical structure, part_of, ?)`): The entity dictionary for `anatomical structure` shows the edge `- isa_inv -> \`tissue\``, which is equivalent to `(tissue, isa, anatomical structure)`. The Tail is a subtype of the Head, which is incorrect for a `part_of` relation. — Correct answer contrast: For the correct answer `organism`, there is no `(organism, isa, anatomical structure)` edge.

**Rationale:** The `part_of` relation describes composition, while `isa` describes classification. If the Tail is a *type of* the Head, it cannot also be a whole that *contains* the Head. This structural pattern reliably detects this logical conflict.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biological Scale

**Signal:** [Positive] — This pattern enforces the core principle of meronymy in biology, where parts are at a smaller organizational scale than the wholes they compose.

**Confidence:** [High] — The hierarchy of biological organization (e.g., molecule < cell < tissue < organ < organism) is a fundamental and stable principle.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; applying the principle of biological scale requires interpreting entity names and mapping them to this known hierarchy.

**Verification Query:** Based on general biological knowledge, is the Head entity at a smaller level of organization than the Tail entity?

**Where to Apply:** Entity names, to place them within the standard biological hierarchy of scale (molecule, cell component, cell, tissue, organ, organism).

**Accept if:** The Head represents a component (e.g., `tissue`) and the Tail represents a larger composite structure that contains it (e.g., `organism`). The pattern firing also implicitly disfavors candidates where the scale is inverted.

**Concrete Example:**
- For `[Positive]`: Principle: "The `part_of` relation generally moves up the hierarchy of biological scale." — Correct answer type: A `cell component` is part of a `cell`. A `tissue` is part of an `animal`. In both cases, the Head is a constituent of the larger-scale Tail. — Hard Negative contrast: A `tissue` cannot be part of a `gene or genome` (Sample 5 hard negative), as this inverts the biological scale (tissue > gene).

**Rationale:** This pattern captures the fundamental transitive nature of physical composition in biology. It is a powerful filter that can accept correctly ordered pairs and reject incorrectly ordered ones, which might not be caught by simple textual or structural checks, especially when direct links are sparse.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate structurally impossible candidates.        |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to eliminate candidates that are ontologically incompatible (e.g., abstract wholes). |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply as a core filter to ensure the candidate respects biological scale.    |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to identify the specific "abnormality occurs in organism" pattern.     |
| 5    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Use as a confirmatory signal when other patterns are ambiguous.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it identifies a direct, deterministic logical contradiction in the graph structure (`(Tail, isa, Head)`). It is the highest-precision signal.
- **Pattern 2.2** is ranked second. It identifies a strong semantic contradiction based on the fundamental nature of the entities (physical vs. abstract), which is a very reliable negative signal.
- **Pattern 4.1** is ranked third because it represents the core domain knowledge for this relation. Enforcing the biological scale hierarchy is essential for correctly identifying valid `part_of` relationships and is a powerful general-purpose filter.
- **Pattern 2.1** is ranked fourth. It is a high-confidence pattern but is specialized for a specific subclass of queries (abnormalities), making it less general than the scale principle.
- **Pattern 3.1** is ranked last. It is a useful structural heuristic for confirming that a Head is of a plausible "type" to be a part of the Tail, but it is less direct than the other patterns and serves best as a supporting signal.