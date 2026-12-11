# Relation Analysis: `evaluation_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a finding, measurement, or observation that is used to assess or quantify the Tail entity, which is typically a biological state, process, or attribute.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Biological State or Process

**Signal:** [Positive] — This pattern identifies candidates that belong to the correct semantic category for this relation.

**Confidence:** [High] — All correct answers are biological states, functions, or processes, while hard negatives like `machine activity` are not.

**Verification Type:** [Semantic] — This requires interpreting the meaning of the entity name and its description, as keywords alone may not be sufficient.

**Verification Query:** Does the Tail entity's name or definition describe a biological/clinical function, process, attribute, or pathological state?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords like "function", "process", "dysfunction", "disease", "syndrome", "attribute", or the definition describes a concept within biology or medicine.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): "The name contains the keyword 'function', indicating it is a process or state that can be evaluated." — Hard Negative contrast: The name `machine activity` and its definition ("A worker–machine activity chart...") clearly place it outside the biomedical domain of states or functions.

**Rationale:** The `evaluation_of` relation in this context is specific to the biomedical domain. The Tail must be a concept that can be clinically or biologically evaluated, such as a function, disease, or attribute of an organism.

### Pattern 2.2: Tail is an Evaluative Concept

**Signal:** [Negative] — This pattern disqualifies candidates that are themselves methods of evaluation, rather than the subject of evaluation.

**Confidence:** [High] — A finding cannot be an evaluation of another finding; this represents a type error for the relation.

**Verification Type:** [Semantic] — This requires understanding that terms like "sign" or "result" refer to evidence, not the underlying condition.

**Verification Query:** Is the Tail entity a type of finding, measurement, sign, symptom, or test result itself?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name or definition identifies the Tail as a form of evidence, observation, or measurement.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): "The name 'sign or symptom' explicitly identifies it as a type of finding or evidence, not the condition being evaluated." — Correct answer contrast: A `disease or syndrome` is the underlying condition that *causes* a sign or symptom; it is not a sign or symptom itself.

**Rationale:** The relation `(Head, evaluation_of, Tail)` requires the Head and Tail to be of different semantic types: Head is the evidence, Tail is the phenomenon. If the Tail is also a form of evidence (e.g., `sign or symptom`, `laboratory or test result`), the relation is logically invalid.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Target of Evaluation

**Signal:** [Positive] — This pattern identifies candidates that are structurally positioned as targets for evaluation in the graph.

**Confidence:** [High] — If an entity is the target of an `evaluation_of` relation from anywhere in the graph, it is a plausible candidate for being the target of this specific evaluation.

**Verification Type:** [Deterministic] — This is a direct check of the candidate's existing edges.

**Verification Query:** Does the Tail have an incoming `evaluation_of` edge (i.e., an outgoing `evaluation_of_inv` edge) from any entity?

**Where to Check:** The Tail's neighbor list for any `evaluation_of_inv` edge.

**Accept if:** The Tail's neighbor list contains at least one `evaluation_of_inv ->` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): `- evaluation_of_inv -> \`laboratory or test result\`` — Hard Negative contrast: The `machine activity` entity has no `evaluation_of_inv` edges from relevant entities in its neighbor list, indicating it is not typically a target of evaluation in this context.

**Rationale:** The existence of an `evaluation_of_inv` edge on a candidate demonstrates that the graph already encodes it as something that is evaluated. This is a very strong structural indicator of its suitability as a Tail for this relation.

### Pattern 3.2: Tail is a Hyponym of the Head

**Signal:** [Negative] — This pattern prevents linking a concept to one of its subtypes via a non-hierarchical relation.

**Confidence:** [High] — This is a structural check for the type error described in Pattern 2.2. An entity cannot be an evaluation of its own subtype.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Head and Tail.

**Verification Query:** Does the Tail have an `isa` edge pointing to the Head (i.e., does the Head have an `isa_inv` edge to the Tail)?

**Where to Check:** The Head's neighbor list for an `isa_inv` edge pointing to the Tail.

**Accept if:** The Head's neighbor list contains the edge `isa_inv -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): `- isa_inv -> \`sign or symptom\`` — Correct answer contrast: The `finding` entity has no `isa_inv` edge to correct answers like `pathologic function`.

**Rationale:** If the Tail is a subtype of the Head (e.g., `sign or symptom` is a type of `finding`), then the `evaluation_of` relation is inappropriate. This pattern uses the `isa` hierarchy to detect and exclude such cases.

### Pattern 3.3: Tail is a Hypernym of the Head

**Signal:** [Negative] — Similar to Pattern 3.2, this prevents linking a concept to its supertype via a non-hierarchical relation.

**Confidence:** [High] — This is another structural check for hierarchical confusion.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Head and Tail.

**Verification Query:** Does the Head have an `isa` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list for an `isa` edge pointing to the Tail.

**Accept if:** The Head's neighbor list contains the edge `isa -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`entity`): `- isa -> \`entity\`` — Correct answer contrast: The `finding` entity has no `isa` edge to correct answers like `pathologic function`.

**Rationale:** The `evaluation_of` relation describes a specific functional relationship, not a generic class membership. If the Tail is a direct superclass of the Head, the relationship is hierarchical (`isa`), not evaluative.

### Pattern 3.4: Co-occurrence of `manifestation_of` or `associated_with`

**Signal:** [Positive] — The existence of a closely related semantic link between the Head and Tail is strong evidence.

**Confidence:** [Medium] — This pattern has high precision but not full coverage, as not all correct answers have these pre-existing links.

**Verification Type:** [Deterministic] — This is a direct check of the Head's existing edges.

**Verification Query:** Does the Head have an existing `manifestation_of` or `associated_with` edge to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbor list contains `manifestation_of -> Tail` or `associated_with -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): `- manifestation_of -> \`pathologic function\`` and `- associated_with -> \`pathologic function\`` are present in the `finding` entity's neighbor list. — Hard Negative contrast: The `machine activity` entity has no existing `manifestation_of` or `associated_with` relationship with `finding`.

**Rationale:** If a finding is a `manifestation_of` or `associated_with` a condition, it is functionally used for the `evaluation_of` that same condition. These relations are semantically coupled in the medical domain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biomedical Plausibility

**Signal:** [Positive] — This pattern uses domain knowledge to confirm that the Tail is a plausible subject of biomedical evaluation.

**Confidence:** [Medium] — This is a reliable principle in medicine but requires domain knowledge to apply correctly, making it less certain than direct graph signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biomedical perspective, is the Tail a state, process, or attribute of an organism that would be assessed using clinical or laboratory findings?

**Where to Apply:** The semantic types of the Head and Tail entities. This involves reasoning about whether a `finding` (the Head type) is a standard way to measure or assess the Tail concept.

**Accept if:** The Tail represents a concept (e.g., a disease, a physiological function) that is known to be diagnosed, monitored, or studied using observable evidence like signs, symptoms, or test results.

**Concrete Example:**
- For `[Positive]`: Principle: "Clinical findings are used to evaluate underlying physiological or pathological states." — Correct answer type: `disease or syndrome` is a classic example of a pathological state that is evaluated via findings. — Hard Negative contrast: A `professional or occupational group` is a social construct, not a biological state evaluated by clinical findings. While a doctor (part of a professional group) *uses* findings, the group itself is not the subject of the evaluation.

**Rationale:** This pattern captures the core real-world relationship that the KG is modeling. It serves as a valuable check when structural or simple textual signals are ambiguous or missing, ensuring that the inferred relationship is semantically sound within the biomedical domain.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first to exclude candidates that are subtypes of the Head.    |
| 2    | 3.3        | [Negative]            | [High]     | [Deterministic]   | Always apply first to exclude candidates that are supertypes of the Head.  |
| 3    | 2.2        | [Negative]            | [High]     | [Semantic]        | Apply to semantically exclude candidates that are themselves findings.     |
| 4    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Primary positive structural signal; check if the candidate can be evaluated. |
| 5    | 3.4        | [Positive]            | [Medium]   | [Deterministic]   | Strong positive signal if a closely related edge already exists.           |
| 6    | 2.1        | [Positive]            | [High]     | [Semantic]        | Broadly filter for candidates of the correct semantic type (biological state). |
| 7    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Fallback check for biomedical plausibility when other signals are weak.    |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.2, 3.3, 2.2) should be used first to prune the candidate list decisively. Then, apply the positive patterns in order of precision. Pattern 3.1 is a strong structural indicator. Pattern 3.4 is highly precise when it fires. Pattern 2.1 sets the broad semantic context, and Pattern 4.1 serves as a final semantic check.

**Priority rationale:**

- **Rank 1-3 (Negative Filters):** The negative patterns (3.2, 3.3, 2.2) are ranked highest because they identify clear logical or type errors. Deterministic structural checks (`isa` links) are the most precise, so 3.2 and 3.3 are at the top. The semantic version (2.2) is just below. Removing impossible candidates early is the most efficient strategy.
- **Rank 4 (Pattern 3.1):** This is the most powerful positive structural pattern. A candidate having an existing `evaluation_of_inv` edge is extremely strong evidence of its suitability.
- **Rank 5 (Pattern 3.4):** This pattern is ranked next because the existence of a `manifestation_of` or `associated_with` link is a very high-precision, though less common, indicator.
- **Rank 6 (Pattern 2.1):** This semantic pattern is broader than the structural ones but essential for ensuring the candidate is in the correct domain (a biological state/process). It's less precise than a direct structural link but has wider coverage.
- **Rank 7 (Pattern 4.1):** The General Knowledge pattern is ranked last as it is the most abstract and relies on external knowledge. It's a fallback for cases where the more direct KG-based signals are insufficient.