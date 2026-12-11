# Relation Analysis: `worksAt`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) is employed by, or holds a professional position at, the Tail entity (an organization, typically a university, company, or institution).

---

## 2. Textual Patterns

### Pattern 2.1: Professional Field Alignment

**Signal:** [Positive] — A person is highly likely to work at an organization that specializes in their stated professional field.

**Confidence:** [High] — This semantic link between a person's expertise and an institution's focus is a primary driver of employment relationships, especially in academia and specialized industries.

**Verification Type:** [Semantic] — This requires interpreting the Head's profession from their description and matching it conceptually to the Tail's specialization, which is not a literal string match.

**Verification Query:** Does the Head's description contain keywords indicating a profession or field of expertise that semantically aligns with the name or description of the Tail organization?

**Where to Look:** The Head's description for profession keywords (e.g., "scholar," "judge," "biologist") and the Tail's name and description for its area of focus (e.g., "Law School," "University," "Hospital").

**Accept if:** A keyword describing the Head's profession or field is a semantic match for the specialization mentioned in the Tail's name or description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`New York University School of Law`): Head `Theodor Meron`'s description contains "legal scholar and judge". The Tail's name is "New York University School of Law". The field "legal"/"Law" is a direct match. — Hard Negative contrast: For `University of Cambridge`, its description is a "prestigious and historic institution of higher education." This is a general description, lacking the specific "Law" focus that provides a strong link to the Head's expertise.

**Rationale:** People's careers are defined by their field of expertise. They work at institutions that operate within that field. A "legal scholar" is expected to work at a "law school" or a court, not a medical school. This pattern captures this fundamental real-world constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualify Alma Mater

**Signal:** [Negative] — The presence of a `graduatedFrom` edge between the Head and a candidate Tail is a strong indicator that the candidate is a hard negative, as models often confuse academic history with employment.

**Confidence:** [High] — In the provided sample, three out of five hard negatives are the Head's alma maters. This indicates it's a common and reliable distinguishing feature between a correct `worksAt` relationship and a plausible but incorrect alternative.

**Verification Type:** [Deterministic] — The check involves verifying the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `(Head, graduatedFrom, Tail)` edge exist in the knowledge graph?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** The Head entity has an outgoing `graduatedFrom` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Harvard Law School`): The entity dictionary for `Theodor Meron` shows the edge: `- graduatedFrom -> \`Harvard Law School\``. — Correct answer contrast: The entity `New York University School of Law` does not appear in `Theodor Meron`'s list of `graduatedFrom` neighbors.

**Rationale:** While people can work at their alma mater, it is common for knowledge graph completion models to over-propose these entities due to strong embedding similarity. The sample data's hard negatives demonstrate that explicitly treating this pattern as a negative signal is a highly effective heuristic for this dataset.

### Pattern 3.2: Geographic Collocation (Country)

**Signal:** [Positive] — A shared country between a person (citizen) and an institution (location) is a strong indicator of a potential employment relationship.

**Confidence:** [Medium] — While not definitive (people can be expatriates), this is a strong logistical prerequisite for most employment. It effectively filters out many geographically distant and irrelevant candidates.

**Verification Type:** [Semantic] — This pattern identifies a shared context (geography) through a path of two different relations (`isCitizenOf`, `isLocatedIn`), requiring interpretation of the path's meaning.

**Verification Query:** Do the Head and Tail entities share a common neighbor that represents a country, where the Head is connected by `isCitizenOf` and the Tail by `isLocatedIn`?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail candidate.

**Accept if:** There exists an entity `X` such that the graph contains both `(Head, isCitizenOf, X)` and `(Tail, isLocatedIn, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`New York University School of Law`): `Theodor Meron` has the edge `- isCitizenOf -> \`United States\`` and `New York University School of Law` has the edge `- isLocatedIn -> \`United States\``. — Hard Negative contrast: For `University of Cambridge`, its dictionary entry shows `- isLocatedIn -> \`London\``, and it has no `isLocatedIn` edge to `United States`.

**Rationale:** This pattern captures the common-sense principle that a person is most likely to work in the country where they hold citizenship and where the institution is located. It's a powerful filter for ruling out international candidates that may be semantically similar but geographically implausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Person-Organization Type Constraint

**Signal:** [Positive] — This pattern validates that the Head and Tail candidates have the correct semantic types (Person and Organization) for a `worksAt` relationship.

**Confidence:** [High] — The `worksAt` relation is ontologically constrained to connect a person to an organization. A violation of this is a fundamental error.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Head entity a person and the Tail entity an organization (e.g., a company, university, or institution)?

**Where to Apply:** Entity names and descriptions, looking for clues to their fundamental type.

**Accept if:** The Head can be identified as a person (e.g., has a human-like name, description mentions a profession) and the Tail can be identified as an organization (e.g., name includes "University," "School," "Corporation," "Foundation").

**Concrete Example:**
- For `[Positive]`: Principle: "The `worksAt` relation connects people to organizations." — Correct answer type: `Theodor Meron` is a person (human name, "legal scholar"). `New York University School of Law` is an organization ("University", "School"). This fits the required types. — Hard Negative contrast: A candidate like `Kalisz` (a city where Theodor Meron was born) would be rejected because a city is a location, not an employing organization, and thus fails the Tail type requirement.

**Rationale:** This pattern serves as a foundational sanity check. While not discriminative among the well-formed candidates in the sample, it is essential for filtering out nonsensical candidates that might be proposed, especially in cases where other signals are sparse. It ensures the basic semantics of the relation are respected.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are the Head's alma mater. |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Head's profession and Tail's specialization can be identified.    |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | To confirm geographic plausibility by checking for a shared country.       |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a baseline filter to ensure candidates are of the correct entity type.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-confidence `[Negative]` signal that directly addresses the most frequent type of hard negative in the sample data. It is the most precise filter.
- **Pattern 2.1 is ranked second** as it is a highly precise `[Positive]` signal based on semantic alignment. A match between a person's profession and an institution's focus is very strong evidence.
- **Pattern 3.2 is ranked third** because it provides a strong, but less precise, positive signal. Geographic collocation is a good heuristic but is broader than professional field alignment (e.g., a person could work at many institutions in the same country).
- **Pattern 4.1 is ranked last** because it is a fundamental type check. While essential for overall quality, it does not help discriminate between the plausible candidates provided in the sample, all of which already satisfy this condition. It is a filter, not a ranker.