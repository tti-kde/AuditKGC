# Relation Analysis: `ingredient_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a substance that is a component of the Tail entity, which is a composite product.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Drug Product

**Signal:** [Positive] — The name "drug" explicitly identifies the entity as a manufactured medicinal product, which is the kind of entity that is composed of ingredients.

**Confidence:** [High] — In the context of biomedical entities, the term "drug" consistently refers to a finished product, making this a very reliable indicator for the tail of an `ingredient_of` relation.

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity name.

**Verification Query:** Does the Tail entity's name contain the word "drug"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity name contains the substring "drug".

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): "clinical drug" — Hard Negative contrast: The name `hazardous or poisonous substance` does not contain the word "drug".

**Rationale:** Across all samples, the correct tail is `clinical drug`. This pattern observes that the tail entity is a manufactured product, and the name itself provides a strong, deterministic signal for this type. Hard negatives are often procedures or other substances, which do not have "drug" in their name.

### Pattern 2.2: Tail is a Process or Activity

**Signal:** [Negative] — This pattern identifies entities that are processes, activities, or techniques, which cannot be composed of physical ingredients.

**Confidence:** [High] — A substance cannot be an "ingredient of" an abstract process or activity. The presence of these keywords is a strong disqualifier.

**Verification Type:** [Deterministic] — This is a keyword search in the entity name, which is a binary check.

**Verification Query:** Does the Tail entity's name contain any of the keywords: "procedure", "activity", "technique", or "research"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic procedure" — Correct answer contrast: The name `clinical drug` does not contain "procedure", "activity", "technique", or "research".

**Rationale:** Many hard negatives are abstract concepts like procedures or activities. A physical substance (the Head) cannot be an ingredient of an abstract process (the Tail). This pattern reliably filters out a large and common class of incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Composite Object

**Signal:** [Positive] — The presence of `ingredient_of_inv` edges indicates that the Tail entity is known in the graph to be a composite object made from ingredients, which is the expected type for the tail of this relation.

**Confidence:** [High] — This is a direct structural confirmation of the entity's role. If an entity has ingredients, it is a prime candidate to be the tail of an `ingredient_of` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the entity's neighbor list.

**Verification Query:** Does the Tail have any outgoing `ingredient_of_inv` edges in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one `ingredient_of_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- ingredient_of_inv -> \`antibiotic\`` — Hard Negative contrast: The neighbor list for `diagnostic procedure` contains no `ingredient_of_inv` edges.

**Rationale:** This pattern identifies the fundamental structural property of the tail entity. The `ingredient_of` relation points from a component to a whole. Therefore, the "whole" (the Tail) must be the kind of entity that has components, which is structurally represented by `ingredient_of_inv` edges.

### Pattern 3.2: Tail is a Sub-Type of Head

**Signal:** [Negative] — If the Tail is a sub-type of the Head (e.g., 'vitamin' is a type of 'chemical'), then the Head cannot be an ingredient of the Tail; they are on the same branch of the ontology, not in a compositional relationship.

**Confidence:** [High] — This pattern captures a fundamental ontological constraint. A general category cannot be an ingredient of one of its specific instances. This is a strong disqualifier.

**Verification Type:** [Deterministic] — This checks for a specific `isa_inv` edge between the Head and Tail.

**Verification Query:** Does the Head have an `isa_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an `isa_inv` edge to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`vitamin` for head `chemical`): `chemical`: `- isa_inv -> \`vitamin\`` — Correct answer contrast: The neighbor list for `chemical` does not contain an edge `- isa_inv -> \`clinical drug\``.

**Rationale:** This pattern prevents illogical inferences where a general class (Head) is proposed as an ingredient of its own subclass (Tail). The `isa` relationship (`Tail isa Head`) is mutually exclusive with the `ingredient_of` relationship in this direction.

### Pattern 3.3: Peer Interaction

**Signal:** [Negative] — An `interacts_with` relationship between two substances typically implies they are distinct, co-occurring entities rather than one being a component of the other.

**Confidence:** [Medium] — While a strong indicator of a non-compositional relationship, the `interacts_with` relation can be broad. However, in the context of distinguishing ingredients from other related substances, it serves as a useful negative heuristic.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Does the Head have an `interacts_with` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an `interacts_with` edge pointing to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance` for head `biomedical or dental material`): `biomedical or dental material`: `- interacts_with -> \`hazardous or poisonous substance\`` — Correct answer contrast: The neighbor list for `biomedical or dental material` does not contain an edge `- interacts_with -> \`clinical drug\``.

**Rationale:** This pattern helps distinguish between ingredients and other functionally related substances. If the Head `interacts_with` the Tail, they are likely two separate components in a larger system, not in a part-whole relationship with each other. This is effective against hard negatives that are functionally related to the head but are not products.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Substance-Product Composition

**Signal:** [Positive] — This pattern captures the core real-world meaning of the relation: a physical substance is used to create a formulated product.

**Confidence:** [Medium] — This is a powerful general principle, but it requires semantic interpretation of entity names and types, making it less precise than deterministic structural or textual patterns. It serves as a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head a type of chemical or biological substance, and is the Tail a type of formulated product (like a medication, material, or food item)?

**Where to Apply:** Entity names and descriptions, interpreted through the lens of general biomedical and chemical knowledge.

**Accept if:** The Head can be classified as a raw or active substance, and the Tail can be classified as a finished, manufactured product that is composed of such substances.

**Concrete Example:**
- For `[Positive]`: Principle: "Ingredients are substances that are combined to create a finished product." — Correct answer type: `clinical drug` is a finished product designed for therapeutic use, which is made from ingredients like `antibiotic` (a substance). — Hard Negative contrast: `diagnostic procedure` is an activity, not a physical product. `hazardous or poisonous substance` is another category of substance, not a finished product that would contain the Head as an ingredient.

**Rationale:** This pattern provides a semantic safety net when specific textual or structural signals are missing. It enforces the fundamental ontological constraint that the `ingredient_of` relation connects an entity from the domain of 'substances' to an entity in the domain of 'products'.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply; strongest positive structural signal for a composite object. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; strongest negative signal for an ontological contradiction.  |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply; reliably filters out a large class of abstract hard negatives. |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply as a strong positive signal when the Tail is a medicinal product.    |
| 5    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to filter out peer substances that are not in a part-whole relation. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when deterministic signals are absent or ambiguous.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because checking for `ingredient_of_inv` edges is the most direct and reliable structural evidence that a candidate is a composite object, which is the fundamental requirement for the tail of this relation.
- **Pattern 3.2** is ranked second because it identifies a direct ontological conflict (`Tail isa Head`). It is a highly precise negative pattern that is almost always a definitive exclusion.
- **Pattern 2.2** is ranked third as it provides a highly reliable, deterministic filter against a very common type of hard negative (abstract processes/activities), which are logically invalid tails for this relation.
- **Pattern 2.1** is ranked fourth. While highly effective for the given samples (where the answer is always `clinical drug`), it is based on a specific keyword. It is ranked below the more general structural and logical patterns.
- **Pattern 3.3** is ranked fifth. It provides a good heuristic for excluding peer entities but is ranked lower because the `interacts_with` relation can be less precise than `isa` or the presence of compositional edges.
- **Pattern 4.1** is ranked last as it is a semantic, non-deterministic pattern. It captures the core logic of the relation and is essential as a fallback when more explicit signals are unavailable, but it should defer to the more concrete evidence from higher-ranked patterns.