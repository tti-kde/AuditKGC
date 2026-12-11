# Relation Analysis: `isAffiliatedTo`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically a footballer) has a professional association with the Tail (an organization, typically a football club or national team).

---

## 2. Textual Patterns

### Pattern 2.1: Incorrect Entity Type in Description

**Signal:** [Negative] — This pattern identifies candidates that are fundamentally the wrong type of entity (e.g., a city instead of a club), making them invalid answers.

**Confidence:** [High] — An entity's description of itself as a non-organization is a definitive disqualifier.

**Verification Type:** [Semantic] — This requires interpreting the meaning of the description, not just keyword matching.

**Verification Query:** Does the Tail's description identify it as a type of entity other than a sports club or organization, such as a geographical location?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The description contains phrases that clearly define the entity as a non-organization (e.g., "is the capital city of") and lacks terms like "club," "team," or "FC."

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Adelaide City`): "Adelaide City is the capital city of South Australia, known for its vibrant arts and culture scene, beautiful parklands, and historic architecture." — Correct answer contrast: The description for the correct answer `Adelaide United FC` is "Adelaide United FC is a professional soccer club based in Adelaide, South Australia...", which correctly identifies it as a sports organization.

**Rationale:** This pattern is highly reliable for filtering out incorrect candidates that arise from name ambiguity (e.g., a club named after a city). If the entity's own description defines it as something other than a sports organization, it cannot be a correct answer for an affiliation relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Existing `playsFor` Edge

**Signal:** [Positive] — The existence of a `playsFor` edge is direct, explicit evidence of a professional affiliation.

**Confidence:** [High] — The `isAffiliatedTo` relation is a superset of the `playsFor` relation. If a person plays for a team, they are affiliated with it. This pattern is correct in the vast majority of observed cases.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge type in the graph.

**Verification Query:** Does an edge `(Head, playsFor, Tail)` exist in the graph?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Tail entity appears in the Head's neighbor list with the relation `playsFor`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eintracht Frankfurt` for head `Jürgen Grabowski`): `- playsFor -> Eintracht Frankfurt` — Hard Negative contrast: For the hard negative `1. FC Kaiserslautern`, the Head's (`Jürgen Grabowski`) neighbor list does not contain an entry `- playsFor -> 1. FC Kaiserslautern`.

**Rationale:** This is the most direct and reliable structural signal. The `playsFor` relation is a specific type of affiliation, making its presence a strong indicator that the more general `isAffiliatedTo` relation also holds. It covers the majority of correct answers across all samples.

### Pattern 3.2: Shared Affiliated Players with Known Club

**Signal:** [Positive] — This pattern identifies candidates that are structurally similar to clubs the Head is already known to be affiliated with, suggesting a likely but unstated connection.

**Confidence:** [Medium] — This is a strong indicator of affiliation within the same football ecosystem (e.g., same league or city), but it is less direct than a `playsFor` edge and can have some noise. It serves as a good fallback.

**Verification Type:** [Semantic] — It requires assessing a "significant" overlap in shared neighbors, which is an interpretive judgment rather than a binary check.

**Verification Query:** Does the Tail share a significant number of `isAffiliatedTo_inv` neighbors (i.e., affiliated people) with an organization that the Head has a `playsFor` edge to?

**Where to Check:** The 2-hop path: `Head --playsFor--> [Organization_X]` and `Tail --isAffiliatedTo_inv--> [Shared_Person] <--isAffiliatedTo_inv-- [Organization_X]`.

**Accept if:** There exists an organization `X` where `(Head, playsFor, X)` is true, and the set of neighbors of `X` via `isAffiliatedTo_inv` has a large intersection with the set of neighbors of the Tail via `isAffiliatedTo_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`C.S.D. Municipal` for head `Gustavo Adolfo Cabrera`): The Head has an edge `playsFor -> C.S.D. Comunicaciones`. `C.S.D. Comunicaciones` has a neighbor `- isAffiliatedTo_inv -> 'Jorge Rodas'`. The Tail candidate `C.S.D. Municipal` also has a neighbor `- isAffiliatedTo_inv -> 'Jorge Rodas'`. These two clubs share many such neighbors, indicating they operate in the same football environment. — Hard Negative contrast: The hard negative `C.D. Suchitepéquez` shares far fewer affiliated players with `C.S.D. Comunicaciones`, indicating a weaker structural connection.

**Rationale:** This pattern captures implicit relationships between clubs. Players, coaches, and staff often move between teams in the same league. A high degree of shared personnel between a candidate club and a club the Head has played for suggests the candidate is a plausible affiliation, covering cases where a direct `playsFor` edge is missing.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Plausibility

**Signal:** [Positive] — This pattern favors candidates that are geographically consistent with a player's career, which is a common real-world constraint.

**Confidence:** [Low] — While players often stay within a specific country's league or play for their national team, international transfers are common. This is a weak heuristic, best used when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's nationality or the location of their other known affiliated clubs, is the Tail a geographically plausible affiliation?

**Where to Apply:** Infer the Head's primary country of activity from their known affiliations (via `playsFor` edges). Check if the Tail is the national team of that country or a club located in that country.

**Accept if:** The Tail is a national team that matches the Head's likely nationality, or it is a club located in a country where the Head has multiple other known affiliations.

**Concrete Example:**
- For `[Positive]`: Principle: "A footballer's career is often centered on their home country's league and national team." — Correct answer type: For `Gustavo Adolfo Cabrera`, who has numerous affiliations with Guatemalan clubs, the candidate `Guatemala national football team` is a highly plausible affiliation. — Hard Negative contrast: The candidate `Costa Rica national football team` is less plausible for a Guatemalan player without specific evidence of a career link to Costa Rica.

**Rationale:** This pattern uses common-sense domain knowledge about how football careers are structured. It provides a useful, albeit weak, signal to prioritize more likely candidates when strong structural evidence from the graph is unavailable or ambiguous. It helps filter out geographically improbable affiliations.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to definitively reject candidates of the wrong entity type. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as the primary positive signal; its presence is strong evidence.     |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback if Pattern 3.1 does not fire.                          |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a weak heuristic when no structural patterns provide a clear signal. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-confidence exclusion rule. Correctly identifying and removing invalid entity types is the most precise first step.
- **Pattern 3.1 is ranked second** as it is the most reliable and direct positive evidence available in the graph. Its deterministic nature makes it highly precise.
- **Pattern 3.2 is ranked third** because it is a powerful structural heuristic that covers cases missed by 3.1, but its semantic nature (requiring a "significant" overlap) makes it slightly less precise than a direct edge check.
- **Pattern 4.1 is ranked last** as it relies on general world knowledge rather than explicit graph structure. It is the least precise signal and should only be used to break ties or provide weak evidence when all other patterns fail.