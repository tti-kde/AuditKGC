# Relation Analysis: `ingredient_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a substance or component that is part of the composite Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Drug Product

**Signal:** [Positive] — The name indicates the Tail is a type of product that is commonly composed of ingredients.

**Confidence:** [High] — The term "drug" specifically implies a formulated product, which is a very strong indicator for being the composite entity in this relationship.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity name contain the word "drug"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains the substring "drug".

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): "clinical **drug**" — Hard Negative contrast: The name `diagnostic procedure` does not contain the word "drug".

**Rationale:** In all sample cases, the correct answer is `clinical drug`. This pattern directly identifies this highly probable candidate type based on a simple, reliable naming convention.

### Pattern 2.2: Tail is a Process or Activity

**Signal:** [Negative] — The name indicates the Tail is a process, activity, or technique, which cannot have a physical substance as an ingredient.

**Confidence:** [High] — This pattern reliably filters out a large class of semantically incompatible candidates. An ingredient is part of a physical object, not an abstract action.

**Verification Type:** [Deterministic] — This is a keyword match against a list of disqualifying terms.

**Verification Query:** Does the Tail entity name contain any of the words: "procedure", "activity", or "technique"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains any of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic **procedure**" — Correct answer contrast: The name `clinical drug` does not contain "procedure", "activity", or "technique".

**Rationale:** Many hard negatives across the samples are procedures, activities, or techniques (e.g., `diagnostic procedure`, `health care activity`, `molecular biology research technique`). These are fundamentally different from composite products and can be safely excluded.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Composite Entity

**Signal:** [Positive] — The presence of incoming `ingredient_of_inv` edges indicates that the graph already recognizes the Tail candidate as a composite entity that has ingredients.

**Confidence:** [High] — This is direct structural evidence of the Tail's role. An entity that has other things as ingredients is a prime candidate to be the result of an `ingredient_of` relation.

**Verification Type:** [Deterministic] — This is a direct check of the existence of specific edge types in the candidate's neighbor list.

**Verification Query:** Does the Tail candidate have at least one outgoing `ingredient_of_inv` edge in its neighbor list?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The neighbor list contains one or more edges of the type `ingredient_of_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- ingredient_of_inv -> \`\_\_antibiotic\`` — Hard Negative contrast: The entity dictionary for `diagnostic procedure` shows no `ingredient_of_inv` edges in its neighbor list.

**Rationale:** This pattern leverages the inherent structure of the knowledge graph. The correct answer `clinical drug` has 22 `ingredient_of_inv` edges, confirming its role as a composite product. None of the provided hard negatives have this structural feature, making it a powerful and precise discriminator.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Product vs. Process Distinction

**Signal:** [Positive] — This pattern enforces the fundamental ontological constraint that ingredients are components of products, not processes.

**Confidence:** [Medium] — This requires semantic interpretation of the entity's role, but it's a core principle of the `ingredient_of` relation that is broadly applicable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity a type of physical or chemical product rather than a process, activity, or abstract concept?

**Where to Apply:** The entity name and description, interpreted through the lens of general biomedical and chemical knowledge.

**Accept if:** The Tail entity can be classified as a formulated product, mixture, or composite material.

**Concrete Example:**
- For `[Positive]`: Principle: "Ingredients are physical/chemical components of a tangible product." — Correct answer type: A `clinical drug` is a tangible, formulated product. — Hard Negative contrast: A `diagnostic procedure` is a sequence of actions or a process; it is not a physical product that has ingredients.

**Rationale:** This pattern captures the essential semantics of the relation when more explicit textual or structural signals (like the word "drug" or an `ingredient_of_inv` edge) might be missing. It serves as a robust fallback by reasoning about the fundamental nature of the entities involved, distinguishing physical products from abstract processes or activities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; strong structural evidence of the candidate's role.    |
| 2    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Apply if 3.1 is inconclusive; strong textual evidence for product type.    |
| 3    | 2.2        | [Negative]            | [High]     | [Deterministic]   | Apply as a high-confidence filter to remove incompatible candidates.       |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Apply as a fallback when deterministic signals are absent or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is the most direct and precise evidence available in the graph. An entity having `ingredient_of_inv` edges is structurally confirmed to be a composite entity, which is the exact role required of the Tail.
- **Pattern 2.1 is ranked second** as it is also a high-confidence, deterministic signal. The name "drug" is a very strong indicator, but it's slightly less general than the structural pattern (a composite product could have a different name).
- **Pattern 2.2 is ranked third** because it is a highly effective negative filter. It reliably prunes a large class of incorrect candidates (processes, activities) but does not, by itself, select the correct answer. It's best used to clean the candidate pool.
- **Pattern 4.1 is ranked last** because it is semantic and requires interpretation. It captures the core logic of the relation but is less precise and more computationally expensive than the deterministic patterns. It is the essential fallback for cases where the explicit textual and structural signals are not present.