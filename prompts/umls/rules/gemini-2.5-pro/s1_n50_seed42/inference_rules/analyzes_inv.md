# Relation Analysis: `analyzes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a procedure or process that analyzes the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — The `analyzes` relation connects a procedure (actor) to a substance/object (target); for the inverse, the Tail must be the procedure.

**Confidence:** [High] — In this domain, entities representing procedures are consistently named with the "procedure" suffix.

**Verification Type:** [Deterministic] — This pattern checks for a specific, literal keyword in the entity name.

**Verification Query:** Does the Tail entity's name end with the word "procedure"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity name has "procedure" as a suffix (e.g., "diagnostic procedure").

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: The name `body substance` does not end with "procedure".

**Rationale:** The `analyzes` relation describes an action. The entity performing the action is the subject, which in the `analyzes_inv` relation is the Tail. Procedures are a class of entities that perform actions like analysis. This naming convention is a highly reliable indicator of the entity's functional role.

### Pattern 2.2: Tail is a Physical Entity or Phenomenon

**Signal:** [Negative] — This pattern identifies candidates that are the *object* of analysis, not the *process* of analysis.

**Confidence:** [High] — Entities that are substances, components, or symptoms are fundamentally not processes and thus cannot perform analysis.

**Verification Type:** [Semantic] — It requires recognizing keywords that denote physical things or observations, not just a single fixed string.

**Verification Query:** Does the Tail entity's name or description identify it as a substance, physical component, biological structure, or an observed sign/symptom?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like "substance", "component", "drug", "gene", "genome", "symptom", or its description defines it as a physical or biological entity rather than a process.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body substance`): "body substance" — Correct answer contrast: The name `diagnostic procedure` does not contain keywords for physical entities and is described as a "process". Another hard negative, `cell component`, also contains a disqualifying keyword.

**Rationale:** An entity that analyzes something is a procedure or activity. This pattern reliably excludes candidates that are ontologically the wrong type—they are the things that get analyzed, not the analyzers themselves.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Analyzer

**Signal:** [Positive] — If a candidate entity is already known to analyze other things, it confirms its functional role as an "analyzer".

**Confidence:** [High] — An entity's established outgoing `analyzes` edges are strong evidence of its capability and function, making it a prime candidate for forming new `analyzes` relationships.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing `analyzes` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains one or more outgoing edges of type `analyzes`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- analyzes -> \`\_\_amino acid peptide or protein\`` — Hard Negative contrast: The `body substance` entity has no outgoing `analyzes` edges in its neighbor list; it only has `analyzes_inv` edges, indicating it is analyzed by others.

**Rationale:** The `analyzes_inv` relation implies the Tail is the actor in an `analyzes` relationship. Therefore, it is highly likely that the Tail entity, as a general type, has other known `analyzes` relationships in the graph, indicating its functional role as an analyzer.

### Pattern 3.2: Co-occurrence with Related Procedures

**Signal:** [Positive] — The relations `analyzes`, `measures`, and `assesses_effect_of` are semantically close for procedures, and their co-occurrence is a strong signal.

**Confidence:** [High] — The presence of a `measures_inv` or `assesses_effect_of_inv` edge between the Head and Tail is extremely strong evidence, as these actions are often performed by the same procedure as analysis.

**Verification Type:** [Deterministic] — This is a direct check for a specific, existing edge between the Head and Tail.

**Verification Query:** Does an edge `(Head, measures_inv, Tail)` or `(Head, assesses_effect_of_inv, Tail)` already exist in the graph?

**Where to Check:** The Head entity's neighbor list, looking for the Tail candidate.

**Accept if:** The Tail is already a neighbor of the Head via the `measures_inv` or `assesses_effect_of_inv` relation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): The sample data for this candidate shows "Existing relations with Head: [measures_inv, assesses_effect_of_inv]". — Hard Negative contrast: The sample data for `body substance` shows no existing relations with the head entity.

**Rationale:** Procedures that `measure` or `assess the effect of` a substance are often the same procedures that `analyze` it. The presence of these parallel relations between the same two entities is strong evidence that the `analyzes_inv` relation also holds.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The textual and structural patterns are highly effective and cover the core semantic and ontological constraints of this relation. Pattern 2.2 (Tail is a Physical Entity or Phenomenon) already captures the essential general knowledge principle (processes analyze things, not the other way around) in a way that is directly observable from the entity names and descriptions, making a separate General Knowledge pattern redundant.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always apply first; strongest signal linking Head and Tail directly.       |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply when 3.2 does not fire; confirms the Tail's functional role.         |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when structural signals are sparse; strong signal from naming convention. |
| 4    | 2.2        | [Negative] | [High]     | [Semantic]        | Use as a high-confidence filter to disqualify fundamentally wrong candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it represents the most specific and reliable evidence: an existing, semantically related connection between the specific Head and Tail entities in the query.
- **Pattern 3.1** is ranked second. It is also a high-precision structural signal that confirms the Tail's general function as an "analyzer," which is a prerequisite for this relation. It is slightly less specific than 3.2 as it doesn't involve the Head.
- **Pattern 2.1** is ranked third. It relies on a strong naming convention that is highly correlated with the correct entity type. It is ranked below structural patterns as graph structure is often more robust than naming conventions.
- **Pattern 2.2** is ranked last. As a negative filter, its primary role is to prune the candidate list of obviously incorrect entities. While highly effective, the positive patterns are prioritized for identifying the correct answer, after which this pattern can be used for disqualification.