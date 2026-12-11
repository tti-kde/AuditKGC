# Relation Analysis: `indicates_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a sign, measurement, or factor that provides evidence for the state or presence of the Head entity. This is the inverse of the `indicates` relation, so `(Head, indicates_inv, Tail)` is equivalent to `(Tail, indicates, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Suggests Indicator

**Signal:** [Positive] — The name itself suggests the entity's function is to be an indicator, which is the core meaning of the base relation `indicates`.

**Confidence:** [Medium] — This pattern correctly identifies the *type* of entity that can be a Tail, but many hard negatives are also of this same general type, requiring other patterns for discrimination.

**Verification Type:** [Deterministic] — This is a simple keyword search on the entity name string.

**Verification Query:** Does the Tail entity's name contain any of the keywords: "result", "test", "factor", "finding", or "measurement"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "The name 'laboratory or test result' contains the keyword 'result'." — Hard Negative contrast: "The name of the hard negative `enzyme` does not contain any of the keywords."

**Rationale:** Entities that act as indicators in this knowledge graph are often named explicitly with terms describing their function, such as being a "result" of a test or a "factor" to be considered. This pattern captures this strong naming convention.

### Pattern 2.2: Tail is a Non-Biological Activity or Group

**Signal:** [Negative] — This pattern identifies entities from domains (e.g., social, governmental) that are semantically incompatible with being a biological or medical indicator.

**Confidence:** [High] — If a candidate is an educational or governmental activity, it is extremely unlikely to be a valid indicator for a biological entity or process.

**Verification Type:** [Semantic] — This requires recognizing the entity's category from its name or definition.

**Verification Query:** Does the Tail entity's name or definition identify it as a social, governmental, educational, or occupational activity or group, rather than a biological or chemical entity/process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "activity", "group", "agency", "organization", or its definition describes it as a social or administrative entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`governmental or regulatory activity`): "The name contains 'activity' and the definition states it is a 'public authority or government agency'." — Correct answer contrast: "The correct answer `laboratory or test result` is defined as a medical test, which is a biomedical procedure, not a social or governmental activity."

**Rationale:** The `indicates` relation in this dataset operates within a biomedical context. This pattern provides a high-confidence filter to exclude candidates from entirely different semantic domains.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `indicates` Edges

**Signal:** [Positive] — An entity that has outgoing `indicates` edges to other entities demonstrates that its role in the graph is to be an indicator, making it a prime candidate for the Tail in this relation.

**Confidence:** [High] — This structural feature is a strong sign of the entity's function. In the sample data, all correct answers have this feature, while the vast majority of hard negatives do not.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the entity's neighbor list.

**Verification Query:** Does the Tail entity have at least one outgoing `indicates` edge to any other entity in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `indicates -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): `- indicates -> virus` — Hard Negative contrast: The neighbor list for the hard negative `enzyme` contains relations like `affects`, `causes`, and `complicates`, but no outgoing `indicates` edges.

**Rationale:** This pattern checks if the candidate entity structurally behaves as an "indicator" elsewhere in the graph. If it does, it's much more likely to be a valid Tail for the `indicates_inv` relation. This is a powerful and reliable structural heuristic.

### Pattern 3.2: Head-Tail Path via `measurement_of`, `evaluation_of`, or `manifestation_of`

**Signal:** [Positive] — The existence of these specific relational paths between the Head and Tail suggests a very close semantic relationship that is a subtype of indication.

**Confidence:** [High] — These relations are semantically very close to `indicates`. A measurement, evaluation, or manifestation of something is a form of indication. This pattern is very precise when it applies.

**Verification Type:** [Deterministic] — This involves checking for a specific, existing edge between the Head and Tail entities.

**Verification Query:** Does an edge `(Head, R, Tail)` exist, where R is one of `measurement_of`, `evaluation_of`, or `manifestation_of`?

**Where to Check:** The "Existing relations with Head" field in the sample data, which corresponds to direct edges between the query head and the candidate.

**Accept if:** An edge `(Head, R, Tail)` exists where R is in the set {`measurement_of`, `evaluation_of`, `manifestation_of`}.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): For the query with head `organism function`, the sample data shows an existing relation `measurement_of_inv`, which corresponds to the edge `(organism function, measurement_of, laboratory or test result)`. — Hard Negative contrast: For the same query, the hard negative `immunologic factor` has existing relations like `produces` and `affects_inv`, none of which are in the target set.

**Rationale:** This pattern identifies cases where the `indicates` relationship is a superset of an existing, more specific relationship. If a test result is a `measurement_of` a function, it also `indicates` that function.

### Pattern 3.3: Head-Tail Path via `associated_with`

**Signal:** [Positive] — An `associated_with` link is a strong, albeit general, signal that two entities are related, which can be a precursor or proxy for the more specific `indicates` relation.

**Confidence:** [Medium] — `associated_with` is a very general relation, so it is less precise than the paths in Pattern 3.2. However, in the context of a biological response and a pathogen, it is a meaningful signal.

**Verification Type:** [Deterministic] — This involves checking for a specific, existing edge between the Head and Tail entities.

**Verification Query:** Does an edge `(Tail, associated_with, Head)` exist?

**Where to Check:** The "Existing relations with Head" field in the sample data.

**Accept if:** The edge `(Tail, associated_with, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): For the query with head `virus`, the sample data shows an existing relation `associated_with_inv`, which corresponds to the edge `(immunologic factor, associated_with, virus)`. — Hard Negative contrast: For the same query, the hard negative `archaeon` has no listed existing relations with the head `virus`.

**Rationale:** This pattern captures cases where a general association is the only existing structural link. An immunologic factor being `associated_with` a virus is strong evidence that it might also `indicate` the virus.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Indicator Type Matches Indicated Type

**Signal:** [Positive] — This pattern uses domain knowledge to match the type of indicator (the Tail) with the type of entity being indicated (the Head).

**Confidence:** [Medium] — This is a strong heuristic for resolving ambiguity between plausible candidates, but it relies on interpreting entity types, which can have exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the semantic type of the Tail entity (the indicator) logically pair with the semantic type of the Head entity (the indicated)?

**Where to Apply:** The names and conceptual types of the Head and Tail entities.

**Accept if:** A logical pairing exists, such as: (1) The Head is a biological function/process and the Tail is a test/measurement/result, OR (2) The Head is a pathogen/organism and the Tail is a biological response factor (e.g., immunologic).

**Concrete Example:**
- For `[Positive]`: Principle: "Measurements are used to assess functions, while immune responses are triggered by pathogens." — Correct answer type: "For a head like `organism function`, a tail like `laboratory or test result` is a logical pairing. For a head like `virus`, a tail like `immunologic factor` is a logical pairing." — Hard Negative contrast: "For the head `rickettsia or chlamydia` (a pathogen), `immunologic factor` (a direct biological response) is a more specific and direct indicator than the more generic `laboratory or test result`."

**Rationale:** This pattern provides a crucial tie-breaker when multiple candidates appear structurally and textually plausible (e.g., both `laboratory or test result` and `immunologic factor` pass Pattern 3.1). It uses domain-specific reasoning to select the most appropriate type of indicator for the given Head entity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always check first; if this path exists, the candidate is very likely correct. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to filter out candidates from clearly incorrect domains.         |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The primary pattern for identifying plausible candidates based on graph role. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to disambiguate between candidates that both pass Pattern 3.1.         |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | A useful secondary check for a direct path if Pattern 3.2 does not fire.   |
| 6    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | A broad, lower-precision filter, useful if higher-ranked patterns fail.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.2):** This is ranked first due to its extremely high precision. The relations it checks for are semantically very close to `indicates`, making it a near-certain signal.
- **Rank 2 (P2.2):** This high-confidence negative filter is ranked second because it efficiently removes a class of obviously incorrect candidates, narrowing the search space.
- **Rank 3 (P3.1):** This is the most powerful and broadly applicable positive pattern, identifying candidates that structurally fulfill the "indicator" role in the graph. It's the main workhorse pattern.
- **Rank 4 (P4.1):** This pattern is ranked after 3.1 because its primary function is to resolve the ambiguity that 3.1 can create (i.e., when multiple candidates have the `indicates` role). It applies domain logic for fine-grained distinction.
- **Rank 5 (P3.3):** This path-based pattern is ranked below the main structural role pattern (3.1) and the tie-breaker (4.1) because the `associated_with` relation is more general and thus less precise.
- **Rank 6 (P2.1):** The textual name pattern is ranked last because it is the most general and has the lowest precision. It correctly identifies the type of candidate but often fires on hard negatives as well, making it best as a final, low-confidence signal.