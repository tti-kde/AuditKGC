# Relation Analysis: `property_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an entity (such as an organism, group, or substance), and the Tail is an abstract attribute, quality, or characteristic that can be ascribed to the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "attribute"

**Signal:** [Positive] — The word "attribute" in the Tail's name is a strong indicator that it represents a property.

**Confidence:** [High] — This pattern correctly identifies the majority of correct answers across the samples (e.g., `clinical attribute`, `organism attribute`, `group attribute`) and does not fire on any hard negatives.

**Verification Type:** [Deterministic] — This is a simple, case-sensitive substring match on the entity name.

**Verification Query:** Does the Tail entity name contain the word "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "attribute".

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute`): "clinical **attribute**" — Hard Negative contrast: The name `carbohydrate sequence` does not contain the word "attribute".

**Rationale:** The naming convention in this knowledge graph explicitly uses the word "attribute" to denote entities that function as properties. This is a highly reliable and direct signal.

### Pattern 2.2: Matching Name Prefix for "sequence" Properties

**Signal:** [Positive] — This indicates a specific type of property (a sequence) is being applied to the correct type of object.

**Confidence:** [High] — This pattern is very precise. While its coverage is low (only one sample case), it perfectly explains why `amino acid sequence` is a property of `amino acid peptide or protein` but not of other entities.

**Verification Type:** [Semantic] — It requires parsing and matching parts of two different entity names.

**Verification Query:** Does the Tail entity name have the format "[X] sequence" and does the Head entity name also contain the prefix "[X]"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Tail name is of the form "[X] sequence" and the Head name contains "[X]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid sequence`): The Head `amino acid peptide or protein` contains "**amino acid**", and the Tail is "`**amino acid** sequence`". — Hard Negative contrast: For the same Head, the hard negative `nucleotide sequence` is a mismatch because the Head name does not contain "nucleotide".

**Rationale:** This pattern captures a specific compositional naming convention where a sequence property is valid only for the entity type mentioned in its name. The word "sequence" by itself is not discriminative (e.g., `carbohydrate sequence`, `nucleotide sequence` are often hard negatives), but the prefix match is.

### Pattern 2.3: Tail is a Physical Object

**Signal:** [Negative] — A property is an abstract characteristic, not a concrete physical object itself.

**Confidence:** [High] — This is a fundamental ontological distinction. An entity cannot be both a property and a physical object in this context.

**Verification Type:** [Semantic] — This requires checking the Tail's identity or its `isa` hierarchy, not just a string match.

**Verification Query:** Is the Tail entity the `physical object` entity itself, or does it have an `isa` relationship to `physical object`?

**Where to Look:** The Tail entity's name and its `isa` relationships.

**Accept if:** The Tail entity is named `physical object`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physical object`): The candidate entity is `physical object`. — Correct answer contrast: The correct answer `clinical attribute` is an abstract concept, not a physical object.

**Rationale:** This pattern enforces the core meaning of a property as an abstract concept. Entities that are themselves physical objects can *have* properties, but they cannot *be* properties of other things in this relational model.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Property of Head's Hypernym

**Signal:** [Positive] — This confirms that the candidate attribute is defined in the graph as being applicable to the general class that the Head entity belongs to.

**Confidence:** [High] — This is a powerful structural pattern that uses the graph's explicit type hierarchy (`isa`) and property definitions (`property_of`) to validate a candidate.

**Verification Type:** [Semantic] — It requires traversing two different relation types (`isa` from Head, `property_of` from Tail) and finding a join.

**Verification Query:** Does the Tail have an outgoing `property_of` edge to an entity `Y`, where the Head also has an outgoing `isa` edge to the same entity `Y`?

**Where to Check:** The outgoing `property_of` edges from the Tail and the outgoing `isa` edges from the Head.

**Accept if:** There exists an entity `Y` such that `(Tail, property_of, Y)` and `(Head, isa, Y)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute` for Head `mammal`): The dictionary for `clinical attribute` shows `- property_of -> \`animal\``, and the dictionary for `mammal` shows `- isa -> \`animal\``. The common entity is `animal`. — Hard Negative contrast: For the hard negative `carbohydrate sequence`, its dictionary entry shows no outgoing `property_of` edges, so the condition cannot be met.

**Rationale:** This pattern formalizes the logic that if "clinical attribute" is a property of "animal", and a "mammal" is an "animal", then "clinical attribute" is a valid property for "mammal". It is a robust, generalizable rule based on the graph's structure.

### Pattern 3.2: Pre-existing Non-Property Relation

**Signal:** [Negative] — The existence of another explicit relationship between the Head and Tail suggests that their connection is already defined and is not a property relationship.

**Confidence:** [Medium] — While entities can sometimes have multiple relationships, in the provided samples this is a reliable signal for hard negatives, especially for `isa` relations which are mutually exclusive with `property_of`.

**Verification Type:** [Deterministic] — This is a direct check of the Head's neighbor list for the presence of the Tail entity under a different relation.

**Verification Query:** Does an edge with a relation type other than `property_of_inv` already exist between the Head and the Tail?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Tail entity appears in the Head's neighbor list connected by any relation other than the query relation.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physical object` for Head `amphibian`): The dictionary for `physical object` contains `- isa_inv -> \`amphibian\``, which means the edge `(amphibian, isa, physical object)` exists. — Correct answer contrast: For the correct answer `clinical attribute`, no pre-existing edge connects it to `amphibian` in the provided data.

**Rationale:** This pattern effectively filters out candidates that are related to the Head in a different capacity (e.g., as a hypernym via `isa`). The model may propose these candidates due to high semantic similarity, but the explicit different relation is a strong disqualifier.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Mismatch

**Signal:** [Negative] — This pattern enforces the fundamental definition of a property as an abstract quality, not a concrete entity.

**Confidence:** [High] — The distinction between an object and its properties is a core ontological principle. An entity that is itself a concrete object, organism, or group cannot also be a property.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, does the Tail entity represent a concrete object, organism, or group, rather than an abstract quality or characteristic?

**Where to Apply:** The Tail entity's name and definition. This is a fallback for when more direct textual or structural signals are absent.

**Accept if:** The Tail entity is understood to be a concrete entity that has properties, rather than being a property itself.

**Concrete Example:**
- For `[Positive]`: Principle: "Properties are abstract qualities, not the concrete things they describe." — Hard Negative type: `age group` is a collection of individuals; it is an entity that *has* properties (like `group attribute`), it is not a property itself. — Correct answer contrast: `group attribute` is explicitly an abstract quality that can be applied to a group.

**Rationale:** This pattern provides a semantic safety net when explicit textual cues (like "attribute") or structural links are missing. It prevents the model from incorrectly assigning entities from object-level categories (like `age group` or `animal`) into a property-level slot (the Tail). It generalizes beyond the specific `physical object` case in Pattern 2.3.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Semantic]        | When Tail is a "sequence" and Head name has a matching prefix.             |
| 2    | 3.1        | [Positive] | [High]     | [Semantic]        | Always; checks if Tail is a property of the Head's type via `isa` hierarchy. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When Tail name contains "attribute".                                       |
| 4    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | When another relation already exists between Head and Tail.                |
| 5    | 2.3        | [Negative] | [High]     | [Semantic]        | When the Tail candidate is `physical object`.                              |
| 6    | 4.1        | [Negative] | [High]     | [Semantic]        | When the Tail is ontologically an object/group, not a quality.             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2):** Highest precision. The matching prefix rule is extremely specific and reliable for the "sequence" properties it covers.
- **Rank 2 (Pattern 3.1):** High precision and good coverage. This structural check is a direct test of the underlying semantics and type system of the graph. It is a very strong positive signal.
- **Rank 3 (Pattern 2.1):** High precision and the best coverage among positive signals. The "attribute" keyword is a very strong heuristic. It's ranked below 3.1 because the structural check is a more formal verification.
- **Rank 4 (Pattern 3.2):** A strong negative filter. The existence of another relation like `isa` is a compelling reason to disqualify a candidate. It's ranked below the main positive signals as its primary role is to prune, not to find.
- **Rank 5 (Pattern 2.3):** A very high-confidence but specific negative rule. It's a clear-cut semantic violation but only applies to one type of hard negative.
- **Rank 6 (Pattern 4.1):** The most general semantic fallback. It is ranked last because it relies on broader interpretation, whereas the higher-ranked patterns use more direct and less ambiguous evidence from the graph and entity names.