# Relation Analysis: `method_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a method, technique, or activity used within the context of the Tail entity, which is typically a broader field, discipline, or higher-level procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Field or High-Level Process

**Signal:** [Positive] — This pattern identifies candidates that belong to the expected semantic type for a "context" or "field" where methods are applied.

**Confidence:** [Medium] — This pattern has good coverage across the samples, but it can occasionally fire on hard negatives if the distinction is more nuanced (e.g., choosing between `biomedical occupation or discipline` and `occupation or discipline`).

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity name.

**Verification Query:** Does the Tail's name contain the substring "occupation", "discipline", or "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): The name contains "occupation" and "discipline". — Hard Negative contrast: The name of `physiologic function` (from Sample 1) does not contain any of these keywords.

**Rationale:** The `method_of` relation connects a specific method (Head) to a broader context (Tail). The names of these contextual entities frequently include type identifiers like "occupation," "discipline," or "procedure," indicating they are a field of practice or a complex process.

### Pattern 2.2: Tail is a Concrete Entity or Function

**Signal:** [Negative] — This pattern identifies and excludes candidates that are objects of study or biological processes, rather than fields or contexts where methods are applied.

**Confidence:** [High] — This is a reliable filter that correctly disqualifies entire categories of semantically inappropriate candidates that appear as hard negatives.

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity name.

**Verification Query:** Does the Tail's name contain any of the following substrings: "function", "tissue", "substance", "concept", "model of disease", or "dysfunction"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physiologic function`): The name contains the disqualifying keyword "function". — Correct answer contrast: The name of `biomedical occupation or discipline` (from Sample 1) does not contain any of these keywords.

**Rationale:** The Tail of a `method_of` relation should be a context for action, like a discipline or a complex procedure. Entities representing biological functions, physical objects, or abstract concepts are typically things that are *acted upon* by methods, not the context itself. Their presence in the Tail position is a strong negative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Negative] — The existence of the inverse relation `(Tail, method_of, Head)` implies a hierarchical or procedural ordering that contradicts the query `(Head, method_of, Tail)`.

**Confidence:** [High] — This indicates a direct semantic contradiction. If a candidate is a method used for the Head, it is highly unlikely that the Head is also a method for the candidate.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the graph contain an edge `(Tail, method_of, Head)`? (This can be checked by looking for a `method_of_inv -> Tail` edge from the Head).

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `method_of_inv -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): In Sample 1, for the Head `diagnostic procedure`, the entity dictionary shows the edge `- method_of_inv -> \`laboratory procedure\``. This confirms the inverse relation `(laboratory procedure, method_of, diagnostic procedure)` exists. — Correct answer contrast: For the correct answer `biomedical occupation or discipline`, no such `method_of_inv` edge exists from `diagnostic procedure`.

**Rationale:** The `method_of` relation implies a directed, often hierarchical relationship (a specific method is part of a broader process/field). A circular relationship `A -> B` and `B -> A` is semantically inconsistent. Finding the inverse edge is strong evidence against the candidate.

### Pattern 3.2: Head is an "Issue In" the Tail

**Signal:** [Positive] — The `issue_in` relation often connects activities to the disciplines that study or practice them, making it a strong structural proxy for the `method_of` relation.

**Confidence:** [High] — When this edge exists, it provides very reliable evidence. Its main limitation is that it does not cover all cases (low coverage).

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the graph contain an edge `(Head, issue_in, Tail)`?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `issue_in -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biomedical occupation or discipline`): In Sample 2, the Head `educational activity` has the edge `- issue_in -> \`biomedical occupation or discipline\`` in its neighbor list. — Hard Negative contrast: The hard negative `therapeutic or preventive procedure` does not appear as a neighbor of `educational activity` via the `issue_in` relation.

**Rationale:** If an activity (Head) is considered an "issue in" a discipline (Tail), it means the activity is a relevant topic or component of that discipline. This conceptual overlap is very similar to the meaning of `method_of`, where the activity is a method used within that discipline.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specific-to-General Hierarchy

**Signal:** [Positive] — This pattern enforces the core semantic meaning of the relation, where a specific action is a component of a broader context.

**Confidence:** [Medium] — This reasoning is fundamental to understanding the relation but requires interpretation. It is most useful for resolving ambiguity when textual or structural signals are weak or conflicting, especially for determining the correct directionality.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a more specific activity that serves as a component or instrument for the broader domain or process represented by the Tail?

**Where to Apply:** The conceptual scopes of the Head and Tail entities, as understood from their names and definitions.

**Accept if:** The Head represents a more specific concept that can be reasonably considered a component or instrument of the broader concept represented by the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "A laboratory procedure is a specific set of actions performed as part of a larger diagnostic procedure." — Correct answer type: The triple `(laboratory procedure, method_of, diagnostic procedure)` (Sample 5) correctly models that a specific method is used for a broader goal. — Hard Negative contrast: The inverse, `(diagnostic procedure, method_of, laboratory procedure)` (a hard negative in Sample 1), is semantically incorrect. A diagnosis is the outcome or goal, not a method used to perform a lab test. This principle helps reject candidates that invert the hierarchy.

**Rationale:** This pattern captures the essential hierarchical nature of the `method_of` relation. Methods (Heads) are instrumentally related to goals, processes, or fields of study (Tails). This principle helps differentiate between correct candidates and hard negatives that are related but invert this specific-to-general hierarchy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a structural contradiction is a strong disqualifier.   |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply; reliably filters semantically inappropriate candidate types. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a high-precision positive signal when the `issue_in` edge exists. |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Apply as a broad heuristic to find likely candidate types.                 |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use for tie-breaking or when other signals are absent/ambiguous.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is ranked first because it identifies a direct structural contradiction. It is the highest-precision negative signal.
- **Rank 2 (Pattern 2.2):** This negative filter is ranked second. It uses a reliable textual heuristic to eliminate entire classes of semantically invalid candidates with high precision.
- **Rank 3 (Pattern 3.2):** This is the highest-ranked positive pattern because it relies on a specific, observed structural correlation (`issue_in`) that is a very strong indicator when present.
- **Rank 4 (Pattern 2.1):** This positive textual pattern is a good general heuristic with broad coverage but is less precise than the patterns above it, as it can sometimes match hard negatives. It's good for identifying potential candidates but needs confirmation.
- **Rank 5 (Pattern 4.1):** The general knowledge pattern is ranked last. It formalizes the core semantics of the relation and is crucial for resolving ambiguity, especially in cases of sparse structural/textual evidence or to confirm the specific-to-general hierarchy, but it is less precise and automated than the deterministic patterns.