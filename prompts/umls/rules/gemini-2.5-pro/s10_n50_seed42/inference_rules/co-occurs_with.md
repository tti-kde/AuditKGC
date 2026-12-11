# Relation Analysis: `co-occurs_with`

## 1. Basic Properties

**Core Meaning:** The Head entity is observed to happen or exist at the same time as the Tail entity, typically within a medical or biological context.

---

## 2. Textual Patterns

### Pattern 2.1: Incompatible Entity Type

**Signal:** [Negative] — This signal identifies candidates that are not biological processes, functions, or conditions, which are the typical subjects of co-occurrence.

**Confidence:** [High] — Entities like physical objects, substances, or external phenomena are fundamentally different from the internal states that co-occur.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its fundamental type.

**Verification Query:** Does the Tail's name or definition indicate it is a physical object, substance, or external phenomenon rather than an internal biological process, function, or condition?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail is identified as a type such as a physical object (e.g., `drug delivery device`), a substance for consumption (e.g., `food`), or a physical location (`body space or junction`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`drug delivery device`): "Drug delivery refers to approaches, formulations, technologies, and systems for transporting a pharmaceutical compound..." — Correct answer contrast: Correct answers like `acquired abnormality` are defined as conditions ("Heterochromia is a difference in coloration..."), not physical devices.

**Rationale:** The `co-occurs_with` relation in this dataset connects abstract biological concepts (functions, dysfunctions, abnormalities). Physical objects or substances may `cause` or `treat` these conditions, but they do not "co-occur" in the same semantic sense. This pattern effectively filters out candidates from incorrect semantic domains.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Negative] — The presence of the inverse relationship `(Tail, co-occurs_with, Head)` is consistently observed in hard negatives, suggesting the relation is treated as asymmetric in this dataset.

**Confidence:** [High] — This pattern is observed across multiple sample cases as a reliable indicator of a hard negative, suggesting a deliberate modeling choice in the KG to avoid symmetric duplication.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific inverse edge.

**Verification Query:** Does the Head entity appear in the Tail's neighbor list with an incoming `co-occurs_with` edge (i.e., does the relation `(Tail, co-occurs_with, Head)` exist)?

**Where to Check:** The Head entity's list of existing relations with the Tail candidate. Look for the `co-occurs_with_inv` relation.

**Accept if:** The Head entity has an existing relation of type `co-occurs_with_inv` with the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`mental or behavioral dysfunction`): In Sample 1, for the query `(neoplastic process, co-occurs_with, ?)`, the hard negative `mental or behavioral dysfunction` has an existing relation `co-occurs_with_inv` with the head. — Correct answer contrast: In Sample 1, none of the correct answers like `acquired abnormality` or `injury or poisoning` have an existing `co-occurs_with_inv` relation with the head `neoplastic process`.

**Rationale:** In this dataset, if `(B, co-occurs_with, A)` is already known, `(A, co-occurs_with, B)` is consistently treated as a hard negative. This implies that the relation is not considered symmetric, and asserting the inverse is incorrect. This is a highly precise rule for disqualifying candidates.

### Pattern 3.2: ISA Hierarchy (Hyponym-Hypernym)

**Signal:** [Positive] — If the Head is a specific type of the Tail (a hyponym), they are often considered to co-occur because the specific instance (`Head`) inherently involves the general category (`Tail`).

**Confidence:** [Medium] — This pattern correctly identifies answers in several samples (e.g., a `sign or symptom` is a `finding`; a `congenital abnormality` is a type of `anatomical abnormality`). However, there is one counterexample where this indicates a hard negative, suggesting the rule is not universally applicable and may depend on the specificity of the Head entity.

**Verification Type:** [Deterministic] — This is a direct check for an `isa` edge between the Head and Tail.

**Verification Query:** Does an edge of type `isa` exist from the Head to the Tail?

**Where to Check:** The Head entity's neighbor list for an outgoing `isa` edge pointing to the Tail.

**Accept if:** The relation `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): For query `(sign or symptom, co-occurs_with, ?)`, the `sign or symptom` entity dictionary shows an edge: `- isa -> \`\_\_finding\`` — Hard Negative contrast: For the same query, hard negatives like `organ or tissue function` do not have an `isa` relationship with `sign or symptom`.

**Rationale:** This pattern captures a hierarchical relationship where the presence of a specific condition implies the presence of its general category. For example, observing a `sign or symptom` means a `finding` has been made. This is a strong indicator of co-occurrence, though it can sometimes be considered too general or redundant, as seen in one hard negative case.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Category Match

**Signal:** [Positive] — From a biomedical perspective, co-occurrence is most meaningful between entities of a similar nature, such as two distinct pathological conditions or two related biological functions.

**Confidence:** [Medium] — This is a strong heuristic for ensuring semantic compatibility. It effectively separates "functions" from "pathologies" and filters out invalid pairings. However, it may not distinguish between fine-grained candidates within the same category.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, do the Head and Tail entities belong to the same broad semantic category, either 'biological functions' or 'pathological conditions/abnormalities'?

**Where to Apply:** The names and definitions of the Head and Tail entities. Classify each into one of two groups:
1.  **Functions:** `cell function`, `molecular function`, `organism function`, `mental process`, etc.
2.  **Pathologies/Abnormalities:** `disease or syndrome`, `neoplastic process`, `acquired abnormality`, `cell or molecular dysfunction`, etc.

**Accept if:** The Head and Tail both fall into the 'Functions' category, OR they both fall into the 'Pathologies/Abnormalities' category.

**Concrete Example:**
- For `[Positive]`: Principle: "Biological functions tend to co-occur with other functions, and pathological states tend to co-occur with other pathological states." — Correct answer type: In Sample 3, the Head `organism function` (a Function) correctly co-occurs with `molecular function` (a Function). In Sample 1, the Head `neoplastic process` (a Pathology) correctly co-occurs with `acquired abnormality` (a Pathology). — Hard Negative contrast: In Sample 7, for the Head `cell function` (a Function), the hard negative `acquired abnormality` (a Pathology) is from a different category and is thus a less likely candidate for co-occurrence in this context.

**Rationale:** This pattern enforces ontological consistency. A biological function's mechanisms are described by other functions, not by diseases. Similarly, a disease's profile is described by co-morbid conditions (other pathologies), not by normal functions. This provides a powerful semantic filter when specific structural signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to deterministically filter out candidates where the inverse relation already exists.    |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-confidence filter to remove candidates that are not biological processes or conditions.   |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to find candidates that are direct hypernyms of the head; a strong but not perfect positive signal. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a general semantic check to ensure the head and tail are in a compatible biomedical category.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-precision negative filter derived from a clear, repeated observation in the hard negatives. It immediately prunes a common type of incorrect answer.
- **Pattern 2.1 is ranked second** as it provides another high-confidence negative filter, removing semantically incompatible candidates based on their fundamental type (e.g., object vs. condition).
- **Pattern 3.2 is ranked third** because it is a specific, structural, and often correct positive pattern. Its confidence is Medium due to one observed exception, so it is ranked below the more reliable negative filters.
- **Pattern 4.1 is ranked last** as it is the most general rule. It provides good coverage and a strong semantic heuristic but is less precise than the specific structural patterns. It is best used as a fallback or a confirmation signal when other patterns are inconclusive.