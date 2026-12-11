# Relation Analysis: `precedes`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a state, function, or process that occurs temporally or logically before the Tail entity, often within a biological or pathological sequence.

---

## 2. Textual Patterns

### Pattern 2.1: Type Mismatch (Abnormality)

**Signal:** [Negative] — This is a negative signal because an "abnormality" is typically a static structural state, whereas `precedes` describes a temporal sequence of processes or functions.

**Confidence:** [High] — This pattern identifies a clear categorical mismatch that is consistently a hard negative in the samples.

**Verification Type:** [Deterministic] — The check is a simple, unambiguous substring match in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "abnormality"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "abnormality".

**Concrete Example:**
- Hard Negative (`acquired abnormality`): "acquired abnormality" — Correct answer contrast: For the query `(cell or molecular dysfunction, precedes, ?)`, the correct answer `disease or syndrome` does not contain "abnormality".

**Rationale:** The `precedes` relation in this dataset links dynamic entities like functions, processes, and diseases. An "abnormality" is generally a static structural defect and does not fit into this temporal or causal sequence.

### Pattern 2.2: Type Mismatch (Procedure)

**Signal:** [Negative] — This is a negative signal because a "procedure" is an external intervention, not an intrinsic event in the natural sequence implied by `precedes`.

**Confidence:** [High] — This is a strong categorical exclusion. Procedures are actions taken upon a system, not events arising from it.

**Verification Type:** [Deterministic] — The check is a simple substring match.

**Verification Query:** Does the Tail entity's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "procedure".

**Concrete Example:**
- Hard Negative (`therapeutic or preventive procedure`): "therapeutic or preventive procedure" — Correct answer contrast: For the query `(physiologic function, precedes, ?)`, the correct answer `organism function` does not contain "procedure".

**Rationale:** The `precedes` relation describes natural biological or pathological progressions. A "procedure" is an external action performed by an agent and thus falls outside the semantic scope of this relation.

### Pattern 2.3: Pathological Category Consistency

**Signal:** [Positive] — This is a positive signal because pathological events (dysfunctions, diseases) often form a causal chain where one precedes another.

**Confidence:** [Medium] — This pattern correctly identifies one of the two main uses of the `precedes` relation, but requires careful keyword selection to avoid false positives.

**Verification Type:** [Semantic] — It requires interpreting entity names to determine if they belong to the "pathological" category.

**Verification Query:** Does the Head entity's name contain a pathology keyword (e.g., "dysfunction", "disease", "syndrome", "neoplastic", "pathologic"), and does the Tail entity's name also contain one of these keywords?

**Where to Look:** The Head and Tail entity names.

**Accept if:** Both the Head and Tail names contain a keyword from the set: {"dysfunction", "disease", "syndrome", "neoplastic", "pathologic"}.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query `(mental or behavioral dysfunction, precedes, ?)`, the Head contains "dysfunction" and the Tail contains "disease" and "syndrome". — Hard Negative contrast: The hard negative `physiologic function` does not contain a pathology keyword.

**Rationale:** This pattern captures the common scenario of disease progression, where an initial dysfunction or pathological process precedes a more developed disease or syndrome.

### Pattern 2.4: Physiological Category Consistency

**Signal:** [Positive] — This is a positive signal because physiological functions are often organized in a hierarchy where fundamental functions precede more complex ones.

**Confidence:** [Medium] — This pattern identifies the second main use of the `precedes` relation, but some hard negatives can also match, indicating it's not perfectly discriminative alone.

**Verification Type:** [Semantic] — It requires interpreting entity names to determine if they belong to the "physiological function" category.

**Verification Query:** Does the Head entity's name contain a physiology keyword (e.g., "function", "process") while not containing a pathology keyword, and does the Tail entity's name also meet this condition?

**Where to Look:** The Head and Tail entity names.

**Accept if:** Both Head and Tail names contain "function" or "process", and neither contains a keyword from {"dysfunction", "disease", "syndrome", "neoplastic", "pathologic"}.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query `(physiologic function, precedes, ?)`, the Head contains "function" and the Tail contains "function", with no pathology keywords in either. — Hard Negative contrast: The hard negative `therapeutic or preventive procedure` does not contain "function" or "process".

**Rationale:** This pattern captures dependencies in healthy biological systems, where basic functions are prerequisites for higher-level, integrated functions.

---

## 3. Structural Patterns

### Pattern 3.1: Self-Precedence

**Signal:** [Negative] — An entity cannot precede itself in a temporal or logical sequence.

**Confidence:** [High] — This is a fundamental logical constraint that should always hold.

**Verification Type:** [Deterministic] — It is a simple identity check.

**Verification Query:** Is the Head entity the same as the Tail entity?

**Where to Check:** The identities of the Head and Tail entities.

**Accept if:** The Head entity is identical to the Tail entity.

**Concrete Example:**
- Hard Negative (`physiologic function`): For the query `(physiologic function, precedes, ?)`, the candidate `physiologic function` is identical to the head. — Correct answer contrast: The correct answer `organism function` is a different entity from the head `physiologic function`.

**Rationale:** The `precedes` relation is irreflexive. This pattern prevents logically impossible self-loops.

### Pattern 3.2: Transitive Path via `precedes`

**Signal:** [Positive] — If the Head precedes an intermediate entity M, and M precedes the Tail, it is strong evidence that the Head also precedes the Tail.

**Confidence:** [High] — This pattern leverages the transitive nature of precedence, which is a very reliable indicator.

**Verification Type:** [Deterministic] — This is a check for a specific 2-hop path in the graph.

**Verification Query:** Does there exist an entity M such that an edge `(Head, precedes, M)` and an edge `(M, precedes, Tail)` both exist in the graph?

**Where to Check:** The outgoing `precedes` neighbors of the Head, and the outgoing `precedes` neighbors of those neighbors.

**Accept if:** An entity M can be found that is a `precedes` neighbor of the Head, and the Tail is a `precedes` neighbor of M.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query `(genetic function, precedes, ?)`, we find an intermediate `M = cell function`. The graph contains `genetic function`: `- precedes -> cell function` and `cell function`: `- precedes -> organism function`. — Hard Negative contrast: For a hard negative like `therapeutic or preventive procedure`, it is highly unlikely to find a function `M` such that `(genetic function, precedes, M)` and `(M, precedes, therapeutic or preventive procedure)` both exist.

**Rationale:** The `precedes` relation appears to be transitive in this domain. A path of length two using the same relation is strong evidence for a direct (shortcut) link.

### Pattern 3.3: Common Predecessor

**Signal:** [Positive] — If the Head and the Tail are both preceded by a common third entity, they likely belong to the same process or functional group.

**Confidence:** [Medium] — This pattern indicates a "sibling" relationship, which increases the plausibility of a direct link, but does not guarantee it or its direction.

**Verification Type:** [Deterministic] — This involves intersecting the `precedes_inv` neighbor sets of the Head and Tail.

**Verification Query:** Does there exist an entity M such that an edge `(M, precedes, Head)` and an edge `(M, precedes, Tail)` both exist in the graph?

**Where to Check:** The incoming `precedes` neighbors (i.e., `precedes_inv` neighbors) of both the Head and the Tail.

**Accept if:** The set of `precedes_inv` neighbors of the Head has a non-empty intersection with the set of `precedes_inv` neighbors of the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query `(physiologic function, precedes, ?)`. The entity `cell function` is a common predecessor. The graph contains `physiologic function`: `- precedes_inv -> cell function` and `organism function`: `- precedes_inv -> cell function`. — Hard Negative contrast: For the hard negative `therapeutic or preventive procedure`, its only predecessor is `diagnostic procedure`, which does not precede `physiologic function`. There is no common predecessor.

**Rationale:** Entities that share a common prerequisite or origin point are often related and may appear sequentially in the same process.

### Pattern 3.4: Common Successor

**Signal:** [Positive] — Similar to the common predecessor pattern, sharing a common successor places the Head and Tail within the same process flow.

**Confidence:** [Medium] — This indicates a "sibling" relationship where both entities are prerequisites for a future event, making a direct link between them more plausible.

**Verification Type:** [Deterministic] — This involves intersecting the `precedes` neighbor sets of the Head and Tail.

**Verification Query:** Does there exist an entity M such that an edge `(Head, precedes, M)` and an edge `(Tail, precedes, M)` both exist in the graph?

**Where to Check:** The outgoing `precedes` neighbors of both the Head and the Tail.

**Accept if:** The set of `precedes` neighbors of the Head has a non-empty intersection with the set of `precedes` neighbors of the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query `(physiologic function, precedes, ?)`. The entity `cell function` is a common successor. The graph contains `physiologic function`: `- precedes -> cell function` and `organism function`: `- precedes -> cell function`. — Hard Negative contrast: For the hard negative `therapeutic or preventive procedure`, it has no outgoing `precedes` edges, so no common successor can be found.

**Rationale:** Entities that both contribute to or precede a common outcome are likely part of the same overarching process, increasing the chance of a direct sequential relationship between them.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Progression (Part-to-Whole)

**Signal:** [Positive] — This is a positive signal because biological and pathological processes often progress from a lower level of organization to a higher one.

**Confidence:** [Medium] — This is a powerful domain heuristic, but correctly identifying the hierarchical level of an entity can be subjective and requires domain knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head entity a process or state at a lower level of biological organization (e.g., molecular, cellular) than the Tail entity (e.g., tissue, organ, organism, syndrome)?

**Where to Apply:** Entity names and descriptions, interpreted with domain knowledge about biological scales (molecular < cellular < tissue < organ < organism < syndrome).

**Accept if:** The Head represents a component or cause, and the Tail represents an integrated system or clinical manifestation, in a recognized biological or pathological hierarchy.

**Concrete Example:**
- For `[Positive]`: Principle: "Cellular-level dysfunctions precede system-level diseases." — Correct answer type: A query like `(cell or molecular dysfunction, precedes, disease or syndrome)` fits this pattern, as the Head is at the molecular/cellular level and the Tail is at the whole-organism/syndrome level. — Hard Negative contrast: The reverse, `(disease or syndrome, precedes, cell or molecular dysfunction)`, would be disfavored as it inverts the typical bottom-up causal progression.

**Rationale:** This pattern captures the fundamental principle of causality and organization in biological systems, where micro-level events precede and give rise to macro-level phenomena. It is useful for determining directionality when textual and structural signals are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to reject logically impossible self-loops.              |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply to reject candidates that are static abnormalities.           |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply to reject candidates that are external interventions.         |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a high-confidence positive signal based on transitivity.          |
| 5    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Apply to identify candidates within the same pathological category.        |
| 6    | 2.4        | [Positive] | [Medium]   | [Semantic]        | Apply to identify candidates within the same physiological category.       |
| 7    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as evidence of a "sibling" relationship via a common predecessor.      |
| 8    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | Use as evidence of a "sibling" relationship via a common successor.        |
| 9    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to reason about directionality from biological principles. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3:** The highest priority is given to high-confidence negative patterns (3.1, 2.1, 2.2) that exclude candidates based on logical impossibility or clear categorical mismatches. These are the most precise filters.
- **Rank 4:** The transitive structural pattern (3.2) is ranked next as it provides very strong positive evidence based on a core property of the `precedes` relation.
- **Rank 5-6:** The textual category consistency patterns (2.3, 2.4) are next. They are highly effective at grouping candidates into the two main semantic classes for this relation (pathological vs. physiological) but are slightly less precise than the hard structural rules.
- **Rank 7-8:** The "common neighbor" structural patterns (3.3, 3.4) are ranked lower. They provide good circumstantial evidence by placing the Head and Tail in a similar process context, but are less direct than a transitive path.
- **Rank 9:** The General Knowledge pattern (4.1) is ranked last. It captures the underlying domain logic but is the most abstract and requires interpretation, making it best suited as a fallback or for sense-checking when other signals are weak or conflicting.