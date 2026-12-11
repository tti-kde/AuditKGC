# Relation Analysis: `graduatedFrom`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) has completed a course of study and received a degree or diploma from the Tail entity (an educational institution).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Educational Institution

**Signal:** [Positive] — This is a fundamental requirement for the relation; the tail must be a place one can graduate from.

**Confidence:** [High] — The `graduatedFrom` relation is exclusively between a person and an academic institution.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords common to educational institutions.

**Verification Query:** Does the Tail's name or description contain any of the keywords: "University", "College", "School", "Academy", or "Institute"?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Brown University`): "Brown University is a prestigious Ivy League research university..." — Hard Negative contrast: The name and description for `Gearbox Software` do not contain these keywords and instead identify it as a "company".

**Rationale:** This pattern enforces the basic type constraint on the tail of the relation. A person can only graduate from an entity that is an educational institution. The presence of these keywords is a strong, reliable indicator of the correct entity type.

### Pattern 2.2: Tail is a Non-Academic Entity

**Signal:** [Negative] — This pattern identifies entities that are fundamentally the wrong type for this relation, making them highly unlikely answers.

**Confidence:** [High] — If an entity is explicitly defined as a company or a geographical region, it cannot be an institution one graduates from.

**Verification Type:** [Semantic] — This requires interpreting the entity's description to determine its type, as specific disqualifying words may vary.

**Verification Query:** Does the Tail's description explicitly identify it as a non-academic entity type, such as a company, district, or software product?

**Where to Look:** The Tail entity's description.

**Accept if:** The description contains phrases like "video game development company", "district in the ... province", or similar non-academic classifiers.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Gearbox Software`): "Gearbox Software is a video game development company..." — Correct answer contrast: The description for `George Washington University` identifies it as a "private research university," which is an academic entity.

**Rationale:** This pattern acts as a strong filter to disqualify candidates that are ontologically incorrect for the `graduatedFrom` relation. It is highly precise because entities like companies or geographical districts are never valid answers.

---

## 3. Structural Patterns

### Pattern 3.1: `worksAt` Relationship Exclusion

**Signal:** [Negative] — The presence of a `worksAt` relation suggests a professional affiliation, which is distinct from an educational one and often confused by models.

**Confidence:** [High] — In the provided samples, an existing `worksAt` link between the Head and a candidate university always corresponds to a hard negative.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Head entity have a `worksAt` edge pointing to the Tail candidate?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An edge of the form `(Head, worksAt, Tail)` is found.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Northwestern University`): The dictionary entry for `Carl Porter Duncan` shows the edge `worksAt -> Northwestern University`. — Correct answer contrast: The dictionary entry for `Carl Porter Duncan` shows no `worksAt` edge to the correct answers `Brown University` or `University of Maine`.

**Rationale:** While in the real world a person can work at the same university they graduated from, in this dataset, the `worksAt` relation is used to identify hard negatives. This suggests the model is confusing two distinct types of person-institution relationships. Explicitly penalizing this overlap provides a very precise negative signal.

### Pattern 3.2: Shared Specific Location

**Signal:** [Positive] — People often attend universities in their home country, state, or city.

**Confidence:** [Medium] — This is a strong signal when the location is specific (e.g., a city), but weaker for broad locations (e.g., a large country like the United States) which can be common to many candidates.

**Verification Type:** [Deterministic] — This pattern checks for a direct overlap in neighbor nodes that are locations.

**Verification Query:** Do the Head and Tail entities share a common neighbor that is a location (connected via relations like `isLocatedIn`, `wasBornIn`, `diedIn`, `isCitizenOf`)?

**Where to Check:** The 1-hop neighbor lists of both the Head and the Tail.

**Accept if:** A common neighbor entity exists and it is a geographical location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of Oslo`): `Trygve Haavelmo` has neighbor `diedIn -> Oslo` and `University of Oslo` has neighbor `isLocatedIn -> Oslo`. — Hard Negative contrast: For the same query, the hard negative `Leiden University` does not share any location-based neighbors with `Trygve Haavelmo`.

**Rationale:** This pattern captures the real-world tendency for a person's education to be geographically co-located with other life events (birth, death, residence). It is a useful heuristic, especially for distinguishing between several otherwise plausible university candidates. Its confidence is medium because it's not always true (people study abroad) and can be noisy if the shared location is too general.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of textual entity typing (Patterns 2.1, 2.2) and structural checks (Patterns 3.1, 3.2) is sufficient to reliably infer this relation. The core general knowledge principle—that people graduate from educational institutions—is fully captured by the textual patterns that verify the Tail's entity type from its name and description. No further abstract reasoning is required.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative]            | [High]     | [Deterministic]   | Always apply first to disqualify candidates with a `worksAt` relationship. |
| 2    | 2.2        | [Negative]            | [High]     | [Semantic]        | Always apply to disqualify candidates that are not academic institutions.  |
| 3    | 2.1        | [Positive]            | [High]     | [Deterministic]   | As a primary filter to ensure all remaining candidates are educational.    |
| 4    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | As a tie-breaker or confirmation signal among valid academic candidates.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is ranked first because it is a highly precise, deterministic negative filter based on a structural feature observed to be a perfect discriminator in the sample data. It immediately removes very confusing hard negatives.
- **Rank 2 (Pattern 2.2):** This is the next-highest priority because it enforces a fundamental ontological constraint. If a candidate is the wrong type of entity (e.g., a company), it can be definitively rejected.
- **Rank 3 (Pattern 2.1):** This is the primary positive filter and a necessary condition for any candidate. It is ranked after the negative filters because simply being a university is not enough to be the *correct* university, making it less precise for final selection than the negative rules are for rejection.
- **Rank 4 (Pattern 3.2):** This pattern is ranked last because it is a heuristic rather than a strict rule. While shared geography is a useful signal, it is not always present for correct answers and can sometimes be present for incorrect ones, making it lower confidence than the other patterns. It serves best as a way to rank candidates that have already passed the higher-priority checks.