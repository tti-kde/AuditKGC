# Relation Analysis: `occurs_in`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a process or function, takes place within the context of the Tail entity, which can be a location, a larger system, or a temporal concept.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Function or Process

**Signal:** [Negative] — This indicates the Tail is a peer process to the Head, not a container or context for it, making the `occurs_in` relationship unlikely.

**Confidence:** [High] — In the provided sample, all hard negatives are correctly identified by this rule, and the correct answer is not, suggesting a strong type constraint.

**Verification Type:** [Deterministic] — This is a simple keyword check against the entity's name.

**Verification Query:** Does the Tail's name contain the substring "function" or "process"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the literal string "function" or "process".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): The name "cell function" contains the disqualifying keyword "function". — Correct answer contrast: The name of the correct answer, `temporal concept`, does not contain "function" or "process".

**Rationale:** The `occurs_in` relation typically connects a process to a context (location, time, organism). If the Tail is also a process or function, it's more likely to be related by other relationships like `precedes`, `co-occurs_with`, or `process_of`, rather than `occurs_in`.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Functional Relationship

**Signal:** [Negative] — The presence of other functional or causal relationships suggests the Head and Tail are peer entities in a process graph, not a process within a context.

**Confidence:** [High] — All hard negatives in the sample exhibit this property, while the correct answer does not. This indicates a strong exclusionary signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicitly named edge types between the Head and the Tail.

**Verification Query:** Is there an existing edge between the Head and the Tail with a relation type from the set {`affects`, `affects_inv`, `process_of`, `process_of_inv`, `result_of`, `result_of_inv`, `precedes`, `precedes_inv`, `co-occurs_with`, `co-occurs_with_inv`}?

**Where to Check:** The list of existing relations between the Head and a candidate Tail.

**Accept if:** An existing relation between the Head and Tail is one of the specified functional/causal types.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): The sample data lists existing relations with the Head `molecular function` including `precedes` and `result_of`. — Correct answer contrast: The correct answer `temporal concept` has no listed pre-existing relations with the Head.

**Rationale:** Entities linked by causal, procedural, or temporal succession relationships (like `affects`, `process_of`, `precedes`) are typically distinct steps or components in a larger workflow. The `occurs_in` relation describes a different axis: a process happening inside a container or context. The presence of the former type of link makes the latter less plausible.

### Pattern 3.2: Tail is a Context Hub

**Signal:** [Positive] — This suggests the Tail serves as a common context for many different processes, making it a plausible candidate for the `occurs_in` relation.

**Confidence:** [High] — The correct answer is a hub for `occurs_in` relations from many different functions, while the hard negatives are not, providing a strong positive signal.

**Verification Type:** [Semantic] — It requires checking the neighbors of the Tail and interpreting whether they are "function" or "process" type entities.

**Verification Query:** Does the Tail have multiple incoming `occurs_in_inv` edges from various function- or process-type entities?

**Where to Check:** The neighbor list of the candidate Tail entity.

**Accept if:** The Tail has multiple neighbors connected by the `occurs_in_inv` relation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`temporal concept`): `- occurs_in_inv -> cell function`, `- occurs_in_inv -> genetic function`, `- occurs_in_inv -> mental process` — Hard Negative contrast: The hard negative `cell function` has no `occurs_in_inv` edges in its neighbor list.

**Rationale:** If a candidate entity is already known to be a context where many other functions occur, it is highly probable that it can also serve as the context for the Head entity, especially if the Head is of a similar type (e.g., another function).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Process-in-Context Ontology

**Signal:** [Positive] — This pattern enforces the core ontological meaning of the `occurs_in` relation.

**Confidence:** [Medium] — While this is the fundamental principle, correctly classifying entities as "process" vs. "context" can be ambiguous without clear textual or structural signals. It's a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general scientific understanding, is the Head a type of process/function and is the Tail a type of context (e.g., a location, organism, or temporal frame) that can contain that process?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be classified as a dynamic process or function, and the Tail can be classified as a static or containing context (spatial, temporal, or systemic).

**Concrete Example:**
- For `[Positive]`: Principle: "A biological or chemical function is a process that unfolds within a specific context, such as time or a location." — Correct answer type: A `molecular function` (Head) is a process, and a `temporal concept` (Tail) is a valid context (time) for that process. — Hard Negative contrast: A `cell function` is another process, not a context for a `molecular function`. A molecular function is more accurately a sub-process of, or a contributor to, a cell function.

**Rationale:** This pattern captures the fundamental semantics of the relation. A process happens *in* a context. It does not happen *in* a parallel process. This reasoning helps distinguish correct "container" candidates from incorrect "peer process" candidates, especially when more deterministic signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | High       | Deterministic     | Always apply first; a strong signal for disqualifying peer-process candidates. |
| 2    | 2.1        | [Negative] | High       | Deterministic     | Apply as a second high-precision filter based on naming conventions.       |
| 3    | 3.2        | [Positive] | High       | Semantic          | Apply to remaining candidates to find the most likely contextual hub.      |
| 4    | 4.1        | [Positive] | Medium     | Semantic          | Use as a fallback or confirmation when other signals are weak or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because checking for existing functional graph edges is a highly precise, deterministic method to exclude candidates that are peers in a process, not contexts.
- **Pattern 2.1** is ranked second. It is also a high-precision negative filter but relies on naming conventions, which might be slightly less reliable than curated graph structure, hence it is ranked just below the structural pattern.
- **Pattern 3.2** is the highest-ranked positive pattern. After negative filters have removed unlikely candidates, this structural pattern provides strong evidence for a candidate that acts as a known "context hub".
- **Pattern 4.1** is ranked last. It formalizes the core domain knowledge but is less precise to implement than the observable textual and structural signals. It is best used to resolve ambiguity or confirm the choices made by higher-ranked patterns.