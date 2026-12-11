# Relation Analysis: `evaluation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a method, observation, or concept used to assess, measure, or characterize the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Activity/Procedure Evaluation Archetype

**Signal:** [Positive] — This pattern identifies a common archetype where an activity or procedure is evaluated by an abstract qualitative concept.

**Confidence:** [High] — The entity names in this ontology are systematic, making this name-based pattern highly reliable when it applies.

**Verification Type:** [Deterministic] — This pattern relies on a direct string match in the entity names.

**Verification Query:** Does the Head entity's name contain the substring "activity" or "procedure", AND is the Tail entity's name "qualitative concept"?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Head's name contains "activity" or "procedure" AND the Tail's name is exactly "qualitative concept".

**Concrete Example:**
- For `[Positive]`: Correct answer (`qualitative concept`): The query `(laboratory procedure, evaluation_of_inv, qualitative concept)` from Sample 1 is a perfect match. The Head name "laboratory procedure" contains "procedure" and the Tail name is "qualitative concept".
- Hard Negative contrast: In Sample 1, the hard negative `educational activity` for the head `laboratory procedure` is rejected because its name is not "qualitative concept".

**Rationale:** The samples show a clear division. When the Head is an action or process (like an activity or procedure), the corresponding evaluation is abstract and qualitative, represented by the `qualitative concept` entity.

### Pattern 2.2: State/Function Evaluation Archetype

**Signal:** [Positive] — This pattern identifies the other major archetype where a biological state or function is evaluated by a concrete observation or measurement.

**Confidence:** [High] — Similar to 2.1, the systematic naming makes this a reliable signal for identifying valid pairings of states and their corresponding evaluation types.

**Verification Type:** [Semantic] — This pattern checks for a set of keywords that denote a class of entities, requiring interpretation of the name's meaning.

**Verification Query:** Does the Head entity's name contain any of the keywords "function", "dysfunction", "disease", "process", or "attribute", AND does the Tail entity's name contain any of the keywords "finding", "result", or "symptom"?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Head's name matches one of the state/function keywords AND the Tail's name matches one of the observation/measurement keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): In Sample 4, for the query `(mental or behavioral dysfunction, evaluation_of_inv, ?)`, the candidate `laboratory or test result` is a match. The Head name contains "dysfunction" and the Tail name contains "result".
- Hard Negative contrast: In Sample 4, the hard negative `qualitative concept` is rejected because its name does not contain "finding", "result", or "symptom".

**Rationale:** This pattern captures the common sense notion that functions, dysfunctions, and attributes are assessed via observable findings, test results, or symptoms. This contrasts with the hard negatives, which are often other functions or concepts that don't fit the "observation" role.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an "Evaluator" Entity

**Signal:** [Positive] — This pattern identifies that valid Tail entities are structurally defined as "evaluators" in the graph, meaning they are the source of `evaluation_of` relations.

**Confidence:** [High] — This is a fundamental structural property. If a candidate entity never performs an "evaluation_of" action, it's unlikely to be the correct answer for an `evaluation_of_inv` query.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail entity have at least one outgoing `evaluation_of` edge to any other entity in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an entry of the form `evaluation_of -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): `- evaluation_of -> biologic function` — The entity dictionary for `finding` shows it has 16 outgoing `evaluation_of` edges, confirming its role as an evaluator.
- Hard Negative contrast: The dictionary for `educational activity` (a hard negative in multiple samples) shows an `evaluation_of_inv` edge but no outgoing `evaluation_of` edges, indicating it is evaluated, but does not evaluate.

**Rationale:** The `evaluation_of_inv` relation implies its inverse, `(Tail, evaluation_of, Head)`. Therefore, any valid Tail must be the kind of entity that can be the head of an `evaluation_of` relation. This pattern checks for that structural role directly.

### Pattern 3.2: Co-occurrence with Semantic Proxy Relations

**Signal:** [Positive] — The presence of relations like `indicates`, `measurement_of`, or `manifestation_of` from the Tail to the Head are strong semantic proxies for `evaluation_of`.

**Confidence:** [High] — These relations are conceptually very close to "evaluation". A test result that `indicates` or is a `measurement_of` a disease is a form of evaluation for that disease.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges between the Tail and the Head.

**Verification Query:** Does an edge exist from the Tail to the Head with a relation type of `indicates`, `measurement_of`, or `manifestation_of`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an entry for `indicates -> {Head}`, `measurement_of -> {Head}`, or `manifestation_of -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): In Sample 7, for the head `molecular function`, the entity dictionary for `laboratory or test result` shows `- measurement_of -> molecular function`. This pattern fires.
- Hard Negative contrast: In Sample 7, the hard negative `organism function` has many relations with `molecular function`, but none of them are `indicates`, `measurement_of`, or `manifestation_of`.

**Rationale:** This pattern captures cases where a strong, alternative semantic link already exists that corroborates the `evaluation_of` relationship. Its presence is a very high-precision positive signal.

### Pattern 3.3: Taxonomic Hierarchy Exclusion

**Signal:** [Negative] — Entities that are in a direct taxonomic relationship (parent or child) are typically peers or categories of each other, not evaluations of each other.

**Confidence:** [High] — This is a strong ontological constraint. An evaluation is conceptually different from a classification. Finding an `isa` link is a reliable disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for the presence of an `isa` or `isa_inv` edge between the Head and Tail.

**Verification Query:** Is there an `isa` or `isa_inv` edge connecting the Head and the Tail?

**Where to Check:** The neighbor lists of both the Head and Tail entities.

**Accept if:** The Head's neighbor list contains `isa -> {Tail}` or `isa_inv -> {Tail}` (or vice-versa in the Tail's list).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): In Sample 4, for the head `mental or behavioral dysfunction`, the hard negative is `disease or syndrome`. The dictionary for `mental or behavioral dysfunction` shows `- isa -> disease or syndrome`. This pattern fires, correctly identifying it as a negative.
- Correct answer contrast: For the same head, the correct answer `laboratory or test result` has no `isa` link with `mental or behavioral dysfunction`.

**Rationale:** This pattern prevents the system from selecting entities that are too conceptually close in the class hierarchy. For example, `mental or behavioral dysfunction` *is a* `disease or syndrome`; the latter does not *evaluate* the former.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Archetype Matching for Head-Tail Pairs

**Signal:** [Positive] — This pattern generalizes the textual patterns by checking if the Head-Tail pair conforms to one of two valid conceptual archetypes: (Activity -> Qualitative Assessment) or (State -> Objective Observation).

**Confidence:** [Medium] — This pattern is powerful but requires semantic interpretation of the entity types beyond simple keyword matching, making it less certain than deterministic patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the domain, does the Head-Tail pair fit either the (Activity/Procedure is evaluated by a Qualitative Concept) archetype or the (State/Function is evaluated by an Observation/Measurement) archetype?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of biomedical and process ontology.

**Accept if:** The Head is an action, process, or procedure and the Tail is an abstract concept of quality, OR the Head is a biological state, function, or attribute and the Tail is a concrete finding, result, or symptom.

**Concrete Example:**
- For `[Positive]`: Principle: "Actions are evaluated qualitatively; states are evaluated quantitatively or observationally."
- Correct answer type: `(research activity, evaluation_of_inv, qualitative concept)` fits the `Activity -> Qualitative` archetype. `(clinical attribute, evaluation_of_inv, finding)` fits the `State -> Observation` archetype.
- Hard Negative contrast: `(mental or behavioral dysfunction, evaluation_of_inv, qualitative concept)` (from Sample 4) is a mismatch. A medical dysfunction (a State) is evaluated by objective findings, not a generic qualitative concept. This pairing violates the principle.

**Rationale:** This pattern provides a fallback when specific keywords from patterns 2.1 and 2.2 are absent. It captures the underlying domain logic that governs what kind of evaluation is appropriate for what kind of entity, making the model more robust to variations in entity naming.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal      | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ----------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative]  | [High]     | [Deterministic]   | Always apply first to disqualify taxonomically related candidates.         |
| 2    | 3.2        | [Positive]  | [High]     | [Deterministic]   | When a strong semantic proxy relation exists between the Tail and Head.    |
| 3    | 3.1        | [Positive]  | [High]     | [Deterministic]   | To confirm the Tail has the structural role of an "evaluator" in the graph. |
| 4    | 2.1        | [Positive]  | [High]     | [Deterministic]   | For Head entities that are explicitly named as activities or procedures.   |
| 5    | 2.2        | [Positive]  | [High]     | [Semantic]        | For Head entities that are explicitly named as states, functions, or diseases. |
| 6    | 4.1        | [Positive]  | [Medium]   | [Semantic]        | As a fallback when specific textual or structural signals are ambiguous.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.3** is ranked first because it is a high-confidence, deterministic negative filter. Eliminating definite non-answers is the most efficient first step.
- **Pattern 3.2** is ranked second because the presence of a direct, semantically-related edge between the candidate Tail and the Head is extremely strong positive evidence.
- **Pattern 3.1** is ranked third. It checks a fundamental structural role of the Tail. It's highly reliable and has good coverage across all correct answers, making it a powerful general-purpose filter.
- **Patterns 2.1 and 2.2** are ranked next. They are high-precision textual patterns that cover the two main archetypes of this relation. They are very effective when their specific keywords match.
- **Pattern 4.1** is ranked last. It is the most general and abstract pattern, formalizing the domain knowledge that underpins the textual patterns. It is best used as a fallback to reason about cases that don't have the exact keywords or structural links found in higher-ranked patterns.