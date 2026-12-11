# Relation Analysis: `diedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) died in the Head entity (a location).

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Geographic Proximity Trap

**Signal:** [Negative] — This pattern identifies candidates that are plausible only due to sharing a country with the death location, which appears to be a common characteristic of hard negatives.

**Confidence:** [Medium] — It correctly identifies several hard negatives in the sample but may not cover all cases. Its reliability depends on this being a consistent error pattern of the baseline model.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges and a shared neighbor between the Head and the Tail.

**Verification Query:** Does the Head have an `isLocatedIn` edge to an entity `C`, and does the Tail have either a `livesIn` or `isCitizenOf` edge to the same entity `C`?

**Where to Check:** The 1-hop neighbors of the Head and Tail entities.

**Accept if:** A common neighbor `C` is found connected via `(Head, isLocatedIn, C)` and (`(Tail, livesIn, C)` or `(Tail, isCitizenOf, C)`).

**Concrete Example:**
- Hard Negative (`Jacob Bernoulli`): `- livesIn -> \`Switzerland\`` — Correct answer contrast: The correct answer `Ernst Marischka` has no `livesIn` or `isCitizenOf` edge in its neighbor list, so the condition does not fire. The Head entity `Chur` has the neighbor `- isLocatedIn -> \`Switzerland\``, which creates the match for the hard negative.

**Rationale:** The provided sample data suggests that candidates sharing a country with the death location (via `livesIn` or `isCitizenOf` relations) are often high-scoring false positives (i.e., hard negatives). This pattern acts as a corrective filter against this specific type of plausible-but-incorrect inference, which likely arises from a model over-weighting simple geographic co-occurrence.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Candidate is a Person

**Signal:** [Positive] — The relation `diedIn_inv` connects a location to a person who died there, so the candidate must be a person.

**Confidence:** [High] — This is a fundamental ontological type constraint for the relation. An entity that is not a person cannot be a valid tail for this relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a person?

**Where to Apply:** The Tail entity's name and definition. The presence of human-centric roles (e.g., "actor", "director", "mathematician") or properties (`hasGender`) indicates a person.

**Accept if:** The Tail entity represents a human being.

**Concrete Example:**
- Principle: "The `diedIn` relation describes a life event of a person."
- Correct answer type: `Ernst Marischka` is described as an "Austrian film director," which is a human profession.
- Hard Negative contrast: While all hard negatives in this sample are also people, this pattern is crucial for filtering out non-person candidates (e.g., organizations, concepts, or other locations) that a model might erroneously propose.

**Rationale:** This pattern enforces the basic semantic type constraint of the relation's object (the person who died). It serves as a powerful, high-precision filter to eliminate categorically incorrect candidates before applying more nuanced, context-specific patterns.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Positive] | [High]     | [Semantic]        | Always apply first to ensure the candidate is of the correct type (a person). |
| 2    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply to person candidates to down-weight those who are merely geographically plausible. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1 is ranked first** because it enforces a fundamental, non-negotiable semantic constraint of the relation. If a candidate is not a person, it is invalid, regardless of any other structural or textual signals. This is the highest precision filter.
- **Pattern 3.1 is ranked second** as it provides a more nuanced, discriminative signal to apply *after* the basic type check is satisfied. It addresses a specific, observable pattern in the hard negatives (a plausible-but-wrong geographic link) and serves as a corrective heuristic. Its precision is lower than the type check, as not all hard negatives will exhibit this specific feature.