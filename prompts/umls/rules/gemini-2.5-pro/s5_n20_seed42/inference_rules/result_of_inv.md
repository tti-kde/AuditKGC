# Relation Analysis: `result_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a state, process, or outcome that is a consequence of, or is brought about by, the Tail entity. This is the inverse of the `result_of` relation, so `(Head, result_of_inv, Tail)` is equivalent to `(Tail, result_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Abstract or Spatial Entity Exclusion

**Signal:** [Negative] — This is a negative signal because the `result_of` relation in this knowledge graph connects biological, medical, or physical phenomena, not abstract concepts or locations.

**Confidence:** [High] — This pattern reliably identifies and excludes hard negatives that are ontologically incompatible with being a cause or process in this domain.

**Verification Type:** [Deterministic] — The check is based on the presence of specific keywords in the entity name, which is a direct string match.

**Verification Query:** Does the Tail's entity name contain any of the following substrings: "concept", "idea", "area", or "space"?

**Where to Look:** The entity name of the Tail candidate.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`qualitative concept`): The name contains the disqualifying keyword "[concept]". — Correct answer contrast: The name of the correct answer `disease or syndrome` does not contain any of the specified keywords.

**Rationale:** The `result_of` relation connects processes, functions, and conditions. Abstract ideas, spatial concepts, and geographic areas do not fit the role of a direct cause or antecedent process for a biological or medical outcome in this KG's schema. This pattern effectively filters out candidates from unrelated semantic categories.

---

## 3. Structural Patterns

### Pattern 3.1: Causal Relational Signature

**Signal:** [Positive] — This is a positive signal because entities that act as causes or processes are characterized by their participation in causal, effectual, and procedural relationships.

**Confidence:** [Medium] — This is a strong heuristic for identifying the correct type of entity, but it is semantic and may not distinguish between very similar candidates (e.g., a correct answer and a closely related hard negative).

**Verification Type:** [Semantic] — This requires interpreting the "type" of a relation (e.g., causal, locational) and assessing the overall signature, which is not a binary check.

**Verification Query:** Does the Tail candidate's list of top relations prominently feature causal, process-oriented, or effect-related relations (e.g., `causes`, `affects`, `process_of`, `result_of`, and their inverses)?

**Where to Check:** The list of top relations in the Tail candidate's graph properties.

**Accept if:** The Tail's top relations are dominated by process/causal types, and not by locational (`location_of`, `contains`) or purely taxonomic (`isa`) types.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): Top relations are `- affects_inv(34), causes_inv(29), process_of(22), affects(22), result_of(21)`. These are all process/causal. — Hard Negative contrast: The hard negative `body space or junction` has top relations `- location_of(19), isa(4), contains(3)`, which are locational and taxonomic, indicating it is not a process-like entity.

**Rationale:** An entity's role in the graph is defined by the types of relations it participates in. Good candidates for the `Tail` of a `result_of` relation are themselves causes and processes. Their relational signature reflects this, contrasting with entities that are primarily locations, abstract concepts, or other non-causal types.

### Pattern 3.2: High Out-Degree for `result_of`

**Signal:** [Positive] — This is a positive signal because an entity that causes many different outcomes is a strong candidate for being a cause in general.

**Confidence:** [Medium] — While a strong indicator, the exact count is not a perfect threshold, and some valid causes might have few documented effects in the KG. It is a strong heuristic rather than a strict rule.

**Verification Type:** [Semantic] — This pattern relies on a threshold (e.g., "more than 5 edges"), which is a semantic choice, not a deterministic property.

**Verification Query:** Does the Tail candidate have a significant number of outgoing `result_of` edges to other entities?

**Where to Check:** The graph properties of the Tail candidate, specifically the count associated with the `result_of` relation.

**Accept if:** The count of `(Tail, result_of, ?)` edges is significantly greater than one (e.g., >5).

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): The graph properties show `result_of(21)`, indicating it is the cause of 21 different outcomes. — Hard Negative contrast: The hard negative `body space or junction` has graph properties showing `result_of(1)`, indicating it is not a prolific cause in the context of this relation.

**Rationale:** The `result_of` relation points from a cause/process to an effect. Entities that represent significant causal processes (e.g., `neoplastic process`, `disease or syndrome`) will naturally have many documented effects in a comprehensive knowledge graph. A high out-degree for the `result_of` relation is therefore a strong structural marker for an entity being a "causal" type, making it a good candidate for the Tail.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Clinical Consequence vs. Methodological Component

**Signal:** [Positive] — This signal favors candidates that represent a clinical event or state that would naturally precede and necessitate the Head entity as a downstream reaction.

**Confidence:** [Medium] — This requires domain-specific reasoning to distinguish between a reactive consequence and an integral component, which may not always be clear-cut.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a medical or biological domain perspective, is the Head (e.g., a procedure, a function) a plausible downstream consequence or reaction to the Tail (e.g., a condition, an injury), rather than an integral component or definitional part of the Tail?

**Where to Apply:** This reasoning is most useful when structural signals are ambiguous, particularly when dealing with procedures, tests, and experimental models.

**Accept if:** The relationship can be described as "The occurrence of the Tail event/state leads to the Head action/state as a response."

**Concrete Example:**
- For `[Positive]`: Principle: "A clinical condition (Tail) often necessitates a diagnostic or therapeutic action (Head) as a consequence." — Correct answer type: For the query `(laboratory procedure, result_of_inv, ?)`, the candidate `injury or poisoning` is a valid Tail. An injury occurs, and as a result, a lab procedure is performed to diagnose it. The procedure is a reactive consequence. — Hard Negative contrast: For the same query, `experimental model of disease` is a hard negative. A lab procedure is used to *study* or *characterize* the model; it is part of the experimental methodology, not a downstream consequence of the model's existence in the same reactive sense.

**Rationale:** The `result_of` relation in this KG appears to model not just direct physical causation but also sequential chains of events, especially in a clinical workflow. This pattern captures the distinction between "A results in B" as a reactive sequence (which is valid) versus "B is a tool used to study A" (which is not modeled by `result_of`). This domain knowledge helps resolve ambiguity where other structural links like `diagnoses` or `measures` are present for both correct and incorrect candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to quickly eliminate ontologically invalid candidates.  |
| 2    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Apply to remaining candidates to check for a high "causal" out-degree.     |
| 3    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a complementary check for a general process-oriented signature.    |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker for ambiguous cases, especially involving procedures. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence, deterministic filter that can efficiently prune a large portion of irrelevant candidates based on a simple, reliable textual cue.
- **Pattern 3.2** is ranked second because it uses a simple, quantitative structural feature (`result_of` out-degree) that is a very strong proxy for the "causal" nature required of a Tail entity. It is more precise than a general signature check.
- **Pattern 3.1** is ranked third as it provides a broader, qualitative assessment of the candidate's role in the graph. It complements 3.2 and can provide a signal even if the specific `result_of` count is low but other causal relations are numerous.
- **Pattern 4.1** is ranked last because it requires external domain knowledge and nuanced interpretation. It is essential for resolving specific, difficult cases where purely structural or textual signals are insufficient, but its lower scalability and higher complexity make it a fallback option.