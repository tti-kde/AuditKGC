# Relation Analysis: `carries_out`

## 1. Basic Properties

**Core Meaning:** The Head entity (typically a biological entity, organization, or group) performs, is responsible for, or is the agent of the Tail entity (an activity, function, or procedure).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity or Procedure

**Signal:** [Positive] — The relation `carries_out` implies the object is an action, which is often named with keywords like "activity" or "procedure".

**Confidence:** [Medium] — This is a strong heuristic for the organizational context of this relation, but it doesn't cover the biological context (e.g., "molecular function") and some "activity" entities can be hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of specific substrings in the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "activity" or "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the literal string "activity" or "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): The name "health care activity" contains "activity". — Hard Negative contrast: The name `geographic area` does not contain "activity" or "procedure".

**Rationale:** In this knowledge graph, entities representing actions are frequently and consistently named using the suffixes "activity" or "procedure". This naming convention provides a reliable, though not exhaustive, signal for identifying valid Tail candidates for organizational Head entities.

### Pattern 2.2: Tail is a Static Concept

**Signal:** [Negative] — The verb `carries_out` requires an action as its object; it is nonsensical to "carry out" a static entity like a place, a group of people, or a concept.

**Confidence:** [High] — This is a strong semantic and type constraint. If an entity is not a process or action, it cannot be "carried out".

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its fundamental type (action vs. static concept).

**Verification Query:** Does the Tail entity's name or description identify it as a physical place, a group of people/organisms, or an abstract concept that is not a process?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail's name or description indicates it is a geographical area, a population/group, or a similar static entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`geographic area`): The name is "geographic area" and the description is "This article contains lists of geographic bodies by area." — Correct answer contrast: `health care activity` is described as "the maintenance or improvement of health", which is a process.

**Rationale:** This pattern acts as a robust filter to eliminate candidates that are categorically incompatible with the `carries_out` relation. The verb's semantics impose a strong constraint that the Tail must be a process, function, or action.

---

## 3. Structural Patterns

### Pattern 3.1: Head is `location_of` Tail

**Signal:** [Positive] — If an organization is the location of an activity, it is highly likely that the organization is also the one carrying out that activity.

**Confidence:** [High] — This structural correlation is extremely strong across multiple sample cases involving organizational Head entities, correctly identifying a large number of true positives while firing on very few hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, location_of, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges as listed in the Entity Dictionary.

**Accept if:** An edge of type `location_of` exists from the Head to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): The `health care related organization` entry shows `- location_of -> \`laboratory procedure\``. — Hard Negative contrast: The `health care related organization` entry has no `location_of` edge to `geographic area`.

**Rationale:** In this domain, the `location_of` and `carries_out` relations are tightly coupled for organizational entities. An organization providing the physical space for an activity is almost always the agent responsible for that activity.

### Pattern 3.2: Shared Hypernym via `carries_out_inv`

**Signal:** [Positive] — This pattern verifies that the Head entity is of a type that is known to perform the Tail activity.

**Confidence:** [Medium] — This is a good indicator of type compatibility, but it is less direct than Pattern 3.1. It correctly identifies many valid pairs but is not as comprehensive.

**Verification Type:** [Semantic] — This pattern requires a two-hop path traversal and inference based on the `isa` hierarchy.

**Verification Query:** Does the Tail have a `carries_out_inv` edge to an entity `X`, for which the Head has an `isa` (is a) edge to the same entity `X`?

**Where to Check:** The Tail's incoming edges for `carries_out_inv` and the Head's outgoing edges for `isa`.

**Accept if:** A common entity `X` is found such that `(Head, isa, X)` and `(Tail, carries_out_inv, X)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): The `health care activity` dictionary shows `- carries_out_inv -> \`organization\``, and the `health care related organization` dictionary shows `- isa -> \`organization\``. The shared hypernym is `organization`. — Hard Negative contrast: `geographic area` has no incoming `carries_out_inv` edges, so no such path can be formed.

**Rationale:** This pattern enforces a logical type constraint. If an activity is known to be carried out by a general class of agents (e.g., `organization`), then a candidate Head for that activity should be a member of that class.

### Pattern 3.3: Tail is an Activity/Event Type

**Signal:** [Positive] — The object of `carries_out` must be an action, which in this ontology is modeled as a subtype of `activity` or `event`.

**Confidence:** [Medium] — This is a good general type filter that works well for organizational heads, but it is not discriminative in the biological context (Sample 1), where all candidates are subtypes of `event`.

**Verification Type:** [Semantic] — This requires traversing the `isa` (is a) hierarchy from the Tail entity.

**Verification Query:** Does the Tail entity have an `isa` or `isa_inv` path leading to `activity`, `occupational activity`, or `event`?

**Where to Check:** The `isa` and `isa_inv` edges of the Tail and its ancestors.

**Accept if:** The Tail is a subtype of `activity`, `occupational activity`, or `event`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`educational activity`): The dictionary for `educational activity` shows `- isa -> \`occupational activity\``. — Hard Negative contrast: The dictionary for `geographic area` shows `- isa -> \`spatial concept\``, which is outside the activity/event hierarchy.

**Rationale:** This pattern leverages the graph's ontological structure to enforce a type constraint on the Tail. It formalizes the intuition that only actions can be "carried out", and in this KG, actions are modeled under the `event` and `activity` superclasses.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biological Scale Consistency

**Signal:** [Positive] — In a biological context, an entity directly carries out functions at its own scale of organization.

**Confidence:** [High] — This is a fundamental principle in biology and is the primary discriminating factor in Sample 1, where all candidates are structurally and textually similar functions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is a biological entity at a specific scale (e.g., gene, molecule), is the Tail a function that also operates at that same scale (e.g., molecular, genetic)?

**Where to Apply:** Head and Tail entity names, when the Head is a biological entity like `gene or genome`.

**Accept if:** The biological scale implied by the Head's name (e.g., "gene" implies molecular) matches the scale implied by the Tail's name (e.g., "molecular function").

**Concrete Example:**
- For `[Positive]`: Principle: "Biological entities perform functions at their corresponding level of organization." — Correct answer type: For a `gene or genome` (molecular level), a correct Tail is `molecular function` or `genetic function` (molecular level). — Hard Negative contrast: `organism function` and `physiologic function` are processes at a much higher, systemic level and are therefore not functions *directly* carried out by a single gene.

**Rationale:** This pattern is essential for cases where simple textual or structural signals fail. In Sample 1, all candidates are "functions" and are structurally similar. Only domain knowledge about biological scales can distinguish the direct functions of a gene from its indirect, downstream effects.

### Pattern 4.2: Activity vs. Method Distinction

**Signal:** [Negative] — An agent "carries out" an activity, but "uses" a technique. This pattern distinguishes the action from the means of action.

**Confidence:** [Medium] — This is a subtle but important semantic distinction. It is useful for filtering out overly specific candidates when a broader activity is more appropriate.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity's name or description identify it as a "technique" or a specific "method" for performing a larger task?

**Where to Apply:** The Tail entity's name and description.

**Accept if:** The Tail's name contains "technique" or it is described as a method or tool.

**Concrete Example:**
- For `[Negative]`: Principle: "One 'carries out' an activity or process, but 'uses' a technique or method." — Hard Negative type: `molecular biology research technique` is explicitly a "technique". It is a method used *during* research, not the research activity itself. — Correct answer contrast: `research activity` is the broader process that is "carried out".

**Rationale:** The `carries_out` relation implies agency over a whole process. A "technique" is a component of or a way to perform a process, not the process itself. This pattern helps prune candidates that are at the wrong level of abstraction, even if they are semantically related.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                          |
| ---- | ---------- | ---------- | ---------- | ----------------- | ------------------------------------------------------ |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | Always; a strong filter for invalid Tail types.        |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | When Head is a biological entity (e.g., `gene`).       |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head is an organization/group.                    |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | When Head is an organization/group.                    |
| 5    | 4.2        | [Negative] | [Medium]   | [Semantic]        | To filter out "method" or "technique" candidates.      |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | General type check for Tails.                          |
| 7    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | When structural signals are absent; keyword-based.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P2.2):** A high-confidence negative filter based on fundamental type constraints is the most efficient way to prune the search space.
- **Rank 2 (P4.1):** This GK pattern is ranked high because it is the *only* reliable signal for the biological context (Sample 1), where it has extremely high precision. It should be applied first in that context.
- **Rank 3 (P3.1):** This is the most precise and reliable positive structural signal for the organizational context. An explicit `location_of` edge is very strong evidence.
- **Rank 4 (P3.2):** This structural pattern is also highly reliable for checking type compatibility in the organizational context, serving as a slightly broader but still strong signal.
- **Rank 5 (P4.2):** This negative GK pattern addresses a specific type of ambiguity (activity vs. technique) and is useful for refining the candidate list after the main positive signals have been applied.
- **Rank 6 (P3.3):** This structural type check is more general and has lower precision than the higher-ranked patterns (especially in the biological case), so it serves as a good fallback or confirmation.
- **Rank 7 (P2.1):** The textual keyword pattern is the least robust, as it can be brittle. It is ranked last as a final check when more structured evidence is unavailable.