# Relation Analysis: `method_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a method, technique, or procedure that is used as part of, or to accomplish, the Head entity. This is the inverse of the `method_of` relation, meaning `(Tail, method_of, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Disqualifying Tail Type (Process/Function/Behavior)

**Signal:** [Negative] — This pattern identifies candidates that are phenomena, states, or general behaviors, which are typically studied *by* methods, rather than being methods themselves.

**Confidence:** [High] — This pattern reliably identifies hard negatives like `neoplastic process`, `pathologic function`, and `behavior`, which are semantically incompatible with the role of a "method".

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity name.

**Verification Query:** Does the Tail's name contain the substring "process" or "function", or is it the exact string "behavior"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains "process" or "function", or is the exact string "behavior".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): The name contains "process". — Correct answer contrast: `laboratory procedure` does not contain "process" or "function" and is not "behavior".

**Rationale:** Entities representing biological processes, states of function, or general behaviors are typically outcomes or phenomena to be studied, not methods or procedures used within a discipline. Their semantic type is incompatible with the `method_of` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `method_of` Link

**Signal:** [Positive] — The existence of the base relation `(Tail, method_of, Head)` is the definitional ground truth for the inverse relation `(Head, method_of_inv, Tail)`.

**Confidence:** [High] — This is the most direct and reliable evidence possible for the relation. If this edge exists, the candidate is correct by definition.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `method_of` edge pointing to the Head?

**Where to Check:** The Tail entity's list of outgoing neighbors.

**Accept if:** The Tail's neighbor list contains an entry `method_of -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): In the context of query `(diagnostic procedure, method_of_inv, ?)`, the entity dictionary for `laboratory procedure` contains `- method_of -> \`\_\_diagnostic procedure\``. — Hard Negative contrast: For the same query, the dictionary for `research activity` shows `- method_of -> \`\_\_occupation or discipline\``, not `diagnostic procedure`.

**Rationale:** The `method_of_inv` relation is the strict inverse of `method_of`. The presence of the `(Tail, method_of, Head)` edge directly confirms the queried relationship.

### Pattern 3.2: Inherited `method_of` Link via `isa`

**Signal:** [Positive] — This pattern identifies cases where the Tail is a method for a super-category of the Head, implying it is also a method for the more specific Head entity.

**Confidence:** [Medium] — This pattern provides good coverage, especially when direct links are absent due to abstraction in the KG. However, it can sometimes fire on hard negatives, making it less precise than a direct link.

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path (`Tail -> method_of -> Z <- isa <- Head`).

**Verification Query:** Does the Tail have an outgoing `method_of` edge to an entity `Z`, for which the Head has an outgoing `isa` edge to that same entity `Z`?

**Where to Check:** The outgoing neighbors of both the Tail and the Head.

**Accept if:** There exists an entity `Z` such that the Tail's neighbors include `method_of -> Z` and the Head's neighbors include `isa -> Z`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research activity`): In the context of query `(biomedical occupation or discipline, method_of_inv, ?)`, `research activity` has `- method_of -> \`\_\_occupation or discipline\`` and the Head `biomedical occupation or discipline` has `- isa -> \`\_\_occupation or discipline\``. — Hard Negative contrast: For the same query, `neoplastic process` has no outgoing `method_of` edges, so the condition cannot be met.

**Rationale:** This pattern captures property inheritance common in ontologies. If a procedure is a method for a general discipline (e.g., `occupation or discipline`), it is often a valid method for a specific sub-discipline (e.g., `biomedical occupation or discipline`).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Scope and Granularity Mismatch

**Signal:** [Negative] — This pattern disfavors candidates that are semantically broader than the Head, as a "method" is typically a component of or tool for a larger concept, not the other way around.

**Confidence:** [Medium] — This reasoning helps resolve ambiguities when structural signals are weak, but it relies on semantic interpretation of scope, which can be subjective.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail entity represent a field, discipline, or category that is significantly broader than or encompasses the Head entity?

**Where to Apply:** The entity names and definitions, interpreting their relative scope.

**Accept if:** The Tail represents a concept that is at a much higher level of abstraction than the Head (e.g., Tail is a broad field, Head is a specific procedure within it).

**Concrete Example:**
- For `[Negative]`: Principle: "A method is a tool for a task, not the entire field in which the task resides." — Hard Negative type: For the query `(occupation or discipline, method_of_inv, ?)`, the candidate `health care activity` is a vast field, not a specific method *for* a generic discipline. Its scope is too broad. — Correct answer contrast: For the same query, `laboratory procedure` is a specific set of actions that serves as a method within many disciplines; its scope is appropriately narrower than the Head.

**Rationale:** The `method_of` relation implies a "part-of" or "tool-for" relationship. A candidate whose semantic scope contains the Head violates this logic. This pattern helps prune candidates that are textually plausible but have the wrong granularity, a distinction often missed by structural patterns alone.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A positive hit is strong evidence for a correct answer.    |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply early to prune semantically incompatible candidates.                   |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply when Pattern 3.1 does not fire, as a fallback for inherited properties. |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply as a final check to resolve ambiguities, especially for broad candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it checks for the definitional ground truth of the relation and is the highest-precision signal.
- **Pattern 2.1** is ranked second because it is a high-confidence, deterministic negative filter that can efficiently prune a class of incorrect candidates based on their semantic type, which is encoded in their name.
- **Pattern 3.2** is ranked third as it is a reliable structural heuristic for cases of property inheritance. It is less precise than a direct link (3.1) but more reliable than general knowledge reasoning.
- **Pattern 4.1** is ranked last because it relies on semantic interpretation of scope, which is less certain than observable graph structure. It serves as a valuable fallback to handle subtle mismatches in granularity that other patterns miss.