# Relation Analysis: `method_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a specific method, technique, or procedure used to carry out or as part of the Head, which is a broader process, activity, or domain.

---

## 2. Textual Patterns

### Pattern 2.1: Functional Mismatch in Name

**Signal:** [Negative] — This pattern identifies candidates whose names indicate a function that is explicitly different from the Head's function, making them unsuitable.

**Confidence:** [High] — In technical domains like medicine, terms like "diagnostic" and "therapeutic" have precise, distinct meanings. A mismatch is a strong disqualifier.

**Verification Type:** [Semantic] — This requires interpreting the meaning of functional keywords like "diagnostic" and "therapeutic" rather than just matching strings.

**Verification Query:** Does the Tail's name contain a functional keyword (e.g., "diagnostic") that conflicts with the Head's functional description (e.g., "therapeutic")?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The Tail's name contains the word "diagnostic" while the Head's name contains "therapeutic" or "preventive".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic procedure" — Correct answer contrast: Correct answers like `laboratory procedure` or `machine activity` do not contain the conflicting term "diagnostic" in their names.

**Rationale:** The relation `(Tail, method_of, Head)` implies the Tail is a way of achieving the Head. If the Head is a therapeutic procedure, a method that is explicitly for diagnosis serves a different, non-therapeutic goal. This functional conflict makes the relationship invalid.

---

## 3. Structural Patterns

### Pattern 3.1: Hypernymy Conflict

**Signal:** [Negative] — This pattern disqualifies candidates that are broader categories (hypernyms) of the Head, as a general category cannot be a specific method for one of its members.

**Confidence:** [High] — This is a strong ontological constraint. A method must be at the same level of abstraction or more specific than the process it is a method for, never more general.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific, observable `isa_inv` edge in the graph.

**Verification Query:** Does the Tail have an `isa_inv` edge to an entity that is a known conceptual sibling of the Head?

**Where to Check:** The Tail's outgoing `isa_inv` edges.

**Accept if:** The Tail has an `isa_inv` edge pointing to an entity that is a sibling of the Head (e.g., `diagnostic procedure` is a sibling of the Head `therapeutic or preventive procedure`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`health care activity`): "- isa_inv -> `diagnostic procedure`" — Correct answer contrast: Correct answers like `laboratory procedure` and `molecular biology research technique` are not hypernyms of the Head or its siblings; they are specific techniques, not broad categories.

**Rationale:** The edge `(health care activity, isa_inv, diagnostic procedure)` means `(diagnostic procedure, isa, health care activity)`. Since `diagnostic procedure` and the Head `therapeutic or preventive procedure` are sibling concepts (both types of medical procedures), this implies the candidate `health care activity` is a hypernym of the Head. A category (health care activity) cannot be a method of one of its instances (therapeutic procedure).

### Pattern 3.2: Sibling Method Transfer

**Signal:** [Positive] — This pattern suggests that if a technique is a method for a closely related task (a sibling concept), it's also likely to be a method for the Head's task.

**Confidence:** [Medium] — This pattern identifies plausible candidates by association but does not guarantee correctness and does not cover all cases. Its reliability depends on correctly identifying a "sibling" concept.

**Verification Type:** [Semantic] — Identifying a "sibling" concept requires understanding the domain, as a direct "is_sibling_of" edge rarely exists.

**Verification Query:** Does the Tail have a `method_of` edge pointing to an entity that is a conceptual sibling of the Head?

**Where to Check:** The Tail's outgoing `method_of` edges.

**Accept if:** An edge `(Tail, method_of, X)` exists, where `X` is a conceptual sibling of the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): "- method_of -> `diagnostic procedure`" — Hard Negative contrast: The hard negative `research activity` has the edge `- method_of -> \`biomedical occupation or discipline\``, but `biomedical occupation or discipline` is a very broad domain, not a sibling procedure to the Head `therapeutic or preventive procedure`.

**Rationale:** In many domains, similar high-level tasks share common methods. The Head is `therapeutic or preventive procedure`, and a close sibling is `diagnostic procedure`. A technique that is a `method_of` diagnosis is often also used in therapy (e.g., for monitoring). This structural association is a good indicator of a valid candidate.

---

## 4. General Knowledge Patterns

N/A

The primary reasoning principles for this relation—functional compatibility and hierarchical specificity—are effectively captured by the textual and structural patterns above. General knowledge would be redundant as it would simply restate the logic behind Pattern 2.1 (functional mismatch) and Pattern 3.1 (hypernymy).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to filter out candidates that are too general (hypernyms). |
| 2    | 2.1        | Negative | High       | Semantic          | Apply to filter candidates with clear functional conflicts in their names.     |
| 3    | 3.2        | Positive | Medium     | Semantic          | Apply as a positive signal for candidates that are methods of sibling tasks.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 (Hypernymy Conflict)** is ranked first because it represents a fundamental ontological violation. A category cannot be a method for one of its members. This is a highly precise, structural disqualifier.
- **Pattern 2.1 (Functional Mismatch in Name)** is ranked second. It is also a high-precision negative filter based on domain-specific terminology. It is ranked slightly below the structural hypernymy check because it relies on semantic interpretation of names, which can be slightly less rigid than a direct structural link.
- **Pattern 3.2 (Sibling Method Transfer)** is ranked last because it is a positive, associative pattern. It provides good evidence when it fires but is less definitive than the negative filters and has incomplete coverage. It is best used to find promising candidates among those not already eliminated by the higher-ranked patterns.