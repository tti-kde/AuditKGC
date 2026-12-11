# Relation Analysis: `livesIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) resides in the Tail entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Organization

**Signal:** [Negative] — This is a type-mismatch; a person lives in a geographical location, not in an organization.

**Confidence:** [High] — This is a strong ontological constraint. The `livesIn` relation requires a location as its object.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to determine if it's an organization rather than a location.

**Verification Query:** Does the Tail's description identify it as a company, corporation, manufacturer, university, or other type of organization?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords like "company", "manufacturer", "university", "institute", "party", or "organization".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Kellogg's`): "Kellogg's is a multinational food manufacturing company..." — Correct answer contrast: The correct answer `Battle Creek, Michigan` is a city, not a company.

**Rationale:** This pattern enforces the correct semantic type for the tail entity. A person cannot `livesIn` a company, even if they work there. This reliably filters out incorrect candidates that are structurally close (e.g., via a `worksAt` or `created` link) but semantically invalid.

---

## 3. Structural Patterns

### Pattern 3.1: Work/Affiliation Location

**Signal:** [Positive] — People typically live near their primary place of work or political affiliation.

**Confidence:** [High] — This is a very strong indicator of current residence, especially for professionals, academics, and politicians.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have a `worksAt` or `isAffiliatedTo` edge to an organization, which in turn has an `isLocatedIn` edge to the Tail?

**Where to Check:** The 1-hop neighbors of the Head entity for `worksAt` or `isAffiliatedTo` relations, and the 1-hop neighbors of that resulting organization for an `isLocatedIn` relation.

**Accept if:** A path `Head -[worksAt|isAffiliatedTo]-> Organization -[isLocatedIn]-> Tail` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pittsburgh`): `Brian MacWhinney` `worksAt` -> `Carnegie Mellon University`. The `Pittsburgh` entity dictionary shows `isLocatedIn_inv` -> `Carnegie Mellon University`. — Hard Negative contrast: The hard negative `Colorado` is linked via a `worksAt` relation to `University of Denver`, but the `Carnegie Mellon` link points to the correct answer, demonstrating the signal's utility.

**Rationale:** This pattern connects a person's professional life to their likely place of residence. It is one of the most reliable ways to infer a person's current location, as seen with `Brian MacWhinney` in Pittsburgh and `Gunilla Carlsson` in Stockholm.

### Pattern 3.2: `graduatedFrom` Location

**Signal:** [Negative] — People often move away from their university location after graduation.

**Confidence:** [High] — While some people stay, it is very common to relocate for work after completing studies. This makes the university location a good negative predictor for current residence, unless a `worksAt` signal confirms they stayed.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path indicating a past location.

**Verification Query:** Does the Head have a `graduatedFrom` edge to an institution that is located in the Tail?

**Where to Check:** The 1-hop neighbors of the Head for a `graduatedFrom` relation, and the location of that institution.

**Accept if:** A path `Head -[graduatedFrom]-> Institution -[isLocatedIn]-> Tail` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Berkeley, California`): `Brian MacWhinney` `graduatedFrom` -> `University of California, Berkeley`. The `Berkeley, California` entity has an `isLocatedIn_inv` edge from `University of California, Berkeley`. — Correct answer contrast: The correct answer `Pittsburgh` is where `Brian MacWhinney` currently works, not where he graduated.

**Rationale:** This pattern identifies a location of past residence, which is often different from the current residence. It is a reliable way to disqualify candidates that represent a past phase of the person's life.

### Pattern 3.3: `wasBornIn` Location

**Signal:** [Negative] — In a mobile society, people frequently move away from their birthplace for education or work.

**Confidence:** [Medium] — This is a common pattern, but there are notable exceptions where people live and work in their hometown.

**Verification Type:** [Deterministic] — This pattern checks for a direct `wasBornIn` edge.

**Verification Query:** Does the Head have a `wasBornIn` edge pointing to the Tail?

**Where to Check:** The 1-hop neighbors of the Head entity.

**Accept if:** An edge `(Head, wasBornIn, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Lund`): `Gunilla Carlsson` `wasBornIn` -> `Lund`. — Correct answer contrast: The correct answer `Stockholm` is where her political party is based, indicating her current sphere of activity, not her birthplace.

**Rationale:** This pattern flags locations associated with a person's origin, which are often not their current residence. While not universally true (e.g., Will Keith Kellogg), it serves as a useful negative heuristic, especially when other signals (like `worksAt`) point elsewhere.

### Pattern 3.4: `diedIn` Location

**Signal:** [Negative] — The place of death is a location associated with the end of life, not necessarily the primary place of residence during their active life.

**Confidence:** [Medium] — Similar to `wasBornIn`, this is a common but not absolute heuristic. A person might die in their long-term home, but they could also die while traveling, in a hospital in a different city, or after retiring to a new location.

**Verification Type:** [Deterministic] — This pattern checks for a direct `diedIn` edge.

**Verification Query:** Does the Head have a `diedIn` edge pointing to the Tail?

**Where to Check:** The 1-hop neighbors of the Head entity.

**Accept if:** An edge `(Head, diedIn, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cambridge`): `Abram Samoilovitch Besicovitch` `diedIn` -> `Cambridge`. — Correct answer contrast: The correct answer `United Kingdom` is a broader region of which he was a citizen and where he lived, not just the specific city where he died.

**Rationale:** This pattern helps distinguish between a person's general area of residence and the specific location of their death. It's a moderately reliable signal that the location might be historical rather than a representation of their primary residence.

### Pattern 3.5: Overly Broad Location (Citizenship/Political)

**Signal:** [Negative] — The country a person is a citizen of or a politician in is often too general, and the `livesIn` relation seeks a more specific location like a city or state/province.

**Confidence:** [Medium] — This pattern is a heuristic for preferring more specific locations. It fails when the country is the only correct answer available in the KG, but it correctly filters out the country-level candidate in many cases where city/state answers are correct.

**Verification Type:** [Deterministic] — This pattern checks for a direct `isCitizenOf` or `isPoliticianOf` edge.

**Verification Query:** Is the Tail a country for which the Head has an `isCitizenOf` or `isPoliticianOf` relation?

**Where to Check:** The 1-hop neighbors of the Head entity.

**Accept if:** An edge `(Head, isCitizenOf, Tail)` or `(Head, isPoliticianOf, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Canada`): `Paul Martin` `isPoliticianOf` -> `Canada`. — Correct answer contrast: The correct answers `Montreal` and `Quebec` are more specific locations where he lives within the country he was a politician of.

**Rationale:** This pattern helps resolve ambiguity in geographic granularity. When a model proposes a country, this pattern provides negative evidence if that country is simply the person's nationality, pushing the model towards more specific sub-regions which are more likely to be the intended answer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Prefer Canonical Location Name

**Signal:** [Positive] — People typically describe their residence using a canonical city or town name, rather than a less common administrative division like a county or statistical area.

**Confidence:** [Medium] — This is a strong heuristic for usability and common sense but can fail if the KG's ground truth specifically uses a less common entity (e.g., a municipality).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a commonly known city or town, as opposed to an administrative region like a county, township, or "urban agglomeration"?

**Where to Apply:** Entity names and their descriptions. Compare candidates at different levels of a geographic hierarchy.

**Accept if:** The Tail is a city or town, and other competing candidates are administrative regions (e.g., county, agglomeration) that contain that city.

**Concrete Example:**
- For `[Positive]`: Principle: "When specifying a residence, city names are preferred over county names." — Correct answer type: `Pittsburgh` is a city and a common way to specify location. — Hard Negative contrast: `Allegheny County, Pennsylvania` is the county containing Pittsburgh; it is a valid but less common and less precise way for a person to state their residence.

**Rationale:** This pattern uses common-sense reasoning about how locations are specified to resolve ambiguity. When multiple geographically-related entities are candidates (e.g., a city and its containing county), this pattern favors the entity that is the most common and canonical referent for a place of residence.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | To find the most likely current residence based on work/political affiliation. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify a past location associated with education.                     |
| 3    | 2.1        | [Negative] | [High]     | [Semantic]        | To disqualify candidates that are organizations, not locations.             |
| 4    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | To provide negative evidence for a person's birthplace.                    |
| 5    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | To provide negative evidence for a person's place of death.                |
| 6    | 3.5        | [Negative] | [Medium]   | [Deterministic]   | To disqualify overly broad country-level candidates.                       |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To resolve ambiguity between city, county, and other administrative regions. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** The `worksAt` location is the most reliable, high-precision positive signal for a person's current residence.
- **Rank 2 (3.2):** The `graduatedFrom` location is a very reliable, high-precision negative signal for a *current* residence.
- **Rank 3 (2.1):** Enforcing the semantic type of the tail is a fundamental, high-precision filter that should be applied early.
- **Ranks 4 & 5 (3.3, 3.4):** `wasBornIn` and `diedIn` are useful negative heuristics that identify locations of interest but are less definitive about current residence than `worksAt` or `graduatedFrom`. They are ranked as medium confidence due to exceptions.
- **Rank 6 (3.5):** The "Overly Broad Location" pattern is a granularity filter. It's useful but ranked lower because sometimes the country-level is the correct answer, making it less precise than the patterns above it.
- **Rank 7 (4.1):** The "Prefer Canonical Name" pattern is a semantic tie-breaker. It's ranked last because it requires more nuanced reasoning than the structural patterns and is best used when more deterministic signals are absent or conflicting.