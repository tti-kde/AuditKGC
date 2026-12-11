# Relation Analysis: `method_of`

## 1. Basic Properties

**Core Meaning:** The Head is a procedure, activity, or technique used within the Tail, which is a broader field, profession, or discipline.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Occupation or Discipline

**Signal:** [Positive] — This is a strong positive signal because the relation connects a method to the field in which it is practiced, and these fields are consistently named as "occupation or discipline".

**Confidence:** [High] — All correct answers in the samples are either `occupation or discipline` or its hyponym `biomedical occupation or discipline`.

**Verification Type:** [Deterministic] — This pattern checks for a literal suffix in the entity name.

**Verification Query:** Does the Tail entity's name end with the phrase "occupation or discipline"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name ends with the literal string "occupation or discipline".

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): "biomedical occupation or discipline" — Hard Negative contrast: The name `therapeutic or preventive procedure` does not end with "occupation or discipline".

**Rationale:** The `method_of` relation connects a specific method (Head) to the broader field (Tail) where it is applied. In this dataset, these fields are consistently represented by entities whose names end with "occupation or discipline", making this a highly reliable and deterministic signal.

### Pattern 2.2: Tail is a Procedure or Activity

**Signal:** [Negative] — This is a strong negative signal because a method is typically a component of a discipline, not of another peer-level method or activity.

**Confidence:** [High] — This pattern effectively excludes candidates that are other specific actions rather than broad fields, which is a common type of hard negative.

**Verification Type:** [Semantic] — The pattern identifies the concept of a "procedure" or "activity", which can be expressed through various keywords.

**Verification Query:** Does the Tail entity's name or definition indicate it is a specific procedure, activity, or technique?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "procedure" or "activity", or its definition describes it as a specific action or process.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): "laboratory procedure" — Correct answer contrast: The name `occupation or discipline` does not contain "procedure" or "activity" and refers to a field of study, not a single action.

**Rationale:** The `method_of` relation implies a hierarchy of specificity, from a concrete method to an abstract discipline. A candidate that is itself a specific procedure or activity exists at the same conceptual level as the Head, making it an unsuitable Tail.

### Pattern 2.3: Tail is a Substance or Object

**Signal:** [Negative] — This is a strong negative signal because a method is an action, and an action cannot be a "method of" a physical substance or object.

**Confidence:** [High] — This provides a clear ontological constraint that reliably filters out incorrect candidates like chemicals, tissues, or drugs.

**Verification Type:** [Semantic] — This pattern identifies the concept of a physical or chemical entity, which is a semantic category.

**Verification Query:** Does the Tail entity's name or definition indicate it is a substance, chemical, tissue, or other physical object?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "substance", "antibiotic", or "tissue", or its definition describes it as a physical or chemical entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "hazardous or poisonous substance" — Correct answer contrast: The entity `biomedical occupation or discipline` is an abstract field of practice, not a physical substance.

**Rationale:** The `method_of` relation connects an action (Head) to a field of practice (Tail). A physical entity like a substance or tissue cannot be a field of practice, making such candidates ontologically incompatible.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse `method_of` relation exists

**Signal:** [Negative] — This is a strong negative signal because if the Tail is a method of the Head, it is logically inconsistent for the Head to also be a method of the Tail.

**Confidence:** [High] — The presence of the inverse relation `(Tail, method_of, Head)` is a direct contradiction to the queried relation `(Head, method_of, Tail)`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `method_of` edge pointing to the Head?

**Where to Check:** The Tail's neighbor list for an outgoing `method_of` edge, or the Head's neighbor list for an incoming `method_of_inv` edge.

**Accept if:** The graph contains the triple `(Tail, method_of, Head)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): In Sample 2, `(therapeutic or preventive procedure, method_of, ?)` has `laboratory procedure` as a hard negative. The dictionary for `laboratory procedure` shows the edge: `- method_of -> \`\_\_therapeutic or preventive procedure\`` — Correct answer contrast: In Sample 2, the correct answer `occupation or discipline` does not have a `method_of` edge pointing to `therapeutic or preventive procedure`.

**Rationale:** The `method_of` relation is hierarchical and asymmetric. Finding the inverse relation is strong evidence that the candidate is incorrect.

### Pattern 3.2: Tail has `method_of_inv` edges

**Signal:** [Positive] — This is a positive signal because it structurally confirms that the Tail entity is a discipline or field that serves as a parent concept for various methods.

**Confidence:** [High] — Correct Tail entities like `occupation or discipline` are hubs for incoming `method_of` relations, which appear as outgoing `method_of_inv` edges.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `method_of_inv` edge?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one edge of type `method_of_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): `- method_of_inv -> \`\_\_diagnostic procedure\`` — Hard Negative contrast: The entity `hazardous or poisonous substance` has no `method_of_inv` edges; its top relations are `interacts_with_inv`, `complicates`, and `affects`.

**Rationale:** The `method_of_inv` relation is the inverse of `method_of`. An entity that is the object of a `method_of` relation (i.e., a discipline) must be the subject of `method_of_inv` relations. The presence of these edges confirms the Tail's role as a field/discipline.

### Pattern 3.3: Tail has `issue_in_inv` edges

**Signal:** [Positive] — This is a positive signal because it indicates the Tail is a broad domain or topic that many other entities relate to as an "issue," which is characteristic of a discipline or field of study.

**Confidence:** [High] — Both correct Tail types (`occupation or discipline` and `biomedical occupation or discipline`) have a very large number of `issue_in_inv` edges, indicating their central role as broad concepts.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `issue_in_inv` edge?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one edge of type `issue_in_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`occupation or discipline`): `- issue_in_inv -> \`\_\_biomedical occupation or discipline\`` — Hard Negative contrast: The entity `therapeutic or preventive procedure` has no `issue_in_inv` edges in its neighbor list.

**Rationale:** An entity that serves as a container for many "issues" is likely a broad domain, field, or discipline. This is the expected type for the Tail of a `method_of` relation. This pattern provides strong structural evidence for the candidate's suitability.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Hierarchy (Method vs. Discipline)

**Signal:** [Positive] — This is a positive signal that captures the core semantic hierarchy of the relation, where a specific action falls under a general field.

**Confidence:** [Medium] — This rule is generally true but requires semantic interpretation of "specific" vs. "broad," making it less precise than deterministic textual or structural patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a specific activity, procedure, or technique that is practiced or studied within the broader field represented by the Tail entity?

**Where to Apply:** The names and definitions of the Head and Tail entities to assess their relative scope and type.

**Accept if:** The Head represents a concrete action (e.g., a procedure, a technique) and the Tail represents an abstract field of knowledge or professional practice (e.g., a science, a discipline).

**Concrete Example:**
- For `[Positive]`: Principle: "A method is a specific process, while a discipline is a broad field of practice or study that encompasses many methods." — Correct answer type: A `diagnostic procedure` (Head) is a specific type of action performed within the professional field of a `biomedical occupation or discipline` (Tail). — Hard Negative contrast: A `diagnostic procedure` (Head) is not a method *of* a `laboratory procedure` (Hard Negative). They are peer activities, not a method within a discipline.

**Rationale:** This pattern formalizes the inherent hierarchical relationship between a method and its parent discipline. It helps distinguish correct, broad-category Tails from incorrect, peer-level or substance-level Tails, especially when explicit textual or structural signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to prune candidates with a contradictory inverse relation. |
| 2    | 2.2        | Negative | High       | Semantic          | Always apply to exclude candidates that are peer-level procedures or activities. |
| 3    | 2.3        | Negative | High       | Semantic          | Always apply to exclude candidates that are ontologically invalid (substances, objects). |
| 4    | 2.1        | Positive | High       | Deterministic     | Apply to identify strong candidates that match the required naming convention. |
| 5    | 3.2        | Positive | High       | Deterministic     | Apply to structurally confirm the candidate is a discipline with methods.      |
| 6    | 3.3        | Positive | High       | Deterministic     | Apply to structurally confirm the candidate is a broad domain.                 |
| 7    | 4.1        | Positive | Medium     | Semantic          | Use as a fallback to reason about the semantic hierarchy if other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (Negative Patterns):** The negative patterns (3.1, 2.2, 2.3) are ranked highest because they are extremely precise. They identify logically or ontologically inconsistent candidates, allowing for efficient pruning of the search space. Pattern 3.1 is first as it identifies a direct logical contradiction.
- **Rank 4 (Textual Positive):** Pattern 2.1 is the highest-ranked positive pattern. It is a deterministic check on the entity name that perfectly matches the type of all correct answers in the samples, making it a highly precise inclusion criterion.
- **Rank 5-6 (Structural Positive):** Patterns 3.2 and 3.3 provide strong, independent structural confirmation that the candidate has the properties of a discipline. They are ranked below the primary textual pattern but are excellent for reinforcing a choice.
- **Rank 7 (General Knowledge):** Pattern 4.1 is ranked last. It captures the core semantics of the relation but is less precise due to its reliance on interpretation. It serves as a valuable fallback when more concrete signals are unavailable or fail to distinguish between plausible candidates.