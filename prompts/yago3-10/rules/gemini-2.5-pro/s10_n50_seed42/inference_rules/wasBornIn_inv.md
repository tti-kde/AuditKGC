# Relation Analysis: `wasBornIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) was born in the Head entity (a location).

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Person

**Signal:** [Positive] — The `wasBornIn_inv` relation connects a location to a person, so the candidate must be a person.

**Confidence:** [High] — This is a fundamental ontological requirement for this relation. Any non-person candidate is incorrect.

**Verification Type:** [Semantic] — It requires interpreting the definition to identify if the entity is described as a person (e.g., having a profession, gender, or personal history).

**Verification Query:** Does the Tail's definition describe a person?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The description identifies the entity as a person, often by stating their profession, nationality, or key life events.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Paul Bosvelt`): "Paul Bosvelt is a retired Dutch professional footballer who played as a midfielder for clubs such as FC Twente, Feyenoord, and Manchester City." — Hard Negative contrast: This pattern does not discriminate against the provided hard negatives, as they are also people. However, it would correctly reject a candidate like `Netherlands` (a country) or `Feyenoord` (a football club).

**Rationale:** This pattern acts as a basic type filter. While it doesn't distinguish between correct people and incorrect people, it is essential for pruning the search space of any candidates that are not people.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Country or Major Region

**Signal:** [Positive] — A person is often a citizen of or politically active in the country where they were born.

**Confidence:** [Medium] — This pattern is a strong indicator for creating a plausible candidate set, but it often lacks precision as many people (both correct and incorrect candidates) from a country will match.

**Verification Type:** [Deterministic] — This is a direct check for a shared neighbor between the Head and the Tail.

**Verification Query:** Does the Tail have an `isCitizenOf` or `isPoliticianOf` edge to an entity that the Head has an `isLocatedIn` edge to?

**Where to Check:** The 1-hop neighbors of the Head and the Tail entities.

**Accept if:** There exists a common neighbor `N` connected to the Head via `isLocatedIn` and to the Tail via `isCitizenOf` or `isPoliticianOf`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kevin Rudd`): `- isPoliticianOf -> \`Australia\`` — Head entity `Nambour` has the neighbor `- isLocatedIn -> \`Australia\``. — Hard Negative contrast: For the same query, the hard negative `Julie Bishop` also has the neighbor `- isPoliticianOf -> \`Australia\``, demonstrating that this signal helps identify a relevant pool of candidates but may not be sufficient to make the final selection.

**Rationale:** This pattern leverages the common real-world correlation between birthplace and nationality/civic participation. It is effective at filtering out candidates from entirely different parts of the world but is less effective within a single country.

### Pattern 3.2: Candidate Died in Head Location

**Signal:** [Negative] — If the knowledge graph already contains the fact that a person died in a location, it is less likely that the primary missing fact about them is that they were also born there.

**Confidence:** [High] — In the sample data, this pattern is a reliable indicator for hard negatives and does not appear for any correct answers.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a `diedIn` edge.

**Verification Query:** Does the Tail have a `diedIn` edge pointing to the Head entity?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** The triple `(Tail, diedIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Marshall Parker`): `- diedIn -> \`Seneca, South Carolina\`` — The Head entity is `Seneca, South Carolina`. — Correct answer contrast: The correct answers for this query, `John Wilson (soccer)` and `John Edwards`, do not have a `diedIn` edge pointing to `Seneca, South Carolina`.

**Rationale:** This pattern identifies a competing relationship. While not mutually exclusive in reality, in the context of knowledge graph completion, the presence of a `diedIn` fact often makes `wasBornIn` a less probable candidate for the single missing edge.

### Pattern 3.3: Affiliation with Organization Named After Head

**Signal:** [Positive] — People, especially athletes, are often affiliated with organizations (like sports clubs) named after their home city.

**Confidence:** [High] — When this pattern fires, it provides a very specific and strong link between the candidate and the head location. Its main limitation is low coverage.

**Verification Type:** [Semantic] — This requires a string match between the name of the affiliated organization and the name of the head location.

**Verification Query:** Does the Tail have an `isAffiliatedTo` or `playsFor` edge to an organization whose name contains the name of the Head entity?

**Where to Check:** The Tail's neighbors and the names of those neighbors.

**Accept if:** The Tail is connected to an entity `N` via `isAffiliatedTo` or `playsFor`, and the name of `N` contains the name of the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bekim Kuli`): `- isAffiliatedTo -> \`Besa Kavajë\`` — The name of the organization, "Besa Kavajë", contains the name of the Head entity, `Kavajë`. — Hard Negative contrast: The hard negative `Sali Berisha` is affiliated with `Democratic Party of Albania`, whose name does not contain "Kavajë".

**Rationale:** This pattern captures a very direct and explicit link. The name of a local team, university, or company often includes the city's name, making this a high-precision signal when available.

### Pattern 3.4: Candidate is a Location

**Signal:** [Negative] — The tail of `wasBornIn_inv` must be a person, not another geographical location.

**Confidence:** [High] — This is a strict ontological constraint. A location cannot be born in another location.

**Verification Type:** [Deterministic] — This is a direct check for edges that are characteristic of locations.

**Verification Query:** Does the Tail have an outgoing `isLocatedIn` edge?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** The Tail entity has one or more `isLocatedIn` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (hypothetical, e.g., `Texas`): `- isLocatedIn -> \`United States\`` — If `Texas` were a candidate, this edge would disqualify it. — Correct answer contrast: The correct answer `Jason Sasser` has no `isLocatedIn` edges; his edges include `isAffiliatedTo` and `hasGender`.

**Rationale:** This pattern provides a structural method to enforce the type constraint on the tail entity, filtering out any candidates that are themselves geographical places.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Name-based Nationality/Ethnicity Correlation

**Signal:** [Positive] — A person's name often suggests their ethnic or national origin, which typically correlates with their country of birth.

**Confidence:** [Medium] — This is a useful heuristic when structural signals are weak or absent. However, it is not universally reliable due to migration, cultural diversity, and naming conventions, so it should be used with caution.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of names and geography, does the Tail's name suggest an ethnicity or nationality consistent with the Head's location?

**Where to Apply:** The Tail's name and the Head's known country/region.

**Accept if:** The candidate's name is common or typical for the primary ethnicity/nationality of the country where the Head location is situated.

**Concrete Example:**
- For `[Positive]`: Principle: "Personal names often have strong correlations with geographic and cultural origins." — Correct answer type: For the query on `Doetinchem` (a city in the Netherlands), names like `Paul Bosvelt` and `Glenn Loovens` are recognizably Dutch, making them plausible candidates. — Hard Negative contrast: For the same query, a candidate named `Sali Berisha` (an Albanian name) would be considered less likely, providing a useful filter when structural data is sparse.

**Rationale:** This pattern mimics a common form of human reasoning used to estimate probability in the absence of hard facts. It is particularly useful for bootstrapping predictions for entities with few structural connections in the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates known to have died in the head location.          |
| 2    | 3.3        | [Positive] | [High]     | [Semantic]        | To strongly favor candidates affiliated with an org named after the head.  |
| 3    | 3.4        | [Negative] | [High]     | [Deterministic]   | To disqualify any candidate that is itself a location.                     |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | As a fundamental filter to ensure the candidate is a person.               |
| 5    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | To identify a pool of likely candidates from the same country/region.      |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when structural signals are sparse or non-discriminatory.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.2):** This is a high-precision negative pattern. Disqualifying a candidate based on a strong negative signal is one of the most effective ways to narrow the search space.
- **Rank 2 (P3.3):** This is the highest-precision positive pattern. An affiliation with a locally-named organization is a very strong, specific piece of evidence.
- **Rank 3 (P3.4) & Rank 4 (P2.1):** These are fundamental ontological filters. They ensure the candidate is of the correct type (person, not place). The negative structural check (P3.4) is slightly higher because it's a deterministic disqualification.
- **Rank 5 (P3.1):** This pattern is ranked lower because its precision is limited. While it effectively identifies a relevant pool of candidates (e.g., people from the same country), it often fails to distinguish the correct answer from hard negatives within that pool.
- **Rank 6 (P4.1):** This general knowledge pattern is the final fallback. It relies on heuristics about name origins, which is less reliable than concrete structural evidence from the graph. It is best used when other signals are absent.