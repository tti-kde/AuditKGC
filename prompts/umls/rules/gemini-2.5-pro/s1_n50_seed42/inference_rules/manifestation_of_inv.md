# Relation Analysis: `manifestation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an underlying condition, process, or abnormality that has the Head entity as one of its observable effects or manifestations.

---

## 2. Textual Patterns

### Pattern 2.1: Observable Concept Name

**Signal:** [Positive] — This pattern identifies a class of entities representing observations, attributes, or findings, which are valid sources of manifestations in this KG's model.

**Confidence:** [Medium] — It reliably identifies a large subset of correct answers based on a consistent naming convention, which is absent in the hard negative "condition" entities.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name.

**Verification Query:** Does the Tail's name contain any of the following keywords: "finding", "result", "symptom", "attribute", or "sign"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "The name contains the keyword 'result'." — Hard Negative contrast: The name of the hard negative `disease or syndrome` does not contain any of the keywords.

**Rationale:** In the provided samples, entities whose names denote an observation (`finding`, `sign or symptom`), a measurement (`laboratory or test result`), or a property (`clinical attribute`, `organism attribute`) are consistently correct answers. This pattern captures this naming convention, which effectively separates this class of entities from underlying conditions or diseases that are often hard negatives.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying Subtype

**Signal:** [Negative] — This pattern identifies candidates that are subtypes of another valid answer, suggesting they are at the wrong level of abstraction for this relation.

**Confidence:** [High] — It correctly identifies several hard negatives by leveraging the graph's hierarchy, while not incorrectly firing on any of the correct answers.

**Verification Type:** [Deterministic] — The presence of a specific `isa` edge is a binary check.

**Verification Query:** Does the Tail have an `isa` edge pointing to the entity `pathologic function`?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail entity has an edge `isa -> 'pathologic function'`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): `- isa -> \`pathologic function\`` — Correct answer contrast: The correct answer `pathologic function` does not have an `isa` edge to itself. The correct answer `neoplastic process` also has no `isa -> 'pathologic function'` edge listed.

**Rationale:** The query's correct answers include the general concept `pathologic function`. However, several of its specific subtypes (e.g., `disease or syndrome`, `experimental model of disease`) are hard negatives. This indicates that for the relation `manifestation_of_inv` with `physiologic function`, the KG prefers the general concept over its more specific children. Therefore, being a direct subtype of `pathologic function` is a strong negative signal.

### Pattern 3.2: Competing `result_of` Relation

**Signal:** [Negative] — The existence of a `(Head, result_of, Tail)` edge suggests a different, potentially mutually exclusive, relationship between the entities.

**Confidence:** [High] — When a specific alternative relationship is already asserted in the graph, it provides strong evidence against the proposed `manifestation_of_inv` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge.

**Verification Query:** Does the Head have a `result_of` edge pointing to the Tail?

**Where to Check:** The Head's existing relations with the Tail, as listed in the sample case data.

**Accept if:** The graph contains the edge `(Head, result_of, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`acquired abnormality`): The sample data notes "Existing relations with Head: [result_of]", implying the edge `(physiologic function, result_of, acquired abnormality)` exists. — Correct answer contrast: The correct answer `congenital abnormality` does not have a `result_of` relation from the Head; its existing relation is `affects_inv`.

**Rationale:** The relations `result_of` and `manifestation_of_inv` describe different causal or associative pathways. If the graph already states that the Tail is a `result_of` the Head, it is unlikely that the Tail is also the source of the Head as a manifestation. The presence of this competing relation is a strong disqualifier.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Domain Mismatch

**Signal:** [Negative] — This pattern disqualifies candidates from semantic domains that are incompatible with the biomedical context of the query.

**Confidence:** [High] — A mismatch in fundamental domains (e.g., sociology vs. biology) is a definitive reason to reject a candidate, regardless of any superficial structural similarities.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity primarily related to social or group behavior rather than individual biology, pathology, or medicine?

**Where to Apply:** The Tail's name, definition, and characteristic neighbor relations.

**Accept if:** The Tail's semantics and graph context place it in a domain (like social science) that is incompatible with the Head's domain (biology/physiology).

**Concrete Example:**
- For `[Negative]`: Principle: "Relations in this biomedical KG connect entities within a coherent domain." — Hard Negative type: `social behavior` is defined by interactions between organisms and has neighbors like `exhibits_inv -> group`, placing it in a sociological domain. — Correct answer contrast: Correct answers like `neoplastic process` are firmly within the biomedical domain of the Head `physiologic function`.

**Rationale:** The relation `manifestation_of` in this knowledge graph describes a biomedical link. A concept from a distinct domain like `social behavior` is semantically incompatible as a source for a `physiologic function` manifestation. This pattern acts as a sanity check to prune candidates that are topically irrelevant despite any accidental structural similarities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | To filter candidates that are at a wrong (too specific) level of abstraction. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | To filter candidates where a different, competing relation is already known. |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | To filter candidates from a completely unrelated semantic domain.           |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | To identify a class of correct "observable" entities by their naming convention. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it's a high-precision structural rule that leverages the KG's own ontology to resolve ambiguity between levels of abstraction (e.g., `pathologic function` vs. `disease or syndrome`).
- **Pattern 3.2** is ranked second as another high-precision structural filter. The existence of a specific, competing relation is strong evidence to disqualify a candidate.
- **Pattern 4.1** is ranked third. It is also a high-precision filter, but it relies on general knowledge and applies to cases of gross semantic mismatch, which may be less common than the subtle ontological issues addressed by 3.1 and 3.2.
- **Pattern 2.1** is ranked last. It is a useful positive heuristic that identifies a large class of correct answers. However, it is ranked below the negative filters because its signal (naming convention) is generally less precise than a direct structural or ontological disqualification. It is best used to find good candidates among those that have not been filtered out by the higher-priority negative patterns.