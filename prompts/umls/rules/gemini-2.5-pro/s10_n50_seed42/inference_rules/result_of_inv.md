# Relation Analysis: `result_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a cause or process, and the Tail entity is a result or outcome of that process. This is derived from the inverse relationship: `(Tail, result_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Domain Keywords

**Signal:** [Positive] — Shared terminology suggests the Head and Tail belong to a related conceptual domain, making a causal link more plausible.

**Confidence:** [Low] — This is a weak heuristic, as keywords can be generic. It is best used as a fallback when structural signals are absent.

**Verification Type:** [Semantic] — Identifying "relevant" keywords requires interpretation of the domain.

**Verification Query:** Do the definitions of the Head and the Tail share relevant, non-trivial keywords (e.g., "behavior", "cellular", "genetic", "abnormality")?

**Where to Look:** The `Description` field of the Head and Tail entities.

**Accept if:** The definitions of the Head and Tail share one or more specific, domain-relevant keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental or behavioral dysfunction`): Head `social behavior` description contains "behavior". Tail `mental or behavioral dysfunction` description contains "behavioral". — Hard Negative contrast: The description for `clinical attribute` ("Entity–attribute–value model (EAV)...") does not share relevant keywords with the description for `social behavior`.

**Rationale:** In biomedical ontologies, entities that are causally linked often operate in the same functional area, which is reflected by shared specific terminology in their definitions. This pattern captures this weak semantic coherence.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Common Result Type

**Signal:** [Positive] — This pattern identifies if the candidate is the *type* of entity that can be a result in this knowledge graph.

**Confidence:** [Medium] — This is a strong heuristic for ontological consistency. It filters out entities that are not outcomes but doesn't confirm the specific link to the Head.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `result_of_inv` edge in its neighbor list?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more `result_of_inv ->` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental or behavioral dysfunction`): `- result_of_inv -> \`\_\_acquired abnormality\`` — Hard Negative contrast: `body space or junction` is a hard negative for query `(anatomical abnormality, result_of_inv, ?)`. Its dictionary entry shows zero `result_of_inv` edges.

**Rationale:** The `result_of_inv` relation implies the Tail is a result. Entities that are outcomes (like diseases, abnormalities, or functions) are often the result of many different causes and thus have many incoming `result_of` edges, which are stored as outgoing `result_of_inv` edges. Candidates lacking any such edges are likely not "result" types in this ontology.

### Pattern 3.2: Strong Association via `manifestation_of`

**Signal:** [Positive] — The `manifestation_of` relation indicates a strong, clinically relevant association between a sign/symptom and an underlying condition, which often co-occurs with or implies a causal link.

**Confidence:** [Medium] — The presence of this link is a strong positive signal of relevance, but the causal direction can be complex or bidirectional in the data, so it's not perfectly deterministic for `result_of_inv`.

**Verification Type:** [Deterministic] — This is a check for a specific edge between the Head and Tail.

**Verification Query:** Is there a `manifestation_of` or `manifestation_of_inv` edge between the Head and the Tail?

**Where to Check:** The "Existing relations with Head" field in the sample data, or the Head's neighbor list.

**Accept if:** An edge of type `manifestation_of` or `manifestation_of_inv` exists between the Head and the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental or behavioral dysfunction`): For the query `(social behavior, result_of_inv, ?)`, the sample data shows `Existing relations with Head: [manifestation_of]`. — Hard Negative contrast: For the same query, the hard negative `experimental model of disease` has no `manifestation_of` or `manifestation_of_inv` link to the head.

**Rationale:** The data shows that `result_of` and `manifestation_of` are tightly coupled, even forming feedback loops where causality is bidirectional. The presence of a `manifestation_of` link in either direction is a strong indicator of the kind of close relationship that is often also labeled as `result_of_inv`, making it a useful, if not perfectly precise, positive signal.

### Pattern 3.3: Abstract Concept Exclusion

**Signal:** [Negative] — This pattern identifies and excludes candidates that are ontologically incompatible with being a biological result.

**Confidence:** [High] — This is a strong negative filter based on a clear ontological category mismatch.

**Verification Type:** [Deterministic] — The check is based on the candidate entity's type, which is explicit in its name.

**Verification Query:** Is the Tail an abstract, non-biological concept such as `idea or concept`, `spatial concept`, or `qualitative concept`?

**Where to Check:** The Tail entity name.

**Accept if:** The Tail's name is one of `idea or concept`, `spatial concept`, `qualitative concept`, or similar non-physical concepts.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`idea or concept`): This entity appears as a hard negative in samples for queries like `(anatomical abnormality, result_of_inv, ?)`. — Correct answer contrast: Correct answers for that query, such as `mental or behavioral dysfunction`, are concrete biomedical phenomena, not abstract concepts.

**Rationale:** The `result_of` relation in this biomedical graph connects physical, biological, or chemical phenomena. Abstract concepts from philosophy or mathematics cannot be the result of a biological process in this context. This pattern reliably prunes a class of irrelevant candidates.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune ontologically incompatible candidates.         |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to find candidates with a strong, direct clinical association.       |
| 3    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply to check if a candidate is the right "type" of entity to be a result. |
| 4    | 2.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback or tie-breaker when structural signals are weak/ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.3 is ranked first** because it is a high-confidence, deterministic negative filter. It efficiently removes a class of candidates that are fundamentally incorrect, providing the highest precision.
- **Pattern 3.2 is ranked second** because it checks for a specific, highly relevant structural link (`manifestation_of`). While the causality in the data is complex, this edge's presence is a strong positive indicator of a close relationship, making it more precise than more general heuristics.
- **Pattern 3.1 is ranked third** as it provides a valuable, more general structural heuristic. It assesses a candidate's general plausibility as an "outcome" within the graph's ontology. It is less precise than a direct link (Pattern 3.2) but has broader coverage.
- **Pattern 2.1 is ranked last** because it relies on semantic interpretation of text, which is inherently less precise and reliable than structural graph patterns. It serves as a weak signal when other, stronger patterns do not fire.