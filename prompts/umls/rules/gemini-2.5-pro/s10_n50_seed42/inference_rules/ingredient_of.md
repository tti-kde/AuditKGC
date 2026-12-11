# Relation Analysis: `ingredient_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a substance that serves as a component or constituent of the Tail entity, which is typically a composite, manufactured product.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity, Process, or Biological Structure

**Signal:** [Negative] — This pattern identifies candidates that are semantically incompatible with being a composite product, as they represent actions, processes, or natural biological entities rather than things that have ingredients.

**Confidence:** [High] — The presence of these keywords is a strong indicator that the candidate is of the wrong semantic type.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name, which has a binary outcome.

**Verification Query:** Does the Tail's name contain any of the following keywords: 'procedure', 'activity', 'effect', 'structure', 'organ', 'cell', 'tissue', 'function'?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): The name contains "procedure". — Correct answer contrast: The name `clinical drug` does not contain any of the disqualifying keywords.

**Rationale:** The `ingredient_of` relation requires the Tail to be a composite entity that can be formed from ingredients. Activities, processes, biological structures, and functions are not composite products in this sense. This pattern effectively filters out a large class of incorrect candidates seen in the samples.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — The existence of the inverse edge `ingredient_of_inv` from the Tail to the Head is direct, explicit evidence that the relationship holds.

**Confidence:** [High] — This is the most direct structural confirmation of the relationship possible within the graph.

**Verification Type:** [Deterministic] — The presence or absence of this specific edge is a binary check.

**Verification Query:** Does the Tail have an outgoing `ingredient_of_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** An edge of the form `Tail - ingredient_of_inv -> Head` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- ingredient_of_inv -> \`\_\_vitamin\`` (from Sample 2, where Head is `vitamin`) — Hard Negative contrast: The `hazardous or poisonous substance` entity has no outgoing `ingredient_of_inv` edges in its dictionary entry.

**Rationale:** This pattern leverages the explicit inverse relations encoded in the knowledge graph. When present, it is the strongest possible positive signal, as it directly confirms the `(Head, ingredient_of, Tail)` triple. All correct samples exhibit this property where the `ingredient_of_inv` edge is present on the `clinical drug` entity.

### Pattern 3.2: Tail is a Manufactured Object

**Signal:** [Positive] — This pattern identifies that the Tail belongs to the correct high-level category of `manufactured object`, which is consistent with being a product made of ingredients.

**Confidence:** [High] — The `isa` relationship provides a reliable ontological classification. Products with ingredients are typically manufactured.

**Verification Type:** [Deterministic] — This is a check for a specific `isa` edge, which is a binary condition.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `manufactured object`?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** An edge of the form `Tail - isa -> 'manufactured object'` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): `- isa -> \`\_\_manufactured object\`` — Hard Negative contrast: The `diagnostic procedure` entity has `- isa -> \`\_\_activity\`` but no `isa` edge to `manufactured object`.

**Rationale:** In all sample cases, the correct Tail (`clinical drug`) is a `manufactured object`. Many hard negatives are of other types, such as activities (`diagnostic procedure`), anatomical parts (`tissue`), or raw substances (`hazardous or poisonous substance`). This type constraint is highly discriminative.

### Pattern 3.3: Tail is a Procedure or Activity

**Signal:** [Negative] — This pattern identifies candidates that are procedures or activities, which cannot have physical ingredients.

**Confidence:** [High] — The presence of relations like `measures` or `treats` is a strong indicator that the entity is a process, not a composite product.

**Verification Type:** [Deterministic] — This is a check for the presence of specific relation types in the Tail's outgoing edges.

**Verification Query:** Does the Tail have an outgoing edge with any of the following relations: `measures`, `analyzes`, `treats`, `prevents`, or `assesses_effect_of`?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail has one or more outgoing edges with any of the specified relation types.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): `- measures -> \`\_\_biologic function\`` — Correct answer contrast: The `clinical drug` entity does not have any outgoing edges with these relation types; its primary outgoing relations are `causes` and `isa`.

**Rationale:** Entities that perform actions like measuring, analyzing, or treating are processes or activities. Such entities are semantically incompatible with being a product composed of ingredients. This pattern effectively rules out hard negatives like `diagnostic procedure`, `laboratory procedure`, and `therapeutic or preventive procedure`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Compositional Plausibility

**Signal:** [Positive] — This pattern supports candidates where the Head-Tail relationship aligns with the real-world concept of physical composition.

**Confidence:** [Medium] — This requires general domain knowledge and is less precise than direct structural evidence, but it provides a robust semantic fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a substance-like entity and is the Tail a composite product that could plausibly contain the Head as a physical ingredient?

**Where to Apply:** The names and definitions of the Head and Tail entities.

**Accept if:** It is common knowledge that the type of substance represented by the Head can be a physical component of the type of product represented by the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "Substances are combined to create formulated products like drugs or foods." — Correct answer type: A `vitamin` (Head) is a substance commonly included as an ingredient in a `clinical drug` (Tail). — Hard Negative contrast: A `diagnostic procedure` (Tail) is an action, not a physical product, and therefore cannot contain a `vitamin` as a physical ingredient.

**Rationale:** This pattern captures the fundamental meaning of "ingredient." It serves as a valuable check when specific structural signals (like `ingredient_of_inv`) are missing or when encountering novel types of products not seen in the training data. It correctly distinguishes between plausible physical compositions (substance in a drug) and implausible ones (substance in a procedure).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the most direct evidence.                      |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a primary type check on the Tail if 3.1 does not fire.            |
| 3    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply to filter out candidates that are structurally identifiable as processes. |
| 4    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply to filter out candidates whose names indicate an incorrect semantic type. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to assess semantic plausibility if structural signals are inconclusive. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the presence of the explicit `ingredient_of_inv` edge is the most precise and reliable signal possible.
- **Pattern 3.2** is ranked second as it provides a highly reliable, deterministic check on the ontological type of the Tail. A candidate must be a `manufactured object` to be a plausible answer.
- **Pattern 3.3** is ranked third. It is a high-confidence negative filter that uses structural cues to eliminate a large and common class of hard negatives (procedures/activities). It is ranked below the positive structural patterns because confirming a positive case is generally more valuable than just ruling out a negative one.
- **Pattern 2.1** is ranked fourth. It is another high-confidence negative filter that complements 3.3 by using textual cues. It is ranked slightly lower because structural evidence (3.3) is often more robust than name-based heuristics.
- **Pattern 4.1** is ranked last. It provides a crucial semantic check for plausibility but is less precise and more subjective than the deterministic structural and textual patterns. It is the essential fallback when the more rigid patterns do not apply or are insufficient.