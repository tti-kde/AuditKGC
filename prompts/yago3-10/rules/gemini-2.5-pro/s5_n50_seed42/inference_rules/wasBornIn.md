# Relation Analysis: `wasBornIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) was born in the Tail entity (a geographical location, typically a city or town).

---

## 2. Textual Patterns

### Pattern 2.1: Nationality and Country Consistency

**Signal:** [Positive] — This is a strong positive signal because a person's stated nationality or country of origin almost always corresponds to the country where their birthplace is located.

**Confidence:** [High] — This is a fundamental constraint for the `wasBornIn` relation. Mismatches are very rare and usually indicate an error or a complex citizenship situation not captured by simple demonyms.

**Verification Type:** [Semantic] — This requires mapping a demonym (e.g., "Scottish", "Hungarian") to a country name ("Scotland", "Hungary"), which is an act of interpretation.

**Verification Query:** Does the Head's definition mention a demonym or country name that corresponds to the country mentioned in the Tail's definition?

**Where to Look:** The Head entity's definition for words indicating nationality (e.g., "Scottish footballer", "Hungarian developer", "French-American neuroscientist"). The Tail entity's definition for the country it is located in (e.g., "...city in Scotland", "...town in Hungary").

**Accept if:** The country implied by the Head's nationality matches the country where the Tail is located.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Christian Dailly` -> `Dundee`): Head's definition: "Christian Dailly is a retired professional footballer from **Scotland**...". Tail's definition: "Dundee is a city located in **Scotland**...". — Hard Negative contrast: For the hard negative `Southampton`, its definition states it is in "England", which mismatches the Head's origin of "Scotland".

**Rationale:** This pattern provides a highly reliable filter for eliminating candidate locations in the wrong country. It leverages explicit statements of origin and location that are fundamental to the entities' identities.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Location-Based Affiliation

**Signal:** [Positive] — This is a positive signal because people often have affiliations (e.g., attend university, play for a sports team) in or near their city of birth.

**Confidence:** [Low] — This pattern has low precision because it also frequently identifies cities where a person lived or worked later in life, which are common hard negatives. It is a good candidate generator but a poor discriminator on its own.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the knowledge graph.

**Verification Query:** Does the Head have an edge (such as `isAffiliatedTo`, `playsFor`, or `graduatedFrom`) to an entity `X`, for which the Tail also has an `isLocatedIn_inv` edge to `X`?

**Where to Check:** The Head's outgoing edges for affiliations and the Tail's incoming `isLocatedIn_inv` edges.

**Accept if:** A common neighbor `X` is found that satisfies the condition `Head -> [affiliation_rel] -> X <- [isLocatedIn_inv] <- Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Šarūnas Jasikevičius` -> `Kaunas`): The Head has an edge `isAffiliatedTo -> \`BC Žalgiris\``. The Tail `Kaunas` has an edge `isLocatedIn_inv -> \`BC Žalgiris\``. — Hard Negative contrast: For the hard negative `Klaipėda`, its `isLocatedIn_inv` neighbors (`BC Neptūnas`, `FK Atlantas`, etc.) are not found in the Head's affiliation list.

**Rationale:** This pattern identifies a concrete structural link between a person's life activities and a candidate location. While not exclusively indicative of a birthplace, the presence of such a link makes a candidate more plausible than one with no such connection. Its low confidence reflects that this link is common for non-birthplace cities as well.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Preference for Non-Metropolitan Birthplace

**Signal:** [Positive] — This pattern provides positive evidence for candidates that are not the primary metropolitan hub, especially when a major hub is also a candidate.

**Confidence:** [Medium] — This is a reliable heuristic based on common demographic and career trajectories, but it is not a universal rule and has exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires assessing the relative prominence of cities, which is an act of interpretation.

**Verification Query:** Is the Tail a regional city or town, rather than the primary national or international metropolis, especially when a major metropolis is present as a hard negative candidate?

**Where to Apply:** This reasoning is applied when comparing a set of candidate locations within the same country (as determined by Pattern 2.1). It involves judging the relative size and "hub" status of the cities.

**Accept if:** The Tail is a smaller or less central city compared to other hard negative candidates that are major economic or cultural capitals.

**Concrete Example:**
- For `[Positive]`: Principle: "Prominent individuals often migrate from smaller home towns to major metropolitan centers for career opportunities. Thus, their birthplace is often a smaller city, while their work affiliations are in larger hubs." — Correct answer type: A city like `Dundee` is a plausible birthplace for `Christian Dailly`, a Scottish footballer. — Hard Negative contrast: Major hubs like `Glasgow` and `Edinburgh` are common career destinations for successful Scots, making them statistically less likely to be the birthplace compared to other Scottish cities when both types of candidates are present.

**Rationale:** This pattern helps to resolve ambiguity between a person's birthplace and the major cities they are associated with through their career. It correctly favors smaller cities like `Independence, Missouri` (for Jim Butcher) or `Eger` (for Gábor Szilágyi) over major hubs like `Chicago` or `Budapest` that are more likely to be career destinations.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | Positive | High       | Semantic          | Always apply first as a high-precision filter to ensure country consistency.                              |
| 2    | 4.1        | Positive | Medium     | Semantic          | Apply as a primary tie-breaker between same-country candidates, favoring non-metropolitan locations.      |
| 3    | 3.1        | Positive | Low        | Deterministic     | Apply last. Use as a weak confirmation signal if it supports a higher-ranked pattern, but distrust if it conflicts. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-confidence filter based on explicit textual evidence. Ensuring the person's nationality matches the location's country is the most reliable first step.
- **Pattern 4.1 is ranked second** because it is a powerful and broadly applicable heuristic for this specific relation. It effectively distinguishes likely birthplaces from likely career locations, which is a common source of ambiguity that structural patterns alone cannot resolve. It correctly guides inference in several sample cases where other signals are weak.
- **Pattern 3.1 is ranked last** due to its low precision. While it finds a valid structural link, it frequently identifies cities where a person has worked or lived, not necessarily where they were born. It is a noisy signal that can easily point to hard negatives (e.g., `Budapest` for `Gábor Szilágyi`), so it must be subordinate to other, more reliable patterns.