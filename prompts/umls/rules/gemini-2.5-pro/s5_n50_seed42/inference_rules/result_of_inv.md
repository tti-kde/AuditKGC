# Relation Analysis: `result_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is an outcome or consequence that can be produced by the Tail entity, which is typically a process, event, or condition. This is the inverse of the `result_of` relation, so `(Head, result_of_inv, Tail)` is equivalent to `(Tail, result_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Exclude Abstract Concepts

**Signal:** [Negative] — This is a negative signal because abstract concepts are not plausible causes for the biological and pathological processes that typically appear as Head entities.

**Confidence:** [High] — Candidates with these keywords are consistently Hard Negatives across all samples, indicating they belong to an incorrect semantic category.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail's name contain the word "concept" or "idea"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains the substring "concept" or "idea".

**Concrete Example:**
- Hard Negative (`idea or concept`): "idea or concept" — Correct answer contrast: The name of the correct answer `experimental model of disease` does not contain "concept" or "idea".

**Rationale:** In this biomedical knowledge graph, abstract concepts are ontologically distinct from the concrete processes, functions, and diseases involved in causal `result_of` relationships. Identifying a candidate as an abstract concept is a strong indicator that it is not a valid cause.

### Pattern 2.2: Exclude Spatial Entities

**Signal:** [Negative] — This is a negative signal because spatial entities represent locations, not causal agents.

**Confidence:** [High] — Candidates representing locations are consistently Hard Negatives, as they describe *where* something happens, not *why*.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail's name contain "space", "junction", "area", or "location"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains any of the keywords: "space", "junction", "area", "location".

**Concrete Example:**
- Hard Negative (`body space or junction`): "body space or junction" — Correct answer contrast: The name of the correct answer `molecular function` does not contain any of these spatial keywords.

**Rationale:** The `result_of` relation captures causality. A physical or geographic location is a context, not a cause in the same way a process or disease is. This pattern filters out candidates that have a locational relationship rather than a causal one.

---

## 3. Structural Patterns

### Pattern 3.1: Definitional Inverse Edge

**Signal:** [Positive] — This is a positive signal because it directly confirms the base relationship that `result_of_inv` is the inverse of.

**Confidence:** [High] — The existence of the `(Tail, result_of, Head)` edge is the ground truth definition for the `(Head, result_of_inv, Tail)` query.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have a `result_of` edge pointing to the Head?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an entry of the form `- result_of -> \`\_\_Head\``.

**Concrete Example:**
- For `(pathologic function, result_of_inv, ?)`:
- Correct answer (`experimental model of disease`): `- result_of -> \`\_\_pathologic function\`` — Hard Negative contrast: The Hard Negative `organism function` does not have an outgoing `result_of` edge to `pathologic function` in its neighbor list.

**Rationale:** This pattern is the most direct and reliable way to verify the relationship. It leverages the explicit structure of the graph to confirm the inverse relationship.

### Pattern 3.2: High Neighborhood Overlap

**Signal:** [Positive] — This is a positive signal because entities in a causal relationship within this domain tend to be semantically close and interact with a similar set of other entities.

**Confidence:** [Medium] — A high Jaccard score is a strong indicator of semantic relatedness, but some valid answers can have lower scores, and some Hard Negatives can have high scores, making it a powerful but not infallible heuristic.

**Verification Type:** [Semantic] — The determination of a "high" overlap is not a fixed binary and requires setting a threshold.

**Verification Query:** Do the Head and the Tail share a significant number of graph neighbors?

**Where to Check:** The neighbor lists of the Head and the Tail.

**Accept if:** The Jaccard similarity between the set of neighbors of the Head and the set of neighbors of the Tail is high (e.g., > 0.4).

**Concrete Example:**
- For `(pathologic function, result_of_inv, ?)`:
- Correct answer (`experimental model of disease`): Has a Jaccard similarity of 0.841 with the Head `pathologic function`. — Hard Negative contrast: The Hard Negative `qualitative concept` has a Jaccard similarity of only 0.093, indicating very little neighborhood overlap and thus low semantic relatedness.

**Rationale:** This pattern captures the principle of network homophily. Causes and their effects in a biomedical context are often studied together, resulting in them being linked to and from many of the same diseases, processes, and functions, leading to a high overlap in their graph neighborhoods.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Causal Plausibility

**Signal:** [Positive] — This is a positive signal because it enforces the core semantic meaning of the relation.

**Confidence:** [Medium] — This relies on a general understanding of biomedical causality, which is powerful but less precise than direct graph signals. It helps distinguish between different types of relationships (e.g., causal vs. correlational).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a general biomedical perspective, is the Tail entity a plausible antecedent (cause, process, condition) for the Head entity (outcome, state)?

**Where to Apply:** The semantic types of the Head and Tail entities, as inferred from their names and descriptions.

**Accept if:** The Tail represents a type of entity (e.g., a disease, injury, process) that can logically cause or lead to the type of entity represented by the Head (e.g., a dysfunction, a clinical finding).

**Concrete Example:**
- Principle: "An injury can lead to a pathological state."
- Correct answer type: For the query `(pathologic function, result_of_inv, ?)`, a correct answer is `injury or poisoning`. This aligns with the domain principle that physical harm can result in abnormal biological functions.
- Hard Negative contrast: For the same query, `body space or junction` is a Hard Negative. A physical space is a location where a function occurs, not a process or event that causes the function. The relationship is locational, not causal.

**Rationale:** This pattern uses high-level domain knowledge to validate the fundamental causal nature of the `result_of` relationship. It is particularly useful when textual or structural signals are ambiguous or absent, helping to filter out candidates that are merely correlated or co-located with the Head.

### Pattern 4.2: Ontological Type Mismatch

**Signal:** [Negative] — This is a negative signal because it identifies candidates that belong to a semantic category that cannot be a cause in a biomedical context.

**Confidence:** [High] — Certain ontological types, like abstract concepts or units of measure, are fundamentally incompatible with being a cause of a biological process. Identifying a candidate as such is a strong reason for disqualification.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail belong to a semantic category, such as "abstract concept" or "spatial entity", that is ontologically incapable of causing a biological process or state?

**Where to Apply:** The semantic types of the Head and Tail entities, as inferred from their names and descriptions.

**Accept if:** The Tail represents an abstract idea, a data model, a spatial concept, or another category that is not a plausible causal agent for a biological outcome.

**Concrete Example:**
- Principle: "Abstract ideas do not directly cause biological dysfunctions."
- Hard Negative type: For the query `(pathologic function, result_of_inv, ?)`, the Hard Negative `idea or concept` is an abstract entity. In the context of this ontology, it cannot be a direct cause of a `pathologic function`.
- Correct answer contrast: A genuine answer like `neoplastic process` is a concrete biological process that can and does cause pathological functions.

**Rationale:** This pattern serves as a semantic backstop to the deterministic textual filters (2.1, 2.2). It uses domain reasoning to identify candidates that are ontologically unfit to be causes, even if their names don't contain specific keywords. This provides a robust way to enforce type constraints on the causal agent (the Tail).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always check first; this is the ground truth. |
| 2    | 2.1        | [Negative]            | [High]     | [Deterministic]   | Apply as a high-precision filter to prune abstract concepts. |
| 3    | 2.2        | [Negative]            | [High]     | [Deterministic]   | Apply as a high-precision filter to prune spatial entities. |
| 4    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | Use as a primary positive signal when 3.1 is not found. |
| 5    | 4.2        | [Negative]            | [High]     | [Semantic]        | Use as a semantic filter for ontologically invalid causes. |
| 6    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a fallback to reason about causal plausibility. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** This pattern checks for the definitional edge and is the most precise signal possible. If it fires, the candidate is correct.
- **Rank 2 & 3 (2.1, 2.2):** These are highly precise, deterministic negative filters based on keywords. They are effective at quickly eliminating entire categories of incorrect candidates with very few false positives.
- **Rank 4 (3.2):** This is the most effective positive heuristic when the definitional edge is missing. High neighborhood overlap is a strong indicator of the semantic proximity required for a causal link in this domain.
- **Rank 5 (4.2):** This pattern is a semantic generalization of the negative textual filters. It is ranked lower because it is not deterministic, but it provides a high-confidence negative signal based on domain-level type constraints.
- **Rank 6 (4.1):** This is the most general positive pattern, relying on an abstract understanding of causality. It is ranked last because it is the least precise and should be used as a final check or when all other signals are inconclusive.