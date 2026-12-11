# Relation Analysis: `diagnoses`

## 1. Basic Properties

**Core Meaning:** The Head entity (a procedure, substance, or sign) is used to determine the presence or nature of the Tail entity (a pathological condition).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological Condition

**Signal:** [Positive] — The `diagnoses` relation requires its object (the Tail) to be a medical condition, abnormality, or dysfunction.

**Confidence:** [High] — This is a fundamental semantic constraint of the relation. Candidates that are normal functions or other entity types are invalid.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to determine if it represents a pathological state.

**Verification Query:** Does the Tail's name or definition describe it as a disease, disorder, abnormality, dysfunction, injury, or other pathological process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords like "abnormality", "dysfunction", "disease", "syndrome", "injury", "poisoning", "pathologic", "neoplastic", OR the definition describes an abnormal, pathological, or disease state.

**Concrete Example:**
- For `[Positive]`: Correct answer (`injury or poisoning`): The name "injury or poisoning" itself indicates a pathological state. — Hard Negative contrast: The name and definition of `cell function` ("...studies the structure and function of the cell, which is the basic unit of life.") describe a normal biological process, not a condition to be diagnosed.

**Rationale:** The act of diagnosis is fundamentally about identifying a deviation from a normal or healthy state. Therefore, the Tail entity must represent such a state. This pattern serves as a strong filter to eliminate semantically inappropriate candidates like normal biological functions or unrelated concepts.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing Inverse Diagnostic Link

**Signal:** [Positive] — This indicates that the knowledge graph already contains information that this type of Tail is diagnosed by this type of Head.

**Confidence:** [High] — This pattern is a direct structural confirmation of the type-level relationship. It is highly precise and discriminates well between correct answers and plausible but incorrect hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have a `diagnoses_inv` edge pointing to the Head entity?

**Where to Check:** The Tail candidate's list of neighbors for an incoming `diagnoses` edge (represented as an outgoing `diagnoses_inv` edge).

**Accept if:** The Tail entity has a `diagnoses_inv` edge to the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome` in Sample 2): `- diagnoses_inv -> laboratory procedure` — Hard Negative contrast: The hard negative `cell or molecular dysfunction` in Sample 2 has `diagnoses_inv` edges to `pharmacologic substance` and `professional or occupational group`, but not to `laboratory procedure`.

**Rationale:** The existence of a `(Tail, diagnoses_inv, Head)` triple in the graph is strong evidence that the KG considers the Head's entity type to be a valid diagnostic method for the Tail's entity type. This pattern is extremely effective for cases where the Head is a procedure or substance, as seen in Samples 2, 3, 4, and 5. Its only limitation is in cases like Sample 1 where the Head (`sign or symptom`) is an observational finding, for which the KG may use different relationship types (e.g., `manifestation_of`).

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of Textual Pattern 2.1 (to ensure the Tail is a valid type of condition) and Structural Pattern 3.1 (to verify a specific type-level diagnostic link) provides strong and reliable signals for this relation. The cases where these patterns are ambiguous (e.g., Sample 1) appear to be due to KG-specific modeling conventions rather than principles that can be captured by general domain knowledge without referencing the graph structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. This is the most precise signal.                                                      |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a necessary condition, especially when Pattern 3.1 does not fire or to filter out invalid types. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because of its exceptional precision. It is a deterministic check for a pre-existing, type-level diagnostic relationship in the graph. When it fires, it is a very strong indicator of a correct answer, and its absence is a strong indicator of a hard negative (as seen in Samples 2, 3, 4, and 5).

- **Pattern 2.1 is ranked second** because it captures the fundamental semantics of the relation but has lower precision than 3.1. It is excellent for filtering out entire categories of incorrect candidates (e.g., normal functions, objects) but cannot distinguish between different types of pathological conditions, where Pattern 3.1 excels. It serves as a crucial fallback and general filter when the more specific structural signal of 3.1 is not present.