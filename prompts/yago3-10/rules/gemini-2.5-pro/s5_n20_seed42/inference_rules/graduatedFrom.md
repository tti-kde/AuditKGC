# Relation Analysis: `graduatedFrom`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) has successfully completed a course of study and received a degree from the Tail entity (an educational institution).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Educational Institution

**Signal:** [Positive] — The `graduatedFrom` relation requires the Tail to be an entity capable of granting degrees, which is typically an educational institution.

**Confidence:** [High] — This is a fundamental type constraint for the relation. If the Tail is not an educational institution, the relation is invalid.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its type, as there isn't a single deterministic keyword.

**Verification Query:** Does the Tail's name or description identify it as a university, college, school, academy, or institute?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like "University", "College", "School", "Institute", "Academy", or its description explicitly states it is an educational or research institution.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Brown University`): "Brown University is a prestigious Ivy League research university..." — Hard Negative contrast: The description for `Gearbox Software` identifies it as "a video game development company," which is not an educational institution.

**Rationale:** This pattern acts as a strong filter to eliminate candidates that are ontologically incompatible with the `graduatedFrom` relation. As seen with hard negatives like `Gearbox Software` and `Tando Allahyar District`, candidates can be companies or geographical locations, which must be excluded.

---

## 3. Structural Patterns

### Pattern 3.1: Head Works At Tail

**Signal:** [Negative] — The pattern firing is evidence against the candidate because individuals often pursue careers at institutions different from where they obtained their degrees.

**Confidence:** [High] — In the provided samples, an existing `worksAt` relationship between the Head and a candidate university consistently points to a hard negative.

**Verification Type:** [Deterministic] — The presence of a `worksAt` edge is a binary, observable fact in the graph.

**Verification Query:** Does a `worksAt` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** The Head's neighbor list contains the entry `- worksAt -> \`{Tail_Name}\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Northwestern University`): For the query on `Carl Porter Duncan`, his neighbor list includes `- worksAt -> \`Northwestern University\``. — Correct answer contrast: For the same query, the correct answers `Brown University` and `University of Maine` do not have a `worksAt` edge from `Carl Porter Duncan`.

**Rationale:** While it's possible for someone to work at their alma mater, it's a common scenario for hard negatives to be institutions where a person works, not where they studied. This pattern captures a frequent source of confusion and provides a strong negative signal.

### Pattern 3.2: Shared Geographic Location

**Signal:** [Positive] — People frequently attend universities in their city, state, or country of birth, residence, or political affiliation.

**Confidence:** [Medium] — This signal is often correct (e.g., `Trygve Haavelmo` and `University of Oslo`) but can also be noisy and lead to hard negatives (e.g., `Sam Johnson` and San Antonio-based universities). Its reliability depends on the specificity of the location.

**Verification Type:** [Semantic] — Matching location names (e.g., "Plano" and "Plano, Texas") requires interpretation.

**Verification Query:** Does the Head have a location-based edge (e.g., `wasBornIn`, `diedIn`, `isCitizenOf`, `isPoliticianOf`, `livesIn`) pointing to a location entity `L`, and does the Tail have an `isLocatedIn` edge pointing to the same `L`?

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** A location entity is a common neighbor between the Head and Tail, connected via a location-relevant relation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of Oslo`): `Trygve Haavelmo` has `- diedIn -> \`Oslo\``. `University of Oslo` has `- isLocatedIn -> \`Oslo\``. — Hard Negative contrast: For the same query, the hard negative `Leiden University` is located in the Netherlands, not sharing the `Oslo` or `Norway` location with the Head.

**Rationale:** Geographic proximity is a strong real-world factor in choosing a university. While not universally true and sometimes misleading, it provides a powerful positive signal when other information is sparse.

### Pattern 3.3: Shared Professional Influence or Peer

**Signal:** [Negative] — Sharing a neighbor who is a professional peer or an academic influence often points to a hard negative, as peers frequently attend different but comparable institutions.

**Confidence:** [Medium] — This pattern is effective in academic contexts where `influences` relations are present. It correctly identifies hard negatives for the `Trygve Haavelmo` query.

**Verification Type:** [Deterministic] — This checks for a specific shared neighbor connected by a specific relation type.

**Verification Query:** Do the Head and Tail share a common neighbor `P` where the Head is connected to `P` via `influences` or `influences_inv`?

**Where to Check:** The neighbor lists of the Head and Tail.

**Accept if:** The Head has an edge `influences -> P` or `influences_inv -> P`, and the Tail has an edge `graduatedFrom_inv -> P`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Leiden University`): For the query on `Trygve Haavelmo`, the head has `- influences_inv -> \`Tjalling Koopmans\``. The candidate `Leiden University` has `- graduatedFrom_inv -> \`Tjalling Koopmans\``. — Correct answer contrast: The correct answer `University of Oslo` does not share an `influences` or `influences_inv` neighbor with `Trygve Haavelmo` in the provided data.

**Rationale:** This pattern captures the "peer institution" phenomenon. Academics and influential figures are connected to their peers, who are likely to be alumni of other top-tier universities, making those universities common hard negatives.

### Pattern 3.4: Shared Close Personal Relation

**Signal:** [Positive] — If a close relative of the Head graduated from the Tail, it increases the likelihood that the Head also graduated from there.

**Confidence:** [High] — This is a very specific signal, but when it appears, it is highly indicative of a correct answer. It represents a strong real-world correlation.

**Verification Type:** [Semantic] — Identifying "close personal relations" (e.g., `hasChild_inv`, `hasSpouse`) is a semantic task.

**Verification Query:** Do the Head and Tail share a common neighbor `P` where `P` is a person connected to the Head by a familial relation (e.g., `hasChild`, `hasParent`, `hasSpouse`)?

**Where to Check:** The neighbor lists of the Head and Tail.

**Accept if:** The Head has a familial relation to a person `P`, and the Tail has a `graduatedFrom_inv` edge to the same person `P`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Forman Christian College`): For the query on `Muhammad Mian Soomro`, the head has `- hasChild_inv -> \`Pervez Musharraf\``. The candidate `Forman Christian College` has `- graduatedFrom_inv -> \`Pervez Musharraf\``. — Hard Negative contrast: The hard negative `University of Karachi` does not share a non-location, non-political neighbor with `Muhammad Mian Soomro`.

**Rationale:** Familial ties to an institution are a strong indicator. This pattern, while having low coverage, is extremely precise when its conditions are met.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — The pattern firing is evidence for the candidate because the relationship is only valid between specific entity types.

**Confidence:** [High] — This is a fundamental rule of the relation's semantics. A `graduatedFrom` fact is nonsensical if the Tail is not an educational organization.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a person and the Tail entity an organization that can confer academic degrees?

**Where to Apply:** The entity types of the Head and Tail. This is a basic sanity check on the candidate pair.

**Accept if:** The Head is a person and the Tail is an educational institution (e.g., university, college, academy).

**Concrete Example:**
- For `[Positive]`: Principle: "Only people can graduate, and they can only graduate from educational institutions." — Correct answer type: `(Sam Johnson, graduatedFrom, George Washington University)` fits the `(Person, graduatedFrom, University)` template. — Hard Negative contrast: `(Sam Johnson, graduatedFrom, Gearbox Software)` is invalid because `Gearbox Software` is a `Company`, not an `Educational Institution`.

**Rationale:** This pattern formalizes the core meaning of the relation. It serves as a primary filter to ensure candidates are of the correct ontological type, which is a prerequisite for any further analysis. It is especially useful when textual cues (Pattern 2.1) are missing or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always; a strong disqualifier if the Head already works at the Tail.       |
| 2    | 3.4        | [Positive] | [High]     | [Semantic]        | When a shared personal connection (e.g., family) is found; high precision. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Always; a fundamental filter to ensure the Tail is an educational entity.  |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fallback/confirmation for 2.1, using general knowledge of entity types. |
| 5    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | For academic/professional Heads to filter out "peer institutions".         |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Broadly applicable positive signal, but with known noise.                  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

-   **Pattern 3.1** is ranked first because it is a deterministic, high-precision negative signal that effectively prunes common hard negatives.
-   **Pattern 3.4** is ranked second. Although rare, its precision is extremely high, making it a very reliable positive signal when it fires.
-   **Patterns 2.1 and 4.1** are ranked next as they enforce the fundamental ontological constraint of the relation. They are essential for filtering out invalid candidate types (e.g., companies, locations) and have very high precision.
-   **Pattern 3.3** follows, providing a more nuanced negative signal that is particularly effective for queries involving academics or other professionals where "peer" entities are a source of confusion.
-   **Pattern 3.2** is ranked last among the primary signals. While it has broad coverage and is intuitive, the sample data shows it can be noisy. It is best used as a general indicator when stronger, more specific signals are absent.