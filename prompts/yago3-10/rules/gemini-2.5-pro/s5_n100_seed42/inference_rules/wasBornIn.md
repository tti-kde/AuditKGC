# Relation Analysis: `wasBornIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) was born in the Tail entity (a location).

---

## 2. Textual Patterns

### Pattern 2.1: Nationality/Country Match

**Signal:** [Positive] — This pattern is positive because a person's stated nationality or country of origin in their description should match the country of their birthplace.

**Confidence:** [High] — This is a very reliable signal, as a person's birthplace is almost always located within their country of nationality, especially for non-immigrants.

**Verification Type:** [Semantic] — This requires interpreting demonyms (e.g., "Scottish," "Hungarian") and matching them to country names found in the location's description.

**Verification Query:** Does the Head's description contain a demonym or country name that matches the country mentioned in the Tail's description?

**Where to Look:** The Head entity's description for nationality keywords (e.g., "Scottish footballer", "Hungarian developer", "French-American") and the Tail entity's description for its location (e.g., "city in Scotland", "town in Hungary", "city in eastern France").

**Accept if:** A nationality/country from the Head's description corresponds to the country in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dundee`): The Head `Christian Dailly`'s description states he is a "footballer from Scotland". The Tail `Dundee`'s description states it is a "city located in Scotland". — Hard Negative contrast: The hard negative `Southampton` is described as a "port city located on the south coast of England", which does not match the Head's Scottish origin.

**Rationale:** This pattern effectively filters out candidate locations from incorrect countries. It is a strong prerequisite for a candidate to be considered correct.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Affiliation/Education Path

**Signal:** [Positive] — The existence of a shared organization (like a team or university) indicates a strong real-world connection between the person and the location, which could be the birthplace.

**Confidence:** [Medium] — This pattern is highly effective at identifying locations where a person has lived, studied, or worked. However, it doesn't distinguish the birthplace from later residences, leading to many valid hard negatives (e.g., places of work).

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have an edge (e.g., `isAffiliatedTo`, `playsFor`, `graduatedFrom`) to an entity that the Tail has an `isLocatedIn_inv` edge to?

**Where to Check:** The neighbor lists of the Head and Tail entities for a common neighbor, connected via an affiliation/education link from the Head and a location link to the Tail.

**Accept if:** A common neighbor `X` exists such that `(Head, {isAffiliatedTo/playsFor/graduatedFrom}, X)` and `(X, isLocatedIn, Tail)` are true.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kaunas`): `Šarūnas Jasikevičius`: `- isAffiliatedTo -> \`BC Žalgiris\`` and `Kaunas`: `- isLocatedIn_inv -> \`BC Žalgiris\``. — Hard Negative contrast: The hard negative `Klaipėda` has no common neighbors with `Šarūnas Jasikevičius`, making it a much less likely candidate than locations with a demonstrated strong association.

**Rationale:** This pattern captures a strong signal of association between a person and a place via a shared institutional link. While not exclusively indicative of a birthplace, its presence makes a candidate far more plausible than one without such a link.

### Pattern 3.2: Location Hub-ness (Degree)

**Signal:** [Negative] — This pattern fires on massive international hubs, which are less likely to be the specific birthplace compared to a more local town, especially when other plausible candidates exist.

**Confidence:** [Low] — This is a weak heuristic and should only be used as a tie-breaker. People are frequently born in large cities, but when choosing between a mega-hub and a smaller regional city that both fit other criteria, the smaller city is often the correct, more specific answer.

**Verification Type:** [Semantic] — Comparing node degrees requires context; "very high" is relative to the degrees of other candidates in the set.

**Verification Query:** Is the Tail entity's graph degree significantly higher (e.g., by an order of magnitude) than other plausible candidates?

**Where to Check:** The "Unique neighbors" count in the "Graph Property" section for the Tail and other candidates.

**Accept if:** The Tail's degree is exceptionally large compared to the average degree of other candidates that also satisfy higher-priority patterns (like Nationality Match).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Paris`): For the query `(Roger Guillemin, wasBornIn, ?)`, the candidate `Paris` has 970 neighbors. — Correct answer contrast: The correct answer `Dijon` has only 21 neighbors, and other plausible candidates in the same region like `Auxerre` (8) and `Mâcon` (9) also have low degrees. The massive degree of `Paris` suggests it's a global hub that attracts people, making it a less specific and less likely birthplace than the regional city `Dijon`.

**Rationale:** This pattern helps to penalize overly general or popular entities (like world capitals) that often appear as high-ranking false positives due to their high connectivity in the graph. It favors more specific, local candidates which are often the correct birthplace.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hometown Affiliation Principle

**Signal:** [Positive] — This pattern is positive because a person's earliest affiliations are often geographically close to their birthplace.

**Confidence:** [Medium] — This principle holds true often, especially for athletes' first clubs or individuals' undergraduate universities, but it's not universal. It serves as a powerful tie-breaker when a person has affiliations in multiple locations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head's career, is the shared affiliation between the Head and Tail likely to be one of the Head's first or most formative affiliations (e.g., youth team, first professional contract, undergraduate university)?

**Where to Apply:** This reasoning is applied to candidates that fire on the "Shared Affiliation/Education Path" (Pattern 3.2). It uses domain knowledge about the person's career trajectory to prioritize locations linked to early-life events.

**Accept if:** The shared organization is known from general knowledge to be the person's first major team, alma mater, or other early-career institution.

**Concrete Example:**
- For `[Positive]`: Principle: "Athletes often start their professional careers at a club in or near their hometown." — Correct answer type: For `(Christian Dailly, wasBornIn, Dundee)`, his first professional club was Dundee United F.C. This early-career affiliation strongly suggests `Dundee` as his birthplace. — Hard Negative contrast: His affiliation with `Southampton F.C.` was a later career move. General knowledge of his career path would deprioritize `Southampton` as a birthplace compared to `Dundee`.

**Rationale:** This pattern refines the structural "Shared Affiliation" signal by incorporating a temporal aspect from domain knowledge. It helps distinguish the birthplace from places the person moved to later in their career, addressing a key ambiguity.

### Pattern 4.2: Ontological Type Constraint

**Signal:** [Positive] — This pattern ensures the candidate is of the correct semantic type (a specific populated place).

**Confidence:** [High] — The `wasBornIn` relation has a strict ontological constraint: the object must be a specific location of birth, not an abstract region or a different entity type.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a specific populated place (e.g., a city, town) rather than a large-scale geographical region (e.g., a country, state) or another type of entity (e.g., a person)?

**Where to Apply:** The entity type of the Tail candidate. Look for keywords like "city," "town," or "commune" in the description.

**Accept if:** The Tail is described as a city, town, or other specific populated place suitable for a birthplace.

**Concrete Example:**
- For `[Positive]`: Principle: "The `wasBornIn` relation points to a specific populated place, not a large administrative region like a country." — Correct answer type: `Dijon` is described as a "city in eastern France," making it a valid candidate type. — Hard Negative contrast: A candidate like `France` would be a poor choice. While `(Roger Guillemin, isCitizenOf, France)` is true, `wasBornIn` requires a more specific location. The system should prefer city-level entities over country-level ones.

**Rationale:** This pattern enforces a fundamental selectional preference for the relation. It helps prune candidates that are semantically or ontologically inappropriate, ensuring that only valid types of locations are considered.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | --------------------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Semantic]        | Always apply first to filter candidates by country.                                                       |
| 2    | 4.2        | [Positive]            | [High]     | [Semantic]        | Always apply to ensure the candidate is a valid location type (city/town, not country/person).            |
| 3    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | Apply to rank candidates that pass the initial filters; presence of a shared affiliation is a strong signal. |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a tie-breaker when a person has shared affiliations with multiple locations (from Pattern 3.1).      |
| 5    | 3.2        | [Negative]            | [Low]      | [Semantic]        | Use as a final, low-confidence tie-breaker to penalize massive international hubs.                        |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 (Nationality/Country Match)** is ranked first because it is a high-precision filter based on explicit textual evidence that dramatically narrows the search space.
- **Pattern 4.2 (Ontological Type Constraint)** is ranked second as it's another high-precision filter that removes fundamentally incorrect candidate types.
- **Pattern 3.1 (Shared Affiliation/Education Path)** is third. It's the most powerful structural signal for identifying a strong person-place association, making it the best tool for ranking the remaining plausible candidates.
- **Pattern 4.1 (Hometown Affiliation Principle)** is ranked fourth because it is a semantic refinement of Pattern 3.1. It requires external knowledge to break ties when the structural signal alone is ambiguous.
- **Pattern 3.2 (Location Hub-ness)** is ranked last. It's a low-confidence heuristic based on a structural property (degree) and is only useful as a final tie-breaker when all other, more precise signals fail to produce a single best answer.