# Relation Analysis: `co-occurs_with_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a condition, function, or phenomenon that is often observed at the same time as the Tail entity. This implies a symmetric relationship where if A co-occurs with B, then B co-occurs with A.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Category Congruence

**Signal:** [Positive] — This is a positive signal because phenomena that co-occur are typically of the same ontological type (e.g., diseases co-occur with other diseases, functions with other functions).

**Confidence:** [High] — This pattern holds true across all sample cases and provides a strong primary filter for plausible candidates.

**Verification Type:** [Semantic] — This requires interpreting entity names to map them to a high-level category, which is not a literal string match.

**Verification Query:** Do the Head and Tail entity names both primarily refer to concepts within the same high-level category (e.g., both are functions/processes, both are pathologies/diseases, or both are observations/findings)?

**Where to Look:** The entity names. Keywords to check for include:
- **Pathologies:** "abnormality", "dysfunction", "disease", "syndrome", "neoplastic", "pathologic", "injury", "model of disease".
- **Functions:** "function", "process", "phenomenon".
- **Observations:** "finding", "result", "sign", "symptom".

**Accept if:** The Head and Tail entity names both contain keywords from the same category.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): The Head `acquired abnormality` belongs to the "Pathologies" category. The Tail `congenital abnormality` also belongs to the "Pathologies" category. — Hard Negative contrast: For the same Head, the hard negative `physiologic function` belongs to the "Functions" category, creating a category mismatch.

**Rationale:** The `co-occurs_with` relation connects entities that are peers within a domain ontology. A function is unlikely to "co-occur" with a disease in the same way it co-occurs with another function; the relationship would more likely be `affects` or `disrupts`. This pattern captures the fundamental principle of assortativity by type for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Existing `co-occurs_with` Edge (Disqualifier)

**Signal:** [Negative] — The existence of a forward `co-occurs_with` edge often indicates a hard negative in this dataset, likely an artifact of treating `r` and `r_inv` as separate prediction tasks where symmetric pairs are not the target.

**Confidence:** [High] — This pattern correctly identifies and excludes a significant number of hard negatives across multiple sample cases with high reliability.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a `co-occurs_with` edge exist from the Head to the candidate Tail?

**Where to Check:** The outgoing neighbors of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `co-occurs_with -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): For the query `(cell function, co-occurs_with_inv, ?)`, the dictionary entry for `cell function` shows `- co-occurs_with -> \`genetic function\``. — Correct answer contrast: For the correct answer `organ or tissue function`, the dictionary for `cell function` does not show a `co-occurs_with` edge to it.

**Rationale:** In this dataset context, if `(Head, co-occurs_with, Tail)` already exists, the task is likely to find a *different* entity `X` for which `(X, co-occurs_with, Head)` is true. Therefore, candidates for which the forward relation already exists are treated as incorrect for the inverse relation query.

### Pattern 3.2: Direct `isa` Hierarchy

**Signal:** [Positive] — This is a positive signal because if the Tail is a specific type of the Head, it inherently "co-occurs" with its parent category whenever it is present.

**Confidence:** [High] — When this pattern applies, it is a very strong indicator. It represents a specific, high-precision form of co-occurrence.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isa_inv` edge.

**Verification Query:** Does an `isa_inv` edge exist from the Head to the candidate Tail?

**Where to Check:** The outgoing neighbors of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `isa_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): For the query `(finding, co-occurs_with_inv, ?)`, the dictionary entry for `finding` shows `- isa_inv -> \`sign or symptom\``. — Hard Negative contrast: For the hard negative `mental process`, the dictionary for `finding` does not contain an `isa_inv` edge to it; it has `evaluation_of -> \`mental process\`` instead.

**Rationale:** This pattern captures co-occurrence through ontological hierarchy. A specific finding like a `sign or symptom` is a type of `finding`, so by definition, its presence implies the presence of the more general category, making them co-occurrent.

### Pattern 3.3: Transitive Co-occurrence (2-Hop Path)

**Signal:** [Positive] — This is a positive signal because co-occurrence is often a transitive property among related entities.

**Confidence:** [Medium] — This pattern is a good indicator of a plausible relationship, but it is less precise than a direct hierarchical link, as longer chains can dilute the relationship strength.

**Verification Type:** [Deterministic] — This pattern involves checking for a sequence of two specific edges in the graph.

**Verification Query:** Does there exist an intermediate entity `Z` such that an edge `(Head, co-occurs_with_inv, Z)` and an edge `(Z, co-occurs_with_inv, Tail)` both exist in the graph?

**Where to Check:** The `co-occurs_with_inv` neighbors of the Head and the `co-occurs_with` neighbors of the candidate Tail.

**Accept if:** There exists an entity `Z` such that `Z` is a `co-occurs_with_inv` neighbor of the Head, and the Head `Z` is a `co-occurs_with` neighbor of the Tail. (This is equivalent to `Head <-co-occurs_with-- Z <-co-occurs_with-- Tail`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): For query `(acquired abnormality, co-occurs_with_inv, ?)`, we can find a path through `Z = anatomical abnormality`.
  1. `anatomical abnormality` dictionary shows `- co-occurs_with_inv -> \`acquired abnormality\`` (First hop: `acquired abnormality --inv--> anatomical abnormality`).
  2. `congenital abnormality` dictionary shows `- co-occurs_with -> \`anatomical abnormality\`` which means `(anatomical abnormality, co-occurs_with_inv, congenital abnormality)` (Second hop: `anatomical abnormality --inv--> congenital abnormality`).
— Hard Negative contrast: For the hard negative `physiologic function`, no such intermediate entity `Z` can be found that connects it to `acquired abnormality` via two `co-occurs_with` steps.

**Rationale:** This pattern formalizes the notion of transitivity. If condition A co-occurs with B, and B co-occurs with C, it is highly plausible that A co-occurs with C. This structural path is strong evidence of such a relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Similar Level of Abstraction

**Signal:** [Positive] — This is a positive signal because phenomena are most informatively described as co-occurring with other phenomena at a similar or adjacent level of biological scale.

**Confidence:** [Low] — This is a nuanced, semantic pattern useful for tie-breaking when stronger signals are absent or non-discriminative. Its application requires domain knowledge about biological organization.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Are the Head and Tail entities concepts that operate at a similar or adjacent level of biological organization (e.g., molecular, cellular, tissue, organ, organism)?

**Where to Apply:** Entity names and general biological knowledge. Compare the scale of the concepts (e.g., `cell function` vs. `organ function` vs. `organism function`).

**Accept if:** The entities are not separated by more than one level in the conceptual hierarchy of biological scale.

**Concrete Example:**
- For `[Positive]`: Principle: "Biological processes are organized hierarchically, and co-occurrence is most meaningful between adjacent levels." — Correct answer type: For a `cell function` (Head), a `organ or tissue function` (Tail) is at an adjacent level of organization, making their co-occurrence a strong and specific relationship. — Hard Negative contrast: For the same `cell function` Head, an `organism function` is several levels removed in the biological hierarchy. While they are related, the link is less direct, making it a less likely candidate for a specific `co-occurs_with` fact compared to a tissue-level function.

**Rationale:** This pattern provides a fine-grained filter, especially within a single semantic category like "Functions". While a `cell function` and an `organism function` are both functions, the statement of co-occurrence is more precise and plausible between closer levels of organization (`cell` and `tissue`) than between distant ones (`cell` and `organism`). This helps discriminate between candidates that all pass the broader `Semantic Category Congruence` pattern.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with an existing forward edge. |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a high-precision check for hierarchical co-occurrence.            |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a fundamental check for semantic type compatibility.              |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Apply to find evidence of transitive co-occurrence via 2-hop paths.        |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a tie-breaker when multiple candidates pass other checks.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative filter that prunes candidates based on a common dataset artifact, preventing the model from learning a trivial but incorrect symmetry.
- **Pattern 3.2** is ranked second because it represents a direct, explicit hierarchical relationship (`isa`), which is one of the strongest and most precise forms of evidence for co-occurrence.
- **Pattern 2.1** is ranked third. It is a powerful and broad filter based on the fundamental principle that co-occurring entities are typically of the same ontological type. It has high coverage and is essential for establishing basic plausibility.
- **Pattern 3.3** is ranked fourth as it provides strong structural evidence through transitivity. It is more general than the `isa` path but still a reliable indicator of a close relationship.
- **Pattern 4.1** is ranked last because it is the most nuanced and requires external domain knowledge. It serves as a valuable fallback or tie-breaker to refine choices among candidates that are otherwise similar (e.g., all are "functions").