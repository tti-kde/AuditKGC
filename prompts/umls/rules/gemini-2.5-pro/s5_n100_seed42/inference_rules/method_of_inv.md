# Relation Analysis: `method_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity represents a method, procedure, or activity that is utilized within the context of the Head entity. This is the inverse of `method_of`, so the underlying relationship is `(Tail, method_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity, Procedure, or Technique

**Signal:** [Positive] — This is a strong positive signal because the names of methods, which are the expected Tail entities, typically include these functional keywords.

**Confidence:** [Medium] — This pattern has high recall, identifying most correct answers. However, its precision is moderate as some hard negatives (e.g., `governmental or regulatory activity`) also match, requiring other patterns for disambiguation.

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity's name.

**Verification Query:** Does the Tail entity's name end with " activity", " procedure", or " technique"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name ends with one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research activity`): "research activity" — Hard Negative contrast: The name `neoplastic process` does not end with one of the target keywords.

**Rationale:** The `method_of` relation connects a method (an activity, procedure, or technique) to a broader context (like a discipline or a higher-level procedure). The names of the method entities (Tails in `method_of_inv`) often reflect this function through common suffixes.

### Pattern 2.2: Tail is a Biological Process or Function

**Signal:** [Negative] — This is a strong negative signal because biological processes or functions are phenomena to be studied or affected, not methods to be employed.

**Confidence:** [High] — This pattern is highly precise in identifying entities that are semantically incompatible with being a "method".

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity's name.

**Verification Query:** Does the Tail entity's name contain the word "process" or "function"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains "process" or "function".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): "neoplastic process" — Correct answer contrast: The name `laboratory procedure` does not contain "process" or "function".

**Rationale:** The `method_of` relation describes a deliberate action or technique. Biological processes or functions are typically natural or pathological phenomena, not methods employed within a discipline or procedure. Their presence as candidates is usually due to high thematic overlap (e.g., being the subject of a method), making this keyword-based exclusion highly effective.

---

## 3. Structural Patterns

### Pattern 3.1: Overly Similar Biological Process/Function

**Signal:** [Negative] — This is a negative signal because entities that are subjects of study, rather than methods, often have high neighbor overlap with a discipline but are not methods themselves.

**Confidence:** [High] — This pattern is very precise for identifying a common type of false positive: a biological process that is heavily studied within a discipline, leading to high structural similarity but incorrect semantic relation.

**Verification Type:** [Semantic] — This pattern combines a textual cue with a threshold on a similarity metric ("very high"), which requires interpretation.

**Verification Query:** Does the Tail's name contain "process" or "function", AND is the Jaccard similarity of neighbors between the Head and Tail greater than 0.6?

**Where to Check:** The Tail entity's name and the neighbor lists of both the Head and the Tail.

**Accept if:** The Tail's name contains "process" or "function" AND the Jaccard similarity of neighbors is very high (e.g., > 0.6).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): For the query with Head `biomedical occupation or discipline`, the candidate `neoplastic process` contains "process" and has a Jaccard similarity of 0.675. — Correct answer contrast: The correct answer `diagnostic procedure` has a high Jaccard of 0.516 but its name does not contain "process" or "function".

**Rationale:** Entities like "neoplastic process" are the *subject* of study or treatment within a discipline, not a *method* of it. They co-occur frequently in literature, leading to high neighbor overlap (e.g., both are associated with `disease or syndrome`). This pattern uses high structural similarity as a flag to check for a semantic mismatch indicated by the entity's name.

### Pattern 3.2: Tail is a Pathologic Function/Process

**Signal:** [Negative] — This is a strong negative signal because a pathological function is a state or process, which is fundamentally different from a method or procedure.

**Confidence:** [High] — This is a highly precise exclusion rule based on a clear ontological distinction captured by the `isa` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `isa` edge pointing to the entity `pathologic function`?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the edge `isa -> pathologic function`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): `- isa -> \`\_\_pathologic function\`` — Correct answer contrast: The correct answer `research activity` has an `isa -> activity` edge, not one pointing to `pathologic function`.

**Rationale:** A method is a planned activity or procedure. A pathologic function or process is an abnormal biological state. These are mutually exclusive categories in this domain. An entity that is structurally defined as a `pathologic function` via an `isa` link cannot be a `method_of` something.

### Pattern 3.3: Tail is Defined as a Method Structurally

**Signal:** [Positive] — This is a positive signal because an entity that serves as a method for anything in the graph is more likely to be a valid method in the current query context.

**Confidence:** [Medium] — This pattern has high recall for correct answers (19/20 in samples) but only moderate precision, as about half of the hard negatives also exhibit this property. It's a strong inclusionary hint but not a definitive proof.

**Verification Type:** [Deterministic] — This pattern checks for the existence of any edge of a specific type.

**Verification Query:** Does the Tail have at least one outgoing `method_of` edge to any entity?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of type `method_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): `- method_of -> \`\_\_diagnostic procedure\`` — Hard Negative contrast: The hard negative `health care activity` (in Sample 3) has no outgoing `method_of` edges in its neighbor list.

**Rationale:** The `method_of_inv` relation implies the Tail is a method. Entities that are methods should, by their nature, have outgoing `method_of` relationships recorded in the graph. The presence of such an edge provides structural evidence for the candidate's fundamental type, making it a more plausible answer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Compatibility

**Signal:** [Positive] — This is a positive signal that relies on understanding the core meaning of the relation: an instrumental action within a broader context.

**Confidence:** [Medium] — This pattern is crucial for resolving ambiguity when simpler patterns fail, but it is subjective and requires domain knowledge to assess what constitutes a "method" versus a "subject of study" or "related concept".

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a plausible method, technique, or procedure used within the domain of the Head?

**Where to Apply:** Entity names and descriptions, reasoning about the relationship between the concepts they represent.

**Accept if:** The Tail can be understood as an action, technique, or procedure that is instrumental to achieving the goal or performing the function described by the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "A method is an instrumental action performed within a discipline or to achieve a procedural goal." — Correct answer type: `research activity` is a method used in a `biomedical occupation or discipline`. This fits the instrumental relationship. — Hard Negative contrast: `neoplastic process` is a subject of study *within* a `biomedical occupation or discipline`, not a method *of* it.

**Rationale:** This pattern captures the core semantic meaning of the `method_of` relation. It serves as a fallback when simple textual or structural patterns are insufficient or conflicting. For example, it helps distinguish between different types of "activities" to determine which are plausible methods for a specific discipline.

### Pattern 4.2: Mismatch in Procedural Goal

**Signal:** [Negative] — This is a strong negative signal based on the logical flow of procedures in domains like medicine.

**Confidence:** [High] — When applicable, this is a highly reliable exclusion principle based on the distinct and ordered goals of different procedures.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of medical or scientific workflows, does the Tail represent a procedure with a fundamentally different and non-instrumental goal than the Head procedure?

**Where to Apply:** Entity names and descriptions, particularly when both the Head and Tail are types of procedures.

**Accept if:** The Head is a diagnostic procedure and the Tail is a therapeutic procedure, or vice-versa.

**Concrete Example:**
- For `[Negative]`: Principle: "In medicine, diagnosis (identifying a condition) and therapy (treating a condition) are distinct, sequential phases. One is not a method for performing the other." — Hard Negative type: For the query `(diagnostic procedure, method_of_inv, ?)`, the candidate `therapeutic or preventive procedure` is a hard negative because therapy is a response to a diagnosis, not a method of making one. — Correct answer contrast: For the same query, `laboratory procedure` is a valid method because lab tests are instrumental in forming a diagnosis.

**Rationale:** This pattern leverages domain knowledge about standard workflows. It identifies semantic incompatibilities that are not obvious from simple keyword matching or generic structural similarity. While "diagnostic procedure" and "therapeutic procedure" are both procedures, they are not interchangeable in a `method_of` relationship due to their distinct roles in the healthcare process.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.2        | [Negative] | [High]     | [Semantic]        | Always apply first to disqualify candidates with incompatible procedural goals. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply to disqualify candidates structurally defined as pathologic functions. |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply to disqualify candidates whose names indicate they are processes/functions. |
| 4    | 3.1        | [Negative] | [High]     | [Semantic]        | Apply to disqualify process/function candidates with very high neighbor overlap. |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a primary inclusionary filter based on entity name keywords.        |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a structural inclusionary filter; check if the candidate is a method for anything. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a final check to resolve ambiguity based on the core meaning of the relation. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-4 (Negative Filters):** The highest priority is given to high-precision negative patterns (`4.2`, `3.2`, `2.2`, `3.1`). These rules reliably identify and eliminate semantically or structurally incompatible candidates (e.g., processes, functions, or procedures with mismatched goals). Removing these clear non-answers first is the most efficient step.
- **Rank 5-6 (Positive Filters):** Next are the broader positive patterns (`2.1`, `3.3`) that have good recall but lower precision. They identify a pool of plausible candidates based on textual keywords ("activity", "procedure") and a general structural property (having a `method_of` edge). They are ranked lower because they can accept some hard negatives.
- **Rank 7 (Semantic Fallback):** The lowest priority is given to the general semantic pattern (`4.1`). It is the most flexible but also the most subjective, making it best suited for resolving ambiguity among candidates that have passed or been filtered inconclusively by the more deterministic patterns above.