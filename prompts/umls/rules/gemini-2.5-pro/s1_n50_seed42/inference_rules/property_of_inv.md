# Relation Analysis: `property_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a type of property or attribute that can be ascribed to the Head entity. This is the inverse of `property_of`, so if `(X, property_of, Y)` holds (X is a property of Y), then `(Y, property_of_inv, X)` also holds (Y has a property of type X).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Suffix "attribute"

**Signal:** [Positive] — The suffix "attribute" explicitly denotes that the entity is a type of property, which is the core meaning of this relation.

**Confidence:** [High] — This naming convention is a very strong and direct signal for this semantic type.

**Verification Type:** [Deterministic] — This is a simple string match on the entity name.

**Verification Query:** Does the Tail entity's name end with the word " attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with the suffix " attribute".

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute`): "clinical attribute" — Hard Negative contrast: The name `carbohydrate sequence` does not end with " attribute".

**Rationale:** In this ontology, concepts representing properties are consistently named with the suffix "attribute". This pattern directly captures this explicit naming convention, making it a highly reliable positive signal.

### Pattern 2.2: Disqualifying Tail Name Suffix

**Signal:** [Negative] — Entity names ending in "sequence" or "concept" in this domain typically represent molecular structures or abstract ideas, not properties of organisms.

**Confidence:** [Medium] — This pattern effectively filters several common types of hard negatives, but it is not exhaustive and other non-property types exist.

**Verification Type:** [Deterministic] — This is a simple string match on the entity name.

**Verification Query:** Does the Tail entity's name end with " sequence" or " concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with the suffix " sequence" or " concept".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`carbohydrate sequence`): "carbohydrate sequence" — Correct answer contrast: The name `clinical attribute` does not end with " sequence" or " concept".

**Rationale:** The hard negatives show a pattern of incorrect candidates being sequences or general concepts. This pattern uses common suffixes for these types as a negative signal, helping to disqualify entities that are semantically distinct from properties or attributes.

---

## 3. Structural Patterns

### Pattern 3.1: Hypernym Property Path

**Signal:** [Positive] — This pattern confirms that the Tail is a property applicable to a general category (hypernym) that the Head belongs to.

**Confidence:** [High] — This two-hop path (`Head <-isa- X <-property_of- Tail`) is a direct structural representation of property inheritance and is a very strong indicator of the relation's validity.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, well-defined edges in the graph.

**Verification Query:** Does the Tail have an outgoing `property_of` edge to an entity `X`, where the Head also has an outgoing `isa` edge to the same entity `X`?

**Where to Check:** The outgoing `property_of` edges from the Tail and the outgoing `isa` edges from the Head.

**Accept if:** A common entity `X` is found that is the target of `(Head, isa, X)` and `(Tail, property_of, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute`): `- property_of -> \`\`vertebrate\`\`` — Hard Negative contrast: The hard negative `carbohydrate sequence` has no outgoing `property_of` edges in its entity dictionary entry, so no such path can be formed. The Head `bird` has the required connecting edge: `- isa -> \`\`vertebrate\`\``.

**Rationale:** A property that applies to a general class (e.g., `vertebrate`) should also apply to a specific member of that class (e.g., `bird`). This pattern formalizes this logical inference, making it a highly precise and reliable signal.

### Pattern 3.2: ISA Relationship is Disqualifying

**Signal:** [Negative] — If the Head `isa` Tail, it means the Head is a type of the Tail. An entity cannot be a property of its own superclass.

**Confidence:** [High] — This represents a fundamental ontological constraint. The `isa` and `property_of` relationships are mutually exclusive in this direction.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge between the Head and the Tail.

**Verification Query:** Does the Head have an outgoing `isa` edge to the Tail?

**Where to Check:** The outgoing edges from the Head, or the incoming `isa_inv` edges to the Tail.

**Accept if:** An edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physical object`): `- isa_inv -> \`\`bird\`\`` (This is equivalent to `(bird, isa, physical object)`) — Correct answer contrast: `bird` does not have an `isa` relationship to `clinical attribute` or `organism attribute`.

**Rationale:** This pattern enforces a critical ontological distinction. A bird *is a* physical object; `physical object` is not a *property of* a bird. Firing this pattern indicates a category error, making it a strong negative signal.

### Pattern 3.3: High Neighborhood Overlap

**Signal:** [Positive] — A high degree of shared neighbors suggests that the Head and Tail entities play similar roles in the graph, which is common when one is a property of the other.

**Confidence:** [Medium] — This is a strong correlational signal but is less precise than a direct path (like Pattern 3.1). It serves as a good heuristic when more direct structural evidence is unavailable.

**Verification Type:** [Semantic] — The choice of a Jaccard threshold is a heuristic, not a binary rule.

**Verification Query:** Is the Jaccard similarity of the 1-hop neighborhoods of the Head and Tail greater than 0.5?

**Where to Check:** The common neighbor overlap statistics provided for the query pair.

**Accept if:** The Jaccard similarity score is > 0.5.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute`): "Common Neighbor Overlap (Jaccard): 0.552" — Hard Negative contrast: For the hard negative `physical object`, the "Common Neighbor Overlap (Jaccard): 0.237" is below the 0.5 threshold.

**Rationale:** The correct attributes (`clinical attribute`, `organism attribute`) share many neighbors with `bird` related to functions and diseases (e.g., `pathologic function`, `disease or syndrome`). This indicates they are discussed in the same contexts. Low overlap suggests the entities are not closely related.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is not a Concrete Object

**Signal:** [Negative] — This pattern enforces the ontological principle that properties are abstract concepts, not physical objects themselves.

**Confidence:** [Medium] — This is a reliable domain principle, but determining if an entity is "concrete" can sometimes be ambiguous without a formal ontology. It's most effective against clear-cut cases.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Tail entity a class of concrete, physical objects?

**Where to Apply:** The Tail entity's name and definition.

**Accept if:** The Tail represents a physical object or a class of physical objects.

**Concrete Example:**
- For `[Negative]`: Principle: "Properties are abstract qualities or attributes, not physical things." — Hard Negative type: `physical object` is, by definition, the archetypal class for concrete physical things. An entity cannot *be* a physical object and also have `physical object` as one of its properties. — Correct answer contrast: `clinical attribute` and `organism attribute` are abstract concepts representing types of properties, not physical objects themselves.

**Rationale:** This pattern captures a fundamental aspect of what a "property" is. It provides a check against candidates that are ontologically unsuitable, such as when the candidate is a superclass of the head (like `physical object` for `bird`), which is a common type of error. This reasoning is valuable when a direct `isa` link (Pattern 3.2) might be missing from the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first as a high-precision filter to disqualify category errors. |
| 2    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Apply to find candidates with direct, logical support via property inheritance. |
| 3    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Apply when structural signals are absent to leverage strong naming conventions. |
| 4    | 2.2        | [Negative]            | [Medium]   | [Deterministic]   | Use to filter common but incorrect candidate types based on name suffixes.     |
| 5    | 4.1        | [Negative]            | [Medium]   | [Semantic]        | Apply as a general sanity check to ensure the Tail is an abstract concept.     |
| 6    | 3.3        | [Positive]            | [Medium]   | [Semantic]        | Use as a fallback heuristic when more precise patterns do not yield a signal.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.2):** The `isa` exclusion is the highest precision filter. It represents a fundamental ontological constraint that is almost never violated.
- **Rank 2 (3.1):** The hypernym property path is the most powerful positive pattern, as it directly models the logical inference of property inheritance. It is extremely reliable.
- **Rank 3 (2.1):** The "attribute" suffix is a very strong, explicit textual signal that is almost as reliable as the structural path and provides excellent coverage.
- **Rank 4 (2.2):** The negative suffix pattern is a good heuristic for filtering common wrong answers but is less precise than the positive patterns above it.
- **Rank 5 (4.1):** The general knowledge check for concrete objects is a semantic version of the `isa` check (3.2). It's ranked lower because it requires interpretation, but it's a valuable fallback.
- **Rank 6 (3.3):** Neighborhood overlap is a useful but general heuristic. It's ranked last because it indicates correlation rather than the direct logical or semantic connection captured by the higher-ranked patterns.