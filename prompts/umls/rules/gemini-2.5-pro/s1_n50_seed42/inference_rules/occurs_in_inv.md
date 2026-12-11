# Relation Analysis: `occurs_in_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a population or group) is a context in which the Tail (a condition, process, or event) occurs. This is the inverse of `(Tail, occurs_in, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Keyword in Tail Name

**Signal:** [Positive] — The presence of these keywords indicates the Tail is a pathological condition, which is the type of event that "occurs in" a population.

**Confidence:** [High] — All correct answers are types of abnormalities, diseases, or dysfunctions, and their names reflect this.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name.

**Verification Query:** Does the Tail's name contain any of the following keywords: "abnormality", "dysfunction", "injury", "poisoning", "disease", "syndrome", "pathologic", or "neoplastic"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): "congenital **abnormality**" — Hard Negative contrast: The name `molecular function` does not contain any of the pathological keywords.

**Rationale:** The `occurs_in` relation in this knowledge graph connects populations to medical conditions. Therefore, entities representing diseases, disorders, and abnormalities are strong candidates for the Tail in an `occurs_in_inv` relation. The names of these entities almost always contain explicit keywords indicating their pathological nature.

### Pattern 2.2: Non-Pathological Function in Tail Name

**Signal:** [Negative] — This pattern identifies entities that represent normal or general biological functions, which are distinct from the pathological conditions that "occur in" populations.

**Confidence:** [High] — This pattern correctly identifies and excludes all provided hard negatives, which are all general "function" types, without incorrectly flagging the single valid "function" (`pathologic function`).

**Verification Type:** [Deterministic] — This is a check for a specific suffix and the absence of specific keywords.

**Verification Query:** Does the Tail's name end with the word "function" and does its name NOT contain the keywords "pathologic" or "dysfunction"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with "function" AND lacks the keywords "pathologic" or "dysfunction".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`molecular function`): "molecular **function**" — Correct answer contrast: The name `pathologic function` also ends in "function", but it contains the keyword "pathologic", so the condition does not fire. The name `disease or syndrome` does not end in "function".

**Rationale:** The hard negative examples are consistently named as types of general functions (`molecular function`, `physiologic function`, etc.). This pattern provides a precise way to disqualify these candidates, while the keyword exclusion prevents it from incorrectly filtering out valid pathological functions like `pathologic function`.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Associated With Tail

**Signal:** [Positive] — The existence of an `associated_with` edge is a strong indicator of a close semantic relationship, which in this context strongly correlates with the `occurs_in` relationship.

**Confidence:** [High] — In the sample data, this structural feature is present for all 10 correct answers and absent for all 5 hard negatives, making it a perfect discriminator for this query.

**Verification Type:** [Deterministic] — The presence or absence of a specific graph edge is a binary, observable fact.

**Verification Query:** Does an edge of type `associated_with` exist from the Head to the Tail?

**Where to Check:** The outgoing edges of the Head entity.

**Accept if:** The Head entity's neighbor list contains an edge `associated_with -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function`): The `population group` entity dictionary entry contains the edge `- associated_with -> \`pathologic function\``. — Hard Negative contrast: The `population group` entity dictionary entry for `molecular function` shows no such edge.

**Rationale:** The `associated_with` relation appears to function as a strong, general co-occurrence link in this graph. For a condition (Tail) to occur in a population (Head), it must be associated with it. The presence of this edge is therefore extremely strong evidence for the `occurs_in_inv` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Epidemiological Context

**Signal:** [Positive] — This pattern uses domain knowledge to identify entities that are conceptually suited to "occur in" a population.

**Confidence:** [Medium] — This relies on a correct interpretation of the entity's meaning, but it correctly captures the core semantics of the relation and provides a robust fallback when more direct signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a medical or epidemiological perspective, is the Tail an event, condition, or process whose prevalence or incidence is typically studied in populations?

**Where to Apply:** The name and definition of the Tail entity.

**Accept if:** The Tail represents a health condition, disease, abnormality, or other phenomenon that is tracked, measured, or studied across a population group.

**Concrete Example:**
- For `[Positive]`: Principle: "Pathological conditions and abnormalities are events whose frequency is measured in populations." — Correct answer type: `disease or syndrome` is a classic example of a condition whose incidence and prevalence are key metrics in epidemiology. — Hard Negative contrast: `physiologic function` describes a normal biological mechanism. While it can be studied, it is not an "event" that "occurs" in a population in the same epidemiological sense as a disease outbreak or the prevalence of a congenital defect.

**Rationale:** The relation `(Condition, occurs_in, Population)` is a core concept in epidemiology. This pattern leverages that domain knowledge to confirm that the Tail entity is a plausible "Condition" in this context. It helps distinguish pathological events (which occur in populations) from normal biological functions (which are properties of organisms).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; a direct structural link is the strongest evidence.    |
| 2    | 2.2        | [Negative]            | [High]     | [Deterministic]   | Apply as a high-precision filter to remove common, incorrect candidates.   |
| 3    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Apply to confirm candidates that are not filtered by 2.2.                  |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a fallback or for confirmation when textual/structural signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a direct, deterministic structural observation that perfectly separates correct from incorrect answers in the sample data. Its precision is maximal.
- **Pattern 2.2** is ranked second because it is a highly precise negative filter. By deterministically identifying and removing a common class of hard negatives (general functions), it significantly prunes the search space.
- **Pattern 2.1** is ranked third. It is a very strong positive signal with broad coverage over the correct answers. It is ranked below the negative filter because precisely excluding known-bad candidates is often more reliable than inclusively matching positive keywords.
- **Pattern 4.1** is ranked last because it is semantic and requires domain interpretation. It captures the core logic of the relation but is less direct than the observable textual and structural patterns. It serves as a valuable fallback to reason about novel candidates that don't fit the stricter patterns.