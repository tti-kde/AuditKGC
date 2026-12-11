# Relation Analysis: `manifestation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a condition, disease, or dysfunction) has the Tail entity (a sign, symptom, finding, or secondary condition) as one of its manifestations. This is the inverse of `manifestation_of`, so `(Head, manifestation_of_inv, Tail)` is equivalent to `(Tail, manifestation_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Pathological Entity Type

**Signal:** [Negative] — This signal identifies candidates that are semantically incompatible with being a medical manifestation.

**Confidence:** [High] — Entities representing behaviors or abstract attributes are fundamentally different from pathological conditions or their observable signs.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to determine its semantic category.

**Verification Query:** Does the Tail's name or definition indicate it is a behavior, a social concept, or a general attribute rather than a pathological condition, finding, or symptom?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains "behavior" or "attribute", or its definition describes actions, mannerisms, or abstract properties instead of a medical condition or finding.

**Concrete Example:**
- Hard Negative (`behavior`): The name contains "behavior" and the definition describes it as "the range of actions and mannerisms made by individuals".
- Correct answer contrast (`sign or symptom`): The name refers to a clinical observation, and its definition provides examples like "fever, swollen lymph", which are pathological signs.

**Rationale:** The `manifestation_of` relation connects pathological states to their observable evidence or resultant conditions. General behaviors or abstract attributes do not fit this model and are therefore incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Asymmetric Manifestation

**Signal:** [Negative] — This pattern identifies a direct contradiction: if the Head is a manifestation of the Tail, the reverse is highly unlikely to be true.

**Confidence:** [High] — The `manifestation_of` relationship is inherently directional and asymmetric (causal/hierarchical), so finding the reverse relationship is a strong disqualifier.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Head have an outgoing `manifestation_of` edge to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains an edge of the form `manifestation_of -> Tail`.

**Concrete Example:**
- Hard Negative (`pathologic function` for query `(disease or syndrome, ...)`): The dictionary for `disease or syndrome` contains the edge: `- manifestation_of -> \`\_\_pathologic function\``.
- Correct answer contrast (`sign or symptom`): The dictionary for `disease or syndrome` does not contain the edge `manifestation_of -> sign or symptom`.

**Rationale:** The query `(Head, manifestation_of_inv, Tail)` asks if `(Tail, manifestation_of, Head)` is true. If the graph already contains `(Head, manifestation_of, Tail)`, then the relationship is in the opposite direction. Given the asymmetry of this relation, the queried direction is almost certainly false.

### Pattern 3.2: Tail is an Evidentiary Concept

**Signal:** [Positive] — This pattern identifies candidates that are structurally defined as types of clinical evidence.

**Confidence:** [Medium] — This is a reliable indicator for one major class of correct answers (findings, symptoms, test results), but it does not cover other valid answers like secondary diseases or abnormalities.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, observable edge types.

**Verification Query:** Does the Tail have an outgoing `evaluation_of`, `indicates`, or `diagnoses` edge to any entity?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one outgoing edge of type `evaluation_of`, `indicates`, or `diagnoses`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): `- evaluation_of -> \`\_\_cell or molecular dysfunction\`` — Hard Negative contrast: The dictionary entry for `neoplastic process` (a hard negative in Sample 1) shows no outgoing `evaluation_of`, `indicates`, or `diagnoses` edges.

**Rationale:** Entities like `sign or symptom`, `finding`, and `laboratory or test result` are structurally characterized by their role in evaluating, diagnosing, or indicating other conditions. The presence of these specific outgoing relations is a strong signal that the candidate is an "evidentiary" concept, which is a common type of manifestation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Pathological Cause and Effect

**Signal:** [Positive] — This pattern captures the fundamental medical principle that diseases cause observable effects.

**Confidence:** [Medium] — This is a good general heuristic but can be overly broad, as many pathological states are related without one being a direct manifestation of the other. It serves as a useful fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical or biological knowledge, is the Tail a plausible sign, symptom, finding, or secondary condition that could result from the Head condition?

**Where to Apply:** The semantic types implied by the Head and Tail entity names and definitions.

**Accept if:** The Head represents a pathological process, condition, or abnormality, and the Tail represents a type of observable evidence (like a symptom or lab result) or a plausible resulting secondary condition.

**Concrete Example:**
- For `[Positive]`: Principle: "Diseases and dysfunctions cause observable signs, symptoms, and other abnormalities." — Correct answer type: An entity like `sign or symptom` is, by definition, an observable manifestation of an underlying condition like `disease or syndrome`. — Hard Negative contrast: An entity like `behavior` represents a general action, not inherently a pathological finding. While a disease can affect behavior, the behavior itself is not typically classified as a manifestation in the same way a symptom is.

**Rationale:** This pattern formalizes the core semantics of the relation. It is particularly useful when structural signals are sparse or when trying to distinguish between multiple plausible-seeming candidates by reasoning about the nature of the cause (Head) and effect (Tail).

### Pattern 4.2: Mutually Exclusive Categories

**Signal:** [Negative] — This pattern uses domain knowledge to identify candidates that are ontologically incompatible with the head entity.

**Confidence:** [High] — When two categories are defined in opposition to each other (e.g., based on onset), one cannot be a manifestation of the other. This is a strong and reliable exclusion principle.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their definitions or common medical understanding, do the Head and Tail belong to mutually exclusive categories (e.g., congenital vs. acquired)?

**Where to Apply:** The definitions and names of the Head and Tail entities.

**Accept if:** The Head and Tail represent concepts that are defined in opposition to each other, making a manifestation relationship logically impossible.

**Concrete Example:**
- For `[Negative]`: Principle: "Some medical categories are defined by mutual exclusion, such as the time of onset." — Hard Negative type: `acquired abnormality` is defined as developing after birth, which is ontologically incompatible with being a manifestation of a `congenital abnormality` (defined as present at birth). This is seen in Sample 2. — Correct answer contrast: `sign or symptom` has no such definitional conflict with `congenital abnormality`; a congenital condition can certainly have signs and symptoms.

**Rationale:** This pattern leverages fundamental ontological distinctions within the medical domain. It provides a high-precision method for excluding candidates that, while potentially related in some way, cannot logically be a manifestation due to their core definitions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a direct structural contradiction is the strongest signal. |
| 2    | 4.2        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates based on strong ontological exclusion rules.       |
| 3    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates that are of a fundamentally wrong semantic type.   |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to identify the common class of "evidentiary" answers.               |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a general fallback to assess plausibility when other signals are weak. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 4.2, 2.1) should be used first to aggressively prune the list of candidates. Pattern 3.2 can then identify a specific class of high-probability positive candidates. Finally, Pattern 4.1 serves as a general semantic check for any remaining candidates.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a direct, structural contradiction of the relation's asymmetry. It is the most precise and reliable signal available.
- **Pattern 4.2** is ranked second as it leverages high-confidence, definitional exclusions from domain knowledge, which are nearly as reliable as a direct structural contradiction.
- **Pattern 2.1** is ranked third. It is another high-confidence negative pattern based on semantic type, which effectively filters out a different class of invalid candidates than 4.2.
- **Pattern 3.2** is the highest-ranked positive pattern. While it only covers a subset of correct answers (the "evidentiary" ones), it does so with high precision based on a clear structural signature.
- **Pattern 4.1** is ranked last because it is the most general and least precise pattern. It captures the core meaning of the relation but relies on broad semantic interpretation, making it best suited as a fallback when more specific signals are absent.