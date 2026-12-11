# Relation Analysis: `evaluation_of`

## 1. Basic Properties

**Core Meaning:** The Head is a metric, finding, or concept used to assess the state, nature, or quality of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Biological or Pathological Entity

**Signal:** [Positive] — This signal is positive because clinical evaluations (like findings, symptoms, lab results) are used to assess biological functions, processes, and pathological states.

**Confidence:** [High] — This pattern covers the vast majority of correct answers for clinical-style head entities like `finding`, `sign or symptom`, and `laboratory or test result`.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity's name.

**Verification Query:** Does the Tail entity name contain any of the keywords: "function", "process", "dysfunction", "disease", "syndrome", or "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): "pathologic **function**" — Hard Negative contrast: The name of the hard negative `entity` does not contain any of the target keywords.

**Rationale:** In the biomedical domain, the subjects of evaluation are typically functions, processes, attributes, or disease states. This pattern identifies candidates that belong to these semantic types based on common naming conventions.

### Pattern 2.2: Tail is an Activity or Behavior

**Signal:** [Positive] — This signal is positive because abstract or qualitative concepts are often used to evaluate activities, behaviors, or procedures.

**Confidence:** [High] — This pattern correctly identifies the class of valid tails for conceptual head entities like `qualitative concept`.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity's name.

**Verification Query:** Does the Tail entity name contain any of the keywords: "activity", "behavior", "procedure", or "technique"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`daily or recreational activity`): "daily or recreational **activity**" — Hard Negative contrast: The name of the hard negative `geographic area` does not contain any of the target keywords.

**Rationale:** This pattern captures a distinct cluster of relationships where abstract concepts are used to evaluate human or machine actions. It is complementary to Pattern 2.1 and covers a different semantic domain.

### Pattern 2.3: Tail is an Observation or Concept Type

**Signal:** [Negative] — This signal is negative because an observation or metric is not an evaluation of another observation or metric within this ontology; they are peer concepts.

**Confidence:** [High] — This is a strong exclusion rule that prevents circular or nonsensical relationships, such as a "symptom" being an evaluation of a "finding".

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity's name.

**Verification Query:** Does the Tail entity name contain any of the keywords: "finding", "result", "symptom", or "concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): "sign or **symptom**" — Correct answer contrast: The name of the correct answer `pathologic function` does not contain any of these disqualifying keywords.

**Rationale:** The `evaluation_of` relation connects an observation (Head) to the thing being observed (Tail). A Tail that is itself an observation type violates this semantic structure. This pattern reliably filters out such invalid candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — This signal is positive because the existence of the inverse edge is a direct confirmation of the relationship from the training data.

**Confidence:** [High] — This is the strongest possible structural evidence for a candidate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `evaluation_of_inv` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an entry `evaluation_of_inv -> `Head``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biologic function`): `- evaluation_of_inv -> `laboratory or test result`` — Hard Negative contrast: The hard negative `genetic function` has an edge `- evaluation_of_inv -> `sign or symptom`` but not one pointing to `laboratory or test result`.

**Rationale:** The `evaluation_of_inv` relation explicitly captures the inverse of the query relation. If this edge exists in the graph between the candidate Tail and the Head, it provides direct, unambiguous evidence for the forward relation.

### Pattern 3.2: Head is Manifestation/Associated with Tail

**Signal:** [Positive] — This signal is positive because relations like `manifestation_of` and `associated_with` are semantically very close to `evaluation_of` in a clinical context.

**Confidence:** [High] — If a finding is a manifestation of a disease, it is inherently an evaluation of that disease. This pattern has high precision and good coverage for clinical heads.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges.

**Verification Query:** Does the Head have a `manifestation_of` or `associated_with` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an entry `manifestation_of -> `Tail`` or `associated_with -> `Tail``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): `- manifestation_of -> `pathologic function`` — Hard Negative contrast: For the hard negative `entity`, the `finding` entity has an `- isa -> `entity`` edge, but not `manifestation_of` or `associated_with`.

**Rationale:** This pattern identifies strong proxy relations. A finding that is a `manifestation_of` or `associated_with` a condition is a primary way that condition is evaluated.

### Pattern 3.3: Head Measures or Indicates Tail

**Signal:** [Positive] — This signal is positive because `measurement_of` and `indicates` are explicit declarations that the Head provides information about the Tail, which is the core of evaluation.

**Confidence:** [High] — These relations are semantically very strong proxies for `evaluation_of`, but they apply to a more limited set of heads (e.g., `laboratory or test result`).

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges.

**Verification Query:** Does the Head have a `measurement_of` or `indicates` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an entry `measurement_of -> `Tail`` or `indicates -> `Tail``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): `- indicates -> `disease or syndrome`` — Hard Negative contrast: For the hard negative `finding`, the `laboratory or test result` entity has an `- isa -> `finding`` edge, but not `measurement_of` or `indicates`.

**Rationale:** This pattern captures highly specific proxy relations that are almost synonymous with `evaluation_of` for certain types of heads, offering very precise signals when applicable.

### Pattern 3.4: Head and Tail in `isa` Hierarchy

**Signal:** [Negative] — This signal is negative because entities in a direct parent-child (`isa`) relationship are being classified, not evaluated against each other.

**Confidence:** [High] — This is a powerful and reliable rule for excluding candidates that are taxonomically too close to the head entity.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable hierarchical edges.

**Verification Query:** Does the Head have an `isa` or `isa_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an entry `isa -> `Tail`` or `isa_inv -> `Tail``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): `- isa_inv -> `sign or symptom`` — Correct answer contrast: The correct answer `pathologic function` does not have a direct `isa` or `isa_inv` link with the head `finding`.

**Rationale:** The `evaluation_of` relation describes an assessment relationship between two distinct types of entities (e.g., a finding and a function). An `isa` link indicates one entity is a type of the other, which is a different kind of relationship altogether.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Evaluation of Pathology vs. Normal Function

**Signal:** [Positive] — This signal is positive because clinical metrics are more often used to evaluate pathological conditions than normal physiological functions.

**Confidence:** [Medium] — This is a strong heuristic in clinical contexts but not an absolute rule, as baseline measurements of normal functions are also performed. It serves as a good tie-breaker.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a type of disease, dysfunction, or pathological process, particularly when the Head is a clinical finding like a lab result or symptom?

**Where to Apply:** Apply this reasoning when a broad textual pattern (like 2.1) matches both a pathological candidate and a normal function candidate.

**Accept if:** The Tail entity represents a pathological state (e.g., its name includes "dysfunction", "disease", "pathologic", "neoplastic") rather than a normal function (e.g., "mental process").

**Concrete Example:**
- For `[Positive]`: Principle: "In a clinical setting, test results and symptoms are primarily used to evaluate deviations from normal health (i.e., pathologies)." — Correct answer type: `mental or behavioral dysfunction` is an explicit pathology. — Hard Negative contrast: `mental process` represents a normal function. While it can be measured, it is a less likely subject for a "laboratory or test result" in this ontology compared to a dysfunction.

**Rationale:** This pattern uses domain knowledge to refine candidate selection. When textual or structural signals are ambiguous, it prioritizes candidates that represent a pathological state, which is the most common target of clinical evaluation. This helps discriminate between closely related concepts like a normal function and its corresponding dysfunction.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune taxonomically related candidates.              |
| 2    | 2.3        | [Negative] | [High]     | [Deterministic]   | Always apply to prune candidates that are themselves observation types.    |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | If this fires, the candidate is very likely correct.                       |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Strong signal for clinical heads; checks for semantically close relations. |
| 5    | 3.3        | [Positive] | [High]     | [Deterministic]   | High-precision signal for specific heads like `laboratory or test result`. |
| 6    | 2.1        | [Positive] | [High]     | [Deterministic]   | Main candidate generation pattern for clinical/biological tails.           |
| 7    | 2.2        | [Positive] | [High]     | [Deterministic]   | Main candidate generation pattern for activity/behavior tails.             |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a tie-breaker when a clinical head has both pathological and normal candidates. |

**Application order:** Apply patterns top-down. The high-ranked negative patterns (3.4, 2.3) should be used as filters to immediately discard invalid candidates. The high-ranked positive structural patterns (3.1, 3.2, 3.3) provide strong confirmation. The broader textual patterns (2.1, 2.2) are excellent for identifying the correct class of candidates. The general knowledge pattern (4.1) serves as a final semantic check to resolve ambiguity between otherwise similar candidates.

**Priority rationale:**
- **Rank 1-2 (Negative Filters):** Patterns 3.4 and 2.3 are ranked first because they are high-precision filters that eliminate structurally or semantically invalid candidates, significantly reducing the search space.
- **Rank 3 (Direct Confirmation):** Pattern 3.1 is the most definitive positive signal, as it confirms the relation via its explicit inverse.
- **Rank 4-5 (Proxy Relations):** Patterns 3.2 and 3.3 identify semantically equivalent relationships in the graph, providing strong, direct evidence. They are ranked just below the inverse relation.
- **Rank 6-7 (Candidate Typing):** Patterns 2.1 and 2.2 are the primary mechanism for identifying the correct *type* of entity for a given head. They have broad coverage but are less precise than direct structural links.
- **Rank 8 (Semantic Tie-breaker):** Pattern 4.1 is ranked last as it requires domain-specific reasoning and is best used as a fallback to disambiguate candidates that are not resolved by the more deterministic textual and structural patterns.