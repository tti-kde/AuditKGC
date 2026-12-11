# Relation Analysis: `isAffiliatedTo`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically an athlete) has a professional association with the Tail (an organization, typically a sports club or national team), often by having played for them at some point.

---

## 2. Textual Patterns

### Pattern 2.1: Type and Domain Match

**Signal:** [Positive] — This is a fundamental constraint; an affiliation can only exist between a person and an organization operating in the same domain (e.g., sport).

**Confidence:** [High] — This is a necessary condition for the relation to hold. A mismatch in entity type or domain is a strong disqualifier.

**Verification Type:** [Semantic] — This requires interpreting entity descriptions to identify types (person, organization) and domains (football, ice hockey).

**Verification Query:** Is the Head entity described as a person (e.g., "footballer", "goaltender") and the Tail entity as an organization (e.g., "club", "team"), and do their described domains of activity (e.g., "football", "ice hockey") match?

**Where to Look:** The entity descriptions for both the Head and the Tail.

**Accept if:** The Head's description identifies it as a person, the Tail's as an organization, and a keyword for a sport or domain (e.g., "football", "ice hockey") is present in both descriptions.

**Concrete Example:**
- For `[Positive]`: Correct answer (`New York Rangers` for head `Jacques Plante`): Head description: "Jacques Plante is a legendary Canadian ice hockey goaltender...". Tail description: "New York Rangers is a professional ice hockey team...". Both are typed correctly and share the "ice hockey" domain. — Hard Negative contrast: A hypothetical candidate like `Manchester United F.C.` ("professional football club") would be rejected due to the "ice hockey" vs. "football" domain mismatch.

**Rationale:** This pattern establishes the basic type and domain compatibility required for an affiliation. It is a powerful filter to eliminate candidates that are categorically incorrect, such as teams from a different sport or entities that are not organizations.

---

## 3. Structural Patterns

### Pattern 3.1: `playsFor` Link Exists

**Signal:** [Positive] — The `playsFor` relation is a specific type of affiliation, making its presence very strong evidence.

**Confidence:** [High] — If a player `playsFor` a team, they are definitionally affiliated with it. This pattern has extremely high coverage across the sample cases.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a `playsFor` edge exist from the Head to the Tail?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The graph contains the triple `(Head, playsFor, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`CFR Cluj` for head `Sergiu Buș`): "`Sergiu Buș`: - playsFor -> `CFR Cluj`" — Hard Negative contrast: For the same head, the hard negative `ACF Gloria Bistrița` does not have a `playsFor` edge from `Sergiu Buș` in the provided data.

**Rationale:** This pattern captures the most direct and explicit evidence of an affiliation. While some sample hard negatives also exhibit this link (likely due to data quality issues or the relation capturing a more nuanced concept than just "ever played for"), its presence for nearly all correct answers makes it the most important positive signal.

### Pattern 3.2: Birthplace Team Link

**Signal:** [Negative] — This pattern firing is evidence against the candidate, as it identifies a common type of plausible-but-incorrect guess.

**Confidence:** [Medium] — While not universally disqualifying, this pattern successfully identifies hard negatives in multiple sample cases by flagging an association that is geographic rather than professional.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path involving `wasBornIn` and `isLocatedIn` edges.

**Verification Query:** Does the Head have a `wasBornIn` edge to a location where the Tail has an `isLocatedIn` edge?

**Where to Check:** The `wasBornIn` neighbor of the Head and the `isLocatedIn` neighbor(s) of the Tail.

**Accept if:** There exists a location entity `L` such that the graph contains both `(Head, wasBornIn, L)` and `(Tail, isLocatedIn, L)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Accra Hearts of Oak SC` for head `Fred Benson`): "`Fred Benson`: - wasBornIn -> `Accra`" and "`Accra Hearts of Oak SC`: - isLocatedIn -> `Accra`". The pattern fires because both are linked to `Accra`. — Correct answer contrast: The correct answer `Lechia Gdańsk` is not located in `Accra`, so the pattern does not fire.

**Rationale:** This pattern identifies candidates that are associated with a player's birthplace but not necessarily their professional career. This is a frequent source of strong but misleading candidates, making this negative signal effective for discrimination.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Career Trajectory

**Signal:** [Positive] — This pattern provides a way to reason about likely affiliations when direct evidence is missing.

**Confidence:** [Low] — Player careers can be unpredictable, but this provides a reasonable heuristic for judging plausibility based on nationality and the prominence of different leagues.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's likely nationality (inferred from name) and the Tail's league/country, is the Tail a plausible team for the Head to be affiliated with?

**Where to Apply:** Infer the Head's nationality from their name and cultural context. Examine the Tail's name and description to determine its country and competitive level.

**Accept if:** The Tail team belongs to a league or country that is a common or known part of the career path for players of the Head's nationality (e.g., their home country's league, a major international league).

**Concrete Example:**
- For `[Positive]`: Principle: "An athlete's affiliations typically include teams from their country of origin and major international leagues they have played in." — Correct answer type: For `Sergiu Buș` (a Romanian name), candidate teams that are part of the Romanian football league system (like `CFR Cluj`) are plausible affiliations. — Hard Negative contrast: A team from a minor, unrelated league (e.g., a club from the Mongolian Premier League) would be implausible for a Romanian professional, unless specific career history is known.

**Rationale:** This pattern serves as a semantic fallback when textual descriptions are ambiguous (e.g., `Todd Simon`, `Bill Myerscough`) or structural links are missing (e.g., `Jacques Plante`). It uses common-sense reasoning about sports careers to assess plausibility, helping to filter out geographically or competitively improbable candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply as a prerequisite filter. A mismatch is a strong disqualifier. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as the primary source of positive evidence.                            |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to disqualify plausible-but-incorrect candidates, especially from birthplace. |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback or tie-breaker when stronger signals are absent or conflicting. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a fundamental prerequisite. If the entity types or domains do not match, no affiliation is possible. It is the most effective initial filter.
- **Pattern 3.1 is ranked second** as it provides the strongest and most direct positive evidence for an affiliation. Its presence is a near-certain indicator of a correct answer, despite some noise in the sample data.
- **Pattern 3.2 is ranked third** because it is a powerful negative signal that effectively prunes common false positives. It can override weaker positive signals by identifying candidates that are merely geographically plausible due to birthplace.
- **Pattern 4.1 is ranked last** as it is the most general and least precise. It is a useful fallback for reasoning about plausibility when direct textual or structural evidence is missing or ambiguous, but it should not override clearer signals from the higher-ranked patterns.