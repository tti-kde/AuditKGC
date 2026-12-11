# Relation Analysis: `method_of`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a type of activity or procedure, is a method used within the domain of the Tail entity, which is an occupation or discipline.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Discipline or Occupation

**Signal:** [Positive] — This is a strong positive signal because the `method_of` relation connects a specific method (Head) to the broader field (Tail) where it is applied, which is typically an occupation or discipline.

**Confidence:** [High] — All correct answers in the samples (`occupation or discipline`, `biomedical occupation or discipline`) conform to this naming convention, and it clearly distinguishes them from hard negatives which are typically procedures, substances, or functions.

**Verification Type:** [Deterministic] — This pattern checks for a literal suffix in the entity name, which is a binary condition.

**Verification Query:** Does the Tail entity's name end with the literal string "occupation or discipline"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name ends with "occupation or discipline".

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): "biomedical occupation or discipline" — Hard Negative contrast: The name `therapeutic or preventive procedure` does not end with this string.

**Rationale:** The names of entities representing occupations and disciplines consistently use this suffix. This pattern captures the ontological type of the Tail entity directly from its name, which is a highly reliable signal for this relation.

### Pattern 2.2: Tail is a Procedure, Activity, or Substance

**Signal:** [Negative] — This is a strong negative signal because a method (Head) is used *within* a discipline, not *of* another specific procedure, activity, or substance. Such candidates are peers or components, not the overarching field.

**Confidence:** [High] — This pattern correctly identifies and excludes the vast majority of hard negatives across all sample cases, which are often other procedures, activities, or substances.

**Verification Type:** [Semantic] — This pattern requires identifying keywords that indicate a conceptual type, which is an act of interpretation.

**Verification Query:** Does the Tail entity's name contain keywords such as "procedure", "activity", "substance", "function", or "tissue"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains any of the keywords: "procedure", "activity", "substance", "function", "tissue".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): "therapeutic or preventive procedure" — Correct answer contrast: The name `occupation or discipline` does not contain any of these disqualifying keywords.

**Rationale:** This pattern works by identifying candidates that belong to the wrong ontological category to be a valid tail for the `method_of` relation. A method is not "of" another method or a substance in this context; it is "of" a discipline.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `issue_in` Relation Exists

**Signal:** [Positive] — An existing `(Head, issue_in, Tail)` edge indicates that the Head activity/procedure is a recognized topic or "issue" within the Tail discipline, making it highly plausible that it is also a method of that discipline.

**Confidence:** [High] — This pattern is observed in multiple sample cases connecting the correct Head and Tail. When this edge exists, it provides very strong, direct evidence for the relationship.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge in the graph.

**Verification Query:** Does a direct edge of type `issue_in` exist from the Head to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, issue_in, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`occupation or discipline` in Sample 2): The sample data for the query (`therapeutic or preventive procedure`, `method_of`, ?) notes for the correct answer: `Existing relations with Head: [issue_in]`. — Hard Negative contrast: For the same query, the hard negative `biomedical occupation or discipline` does not have an `issue_in` relation from the head, as indicated by its absence in the sample data.

**Rationale:** The `issue_in` relation provides a strong semantic link, suggesting the Head is a relevant concept within the context of the Tail. This structural shortcut is a highly precise indicator for the `method_of` relation.

### Pattern 3.2: Tail is a Hub for `issue_in` Relations

**Signal:** [Positive] — This pattern identifies the Tail as a discipline-like entity by observing that it serves as a conceptual hub for many different "issues" (i.e., it has many incoming `issue_in` edges).

**Confidence:** [High] — All correct Tail entities in the samples (`occupation or discipline`, `biomedical occupation or discipline`) have a very large number of incoming `issue_in` edges, while none of the hard negatives do.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail entity have incoming `issue_in` edges (represented as outgoing `issue_in_inv` edges in the dictionary)?

**Where to Check:** The Tail entity's neighbor list for `issue_in_inv` edges.

**Accept if:** The Tail's neighbor list contains edges of type `issue_in_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): `- issue_in_inv -> \`\_\_antibiotic\`` (and 107 other similar edges). — Hard Negative contrast: The dictionary entry for `therapeutic or preventive procedure` shows no `issue_in_inv` edges.

**Rationale:** This structural feature is a powerful proxy for identifying entities that are disciplines or fields of study. These entities act as contexts for numerous topics, procedures, and substances, which is captured by the high volume of incoming `issue_in` relations.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Compatibility

**Signal:** [Positive] — This pattern leverages the fundamental understanding that a "method" is a specific process or action, while the entity it is a "method of" is the broader domain or field in which that action is performed.

**Confidence:** [High] — This principle is the semantic foundation of the `method_of` relation and holds true universally. It explains why the more specific textual and structural patterns are effective.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of how activities and fields are categorized, is the Head a specific, executable procedure or activity, and is the Tail a broader field of study or professional domain?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general ontological principles.

**Accept if:** The Head entity represents a concrete action/process, and the Tail entity represents an abstract domain of knowledge or practice that encompasses such actions.

**Concrete Example:**
- For `[Positive]`: Principle: "Specific, concrete actions (methods, procedures) are performed within broader, abstract domains (disciplines, occupations)." — Correct answer type: A `diagnostic procedure` (a specific action) is a method used within the `biomedical occupation or discipline` (a broad domain). — Hard Negative contrast: A `therapeutic or preventive procedure` is another specific action, not a domain. It is ontologically inconsistent for one specific action to be a "method of" another peer action in this context; they are both methods within a larger discipline.

**Rationale:** This pattern provides a robust semantic check that is independent of specific keywords or graph structures. It is particularly useful for resolving ambiguity or handling cases where more deterministic signals are absent, by reasoning about the fundamental types of the entities involved.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a direct `issue_in` link is the strongest evidence.      |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to disqualify candidates of the wrong type. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to identify candidates with the correct naming convention for a discipline. |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Use to confirm a candidate's structural role as a "discipline" hub.        |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a fallback or for confirmation, applying ontological reasoning.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because an existing `issue_in` edge is the most direct and precise piece of structural evidence connecting the specific Head and Tail.
- **Pattern 2.2** is ranked second because it is a highly effective negative filter. Disqualifying candidates that are clearly the wrong ontological type (e.g., other procedures, substances) is a very precise way to narrow the search space.
- **Pattern 2.1** is ranked third. It is a very strong positive identifier based on a consistent naming convention. It's slightly less precise than the direct `issue_in` link because it's a general property of the candidate, not its relationship to the head.
- **Pattern 3.2** is ranked fourth as it provides strong structural confirmation that a candidate has the properties of a discipline. It is highly correlated with Pattern 2.1 but relies on graph structure rather than name strings.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it provides the semantic foundation for all other patterns. It is essential for understanding the relation but is used as a fallback when more concrete, deterministic signals are unavailable or conflicting.