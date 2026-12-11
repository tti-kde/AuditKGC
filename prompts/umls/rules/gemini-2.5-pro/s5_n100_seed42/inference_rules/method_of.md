# Relation Analysis: `method_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a procedure, activity, or technique that is used within the broader field of study, profession, or discipline represented by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Indicates Occupation or Discipline

**Signal:** [Positive] — The pattern firing indicates the candidate has the correct semantic type for a Tail in this relation.

**Confidence:** [High] — All correct answers in the samples are a type of "occupation or discipline," and their names reflect this. This is a strong positive signal.

**Verification Type:** [Deterministic] — This is a simple, case-sensitive substring search on the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "occupation" or "discipline"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains "occupation" or "discipline".

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): "biomedical occupation or discipline" — Hard Negative contrast: The name `therapeutic or preventive procedure` does not contain "occupation" or "discipline".

**Rationale:** The `method_of` relation connects a method to a field. The names of entities representing fields in this dataset consistently include the words "occupation" or "discipline". This pattern directly checks for this naming convention.

### Pattern 2.2: Tail Name Indicates Incorrect Semantic Type

**Signal:** [Negative] — The presence of these keywords indicates the candidate is a procedure, function, or substance, which is the wrong semantic type for the Tail of this relation.

**Confidence:** [High] — This pattern reliably identifies candidates that are procedures, functions, or objects, which are common hard negatives but are ontologically incorrect as tails for `method_of`.

**Verification Type:** [Deterministic] — This is a simple substring search for a set of disqualifying keywords.

**Verification Query:** Does the Tail entity's name contain any of the following substrings: "procedure", "activity", "function", "substance", "tissue"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains one or more of the specified disqualifying keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): "therapeutic or preventive procedure" — Correct answer contrast: The name `occupation or discipline` does not contain "procedure", "activity", "function", "substance", or "tissue".

**Rationale:** The Tail of a `method_of` relation must be a discipline or field. Candidates whose names explicitly label them as a procedure, activity, function, or substance are semantically incorrect and can be strongly disfavored.

---

## 3. Structural Patterns

### Pattern 3.1: Reversed `method_of` Relation Exists

**Signal:** [Negative] — This pattern indicates that the candidate is a method *of the Head*, which reverses the expected relationship and makes the candidate an incorrect Tail.

**Confidence:** [High] — The existence of a `(Candidate_Tail, method_of, Head)` triple is a direct contradiction to the query `(Head, method_of, Candidate_Tail)`, implying the candidate is another method, not a discipline.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge of type `method_of` exist from the Tail candidate to the Head entity?

**Where to Check:** The Tail candidate's outgoing edges.

**Accept if:** The graph contains the triple `(Candidate_Tail, method_of, Head)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): In Sample 2, for query `(therapeutic or preventive procedure, method_of, ?)`, the dictionary for `laboratory procedure` shows `- method_of -> \`therapeutic or preventive procedure\``. — Correct answer contrast: For the correct answer `occupation or discipline`, there is no outgoing edge `method_of -> therapeutic or preventive procedure`.

**Rationale:** This pattern identifies cases where the candidate is another procedure or method related to the Head, rather than the overarching discipline. This is a common and highly discriminative feature of hard negatives.

### Pattern 3.2: Tail is a Hub for Methods

**Signal:** [Positive] — A candidate that serves as a Tail for many different methods is more likely to be a genuine discipline or field.

**Confidence:** [Medium] — While a higher count of `method_of_inv` edges is a good indicator, the exact threshold is not absolute. However, correct answers consistently have a higher count than hard negatives that are not disciplines.

**Verification Type:** [Semantic] — This pattern requires setting a threshold (e.g., > 5) for what constitutes a "hub," which is a semantic choice.

**Verification Query:** Does the Tail candidate have a significant number of incoming `method_of` edges (i.e., outgoing `method_of_inv` edges)?

**Where to Check:** The Tail candidate's outgoing `method_of_inv` edges.

**Accept if:** The count of `method_of_inv` edges for the Tail candidate is high (e.g., > 5).

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): `- method_of_inv -> \`diagnostic procedure\``, `- method_of_inv -> \`educational activity\``, `- method_of_inv -> \`laboratory procedure\``, etc. (total of 7). — Hard Negative contrast: The dictionary for `diagnostic procedure` shows it has only 2 `method_of_inv` neighbors.

**Rationale:** A discipline or occupation is an abstract field that encompasses many methods. Therefore, a node representing a discipline should structurally act as a hub, collecting incoming `method_of` edges from various procedures and activities.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Compatibility

**Signal:** [Positive] — This pattern enforces the fundamental semantics of the relation: a specific action is a method within an abstract field.

**Confidence:** [Medium] — This reasoning is powerful but requires semantic interpretation of entity names and descriptions, making it less deterministic than keyword matching. It serves as a crucial fallback when naming conventions are not explicit.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail entity represent an abstract field of human endeavor (like a profession, science, or discipline) rather than a concrete action, object, or biological process?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head is a type of procedure or activity, and the Tail is a type of occupation or discipline.

**Concrete Example:**
- For `[Positive]`: Principle: "A method is a way of doing something within a larger field of practice." — Correct answer type: `biomedical occupation or discipline` is a field of practice. — Hard Negative contrast: `hazardous or poisonous substance` is a type of object/substance, not a field of practice where methods are applied.

**Rationale:** This pattern captures the core ontological constraint of the `method_of` relation. The Head must be a process/activity, and the Tail must be the domain/field in which that process occurs. This is essential for filtering out semantically inappropriate candidates (e.g., substances, functions, body parts) that textual or simple structural patterns might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with a reversed relationship.  |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify candidates with names indicating the wrong semantic type. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates with names matching the expected Tail type.       |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use as a structural signal to favor candidates that act as hubs for methods. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to check for fundamental semantic type compatibility.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a direct, structural contradiction. If `(Candidate, method_of, Head)` exists, the candidate is definitively not the discipline the head belongs to. It is the most precise negative signal.
- **Pattern 2.2** is ranked second. It is another high-precision negative filter based on deterministic keyword matching in the name, which reliably identifies semantically incorrect types.
- **Pattern 2.1** is ranked third. It is a high-precision positive signal based on a strong naming convention in the data. It's ranked below the negative filters because it's better to first eliminate definite non-answers.
- **Pattern 3.2** is ranked fourth. It provides good structural evidence but is less precise than the name-based patterns because it relies on a "soft" threshold (the number of `method_of_inv` edges). It's a good secondary signal.
- **Pattern 4.1** is ranked last. It captures the core semantics of the relation but is the least precise because it relies on general knowledge and interpretation. It is the essential fallback when more deterministic signals are absent or ambiguous.