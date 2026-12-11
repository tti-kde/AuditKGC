# Relation Analysis: `livesIn`

## 1. Basic Properties

**Core Meaning:** The Head (a person) resides in the Tail (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Geographical Location

**Signal:** [Positive] — The `livesIn` relation requires the object to be a location; if the candidate is not a location, it cannot be a valid answer.

**Confidence:** [High] — This is a fundamental type constraint for the relation's object. An entity that is not a geographical place cannot be a residence.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition to identify keywords that confirm its type as a location.

**Verification Query:** Does the Tail's name or definition contain keywords indicating it is a geographical location (e.g., "city", "state", "country", "county", "region", "province")?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's description explicitly identifies it as a type of geographical location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Atlanta`): "Atlanta is a major city in the southeastern United States..." — Hard Negative contrast: The hard negative `Kellogg's` is described as a "multinational food manufacturing company," not a location.

**Rationale:** This pattern acts as a strong type filter, disqualifying candidates that are not geographical locations. The `livesIn` relation semantically requires a location as its object.

### Pattern 2.2: Head's Definition Mentions Tail Location

**Signal:** [Positive] — A direct mention of the location in the person's biographical summary is a very strong indicator of a significant connection, likely including residence.

**Confidence:** [High] — This is a form of direct textual evidence linking the Head and Tail, often referencing a role (like "Governor of New York") that implies residency.

**Verification Type:** [Semantic] — It requires matching the Tail's name (or a variant) within the Head's definition text.

**Verification Query:** Does the Head's definition text contain the name of the Tail entity?

**Where to Look:** The Head entity's description.

**Accept if:** The name of the Tail entity is present in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`New York City`): The Head, `Nelson Rockefeller`, is described as "the Governor of New York...". — Hard Negative contrast: The description of `Nelson Rockefeller` does not mention other candidate cities like `Washington, D.C.` or `Cleveland`.

**Rationale:** While not always present, a mention of the location in a person's biography (e.g., as a place of political office or major life events) is a strong signal of residency or a very close association.

---

## 3. Structural Patterns

### Pattern 3.1: Citizenship Implies Country Residence

**Signal:** [Positive] — A person's country of citizenship is a very common and often correct, if general, answer for their place of residence.

**Confidence:** [High] — This is a very precise pattern for identifying a country-level residence, especially for academics, scientists, and national figures where a specific city may not be the canonical answer.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `(Head, isCitizenOf, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** The edge `(Head, isCitizenOf, Tail)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): `Joseph M. Pettit`: `- isCitizenOf -> \`\_\_United States\`` — Hard Negative contrast: For the same query, the hard negative `Georgia (U.S. state)` has no `isCitizenOf` edge from `Joseph M. Pettit`.

**Rationale:** The `isCitizenOf` relation provides a strong, explicit link between a person and a country. In many cases, especially when more specific information is unavailable or less relevant, this is equivalent to a `livesIn` relationship at the national level.

### Pattern 3.2: Candidate is Not a Location Type

**Signal:** [Negative] — If a candidate entity lacks the typical structural connections of a geographical location, it is unlikely to be one.

**Confidence:** [High] — This pattern uses graph structure to perform a type check. Locations are hubs for events and other locations, and their absence is a strong negative signal.

**Verification Type:** [Deterministic] — It checks for the absence of a set of specific incoming edge types.

**Verification Query:** Does the Tail candidate have any incoming edges of type `isLocatedIn_inv`, `wasBornIn_inv`, `diedIn_inv`, or `livesIn_inv`?

**Where to Check:** The Tail entity's neighbor list for specific incoming relation types.

**Accept if:** The Tail has none of the specified location-related incoming edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Kellogg's`): `- created_inv -> \`\_\_Will Keith Kellogg\``, `- isLocatedIn -> \`\_\_Battle Creek, Michigan\``. It has no incoming edges like `wasBornIn_inv` or `diedIn_inv`. — Correct answer contrast: The correct answer `Battle Creek, Michigan` has `wasBornIn_inv`, `diedIn_inv`, and `isLocatedIn_inv` edges, confirming its status as a location.

**Rationale:** Geographical locations in the graph are structurally defined by containing other entities (`isLocatedIn_inv`), being the site of births (`wasBornIn_inv`) and deaths (`diedIn_inv`), and having residents (`livesIn_inv`). A candidate lacking all of these is almost certainly not a location and can be rejected.

### Pattern 3.3: Location of Workplace

**Signal:** [Positive] — The location of a person's workplace is a strong indicator of a place they are highly connected to, and is often their place of residence.

**Confidence:** [Medium] — This is a strong signal, but it can sometimes point to a past residence, a temporary work location, or a location that is more specific than the canonical answer (e.g., a city when the answer is the country).

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path in the graph.

**Verification Query:** Does the Head have a `worksAt` edge to an organization that, in turn, has an `isLocatedIn` edge to the Tail?

**Where to Check:** A two-hop path from Head: `(Head) -> worksAt -> (Organization) -> isLocatedIn -> (Tail)`.

**Accept if:** The specified path exists.

**Concrete Example:**
- For `[Positive]`: Hard Negative (`Cambridge, Massachusetts`): `Seth Lloyd`: `- worksAt -> \`\_\_Massachusetts Institute of Technology\``. `Massachusetts Institute of Technology`: `- isLocatedIn -> \`\_\_Cambridge, Massachusetts\``. This path makes `Cambridge, Massachusetts` a highly plausible (though in this case, incorrect) candidate. — Hard Negative contrast: For the same query, the hard negative `United Kingdom` has no such connecting path from an organization `Seth Lloyd` works at.

**Rationale:** People often live near where they work. This path provides a strong, structurally-grounded reason to consider a location as a potential residence.

### Pattern 3.4: Location of Alma Mater

**Signal:** [Positive] — The location where a person attended a university is a plausible, though often past, place of residence.

**Confidence:** [Low] — This signal is weaker than the workplace location, as it's more likely to refer to a historical location rather than a current residence. However, it still identifies a place of significant connection.

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path in the graph.

**Verification Query:** Does the Head have a `graduatedFrom` edge to an institution that, in turn, has an `isLocatedIn` edge to the Tail?

**Where to Check:** A two-hop path from Head: `(Head) -> graduatedFrom -> (Organization) -> isLocatedIn -> (Tail)`.

**Accept if:** The specified path exists.

**Concrete Example:**
- For `[Positive]`: Hard Negative (`New York City`): `Seth Lloyd`: `- graduatedFrom -> \`\_\_Rockefeller University\``. `Rockefeller University` is located in `Manhattan`, which has an `isLocatedIn` edge to `New York City`. — Hard Negative contrast: For the same query, the hard negative `United Kingdom` has no such connecting path from an institution `Seth Lloyd` graduated from.

**Rationale:** This pattern identifies locations where the Head spent a significant amount of time, making them plausible candidates for residence, especially if other signals are absent. It's less reliable for *current* residence than `worksAt`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausibility of Multiple High-Status Residences

**Signal:** [Positive] — This pattern helps to accept multiple, geographically diverse locations as correct for a certain type of person, even with sparse graph evidence.

**Confidence:** [Low] — This is a soft reasoning pattern for cases that lack other signals. It's useful for explaining multiple correct answers but has low predictive power on its own.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head described as a wealthy international figure (e.g., "businessman", "entertainer"), and are the candidate locations known as international hubs for finance, luxury, or leisure?

**Where to Apply:** Apply to Head entities described in terms of wealth or international business/fame. Evaluate Tail candidates based on their global reputation (e.g., Geneva, Marbella, Monaco, etc.).

**Accept if:** The Head's profile fits that of a high-net-worth individual, and the candidate Tail is a location known to attract such individuals.

**Concrete Example:**
- For `[Positive]`: Principle: "Wealthy international businesspeople often maintain multiple residences in different countries." — Correct answer type: For `John Magnier` ("Irish businessman"), having residences in `County Tipperary` (home base), `Marbella` (luxury resort), and `Geneva` (finance hub) is a plausible lifestyle. — Hard Negative contrast: This pattern doesn't exclude the containing countries (`Spain`, `Switzerland`), but it provides a rationale for accepting a set of specific, high-status cities that might otherwise seem unrelated.

**Rationale:** When textual and structural signals are absent, understanding the typical behavior of certain demographics (like international businesspeople) can explain why multiple, seemingly disconnected locations are all valid residences.

### Pattern 4.2: Distinguishing Residence from Life Event Location

**Signal:** [Negative] — This pattern uses world knowledge to be skeptical of a location if its only connection to the Head is a single, specific life event like birth or death.

**Confidence:** [Medium] — This is a useful heuristic for pruning candidates that are factually connected to the Head but not in the sense of `livesIn`. It's not high confidence because people can and do live where they were born or died.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the candidate location primarily famous in relation to the Head as their place of birth or death, rather than a place they inhabited for a significant period?

**Where to Apply:** Consider the historical context of the Head and Tail. This is especially relevant for historical figures.

**Accept if:** The candidate location is strongly and singularly associated with the Head's birth or death, and other locations are more famously associated with their life and work.

**Concrete Example:**
- For `[Negative]`: Principle: "A person's place of birth or death is not automatically their primary residence." — Hard Negative type: For `Abraham Lincoln`, `Washington, D.C.` is where he worked as President and was assassinated (`diedIn`). It is a hard negative for the general `livesIn` query, which is more strongly associated with his long-term home. — Correct answer contrast: `Springfield, Illinois` is famously known as Lincoln's home for many years before his presidency and is the correct answer.

**Rationale:** This pattern adds a layer of common-sense reasoning. While a person might live where they were born or died (e.g., Will Keith Kellogg), a location's fame as *only* the site of such an event, especially for a historical figure, makes it a less likely candidate for a general `livesIn` relation compared to a place they established a home.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out non-location candidates.                  |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply to confirm candidate is a location type.                      |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the candidate is a country and an `isCitizenOf` edge exists.          |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | When direct textual evidence links the person's bio to the location.       |
| 5    | 4.2        | [Negative] | [Medium]   | [Semantic]        | To down-rank candidates known only as a birth/death place.                 |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When a structural path through a workplace exists.                         |
| 7    | 3.4        | [Positive] | [Low]      | [Deterministic]   | When a structural path through an alma mater exists.                       |
| 8    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback for wealthy individuals when other signals are sparse.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.2, 2.1):** These are fundamental type-checking patterns. A candidate that is not a location is definitively incorrect. They are ranked highest for their near-perfect precision.
- **Rank 3 (3.1):** The `isCitizenOf` pattern is extremely reliable for predicting country-level residence, which is a common answer type in the samples.
- **Rank 4 (2.2):** Direct textual evidence in the Head's bio is very strong and ranks highly, just below the near-certain structural citizenship link.
- **Rank 5 (4.2):** This negative GK pattern is ranked next to prune common and plausible-but-wrong hard negatives (birth/death places), which improves precision before considering weaker positive signals.
- **Rank 6 & 7 (3.3, 3.4):** Workplace and alma mater paths are good positive signals but are ranked lower because they can point to past residences or be part of a location hierarchy that requires more reasoning. Workplace is ranked above alma mater as it's more likely to indicate a current residence.
- **Rank 8 (4.1):** This GK pattern is ranked last as it is the most speculative. It is a useful fallback to explain data-sparse cases but should only be used when no other patterns fire.