# Relation Analysis: `indicates_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a condition, state, or disease) is indicated by the Tail (an observation, test result, or factor). This is the inverse of the `indicates` relation, meaning `(Tail, indicates, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Test, Result, or Factor

**Signal:** [Positive] — This is a positive signal because entities whose names suggest they are measurements or markers are prime candidates for being indicators.

**Confidence:** [High] — The naming convention is a very strong signal for an entity's intended role in this ontology.

**Verification Type:** [Semantic] — This pattern requires interpreting the meaning of words like 'test', 'result', or 'factor', which is a semantic task.

**Verification Query:** Does the Tail's name contain words related to testing, measurement, or observation (e.g., 'test', 'result', 'laboratory', 'factor')?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name includes keywords such as "laboratory", "test", "result", or "factor".

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "The name contains 'laboratory', 'test', and 'result'." — Hard Negative contrast: The name `enzyme` does not contain any indicator-related keywords.

**Rationale:** The relation `indicates_inv` seeks an "indicator" for the Head. Entities explicitly named as tests, results, or factors are, by definition, created to serve this indicative purpose. This is a strong semantic clue about the entity's function.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Indicating Entity Type

**Signal:** [Positive] — This is a positive signal because having outgoing `indicates` edges is the primary structural marker for an entity that can act as an indicator.

**Confidence:** [High] — The absence of any `indicates` edges is a powerful negative filter. Its presence is a necessary, though not always sufficient, condition for a correct answer.

**Verification Type:** [Deterministic] — This is a binary check for the presence of a specific edge type in the entity's neighbor list.

**Verification Query:** Does the Tail have any outgoing `indicates` edges in its neighbor list?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `- indicates -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): `- indicates -> disease or syndrome` — Hard Negative contrast: The entity dictionary entry for `enzyme` shows no outgoing `- indicates ->` edges.

**Rationale:** The query `(Head, indicates_inv, ?Tail)` is equivalent to finding a `Tail` for which `(Tail, indicates, Head)` is true. Therefore, any valid `Tail` must be the kind of entity that can be the subject of an `indicates` triple. Structurally, these are the entities that have outgoing `indicates` edges. This pattern filters out all candidates that are never used as indicators anywhere in the graph.

### Pattern 3.2: Confirmatory Diagnostic Relationship

**Signal:** [Positive] — This is a positive signal because relations like `evaluation_of` and `manifestation_of` are semantically very close to `indicates`, and their presence strongly suggests the entities are related in the required way.

**Confidence:** [High] — This pattern has very high precision. If a test result is an "evaluation of" a disease, it almost certainly also "indicates" it. However, its coverage is low, as it only applies to certain types of indicators.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, pre-existing edges between the Head and Tail.

**Verification Query:** Does an `evaluation_of_inv`, `manifestation_of_inv`, or `associated_with_inv` edge already exist between the Head and the Tail?

**Where to Check:** The "Existing relations with Head" field in the sample case data for the Tail candidate.

**Accept if:** The list of existing relations includes `evaluation_of_inv`, `manifestation_of_inv`, or `associated_with_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "Existing relations with Head: [associated_with_inv, evaluation_of_inv, manifestation_of_inv]" — Hard Negative contrast: The existing relations for `enzyme` are `[affects_inv, causes_inv, complicates_inv]`, none of which are the target diagnostic relations.

**Rationale:** Relations like `evaluation_of`, `manifestation_of`, and `associated_with` are thematically linked to `indicates`. Their existence between a candidate Tail and the Head serves as strong corroborating evidence. For example, if a lab result is an `evaluation_of` a dysfunction, it is inherently an indicator for it. This pattern captures these strong semantic overlaps.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Indicator vs. Functional Component

**Signal:** [Positive] — This is a positive signal because it favors entities that are conceptually measurements or observations over those that are functional biological parts.

**Confidence:** [Medium] — This relies on a correct interpretation of the entity's role from a biomedical perspective, which can be ambiguous. However, it provides a crucial logical distinction when structural signals are similar, as seen in the sample case's high common neighbor overlap.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, does the Tail entity represent a type of measurement or observation, rather than a functional biological component?

**Where to Apply:** The semantic category of the Tail entity, as understood from its name and general biomedical knowledge.

**Accept if:** The Tail entity represents a measurement, observation, or a class of markers (e.g., 'factor', 'marker'), rather than a class of functional molecules or structures (e.g., 'enzyme', 'hormone', 'receptor').

**Concrete Example:**
- For `[Positive]`: Principle: "In medicine, an 'indicator' (e.g., a test result) is conceptually distinct from the biological substance or process it measures (e.g., a hormone)." — Correct answer type: `laboratory or test result` is by definition a measurement. `immunologic factor` represents a class of substances often used as measurable markers. — Hard Negative contrast: `enzyme`, `hormone`, and `receptor` are functional classes of molecules. While their levels can be measured, the entities themselves are not the indicators; the measurement of their levels is. This KG correctly separates these concepts.

**Rationale:** This pattern captures the ontological distinction between a thing and the measurement of that thing. The `indicates` relation connects an indicator (the measurement/observation) to the condition it points to. Therefore, the Tail of `indicates_inv` should be the indicator itself. This principle explains why entities like `enzyme` or `hormone` are poor candidates, even if their levels are what a `laboratory or test result` might measure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; a strong filter. |
| 2    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply if Tail passes 3.1 or as a primary signal. |
| 3    | 3.2        | [Positive]            | [High]     | [Deterministic]   | As a high-precision confirmation for candidates that pass other checks. |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a fallback or to resolve ambiguity when other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, structural prerequisite. An entity that has never been observed to `indicate` anything is an extremely unlikely candidate to be the answer to an `indicates_inv` query. It perfectly separates correct from incorrect answers in the sample.
- **Pattern 2.1** is ranked second. It is also highly effective and captures the semantic essence of an indicator through keywords. It is ranked below 3.1 only because checking graph structure is often more rigid and reliable than keyword matching.
- **Pattern 3.2** is ranked third because it is extremely precise but has low coverage. It's a "smoking gun" pattern—if it fires, the candidate is almost certainly correct, but it will miss many other valid candidates. It serves as an excellent confidence booster.
- **Pattern 4.1** is ranked last as it is the most abstract. It provides the underlying domain logic for why the other patterns work and is useful for resolving ambiguity or handling novel entities where clear textual or structural signals might be missing.