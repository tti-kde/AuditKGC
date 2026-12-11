# Relation Analysis: `evaluation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a finding, result, or concept used to evaluate the Head, which is typically a function, process, disease, or activity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Process or Function

**Signal:** [Negative] — This pattern identifies candidates that are the *subject* of evaluation, not the evaluation itself, making them incorrect tails for this relation.

**Confidence:** [High] — Entities named as functions, processes, or diseases are consistently hard negatives across all samples, as they belong to the same semantic type as the head, not the evaluative tail.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity name.

**Verification Query:** Does the Tail's name contain any of the keywords: "function", "process", "behavior", "syndrome", "dysfunction", or "disease"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organ or tissue function`): "organ or tissue function" — Correct answer contrast: The name of the correct answer `finding` does not contain any of the disqualifying keywords.

**Rationale:** The `evaluation_of_inv` relation connects a phenomenon (Head) to its evaluation method/result (Tail). If a candidate Tail is itself a phenomenon (e.g., a function, process, or disease), it cannot also be the evaluation of the Head. This pattern acts as a strong type-based filter.

### Pattern 2.2: Tail is an Evaluative Term

**Signal:** [Positive] — This pattern identifies candidates whose names explicitly suggest they are types of evaluations, findings, or results.

**Confidence:** [Medium] — While this pattern correctly identifies the class of potential answers, it doesn't distinguish between different types of evaluations (e.g., qualitative vs. quantitative), which is sometimes necessary.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity name.

**Verification Query:** Does the Tail's name contain any of the keywords: "finding", "result", "symptom", or "concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or test result" — Hard Negative contrast: The name of the hard negative `organ or tissue function` does not contain any of these evaluative keywords.

**Rationale:** The names of correct tail entities for this relation consistently include terms that denote observation, measurement, or conceptualization. This pattern captures the fundamental semantic category of valid tails.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurring Diagnostic Relations

**Signal:** [Positive] — The presence of these specific relations indicates a close semantic relationship between the Head and Tail, strongly suggesting the Tail is used to assess the Head.

**Confidence:** [High] — These relations (`manifestation_of`, `indicates`, `measurement_of`) are semantically intertwined with `evaluation_of`. Their presence is a highly reliable predictor.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does an edge exist between the Head and the Tail with a relation type of `manifestation_of_inv`, `indicates_inv`, or `measurement_of_inv`?

**Where to Check:** The existing relations between the Head and the candidate Tail, as listed in the sample data's "Existing relations with Head" field or the Head's neighbor list.

**Accept if:** An edge with one of the specified relation types exists from the Head to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): In Sample 3 for Head `cell function`, the sample data shows `Existing relations with Head: [measurement_of_inv, indicates_inv]` for this correct answer. — Hard Negative contrast: The hard negative `organ or tissue function` has existing relations like `result_of`, `process_of`, and `affects`, but none of the target diagnostic relations.

**Rationale:** A `manifestation`, `indicator`, or `measurement` of a function or process is inherently a form of evaluation. The presence of these more specific relations is strong evidence that the more general `evaluation_of_inv` relation also holds.

### Pattern 3.2: Shared Functional Context

**Signal:** [Positive] — This pattern suggests the Tail is relevant because it evaluates phenomena that are known to be functionally related to the Head.

**Confidence:** [Medium] — This is a good indicator of relevance, but the connection is less direct than Pattern 3.1. It's a strong signal when present but its absence is not a strong negative.

**Verification Type:** [Semantic] — It requires checking for a shared neighbor, which is structural, but the meaning comes from the semantic link this implies.

**Verification Query:** Does the Tail have an outgoing `evaluation_of` edge to an entity `X` which is also a neighbor of the Head via any relation type?

**Where to Check:** The 1-hop neighbors of the Head and the outgoing `evaluation_of` neighbors of the Tail.

**Accept if:** A common entity `X` is found that satisfies `(Head, any_relation, X)` and `(Tail, evaluation_of, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): For the query (`cell function`, `evaluation_of_inv`, ?), the Head `cell function` has a neighbor `process_of -> \`pathologic function\``. The Tail `finding` has a neighbor `evaluation_of -> \`pathologic function\``. The shared neighbor is `pathologic function`. — Hard Negative contrast: For the same query, the hard negative `qualitative concept` has `evaluation_of` neighbors like `behavior` and `educational activity`, none of which are neighbors of `cell function`.

**Rationale:** This "triangle closure" pattern (`Head -> X <- Tail`) is a classic structural motif indicating a strong relationship. If a candidate Tail evaluates things in the Head's immediate functional context, it is more likely to be a valid evaluation for the Head itself.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain-Specific Evaluation Method

**Signal:** [Positive] — This pattern favors candidates that represent a type of evaluation that is appropriate for the domain of the head entity.

**Confidence:** [Medium] — This pattern is powerful for resolving ambiguity but relies on external world knowledge about scientific domains, which may not always be clear-cut.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the evaluation method represented by the Tail (e.g., a biochemical test, an abstract concept, a clinical observation) appropriate for the phenomenon represented by the Head (e.g., a biological process, a social behavior)?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of domain knowledge (e.g., biology, sociology).

**Accept if:** The Tail's evaluation modality matches the Head's domain. For example, biological phenomena are matched with biological tests/observations, and social phenomena are matched with behavioral or qualitative concepts.

**Concrete Example:**
- For `[Positive]`: Principle: "Abstract activities are evaluated using qualitative or conceptual frameworks, not biochemical tests." — Correct answer type: For a Head like `social behavior`, a Tail like `qualitative concept` is an appropriate match. — Hard Negative contrast: For the Head `social behavior`, a Tail like `laboratory or test result` would be an inappropriate match, as a blood test does not directly evaluate social behavior. This principle explains why `laboratory or test result` is a hard negative for `mental process` in Sample 1 but a correct answer for `cell function` in Sample 3.

**Rationale:** The nature of "evaluation" is highly context-dependent. A lab test is a valid evaluation for a `cell function` but not for `social behavior`. This pattern uses domain knowledge to resolve ambiguities that textual and structural patterns alone cannot, such as distinguishing between different types of valid evaluative concepts.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | As a primary filter to quickly discard candidates that are phenomena, not evaluations. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | To identify high-confidence candidates with direct, semantically-related structural evidence. |
| 3    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | To identify the general class of valid candidates based on name keywords.      |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | To find candidates that are relevant to the Head's functional context.     |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To resolve ambiguity between plausible candidates by matching their domains. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-precision, deterministic negative filter that can eliminate a large class of incorrect candidates immediately.
- **Pattern 3.1** is ranked second because it identifies candidates with the strongest possible positive evidence short of the query edge itself—the presence of closely related, explicit structural links.
- **Pattern 2.2** is ranked third as a good, broad positive filter that identifies the correct semantic category of entities, but it is less precise than the specific structural evidence of 3.1.
- **Pattern 3.2** is ranked fourth. It provides a strong structural hint but is less direct than 3.1 and requires more graph traversal, making it a good secondary structural check.
- **Pattern 4.1** is ranked last because it is the "resolver" pattern. It is essential for handling subtle cases where other patterns are ambiguous (e.g., multiple candidates pass patterns 2.2 and 3.1), but it relies on external knowledge and is less scalable than KG-observable signals.