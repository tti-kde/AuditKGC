# Relation Analysis: `precedes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a process or event that occurs before the Head entity. This is the inverse of the `precedes` relation, so the query `(Head, precedes_inv, Tail)` is equivalent to the triple `(Tail, precedes, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Biological Process or Function

**Signal:** [Positive] — This pattern ensures that the candidate Tail belongs to the correct semantic category (biological/pathological processes) for a `precedes` relationship.

**Confidence:** [High] — This is a strong type constraint. The `precedes` relation in this dataset consistently links entities representing functions, processes, or dysfunctions. Candidates outside this category are almost always incorrect.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine if it represents a biological process, as a simple keyword match might not be exhaustive.

**Verification Query:** Does the Tail's name or definition indicate it is a biological or pathological process, function, or dysfunction?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like "function", "process", "dysfunction", or "syndrome", or its definition describes a biological phenomenon rather than an abstract concept, procedure, or occupation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): The name contains "dysfunction", clearly indicating a pathological process. — Hard Negative contrast: `quantitative concept`'s name lacks process keywords, and its definition ("Concept testing... is the process of using surveys...") describes a research methodology, not a biological process.

**Rationale:** The `precedes` relation describes temporal ordering between events. In this biomedical context, those events are overwhelmingly biological functions, processes, or their dysfunctions. This pattern serves as a fundamental semantic type check.

### Pattern 2.2: Non-Reflexive

**Signal:** [Negative] — A process or event cannot precede itself. This is a logically necessary condition for this relation.

**Confidence:** [High] — This is a rule with no exceptions. If the Head and Tail are the same entity, the `precedes` relationship is impossible.

**Verification Type:** [Deterministic] — This is a simple string comparison of the Head and Tail entity names.

**Verification Query:** Is the Head entity name identical to the Tail entity name?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head entity name is identical to the Tail entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): In the query `(genetic function, precedes_inv, ?)`, the candidate `genetic function` is identical to the head. — Correct answer contrast: For the same query, the correct answer `organism function` is not identical to the head `genetic function`.

**Rationale:** The `precedes` relation is irreflexive by definition. This pattern enforces that logical constraint, providing a perfect-precision negative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying Relation Type

**Signal:** [Negative] — The presence of certain relation types between the Head and Tail indicates a relationship from a different semantic domain (e.g., measurement, classification, occupation), making a temporal `precedes` link highly improbable.

**Confidence:** [High] — If two entities are linked by a relation like `measurement_of` or `issue_in`, they have a specific, non-temporal relationship that typically precludes a `precedes` relationship.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, disqualifying edge labels between the Head and Tail.

**Verification Query:** Does an edge exist between the Head and Tail with a relation type from the set {`measurement_of`, `measurement_of_inv`, `issue_in`, `issue_in_inv`, `method_of`, `method_of_inv`, `diagnoses`, `diagnoses_inv`, `analyzes`, `analyzes_inv`}?

**Where to Check:** The existing edges between the Head and the candidate Tail.

**Accept if:** An edge with one of the specified disqualifying relation labels is found between the Head and Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`quantitative concept`): For the query `(organ or tissue function, precedes_inv, ?)`, the candidate `quantitative concept` has an existing `measurement_of_inv` relation with the head. The dictionary for `quantitative concept` shows: `- measurement_of -> \`organ or tissue function\``. — Correct answer contrast: Correct answers like `organism function` are linked to the head via relations like `process_of` and `result_of`, which are consistent with a temporal/causal relationship and not in the disqualifying set.

**Rationale:** This pattern leverages mutual exclusivity of relation types. The `precedes` relation operates within the domain of processes and events. Relations like `measurement_of` or `issue_in` operate in different domains (quantification, academic disciplines). Their presence is strong evidence against a `precedes` link.

### Pattern 3.2: High Neighborhood Overlap

**Signal:** [Positive] — Entities that are temporally linked in a biological system are likely to be involved in, affect, or be affected by the same set of other processes, functions, and diseases. A high degree of shared neighbors reflects this shared context.

**Confidence:** [Medium] — This pattern is effective at filtering out semantically distant candidates but is less effective at discriminating between correct answers and other closely related processes (near-miss hard negatives), which also have high overlap.

**Verification Type:** [Semantic] — This relies on a similarity score (Jaccard index) which requires a threshold to be set for firing.

**Verification Query:** Do the Head and the Tail share a significant portion of their neighbors in the graph?

**Where to Check:** The 1-hop neighbor sets of the Head and Tail entities.

**Accept if:** The Jaccard similarity between the neighbor sets of the Head and Tail is above a high threshold (e.g., > 0.6).

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query `(organ or tissue function, precedes_inv, ?)`, the Jaccard overlap with `organism function` is 0.880. — Hard Negative contrast: The hard negative `quantitative concept` has a Jaccard overlap of only 0.128 with the head, indicating it does not share the same biological context.

**Rationale:** This pattern captures the principle of "guilt by association." If two processes are linked, they should operate in a similar context, which is reflected structurally by a high number of shared neighbors in the knowledge graph.

### Pattern 3.3: Causal Link Exists

**Signal:** [Positive] — The `precedes` relation is temporal, which is a necessary precondition for causality. The presence of a `result_of` link between the Head and Tail suggests a causal connection, making a temporal one plausible.

**Confidence:** [Low] — This pattern confirms that the entities are in a cause-effect relationship, which supports a temporal ordering. However, it also fires for many near-miss hard negatives, making it a weak discriminator on its own. It is best used as a low-confidence confirmation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a `result_of` or `result_of_inv` edge.

**Verification Query:** Is there a `result_of` or `result_of_inv` edge between the Head and the Tail?

**Where to Check:** The existing edges between the Head and the candidate Tail.

**Accept if:** An edge with the relation `result_of` or `result_of_inv` exists between the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): For the query `(organ or tissue function, precedes_inv, ?)`, the sample data shows an existing `result_of` relation. The dictionary for `genetic function` confirms this with `- result_of_inv -> \`organ or tissue function\``, which means `(organ or tissue function, result_of, genetic function)`. — Hard Negative contrast: The hard negative `quantitative concept` has no `result_of` link with `organ or tissue function`.

**Rationale:** While not all preceding events are causes, all causes must precede their effects. The presence of a `result_of` link strongly suggests the entities are part of a causal chain, making the `precedes` relationship more likely than if no such link existed.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The `precedes` relation in this dataset does not consistently follow a simple, intuitive principle like the hierarchy of biological organization (molecular -> cellular -> tissue -> organism). For example, `organism function` (higher level) is found to precede `cell function` (lower level), but `cell function` is also found to precede `molecular function` (even lower level), while `organ or tissue function` (higher) is found to precede `cell function` (lower). The relationships are complex and data-specific, making high-level general knowledge rules unreliable. The observable textual and structural patterns are more robust.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate logically impossible reflexive candidates. |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply to eliminate candidates from the wrong semantic domain.              |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to ensure candidate is of the correct semantic type (process/function). |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use to identify candidates that share a similar biological context.        |
| 5    | 3.3        | [Positive] | [Low]      | [Deterministic]   | Use as a weak confirmation of a potential causal/temporal link.            |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.2, 3.1) should be used first to prune the candidate space of logically or semantically impossible answers. Then, the high-confidence positive pattern (2.1) ensures type correctness. The lower-confidence structural patterns (3.2, 3.3) can then be used to rank the remaining plausible candidates.

**Priority rationale:**

- **Pattern 2.2 (Non-Reflexive)** is ranked first because it is a perfect-precision logical rule that is computationally trivial to apply.
- **Pattern 3.1 (Disqualifying Relation Type)** is ranked second. It is another high-precision negative filter that effectively removes candidates from incorrect semantic domains based on observed graph structure.
- **Pattern 2.1 (Tail is a Biological Process)** is ranked third. It is a crucial semantic type check that forms the basis for considering any candidate. It is ranked below the deterministic negative filters because it is semantic and has slightly more room for ambiguity.
- **Pattern 3.2 (High Neighborhood Overlap)** is ranked fourth. It's a powerful heuristic for finding related entities but lacks the precision to distinguish between correct answers and near-misses, so it serves best as a mid-tier filter.
- **Pattern 3.3 (Causal Link Exists)** is ranked last because it has the lowest discriminative power among the identified patterns, often firing for both correct answers and near-miss hard negatives. It serves as a weak confirmatory signal.