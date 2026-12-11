# Relation Analysis: `diedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) passed away in the Tail entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Populated Place

**Signal:** [Positive] — This is a fundamental type constraint; the relation requires the Tail to be a geographical location where a person can be.

**Confidence:** [High] — The relation `diedIn` is nonsensical if the Tail is not a location.

**Verification Type:** [Semantic] — This requires interpreting the entity's description to confirm it represents a city, region, or other populated place.

**Verification Query:** Does the Tail's name or description identify it as a city, capital, metropolis, or other habitable geographical location?

**Where to Look:** The Tail's name and description.

**Accept if:** The description contains keywords like "city", "capital", "town", "metropolis", or the name is a well-known location (e.g., "New York City").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Washington, D.C.`): "Washington, D.C. is the capital city of the United States..." — Hard Negative contrast: A hypothetical non-location entity like `Republican Party (United States)` would fail this check, as its description identifies it as a political party, not a place.

**Rationale:** This pattern enforces the basic semantic type constraint of the `diedIn` relation's object. While all provided candidates are locations, this serves as a foundational check to filter out incorrectly typed candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Birthplace Exclusion

**Signal:** [Negative] — A person's place of birth is a common distractor but is distinct from their place of death in the majority of cases in this dataset.

**Confidence:** [High] — In 4 out of 5 sample cases, the birthplace is presented as a hard negative, indicating it's a reliable disqualifying signal.

**Verification Type:** [Deterministic] — The existence of a `wasBornIn` edge is a direct, binary check.

**Verification Query:** Does a `(Head, wasBornIn, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** An edge of type `wasBornIn` exists from the Head to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Berkane`): For the query (`Zakaria Zerouali`, `diedIn`, ?), the head entity has the edge `wasBornIn -> Berkane`. — Correct answer contrast: The correct answer `Casablanca` has no `wasBornIn` edge from `Zakaria Zerouali`.

**Rationale:** People often move from their birthplace. While it's possible to die where one was born, it's a frequent source of false positives in knowledge graph completion. This pattern leverages the explicit `wasBornIn` relation as a strong negative signal.

### Pattern 3.2: Location of Work or Affiliation

**Signal:** [Positive] — People often die in a city where they have significant professional or personal affiliations, such as their workplace or the home of a team they play for.

**Confidence:** [High] — This pattern correctly identifies a strong connection for the correct answers in multiple samples (e.g., Pauli in Zürich, Zerouali in Casablanca). Its presence is a powerful positive indicator.

**Verification Type:** [Semantic] — This pattern looks for a general class of affiliation edges (`worksAt`, `playsFor`, `isAffiliatedTo`, etc.) which requires semantic interpretation.

**Verification Query:** Does the Head have an affiliation-type edge (e.g., `worksAt`, `playsFor`, `isAffiliatedTo`) to an organization that has an `isLocatedIn` edge to the Tail?

**Where to Check:** This is a 2-hop path: `Head -[affiliation]-> Organization -[isLocatedIn]-> Tail`.

**Accept if:** A path exists where the Head is linked to an organization, and that organization is located in the Tail city.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich`): `Wolfgang Pauli` has an edge `- worksAt -> \`ETH Zurich\``. The `Zürich` entity has an edge `- isLocatedIn_inv -> \`ETH Zurich\``, which signifies that `(ETH Zurich, isLocatedIn, Zürich)`. — Hard Negative contrast: For the query (`Cochin Haneefa`, `diedIn`, ?), the hard negative `Kochi` has no such 2-hop affiliation path, whereas the correct answer `Chennai` is a hub for the film industry he worked in (a General Knowledge signal).

**Rationale:** This structural pattern connects a person to a location via a mediating entity (an organization). It captures the strong real-world correlation between a person's long-term location and their primary place of work or major affiliation.

### Pattern 3.3: Shared Country of Citizenship

**Signal:** [Positive] — A person is more likely to die in a country of which they are a citizen than in a random foreign country, unless other strong factors are present.

**Confidence:** [Medium] — This is a good heuristic for filtering, but it has low discriminative power when all candidate cities are within the same country of citizenship, as seen in the `Arthur Woods` sample.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path involving `isCitizenOf` and `isLocatedIn`.

**Verification Query:** Does the Head have an `isCitizenOf` edge to a country entity, and does the Tail have an `isLocatedIn` edge to that same country entity?

**Where to Check:** A 2-hop path: `Head -[isCitizenOf]-> Country <-[isLocatedIn]- Tail`.

**Accept if:** The Head and Tail share a common country neighbor via `isCitizenOf` and `isLocatedIn` relations, respectively.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich`): `Wolfgang Pauli` has an edge `- isCitizenOf -> \`Switzerland\``. The `Zürich` entity has an edge `- isLocatedIn -> \`Switzerland\``. — Hard Negative contrast: A candidate like `Chennai` would not fire for `Wolfgang Pauli`, as `Chennai` is in `India`, not `Switzerland`.

**Rationale:** This pattern uses citizenship as a proxy for the most probable geographical area of life and death. It's a useful, broad filter, though it's less precise than specific work/affiliation locations.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Professional Hub

**Signal:** [Positive] — When direct structural links are absent, a person's profession can strongly suggest a location if that location is a major hub for the corresponding industry.

**Confidence:** [Medium] — This pattern is effective for certain professions (e.g., acting, politics) but is less reliable than direct structural evidence and requires external knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's profession listed in their description, is the Tail a widely recognized international or national center for that field?

**Where to Apply:** The Head's description (to find their profession) and general world knowledge about cities and industries.

**Accept if:** The Head's profession is strongly associated with the Tail city (e.g., an actress and Los Angeles, a politician and Washington D.C., a film director and Mumbai).

**Concrete Example:**
- For `[Positive]`: Principle: "Individuals in specialized professions often reside and pass away in the global or regional centers of those professions." — Correct answer type: `Mildred Harris` was an "American actress who appeared in over 70 films during the silent film era". `Los Angeles` is the historical and current center of the American film industry. — Hard Negative contrast: Her birthplace, `Cheyenne, Wyoming`, has no such connection to the film industry.

**Rationale:** This pattern provides a crucial fallback for entities like artists or historical figures where explicit `worksAt` links may be missing from the KG, but a strong, well-known connection between their career and a specific city exists.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first; a strong disqualifier for common false positives.      |
| 2    | 3.2        | Positive | High       | Semantic          | Primary positive structural signal; check for direct life-activity links.  |
| 3    | 4.1        | Positive | Medium     | Semantic          | Apply when direct structural links (3.2) are absent or non-discriminative. |
| 4    | 3.3        | Positive | Medium     | Deterministic     | Use as a broader filter or confirmation, especially to rule out foreign locations. |
| 5    | 2.1        | Positive | High       | Semantic          | A foundational type-check; has low discriminative power on its own.        |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-confidence negative pattern that effectively prunes the most common type of hard negative (the birthplace).
- **Pattern 3.2** is ranked second as it is the strongest and most precise positive structural signal, directly linking a person's life activities to a location via an organization.
- **Pattern 4.1** is ranked third to serve as a powerful fallback when the explicit structural links of Pattern 3.2 are not available. It captures strong real-world semantics that may not be encoded structurally.
- **Pattern 3.3** is ranked fourth because it is a much broader signal than work location. It is useful for coarse filtering but often fails to distinguish between plausible candidates within the same country.
- **Pattern 2.1** is ranked last because it is a basic type constraint that all plausible candidates will likely satisfy. Its role is to ensure semantic validity rather than to discriminate between strong candidates.