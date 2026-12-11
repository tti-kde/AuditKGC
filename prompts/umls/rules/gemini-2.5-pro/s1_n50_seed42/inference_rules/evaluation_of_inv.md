# Relation Analysis: `evaluation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an observation, finding, or test result that is used to evaluate the Head, which is typically a function, process, or condition. This relationship means the triple `(Tail, evaluation_of, Head)` holds in the graph.

---

## 2. Textual Patterns

### Pattern 2.1: Evaluation Keyword Match

**Signal:** [Positive] — The presence of keywords related to observation or measurement in the Tail's name is strong evidence that it is an evaluative entity.

**Confidence:** [High] — These keywords are highly specific to the semantic role of an evaluator and are unlikely to appear in entities that are functions or processes being evaluated.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name, which has a binary outcome.

**Verification Query:** Does the Tail entity name contain any of the words 'finding', 'result', 'symptom', 'sign', or 'test'?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or test **result**" — Hard Negative contrast: The name `organism function` does not contain any of the keywords.

**Rationale:** The base relation `evaluation_of` connects an evaluation (like a test result) to the thing being evaluated. Therefore, for the inverse relation, the Tail entity must be the evaluation itself. Names containing these keywords explicitly state this role.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Evaluator

**Signal:** [Positive] — If a candidate Tail has outgoing `evaluation_of` edges to other entities, it demonstrates that its role in the graph is to act as an evaluator, which is the correct role for a Tail in this relation.

**Confidence:** [High] — This structural property is a strong indicator of the entity's functional type. An entity that evaluates other things is a prime candidate to evaluate the Head.

**Verification Type:** [Deterministic] — The presence of specific outgoing edges is a checkable fact in the graph.

**Verification Query:** Does the Tail have at least one outgoing `evaluation_of` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one `evaluation_of ->` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): `- evaluation_of -> \`biologic function\`` — Hard Negative contrast: The entity `organism function` has no outgoing `evaluation_of` edges; it only has incoming `evaluation_of_inv` edges, indicating it is evaluated, but does not evaluate.

**Rationale:** The `evaluation_of_inv` relation seeks a Tail that performs an evaluation on the Head. Entities that already perform evaluations on other, similar entities are excellent candidates. Conversely, entities that are only ever evaluated (i.e., only have `evaluation_of_inv` edges) are poor candidates.

### Pattern 3.2: Subtype of Finding

**Signal:** [Positive] — The entity `finding` is a canonical type of evaluation. If a candidate Tail is a subtype of `finding`, it inherits this evaluative property.

**Confidence:** [High] — The `isa` relation provides a strong, explicit ontological hierarchy. Being a type of `finding` is a very precise signal for being an evaluation.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `finding`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the edge `isa -> \`finding\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): `- isa -> \`finding\`` — Hard Negative contrast: The entity `neoplastic process` does not have an `isa -> \`finding\`` edge in its neighbor list.

**Rationale:** This pattern leverages the ontology encoded in the graph. `finding` is a general class for observations and evaluations. Its subclasses, like `sign or symptom` and `laboratory or test result` (which also has an `isa -> finding` link), are specialized types of evaluations and thus strong candidates.

### Pattern 3.3: High Structural Similarity

**Signal:** [Negative] — A very high neighbor overlap between the Head and Tail suggests they are sibling concepts (e.g., two different types of functions) rather than an entity and its evaluation.

**Confidence:** [Medium] — While effective for pruning sibling concepts, the specific Jaccard threshold is a heuristic. It correctly identifies several hard negatives in the sample but might be too aggressive in other contexts.

**Verification Type:** [Semantic] — The choice of a specific threshold (e.g., 0.7) makes this an interpretive rule rather than a purely deterministic one.

**Verification Query:** Is the Jaccard similarity of the neighbors of the Head and Tail greater than 0.7?

**Where to Check:** The "Common Neighbor Overlap (Jaccard)" value provided in the sample data.

**Accept if:** The Jaccard similarity score is > 0.7.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organism function`): "Common Neighbor Overlap (Jaccard): 0.857" — Correct answer contrast: The correct answer `finding` has a Jaccard score of 0.277, which is well below the threshold, indicating it occupies a different structural position in the graph than the Head `molecular function`.

**Rationale:** Entities that are evaluated (functions, processes) tend to interact with a similar set of other biological entities, leading to high neighbor overlap. Evaluations (findings, results) have a different interaction profile. This pattern disqualifies candidates that are "too similar" to the Head, which are likely incorrect.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Mismatch

**Signal:** [Positive] — This pattern enforces the core meaning of the relation: an evaluation is an observable concept used to assess a process or function.

**Confidence:** [High] — This principle is fundamental to the definition of evaluation in a biomedical context. It provides a robust semantic check when structural or textual signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head a process or function, and is the Tail an observable finding or measurement, rather than another process or function?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Tail can be classified as an observable/finding/measurement, and the Head can be classified as a process/function/state that can be measured.

**Concrete Example:**
- For `[Positive]`: Principle: "Evaluations are observations about processes." — Correct answer type: A `sign or symptom` is an observable manifestation used to assess an underlying biological phenomenon like a `molecular function`. — Hard Negative contrast: A `cell function` is another biological function. One function is not an "evaluation" of another in this context; they are peer concepts in an ontological hierarchy.

**Rationale:** This pattern captures the essential semantic types of the Head and Tail. The `evaluation_of` relation is asymmetric in type: it bridges concepts from an "observable" category to a "functional/process" category. This pattern ensures a candidate Tail belongs to the correct starting category. It is especially useful for distinguishing correct answers from hard negatives that are other types of functions or processes.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | Positive | High       | Deterministic     | Always apply first; `isa -> finding` is an extremely precise positive signal. |
| 2    | 2.1        | Positive | High       | Deterministic     | Apply if 3.2 does not fire; keywords are a strong textual signal.          |
| 3    | 3.1        | Positive | High       | Deterministic     | A more general structural check for the candidate's role as an "evaluator". |
| 4    | 3.3        | Negative | Medium     | Semantic          | Apply to prune candidates that are structurally too similar to the Head.   |
| 5    | 4.1        | Positive | High       | Semantic          | Use as a fallback or confirmation based on domain knowledge of entity types. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2 (Subtype of Finding)** is ranked first because it is the most precise and reliable signal available. Leveraging the graph's explicit `isa` hierarchy to a canonical "evaluator" class (`finding`) is highly discriminative.
- **Pattern 2.1 (Evaluation Keyword Match)** is ranked second. It is also highly precise and deterministic, but relies on naming conventions which can be less formal than `isa` links. It's an excellent textual proxy for Pattern 3.2.
- **Pattern 3.1 (Candidate is an Evaluator)** is third. It's a more general version of the structural role check. It has high coverage for identifying the right class of entities but is slightly less precise than 3.2, as some "evaluators" might not be relevant to the specific Head.
- **Pattern 3.3 (High Structural Similarity)** is a negative filter. It is ranked after the primary positive signals because its main role is to prune likely false positives (e.g., sibling concepts) that might otherwise seem plausible.
- **Pattern 4.1 (Ontological Category Mismatch)** is ranked last. As a general knowledge pattern, it formalizes the underlying semantics. It is the ultimate fallback for ambiguous cases where clear textual or structural signals are missing, requiring more abstract reasoning.