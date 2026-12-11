# Relation Analysis: `causes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a cause of the Head entity, which is typically a negative health outcome like a disease, abnormality, or injury.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Harm Language in Tail Definition

**Signal:** [Positive] — If a candidate's definition explicitly describes it as harmful, it is a strong candidate for causing a negative health outcome.

**Confidence:** [High] — This pattern relies on definitional properties of the candidate that directly align with the semantics of the `causes` relation.

**Verification Type:** [Semantic] — This requires interpreting the definition for words that imply harm, which goes beyond simple keyword matching.

**Verification Query:** Does the Tail's definition contain words indicating inherent harm, such as "poison", "toxic", "hazardous", "harm", "infectious", or "pathogen"?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The definition contains one or more of the specified keywords in a context describing the entity's nature.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hazardous or poisonous substance`): "In biology, **poisons** are substances that cause death, injury or **harm** to organisms..." — Hard Negative contrast: The definition for `chemical` ("A chemical substance is a form of matter having constant chemical composition and characteristic properties.") is neutral and lacks any language of harm.

**Rationale:** The `causes` relation in this biomedical context often links a harmful agent to a pathological effect. An entity defined by its harmfulness (e.g., a poison, a pathogen) is therefore a prime candidate. This pattern has high precision, though its coverage may be limited to entities with sufficiently descriptive definitions.

---

## 3. Structural Patterns

### Pattern 3.1: Diagnostic Relationship with Head

**Signal:** [Negative] — An entity used to diagnose a condition is not the cause of that condition.

**Confidence:** [High] — The roles of a causal agent and a diagnostic tool are mutually exclusive in this context.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `diagnoses` edge pointing to the Head?

**Where to Check:** The Tail's outgoing edges, or the `Existing relations with Head` field in the sample data.

**Accept if:** An edge of the form `(Tail, diagnoses, Head)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pharmacologic substance` for query `(pathologic function, causes_inv, ?)`): The sample data shows `Existing relations with Head: [..., diagnoses_inv, ...]`, which corresponds to the edge `(pathologic function, diagnoses_inv, pharmacologic substance)`, equivalent to `(pharmacologic substance, diagnoses, pathologic function)`. — Correct answer contrast: Correct answers for the same query, such as `eicosanoid` or `hazardous or poisonous substance`, do not have a `diagnoses` relationship with `pathologic function`.

**Rationale:** This pattern identifies candidates that have a diagnostic, rather than causal, relationship with the head entity. This is a strong disqualifying signal, as diagnosis and causation are opposing functions. While its coverage is low across the samples, its precision is very high when it applies.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Primary Function vs. Incidental Effect

**Signal:** [Positive] — A candidate is more likely to be the correct cause if causing the Head's condition is its primary, definitional function, rather than a rare or secondary side effect.

**Confidence:** [Low] — This requires significant domain knowledge to distinguish between primary functions and side effects, making it highly interpretive and less certain than observable KG signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is causing the Head's condition a primary or well-known characteristic of the Tail, as opposed to a less common side effect?

**Where to Apply:** The general understanding of the entity types involved, comparing the Tail's primary purpose with the specific outcome represented by the Head.

**Accept if:** The causal link is definitional or a primary mechanism of action for the Tail entity type.

**Concrete Example:**
- For `[Positive]`: Principle: "Some causal links are definitional (e.g., a poison causes poisoning), while others are incidental (e.g., a therapeutic drug has a toxic side effect). The former is a stronger signal." — Correct answer type: For the query `(injury or poisoning, causes_inv, ?)`, the candidate `hazardous or poisonous substance` is an excellent fit because causing injury/poisoning is its defining characteristic. — Hard Negative contrast: For the same query, `pharmacologic substance` is a weaker candidate. While drugs can be poisonous in overdose, their primary purpose is therapeutic. Causing injury is an incidental side effect, not their main function.

**Rationale:** This pattern addresses the ambiguity where many candidates are plausible causes. It prioritizes candidates whose fundamental nature is to cause the effect in question. It serves as a fallback reasoning mechanism when more direct textual or structural signals are absent or fail to discriminate between strong candidates, which is common for this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a `diagnoses` link is a strong disqualifier.           |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when a candidate is not disqualified; strong positive evidence.        |
| 3    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a fallback to resolve ambiguity between otherwise plausible candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-confidence negative signal. If an entity is used to diagnose a condition, it is fundamentally not its cause. This provides a clear and reliable exclusion rule.
- **Pattern 2.1** is ranked second. It is a high-confidence positive signal based on explicit textual evidence in the entity's own definition. When an entity is defined by its harmful nature, it is a very strong candidate for causing a harmful outcome.
- **Pattern 4.1** is ranked last because it relies on nuanced domain knowledge and interpretation, making it the least certain. It is a necessary fallback for this difficult relation, where many candidates are structurally and textually similar, but it should only be used to break ties or when no other signals are present.