# Relation Analysis: `method_of`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a procedure, technique, or activity that is used as a method within the context of the Tail entity, which is typically a broader discipline, field, or process.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure, not a Discipline

**Signal:** [Negative] — This signal indicates a type mismatch, as a procedure is a method *of* a discipline, not a method of another, different procedure.

**Confidence:** [High] — The entity names in this domain are highly descriptive of their type. An entity with "procedure" in its name is almost certainly not a discipline.

**Verification Type:** [Deterministic] — This is a direct keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "procedure".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic procedure" — Correct answer contrast: The name of the correct answer, `occupation or discipline`, does not contain the word "procedure".

**Rationale:** The `method_of` relation connects a specific method (Head) to a general field (Tail). If the Tail is also a procedure, it's likely a sibling concept to the Head (e.g., two different types of medical procedures), not the field in which the Head is applied.

### Pattern 2.2: Tail is a Substance, not a Discipline

**Signal:** [Negative] — This signal identifies a fundamental categorical mismatch; a procedure is a method used in a discipline, not a method of a substance.

**Confidence:** [High] — The term "substance" clearly delineates the entity as a material or chemical, which cannot be a domain of practice in the way this relation implies.

**Verification Type:** [Deterministic] — This is a direct keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "substance"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "substance".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "hazardous or poisonous substance" — Correct answer contrast: The name of the correct answer, `occupation or discipline`, does not contain the word "substance".

**Rationale:** This pattern disqualifies candidates that are of the wrong semantic type. A procedure is an action, while a substance is a material. A procedure can *use* a substance, but it is not a *method of* a substance in the sense of this relation.

### Pattern 2.3: Procedure-Discipline Name Match

**Signal:** [Positive] — This pattern captures the core semantic type signature of the relation: a procedure-like entity being a method of a discipline-like entity.

**Confidence:** [Medium] — While this pattern correctly identifies the right types of entities for the Head and Tail, it may not be sufficient to distinguish between a general discipline (correct) and a more specific sub-discipline (incorrect but still matches the pattern).

**Verification Type:** [Deterministic] — This is a direct keyword match in both the Head and Tail entity names.

**Verification Query:** Does the Head's name contain "procedure" or "activity", AND does the Tail's name contain "occupation" or "discipline"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head name contains a keyword like "procedure", and the Tail name contains a keyword like "discipline" or "occupation".

**Concrete Example:**
- For `[Positive]`: Correct answer (`occupation or discipline`): Head "therapeutic or preventive procedure" contains "procedure"; Tail "occupation or discipline" contains "occupation" and "discipline". — Hard Negative contrast: The name of the hard negative `diagnostic procedure` does not contain "occupation" or "discipline".

**Rationale:** The names of entities in this knowledge graph are highly structured and descriptive. This pattern leverages the naming convention to identify pairs that fit the expected `(method, domain)` structure of the `method_of` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Reflexive Relationship

**Signal:** [Negative] — An entity cannot be a method of itself.

**Confidence:** [High] — This is a logical constraint that should hold universally. Reflexive relationships for `method_of` are nonsensical.

**Verification Type:** [Deterministic] — This is a simple identity check.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Check:** The identifiers of the Head and Tail entities.

**Accept if:** The Tail entity is identical to the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The candidate entity is the same as the head entity `therapeutic or preventive procedure`. — Correct answer contrast: The correct answer `occupation or discipline` is a different entity from the head.

**Rationale:** This pattern prevents illogical reflexive inferences. A method is applied within a domain; it cannot be its own domain.

### Pattern 3.2: Inverse Relation Exists

**Signal:** [Negative] — If the Tail is a method of the Head, then the Head is unlikely to be a method of the Tail, as the relation is asymmetric.

**Confidence:** [High] — The existence of the inverse relation `(Tail, method_of, Head)` strongly implies the two entities exist at the same conceptual level (e.g., two procedures) or that the directionality is reversed, making the forward relation `(Head, method_of, Tail)` incorrect.

**Verification Type:** [Deterministic] — This check relies on the presence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, method_of_inv, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `method_of_inv` edge to the Tail.

**Accept if:** The graph contains the triple `(Head, method_of_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The sample data for this candidate shows `Existing relations with Head: [method_of_inv]`. This confirms the existence of the edge `(therapeutic or preventive procedure, method_of_inv, laboratory procedure)`. — Correct answer contrast: No `method_of_inv` edge exists between the head and the correct answer `occupation or discipline`.

**Rationale:** The `method_of` relation is directional and hierarchical (method -> domain). The inverse relation `method_of_inv` indicates `(Tail, method_of, Head)`. If this is true, then Head and Tail are not in the `(Head, method_of, Tail)` relationship.

### Pattern 3.3: Overly Specific Discipline

**Signal:** [Negative] — This pattern identifies candidates that are sub-types of a more general, and likely more correct, answer.

**Confidence:** [High] — In cases of ambiguity, knowledge graphs often link to the most general applicable class. A candidate that is a specific sub-class of another valid candidate is often a "too specific" hard negative.

**Verification Type:** [Deterministic] — This check relies on the presence of an `isa` edge between the candidate and another entity.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `occupation or discipline`?

**Where to Check:** The Tail entity's neighbor list for an outgoing `isa` edge.

**Accept if:** The graph contains the triple `(Tail, isa, occupation or discipline)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biomedical occupation or discipline`): The dictionary entry for `occupation or discipline` shows `isa_inv -> \`biomedical occupation or discipline\``, which is equivalent to the triple `(\`biomedical occupation or discipline\`, isa, \`occupation or discipline\`)`. — Correct answer contrast: The correct answer `occupation or discipline` is the parent class and does not have an outgoing `isa` link to a more general discipline.

**Rationale:** The hard negative `biomedical occupation or discipline` is a child of the correct answer `occupation or discipline`. This indicates the model is struggling to choose the correct level of generality. Penalizing the more specific entity in an `isa` hierarchy, when the more general one is also a candidate, is a powerful heuristic for this type of relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Method-Domain Semantic Match

**Signal:** [Positive] — This pattern uses domain knowledge to verify that the Head and Tail entities fit the abstract roles of "method" and "domain".

**Confidence:** [Medium] — This is a strong guiding principle but relies on interpretation, as the boundaries of what constitutes a "method" versus a "domain" can be fuzzy. It is less precise than specific structural or textual rules.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, does the Head entity represent a concrete process or technique, and does the Tail entity represent a recognized field of study or professional practice?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be understood as a "how" (a process) and the Tail can be understood as a "where" or "in what context" (a domain of practice).

**Concrete Example:**
- For `[Positive]`: Principle: "A specific action or procedure is performed within a broader professional or academic field." — Correct answer type: `occupation or discipline` is a field of practice. A `therapeutic or preventive procedure` is an action performed within such a field. — Hard Negative contrast: `hazardous or poisonous substance` is a material, not a field of practice. A procedure is not a "method of" a substance.

**Rationale:** This pattern captures the fundamental semantics of the `method_of` relation. It serves as a valuable check when textual or structural signals are ambiguous or absent. It helps filter out candidates that are categorically incorrect, even if they share surface-level similarities with the head entity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; rules out illogical reflexive candidates.              |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; rules out candidates where the inverse relation already holds. |
| 3    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply to rule out candidates that are overly specific sub-types.           |
| 4    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply to rule out candidates that are sibling procedures, not disciplines. |
| 5    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to rule out candidates that are the wrong semantic type (substances).  |
| 6    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | Use as the primary positive signal to find correctly typed candidates.     |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or confirmation for the overall semantic fit.            |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 3.2, 3.3, 2.1, 2.2) should be used first to prune the candidate list of definitively incorrect options. Then, the positive pattern (2.3) can be used to identify promising candidates from the remaining pool. The general knowledge pattern (4.1) serves as a final semantic check.

**Priority rationale:**

- **Rank 1-2 (3.1, 3.2):** These structural patterns are deterministic and based on logical absolutes (non-reflexivity, asymmetry). They are the most precise and should be applied first.
- **Rank 3 (3.3):** This structural pattern is highly effective at resolving the common "generality level" ambiguity seen in the hard negatives. It is very precise for this dataset's structure.
- **Rank 4-5 (2.1, 2.2):** These textual patterns are also deterministic and highly precise, using name conventions to disqualify entire categories of incorrect candidates (sibling procedures, wrong entity types).
- **Rank 6 (2.3):** This is the primary positive pattern. It is ranked below the negative patterns because its role is to find good candidates, while the higher-ranked patterns' role is to eliminate definitively bad ones. It has medium confidence because it can match both the correct answer and overly specific hard negatives.
- **Rank 7 (4.1):** The general knowledge pattern is ranked last because it is the least precise and most interpretive. It provides a valuable semantic backstop but should only be relied upon when the more concrete signals above are insufficient.