# Relation Analysis: `evaluation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a function, process, or state, and the Tail is a method, observation, or concept used to assess or measure the Head. This is the inverse of `evaluation_of`, so `(Tail, evaluation_of, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Evaluation Concept

**Signal:** [Positive] — The relation seeks entities that represent evaluations, and the names of correct answers consistently reflect this role.

**Confidence:** [High] — The names of the correct Tail entities are strong indicators of their semantic type, which is central to this relation.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name.

**Verification Query:** Does the Tail's name contain any of the keywords: "finding", "symptom", "result", "test", or "concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or test result" — Hard Negative contrast: The name `cell function` does not contain any of the keywords.

**Rationale:** The `evaluation_of_inv` relation connects a subject to its method of evaluation. The entities that serve as evaluations (the Tail) belong to a specific semantic class (e.g., observations, measurements). Their names directly reflect this class, making keyword matching a reliable positive signal.

### Pattern 2.2: Tail is a Function, Process, or Disease

**Signal:** [Negative] — This pattern identifies candidates that are subjects of evaluation, rather than methods of evaluation, making them incorrect Tail entities.

**Confidence:** [High] — Entities representing functions, processes, or diseases are the typical Heads of this relation, not the Tails. Identifying them as candidates indicates a type mismatch.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords in the entity name that indicate a mismatch.

**Verification Query:** Does the Tail's name contain any of the keywords: "function", "process", "dysfunction", "disease", or "syndrome"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): "pathologic function" — Correct answer contrast: The name `finding` does not contain any of the disqualifying keywords.

**Rationale:** Hard negatives in the sample data are frequently other functions, processes, or disease states that are semantically close to the Head but are the wrong entity type for the Tail. This pattern acts as a strong filter to exclude them.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Hub for `evaluation_of`

**Signal:** [Positive] — This pattern identifies candidates that are structurally defined as "evaluators" in the graph.

**Confidence:** [High] — A candidate with many outgoing `evaluation_of` edges is, by definition, an entity used to evaluate many other things, which is the exact role of the Tail in this relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does the Tail have at least one outgoing `evaluation_of` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more `evaluation_of ->` entries.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): `- evaluation_of -> \`\_\_biologic function\`` — Hard Negative contrast: The dictionary entry for `disease or syndrome` shows no outgoing `evaluation_of` edges.

**Rationale:** This pattern captures the fundamental structural role of a correct Tail. Correct answers like `finding` and `laboratory or test result` are hubs that connect to many entities via the `evaluation_of` relation, while hard negatives are typically leaf nodes for this relation (i.e., they are evaluated, they don't evaluate).

### Pattern 3.2: Tail is an Evaluated Entity

**Signal:** [Negative] — This pattern identifies candidates that are themselves subjects of evaluation, which disqualifies them from being an evaluation method.

**Confidence:** [High] — If a candidate is on the receiving end of an `evaluation_of` relation, it cannot also be the originator of one in the same context. This indicates a role reversal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific incoming edge type.

**Verification Query:** Does the Tail have an incoming `evaluation_of_inv` edge from any entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more `evaluation_of_inv ->` entries.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): `- evaluation_of_inv -> \`\_\_finding\`` — Correct answer contrast: The dictionary entries for `finding`, `sign or symptom`, and `laboratory or test result` show no incoming `evaluation_of_inv` edges.

**Rationale:** This pattern is the inverse of 3.1 and serves as a powerful filter. Hard negatives are often entities like `disease or syndrome` or `pathologic function`, which are things that are evaluated. Structurally, this is represented by them having incoming `evaluation_of_inv` edges. Correct tails do not have this property.

### Pattern 3.3: Manifestation Path

**Signal:** [Positive] — The existence of a `manifestation_of` link suggests a close semantic relationship where the Tail is an observable sign of the Head, which is a form of evaluation.

**Confidence:** [Medium] — This path is a strong indicator when present, as seen in multiple samples. However, it is not universally present for all correct answers (e.g., `laboratory or test result`), so its absence is not a strong negative signal.

**Verification Type:** [Deterministic] — This checks for a specific edge `(Head, manifestation_of_inv, Tail)`.

**Verification Query:** Does an edge `(Head, manifestation_of_inv, Tail)` exist in the graph?

**Where to Check:** The "Existing relations with Head" field in the sample data for the Tail candidate.

**Accept if:** The list of existing relations includes `manifestation_of_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding` for Head `mental process`): "Existing relations with Head: [manifestation_of_inv]" — Hard Negative contrast: For the same query, the hard negative `laboratory or test result` does not have this existing relation.

**Rationale:** If a `finding` is a `manifestation_of` a `mental process`, it is also a way to `evaluate` that process. This structural path captures a common reasoning pattern for this relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain-Specific Evaluation Method

**Signal:** [Positive] — This pattern refines candidate selection by ensuring the evaluation method is appropriate for the domain of the entity being evaluated.

**Confidence:** [Medium] — This requires semantic interpretation of the entity domains but is crucial for resolving ambiguity between several plausible evaluation types.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general scientific knowledge, is the Tail a standard type of evaluation for the domain of the Head (e.g., biological, psychological, social)?

**Where to Apply:** The names and definitions of the Head and Tail entities to determine their respective domains.

**Accept if:** The Tail's evaluation method is appropriate for the Head's domain. For example, `laboratory or test result` is a standard evaluation for a biological `cell function`, while `qualitative concept` is a standard evaluation for `social behavior`.

**Concrete Example:**
- For `[Positive]`: Principle: "Different scientific domains use different primary methods of evaluation." — Correct answer type: For a Head like `cell function`, a `laboratory or test result` is a standard, direct form of evaluation. — Hard Negative contrast: For the query `(mental process, evaluation_of_inv, ?)`, `laboratory or test result` is a hard negative because direct lab tests are not the primary method for evaluating a cognitive process, whereas `finding` or `sign or symptom` are.

**Rationale:** This pattern addresses subtle distinctions that purely structural or keyword-based methods might miss. It explains why `laboratory or test result` is a correct answer for biological functions but a hard negative for `mental process`, and why `qualitative concept` is correct for `social behavior` but not for `cell function`. It uses domain knowledge to match the tool (Tail) to the job (Head).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; check if the candidate is structurally an "evaluator".             |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always; filter out candidates that are "evaluated" entities.               |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; check if the candidate's name indicates an evaluation type.        |
| 4    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always; filter out candidates whose names indicate they are functions/processes. |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When a `manifestation_of` path exists, it's a strong positive signal.      |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To resolve ambiguity between multiple valid evaluation types.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.1, 3.2):** These structural patterns are ranked highest because they directly test the definitional role of the entities in the graph. Pattern 3.1 confirms the candidate *is* an evaluator, while 3.2 confirms it *is not* a subject of evaluation. They are the most precise and reliable signals.
- **Rank 3 & 4 (2.1, 2.2):** These textual patterns are nearly as strong as the structural ones, capturing the semantic type of the entity from its name. They are highly effective at filtering candidates but are ranked just below the structural patterns as names can occasionally be less precise than graph structure.
- **Rank 5 (3.3):** This path-based pattern is a strong positive signal but has lower coverage than the type-based patterns. It's a powerful confirmation when present but can't be relied upon for all cases.
- **Rank 6 (4.1):** The general knowledge pattern is ranked last. It is essential for resolving subtle cases where multiple candidates pass the initial filters (e.g., choosing the *right kind* of evaluation). It serves as a final, nuanced tie-breaker rather than a primary filter.