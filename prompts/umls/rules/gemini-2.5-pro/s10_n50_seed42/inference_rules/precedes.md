# Relation Analysis: `precedes`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a state, process, or event that occurs temporally or logically before the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Disallow Self-Precedence

**Signal:** [Negative] — A process or state cannot precede itself.

**Confidence:** [High] — This is a logical axiom for a precedence relation.

**Verification Type:** [Deterministic] — This is a simple string comparison of entity names.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organ or tissue function`): "The candidate `organ or tissue function` is identical to the head entity in the query (`organ or tissue function`, `precedes`, ?)." — Correct answer contrast: "Correct answers like `organism function` are distinct entities from the head."

**Rationale:** The `precedes` relation implies a sequence between two distinct entities. An entity cannot precede itself, making this a reliable negative filter.

### Pattern 2.2: Type Consistency

**Signal:** [Positive] — The `precedes` relation typically connects entities of the same general category, such as a function leading to another function, or a pathology leading to another pathology.

**Confidence:** [High] — The sample data strongly supports this; functions precede other functions, and pathologies precede other pathologies, but there are no examples of cross-category precedence.

**Verification Type:** [Semantic] — Classifying entities as "Function/Procedure" vs. "Pathology/Abnormality" requires interpreting the entity names.

**Verification Query:** Do the Head and Tail entities both belong to the "Function/Procedure" category, or do they both belong to the "Pathology/Abnormality" category?

**Where to Look:** Entity names. "Function/Procedure" entities often contain words like "function", "process", "procedure". "Pathology/Abnormality" entities often contain words like "disease", "syndrome", "dysfunction", "abnormality", "neoplastic", "injury".

**Accept if:** (The Head entity is a Function/Procedure AND the Tail entity is a Function/Procedure) OR (The Head entity is a Pathology/Abnormality AND the Tail entity is a Pathology/Abnormality).

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): "For the query (`organ or tissue function`, `precedes`, ?), the Head `organ or tissue function` is a function, and the correct Tail `organism function` is also a function." — Hard Negative contrast: "The hard negative `experimental model of disease` is a pathology, which is a different category from the function-based Head."

**Rationale:** This pattern acts as a strong type-checking filter. Temporal and logical sequences in this domain are typically described between entities of a similar nature. A mismatch in category is a strong indicator that the relationship is not `precedes`.

### Pattern 2.3: Procedure Workflow

**Signal:** [Positive] — In a medical context, diagnostic activities precede therapeutic ones.

**Confidence:** [High] — This reflects a fundamental and universal workflow in medicine and science.

**Verification Type:** [Semantic] — This pattern relies on recognizing the semantic roles of "diagnostic" and "therapeutic" from the entity names.

**Verification Query:** Does the Head entity name contain a word like "diagnostic" or "test", and does the Tail entity name contain a word like "therapeutic" or "preventive"?

**Where to Look:** The entity names.

**Accept if:** The Head entity name suggests diagnosis/assessment, and the Tail entity name suggests treatment/intervention.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): "For the query (`diagnostic procedure`, `precedes`, ?), the Head name contains 'diagnostic' and the Tail name contains 'therapeutic or preventive'." — Hard Negative contrast: "Hard negatives like `physiologic function` do not contain terms related to therapy or prevention."

**Rationale:** This pattern captures a highly reliable, real-world sequence. The act of diagnosing a condition must come before the act of treating it.

---

## 3. Structural Patterns

### Pattern 3.1: Diagnose-Then-Treat Path

**Signal:** [Positive] — A diagnostic procedure precedes a therapeutic procedure if they both target the same underlying condition.

**Confidence:** [High] — This structural path provides strong evidence for a logical workflow, making the `precedes` relationship very likely.

**Verification Type:** [Semantic] — This pattern requires interpreting the meaning of the connecting relations (`diagnoses`, `measures`, `treats`, `prevents`).

**Verification Query:** Is there a common entity X such that the Head has a `diagnoses` or `measures` edge to X, and the Tail has a `treats` or `prevents` edge to the same X?

**Where to Check:** The 1-hop neighbors of the Head and Tail entities.

**Accept if:** There exists an entity `X` such that `(Head, {diagnoses|measures}, X)` and `(Tail, {treats|prevents}, X)` both exist in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): For the query (`diagnostic procedure`, `precedes`, ?), we find `diagnostic procedure`: `- measures -> \`\_\_disease or syndrome\`` and `therapeutic or preventive procedure`: `- treats -> \`\_\_disease or syndrome\``. The common entity is `disease or syndrome`. — Hard Negative contrast: The hard negative `physiologic function` does not have `treats` or `prevents` edges to `disease or syndrome`.

**Rationale:** This pattern formalizes the "Procedure Workflow" (2.3) using graph structure. It identifies a common object (a disease) that is first measured/diagnosed by the Head and then treated/prevented by the Tail, mirroring the logical flow of medical intervention.

### Pattern 3.2: Function Hierarchy (Process/Part)

**Signal:** [Positive] — A function that is a `process_of` a larger function logically precedes it.

**Confidence:** [High] — The `process_of` relation implies that the Head is a constituent part or step of the Tail, establishing a clear logical precedence.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type.

**Verification Query:** Does the Head have a `process_of` edge to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbor list contains the entry `- process_of -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query (`organ or tissue function`, `precedes`, ?), the entity dictionary for `organ or tissue function` contains `- process_of -> \`\_\_organism function\``. — Hard Negative contrast: For the same query, the hard negative `biologic function` does not have a `process_of` link from the head; instead, the link is `isa`.

**Rationale:** If function A is a process of a larger function B, then A must occur for B to be complete. This establishes a reliable part-to-whole precedence relationship.

### Pattern 3.3: Function Hierarchy (Specific to General)

**Signal:** [Positive] — A more specific function (sub-type) precedes the more general function (super-type) it belongs to.

**Confidence:** [High] — The `isa` relationship defines a conceptual hierarchy that often maps to logical precedence, where the specific instance or sub-type is considered first.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type and direction.

**Verification Query:** Does the Tail have an `isa` edge to the Head?

**Where to Check:** The Tail's neighbor list for an `isa` edge, or the Head's neighbor list for an `isa_inv` edge.

**Accept if:** The Tail's neighbor list contains `- isa -> \`\_\_Head\`` (or equivalently, the Head's list contains `- isa_inv -> \`\_\_Tail\``).

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query (`physiologic function`, `precedes`, ?), the entity dictionary for `physiologic function` contains `- isa_inv -> \`\_\_organism function\``, which means `(organism function, isa, physiologic function)`. — Hard Negative contrast: For the same query, the hard negative `genetic function` does not have an `isa` relationship with `physiologic function` in this direction.

**Rationale:** This pattern leverages the ontological structure of the graph. A specific instance of a function (`isa` child) can be seen as preceding the general category (`isa` parent) in a logical or developmental sequence.

### Pattern 3.4: Pathology Hierarchy (Specific to General)

**Signal:** [Positive] — A specific pathological finding or process precedes the diagnosis of the more general disease or syndrome it is part of.

**Confidence:** [Medium] — While generally reliable, relations like `manifestation_of` can sometimes be concurrent rather than strictly preceding. However, it's a strong indicator.

**Verification Type:** [Semantic] — This pattern combines multiple relation types that point towards a part-whole or specific-general relationship in a pathological context.

**Verification Query:** Does the Head have an `isa`, `occurs_in`, or `manifestation_of` edge to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbor list contains `- isa -> \`\_\_Tail\`` OR `- occurs_in -> \`\_\_Tail\`` OR `- manifestation_of -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query (`neoplastic process`, `precedes`, ?), the entity dictionary for `neoplastic process` contains `- occurs_in -> \`\_\_disease or syndrome\``. — Hard Negative contrast: For the same query, the hard negative `cell or molecular dysfunction` is not linked from `neoplastic process` via `isa`, `occurs_in`, or `manifestation_of`.

**Rationale:** Similar to the function hierarchies, this pattern uses ontological and compositional relations (`isa`, `occurs_in`, `manifestation_of`) to infer precedence. A specific process or finding is a necessary precursor to identifying the larger syndrome.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided textual and structural patterns are sufficiently comprehensive and precise for this relation. The core principles of type homogeneity and logical workflows are well-captured by Patterns 2.2, 2.3, and the structural hierarchy patterns, making dedicated general knowledge patterns redundant.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a hard filter to eliminate invalid self-loops.                                      |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply as a primary filter; if entity types don't match, the candidate is very unlikely to be correct.     |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | When Head/Tail are procedures; this is a highly precise structural indicator of a medical workflow.         |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | When dealing with functions; the `process_of` relation is a strong signal for precedence.                 |
| 5    | 3.3        | [Positive] | [High]     | [Deterministic]   | When dealing with functions; the `isa` hierarchy provides a strong ontological basis for precedence.        |
| 6    | 3.4        | [Positive] | [Medium]   | [Semantic]        | When dealing with pathologies; maps compositional relations like `occurs_in` to precedence.                 |
| 7    | 2.3        | [Positive] | [High]     | [Semantic]        | As a textual confirmation for Pattern 3.1, or a fallback when structural links are missing.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (2.1):** This is a definitive negative filter based on the logic of precedence and must be applied first.
- **Rank 2 (2.2):** Type Consistency is the most powerful general heuristic. It acts as a strong filter, dramatically reducing the search space to candidates of the same semantic category as the head.
- **Rank 3-6 (Structural Patterns):** These patterns are ranked next because they rely on concrete, high-precision structural evidence within the graph (`diagnoses`/`treats`, `process_of`, `isa`, `occurs_in`). They are ordered with the most specific and reliable patterns (3.1, 3.2, 3.3) ranked higher. They provide the core evidence for ranking candidates that have already passed the Type Consistency filter.
- **Rank 7 (2.3):** The textual procedure workflow is ranked last. It is a useful and intuitive pattern but is less precise than its structural counterpart (3.1) and serves mainly as a fallback or confirmation when structural information is sparse.