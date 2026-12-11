# Relation Analysis: `precedes`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a biological process or function that occurs temporally before the Tail entity, often as part of a causal or developmental sequence.

---

## 2. Textual Patterns

### Pattern 2.1: Self-Reference is Invalid

**Signal:** [Negative] — A process cannot precede itself.

**Confidence:** [High] — This is a logical constraint based on the irreflexive nature of temporal precedence.

**Verification Type:** [Deterministic] — This is a simple string comparison of the Head and Tail entity names.

**Verification Query:** Is the Tail entity's name identical to the Head entity's name?

**Where to Look:** The full entity names of the Head and the Tail.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): "cell function" — Correct answer contrast: The name of any correct answer, like `physiologic function`, is not identical to the head's name "cell function".

**Rationale:** The `precedes` relation is irreflexive by definition. An event or process cannot happen before itself. This pattern provides a simple, high-precision filter to eliminate invalid candidates.

### Pattern 2.2: Non-Process Entity Type

**Signal:** [Negative] — The `precedes` relation connects biological processes, not external procedures or measurements.

**Confidence:** [High] — Entity names containing keywords like "procedure", "test", or "result" indicate a different semantic type that does not fit into a natural biological sequence.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the Tail entity's name.

**Verification Query:** Does the Tail entity's name contain any of the keywords: "procedure", "test", "result"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): "laboratory or test **result**" — Correct answer contrast: The names of correct answers like `organism function` do not contain these keywords.

**Rationale:** This pattern distinguishes between endogenous biological functions and exogenous activities (like medical procedures) or observations (like test results). A biological function precedes another biological function, not a lab test that measures it.

### Pattern 2.3: Pathological Process Exclusion

**Signal:** [Negative] — In the context of a normal function as the Head, a pathological function is an unlikely successor in a standard sequence.

**Confidence:** [Medium] — While a normal process can lead to a pathological one (i.e., disease etiology), the `precedes` relation in this dataset appears to connect sequences of normal physiological functions. This is a strong heuristic but may have exceptions.

**Verification Type:** [Semantic] — Identifying a "pathologic" process requires interpreting the meaning of the word in a biological context.

**Verification Query:** Does the Tail entity's name or definition indicate it is a pathological or abnormal function?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the keyword "pathologic".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): "**pathologic** function" — Correct answer contrast: Correct answers like `physiologic function` refer to normal, not pathological, processes.

**Rationale:** The query starts with `cell function`, a normal process. The correct answers are also normal processes (`physiologic function`, `genetic function`, etc.). This suggests that for this type of query, `precedes` maps a normal process to another subsequent normal process, making a `pathologic function` an incorrect tail.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — The existence of a `precedes_inv` edge from the Tail to the Head is direct evidence for the `precedes` relationship.

**Confidence:** [High] — This is the most direct structural evidence possible, as `precedes_inv` is the explicit inverse of the `precedes` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge of type `precedes_inv` exist from the Tail to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbor list contains an edge `precedes_inv -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`physiologic function`): The sample data shows `Existing relations with Head: [..., precedes_inv, ...]`, which confirms the edge `(physiologic function, precedes_inv, cell function)` exists. — Hard Negative contrast: The sample data for `biologic function` shows `Existing relations with Head: [process_of, result_of, process_of_inv, affects_inv, result_of_inv]`, which does not include `precedes_inv`.

**Rationale:** If the graph explicitly states that `(Tail, precedes_inv, Head)`, it is equivalent to stating `(Head, precedes, Tail)`. This is the strongest possible confirmation short of observing the query triple itself.

### Pattern 3.2: Shared Predecessor

**Signal:** [Positive] — If the Head and Tail are both preceded by the same third entity, they are likely related processes occurring in a similar context or sequence.

**Confidence:** [High] — This "co-preceded" pattern indicates that the Head and Tail are siblings in a developmental or functional hierarchy, making a direct `precedes` link between them plausible.

**Verification Type:** [Deterministic] — This pattern involves checking for a specific two-path structure in the graph.

**Verification Query:** Does there exist any entity `X` that has an outgoing `precedes` edge to both the Head and the Tail?

**Where to Check:** The neighbor lists of all entities that have an outgoing `precedes` edge to the Head.

**Accept if:** An entity `X` is found such that `(X, precedes, Head)` and `(X, precedes, Tail)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): The entity `genetic function` acts as a shared predecessor. The dictionary entry for `genetic function` shows: `- precedes -> cell function` (the Head) and `- precedes -> organ or tissue function` (the Tail). — Hard Negative contrast: For the hard negative `pathologic function`, no entity `X` can be found in the dictionary that has `precedes` edges to both `cell function` and `pathologic function`.

**Rationale:** This pattern captures a common hierarchical relationship. Processes that share a common origin or prerequisite are often sequential. For example, a genetic function can precede both a molecular function and a cellular function, and the cellular function may in turn precede the molecular one (e.g., via feedback).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Different Level of Biological Organization

**Signal:** [Positive] — The `precedes` relation often connects processes at different scales of biological organization (e.g., genetic, molecular, cellular, tissue, organism).

**Confidence:** [Medium] — This is a strong organizing principle in biology, but the KG's representation may not always strictly adhere to it. It serves as a powerful semantic check when structural signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, do the Head and Tail entities represent functions at different levels of the biological organization hierarchy (genetic, molecular, cellular, tissue, organismal)?

**Where to Apply:** The entity names of the Head and Tail.

**Accept if:** The Head and Tail can be classified into different levels of biological organization.

**Concrete Example:**
- For `[Positive]`: Principle: "Biological processes are organized hierarchically from the genetic level up to the organism level, and `precedes` often links steps across these levels." — Correct answer type: The head `cell function` is at the cellular level. A correct tail like `organ or tissue function` is at the tissue level. These are different levels. — Hard Negative contrast: The hard negative `cell function` is at the same cellular level as the head, violating the principle of connecting different levels.

**Rationale:** This pattern captures the fundamental biological principle of hierarchical organization. A process at one level (e.g., cellular) enables or leads to a process at another level (e.g., tissue). This provides a robust semantic filter that explains why `(cell function, precedes, cell function)` is invalid and why candidates like `organism function` are valid.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate invalid reflexive candidates.              |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply early to filter out candidates of the wrong semantic type.           |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | After initial filtering, check for this direct, high-precision evidence.   |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Use as a primary structural reasoning pattern if Pattern 3.1 does not fire. |
| 5    | 2.3        | [Negative] | [Medium]   | [Semantic]        | Use to discriminate between different types of biological functions.       |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general semantic check or when structural signals are sparse.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.1 Self-Reference):** This is the most precise negative filter, based on a logical absolute (irreflexivity). It should always be checked first.
- **Rank 2 (2.2 Non-Process Entity):** This is another high-precision negative filter based on a clear semantic type mismatch identified by keywords. It's effective for pruning irrelevant candidates.
- **Rank 3 (3.1 Inverse Relation):** This is the most precise positive pattern, as it relies on a direct, explicit edge in the graph. If this pattern fires, the candidate is very likely correct.
- **Rank 4 (3.2 Shared Predecessor):** This is a highly reliable positive structural pattern that captures a key reasoning schema for this relation. It is ranked below the direct inverse check but is more powerful than semantic checks.
- **Rank 5 (2.3 Pathological Process Exclusion):** This is a useful semantic filter but is ranked lower because its applicability might depend on the context of the head entity (normal vs. abnormal).
- **Rank 6 (4.1 Different Biological Level):** This general knowledge pattern is ranked last. It provides excellent explanatory power and a fallback for generalization, but it is less precise than direct structural evidence and requires more interpretation.