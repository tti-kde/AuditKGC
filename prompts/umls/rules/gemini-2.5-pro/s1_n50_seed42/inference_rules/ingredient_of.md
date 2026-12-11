# Relation Analysis: `ingredient_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a substance or component that is part of the composition of the Tail entity, which is typically a composite product or mixture.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Represents a Composite Product

**Signal:** [Positive] — This aligns with the core meaning of the relation, where an ingredient is part of a larger, often manufactured, whole.

**Confidence:** [Medium] — While a strong indicator, names and definitions can be ambiguous; "substance" could refer to a pure chemical or a formulated product. It's less precise than a structural type check.

**Verification Type:** [Semantic] — Determining if something is a "composite product" requires interpretation of its name and description.

**Verification Query:** "Based on its name or definition, does the Tail represent a manufactured product, formulation, or mixture?"

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name or definition suggests it is a composite entity like a "drug," "material," "food," or "mixture," rather than a basic chemical class or a natural substance.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): "The name 'drug' implies a manufactured pharmacological product, which is a composite entity." — Hard Negative contrast: "The name `body substance` refers to substances naturally found in the body (e.g., blood, urine), not manufactured products."

**Rationale:** The `ingredient_of` relation connects a component to a final product. This pattern identifies candidates that fit the "product" role based on their description, distinguishing them from candidates that are themselves basic substances, substance classes, or abstract phenomena.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Sub-type of Head

**Signal:** [Negative] — This indicates a taxonomic (`isa`) relationship, which is typically mutually exclusive with a compositional (`ingredient_of`) relationship.

**Confidence:** [High] — It is logically inconsistent for a general category (Head) to be an ingredient of one of its own specific sub-types (Tail).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** "Does the Head have an `isa_inv` edge to the Tail?"

**Where to Check:** The Head entity's outgoing edges in the Entity Dictionary.

**Accept if:** An edge of the form `(Head, isa_inv, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): The Head `substance` has the edge `- isa_inv -> \`hazardous or poisonous substance\`` in its neighbor list. — Correct answer contrast: The Head `substance` has no `isa_inv` edge to the correct answer `clinical drug`.

**Rationale:** This pattern is a powerful exclusion rule. If the Tail is a sub-type of the Head (e.g., `vitamin` `isa` `substance`), then the Head represents a broader class and cannot be a component ingredient of the Tail. This correctly filters out many hard negatives that are taxonomically related to the Head.

### Pattern 3.2: Tail is a Known Composite Product

**Signal:** [Positive] — This provides strong evidence that the Tail is the correct type of entity (a composite product) to be the object of an `ingredient_of` relation.

**Confidence:** [High] — If an entity is already known to have other ingredients, it is highly plausible that it can have the Head as an ingredient as well.

**Verification Type:** [Deterministic] — This pattern involves a direct check for the presence and count of a specific edge type on the Tail.

**Verification Query:** "Does the Tail have one or more outgoing `ingredient_of_inv` edges?"

**Where to Check:** The Tail entity's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail entity has at least one `ingredient_of_inv` edge pointing to another entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- ingredient_of_inv -> \`antibiotic\`` (and 21 other similar edges). — Hard Negative contrast: The entity `hazardous or poisonous substance` has no `ingredient_of_inv` edges in its neighbor list.

**Rationale:** An entity that is the object of an `ingredient_of` relation is by definition a composite product. The graph structure reflects this by showing incoming `ingredient_of` edges (represented as outgoing `ingredient_of_inv` edges). A candidate that already has known ingredients is a very strong candidate.

### Pattern 3.3: Tail is a Manufactured Object

**Signal:** [Positive] — This structurally confirms the Tail is a product, which is the expected type for this relation, distinguishing it from raw substances or abstract concepts.

**Confidence:** [High] — The `isa -> manufactured object` link is a precise, explicit statement of the entity's nature as a product, making it a reliable signal.

**Verification Type:** [Deterministic] — This is a check for a specific, observable `isa` edge.

**Verification Query:** "Does the Tail have an `isa` edge to the entity `manufactured object`?"

**Where to Check:** The Tail entity's outgoing `isa` edges in the Entity Dictionary.

**Accept if:** An edge `(Tail, isa, manufactured object)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- isa -> \`manufactured object\`` — Hard Negative contrast: The entity `hormone` has `- isa -> \`chemical\`` and `- isa -> \`chemical viewed functionally\``, but not to `manufactured object`.

**Rationale:** The `ingredient_of` relation typically connects a substance to a product. The type `manufactured object` is a strong structural indicator that the Tail is such a product. This pattern effectively distinguishes valid composite products from other entity types like basic substances, natural phenomena, or functional classes.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Physical Composition Plausibility

**Signal:** [Positive] — This pattern uses common sense reasoning to check if the Head-Tail pairing is physically plausible.

**Confidence:** [Medium] — This reasoning is generally reliable but can be subjective. It serves as a good fallback when structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "From general knowledge, is the Head a type of substance that can plausibly be a physical component of the Tail, which is a type of composite object or mixture?"

**Where to Apply:** The general categories of the Head and Tail entities, inferred from their names and definitions.

**Accept if:** The Tail represents a composite physical entity (like a drug, food, or material) and the Head represents a substance that could plausibly be part of its formulation.

**Concrete Example:**
- For `[Positive]`: Principle: "Substances are ingredients of composite products, not of other substance categories or abstract phenomena." — Correct answer type: A `clinical drug` is a composite product by definition, and it is plausible for a generic `substance` to be an ingredient in it. — Hard Negative contrast: A `substance` cannot be an ingredient of a `hazardous or poisonous substance`, because the latter is a functional classification *of* a substance, not a composite object that *contains* it.

**Rationale:** This pattern captures the core real-world meaning of "ingredient." It helps filter out candidates that are categorically incorrect (e.g., processes, attributes, or taxonomically related concepts) when more direct textual or structural signals are missing or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a strong exclusion rule.                             |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates that are already known to be composite products.  |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate is structurally typed as a manufactured good. |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use when structural type information (Pattern 3.3) is missing.             |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when KG signals are sparse or to resolve ambiguity.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

-   **Pattern 3.1** is ranked first because it is a highly precise negative filter. Identifying a mutually exclusive relationship (`isa`) is a very strong signal to disqualify a candidate.
-   **Pattern 3.2** is ranked second because it leverages existing, explicit `ingredient_of` relationships in the graph. A candidate that is already known to have ingredients is an extremely strong positive candidate.
-   **Pattern 3.3** is ranked third. It is another high-confidence structural signal that confirms the candidate is of the correct ontological type (`manufactured object`). It is slightly less direct than 3.2 but more precise than semantic analysis.
-   **Pattern 2.1** is ranked fourth as it is the semantic counterpart to 3.3. It has broader coverage but lower precision, making it a good supplement when the strict structural `isa` link is absent.
-   **Pattern 4.1** is ranked last. As a general knowledge pattern, it is the broadest and most subjective, serving as a final check on semantic plausibility when more concrete evidence from the graph is unavailable.