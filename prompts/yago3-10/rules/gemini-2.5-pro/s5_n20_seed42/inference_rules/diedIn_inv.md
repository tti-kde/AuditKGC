# Relation Analysis: `diedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a geographical location where the Tail, a person, died.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Candidate has `diedIn` Edge

**Signal:** [Positive] — The presence of any `diedIn` edge on a candidate entity strongly suggests it is a person whose death information is recorded, making it a plausible candidate for this relation.

**Confidence:** [High] — In all sample cases, every correct answer has a `diedIn` edge, while most hard negatives do not. This is a highly reliable positive indicator.

**Verification Type:** [Deterministic] — This is a binary check for the existence of a specific relation type in the candidate's neighborhood, which requires no semantic interpretation.

**Verification Query:** Does the Tail entity have an outgoing `diedIn` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the type `diedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Maureen Stapleton`): `diedIn(1)` is listed in her graph properties. — Hard Negative contrast: The entry for `Mr. Lif` does not list any `diedIn` edges.

**Rationale:** The `diedIn_inv` relation requires the Tail to be a person who has died. The presence of a `diedIn` edge on the Tail entity confirms this fundamental prerequisite. While the edge might not point to the specific Head entity of the query (as that is the fact being predicted), its mere existence is a powerful signal that the entity is of the correct type and has the relevant life-event information recorded in the graph.

### Pattern 3.2: Existing `wasBornIn` Relationship

**Signal:** [Negative] — The candidate having been born in the location makes it a less likely answer for having died there, as these are often different places. This pattern is common among hard negatives.

**Confidence:** [Medium] — This pattern correctly identifies many hard negatives across the samples. However, it is not High confidence because a person can be born and die in the same place (e.g., correct answer `Bigode` for `Belo Horizonte`).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge between the Head and the Tail.

**Verification Query:** Does an edge `(Head, wasBornIn_inv, Tail)` exist in the graph?

**Where to Check:** The existing relations between the Head and Tail entities as listed in the sample case data.

**Accept if:** An edge of type `wasBornIn_inv` exists from the Head to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Theodore Wharton` for query `Milwaukee`): The sample data shows `Existing relations with Head: [wasBornIn_inv]`. — Correct answer contrast: The correct answer `Monte Blue` has no such existing relation with `Milwaukee`.

**Rationale:** In knowledge graphs, `wasBornIn` and `diedIn` are distinct life events. While not mutually exclusive for a single location, they are different facts. Models often propose entities with any strong connection to a location as candidates. This negative pattern helps to prune candidates that are related to the Head location via the `wasBornIn` relation, which is a common source of confusion.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Person-Location Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint of the relation: a person dies in a location.

**Confidence:** [Low] — This is a necessary condition but has low discriminative power, as both correct answers and the provided hard negatives are typically people. It serves as a basic sanity check rather than a primary signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity's description, is the Head a geographical location and is the Tail a person?

**Where to Apply:** The entity names and descriptions for both the Head and the Tail.

**Accept if:** The Head entity can be classified as a geographical place (city, town, etc.) and the Tail entity can be classified as a person.

**Concrete Example:**
- For `[Positive]`: Principle: "The `diedIn` relation connects a person to a location." — Correct answer type: `Maureen Stapleton` is an "award-winning American actress", which is a person. — Hard Negative contrast: `Mr. Lif` is a "hip-hop artist and rapper", which is also a person. This demonstrates the pattern is a valid check but does not distinguish between these specific entities.

**Rationale:** This pattern captures the core ontological constraint of the `diedIn_inv` relation. While it doesn't distinguish between the highly plausible hard negatives provided in the samples (which are already of the correct type), it is essential for filtering out nonsensical candidates (e.g., a building, an organization, or an abstract concept) that a model might propose based on embedding similarity alone. It's a foundational check for when stronger structural signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first as a strong positive signal. |
| 2    | 3.2        | [Negative]            | [Medium]   | [Deterministic]   | Apply as a strong negative filter, especially for candidates that passed 3.1. |
| 3    | 4.1        | [Positive]            | [Low]      | [Semantic]        | Apply as a basic sanity check if other signals are absent or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is the most precise and reliable positive signal. The presence of a `diedIn` edge on a candidate is the strongest available evidence that it is an entity of the right type (a deceased person) for whom this information is recorded, making it highly likely to be a correct answer.
- **Pattern 3.2 is ranked second** as it is a powerful negative filter. It addresses a very common type of hard negative (a person born in the location) and is highly effective at pruning the candidate list. Its confidence is Medium rather than High due to a valid counterexample, placing it below the more universally applicable Pattern 3.1.
- **Pattern 4.1 is ranked last** because it provides the lowest discriminative power among the identified patterns. While it captures a fundamental truth about the relation's types, the provided hard negatives already satisfy this constraint. It is best used as a fallback or a basic filter for a wider, noisier set of initial candidates.