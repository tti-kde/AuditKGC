# Relation Analysis: `assesses_effect_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a procedure or method used to assess the effects of the Head entity, which is typically a substance or biological function.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — This is a strong positive signal because the entities that perform assessments are consistently labeled as "procedures".

**Confidence:** [High] — This pattern has high recall, as all correct answers are procedures, but its precision is imperfect as some hard negatives are also procedures (e.g., `diagnostic procedure` in Sample 2).

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "procedure"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: The name of `biomedical occupation or discipline` does not contain "procedure".

**Rationale:** The `assesses_effect_of` relation is consistently sourced by entities that are explicitly named as procedures. This naming convention is a very strong, though not perfect, indicator.

### Pattern 2.2: Tail is Not a Broad Activity or Technique

**Signal:** [Negative] — This is a negative signal because broader categories like "activity" or "technique" are consistently shown to be incorrect, suggesting the relation requires a more specific "procedure".

**Confidence:** [High] — This pattern reliably disqualifies a class of plausible but incorrect hard negatives across multiple samples.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "activity" or "technique"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains the substring "activity" or "technique".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`research activity`): "research activity" — Correct answer contrast: The name `laboratory procedure` does not contain "activity" or "technique".

**Rationale:** The relation requires a specific, defined procedure. Broader concepts like "research activity" or "molecular biology research technique" are too general and are consistently incorrect candidates, even though they are semantically related.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Source of `assesses_effect_of`

**Signal:** [Positive] — This is a strong positive signal because an entity can only be a destination for `assesses_effect_of_inv` if it is a source for the base relation `assesses_effect_of`.

**Confidence:** [High] — This is extremely discriminative. In the sample data, only the correct answers have outgoing `assesses_effect_of` edges, indicating they are the correct entity type to perform this action.

**Verification Type:** [Deterministic] — This is a direct check of the candidate's outgoing edges in the graph.

**Verification Query:** Does the Tail have at least one outgoing `assesses_effect_of` edge to any entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains at least one edge of type `assesses_effect_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- assesses_effect_of -> \`\_\_amino acid peptide or protein\`` — Hard Negative contrast: The neighbor list for `pharmacologic substance` shows no outgoing `assesses_effect_of` edges.

**Rationale:** This pattern verifies that the candidate entity is of the correct "functional type" to be the source of an `assesses_effect_of` relation. If a candidate has never been observed to assess the effect of anything, it is highly unlikely to be the correct answer.

### Pattern 3.2: Tail `measures` Head

**Signal:** [Negative] — This is a strong negative signal because `measures` and `assesses_effect_of` appear to be mutually exclusive relations between the same two entities.

**Confidence:** [High] — This pattern provides critical fine-grained discrimination, correctly ruling out `diagnostic procedure` when it appears as a hard negative in Samples 2 and 3.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the candidate and the head.

**Verification Query:** Does the Tail have a `measures` edge pointing to the Head?

**Where to Check:** The Tail candidate's neighbor list for an outgoing `measures` edge to the Head, or the Head's neighbor list for an incoming `measures_inv` edge from the Tail.

**Accept if:** The edge `(Tail, measures, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure` in Sample 2, where Head is `organism function`): The dictionary entry for `diagnostic procedure` shows the edge `- measures -> \`\_\_organism function\``. — Correct answer contrast: The dictionary entry for `laboratory procedure` does not show a `measures` edge to `organism function`.

**Rationale:** The graph uses `measures` when a procedure quantifies a function or attribute directly, but uses `assesses_effect_of` when a procedure evaluates the impact of a substance or intervention. The presence of a `measures` link implies the relationship is not `assesses_effect_of`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Typing: Procedure Assesses Substance/Function

**Signal:** [Positive] — This is a positive signal because it enforces the fundamental semantic roles of the relation.

**Confidence:** [High] — This principle is core to the meaning of "assess effect" and reliably distinguishes between valid and invalid candidate types.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a type of procedure or process, and is the Head a type of substance or biological function?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Tail can be ontologically classified as a procedure/process, and the Head can be classified as a substance or function whose effects can be measured.

**Concrete Example:**
- For `[Positive]`: Principle: "A procedure is used to assess the effect of a substance or function." — Correct answer type: A `laboratory procedure` is a process, and it can be used to assess the effects of a `hormone` (a substance). — Hard Negative contrast: A `pharmacologic substance` is itself a substance, not a procedure, so it cannot be the entity that performs the assessment.

**Rationale:** This pattern captures the core logic of the relation, which structural or simple textual patterns might miss. It provides a robust way to filter out candidates that are semantically the wrong type (e.g., substances, occupations, concepts) for the Tail role, even if they have high textual or structural similarity to the Head.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | First, to filter for candidates that can perform this type of action at all. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | To resolve ambiguity between two strong procedure-like candidates.         |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are too abstract (e.g., "activity").         |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a primary semantic check or when structural signals are ambiguous.      |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | As a strong heuristic when a candidate's name explicitly marks it as a procedure. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic filter that checks for the fundamental capability of the candidate to perform the action in question. If a candidate fails this, it's almost certainly incorrect.
- **Pattern 3.2** is ranked second because it is a high-precision negative pattern that resolves the specific, observed ambiguity between `measures` and `assesses_effect_of`, which is crucial for distinguishing correct answers from very similar hard negatives.
- **Pattern 2.2** is ranked third as another high-precision negative rule that handles a different class of hard negatives (overly broad concepts), complementing the other patterns.
- **Pattern 4.1** is ranked fourth. It captures the core semantic logic of the relation with high precision. It is placed below the deterministic structural rules because they are computationally cheaper, but it provides the essential domain knowledge to understand *why* the structural patterns work.
- **Pattern 2.1** is ranked last. While it has high recall, its precision is lower than the other patterns, as it can fire on hard negatives. It serves as a good heuristic but must be overruled by the higher-ranked patterns in case of conflict.