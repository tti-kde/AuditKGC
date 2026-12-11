# Relation Analysis: `owns`

## 1. Basic Properties

**Core Meaning:** The Head entity has a relationship of ownership, control, membership, or primary association (such as a home base) with the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Head Based In Tail

**Signal:** [Positive] — This pattern identifies cases where the `owns` relation signifies a "home base," such as a sports team being based in a city.

**Confidence:** [High] — A direct statement of location in the Head's definition is very strong evidence.

**Verification Type:** [Semantic] — This requires interpreting phrases like "based in" or "located in," which is a semantic task.

**Verification Query:** Does the Head's definition contain a phrase like "based in" or "located in" that is immediately followed by the Tail's entity name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description explicitly states it is based or located in the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ankara`): The Head `Gençlerbirliği S.K.`'s description is "Gençlerbirliği S.K. is a professional football club **based in Ankara, Turkey**...". — Hard Negative contrast: The Head's description does not mention being based in `Istanbul`.

**Rationale:** For entities like sports clubs, the `owns` relation is used in this dataset to link the club to its home city. The club's definition explicitly stating its location is the most direct evidence for this specific sense of the relation.

### Pattern 2.2: Tail Based In Head's Location

**Signal:** [Positive] — This pattern identifies ownership of assets (like airports or teams) by a governing body or a larger geographical entity (like a country).

**Confidence:** [High] — When the Tail's location is explicitly mentioned in its definition and aligns with the Head's name/scope, it's a strong indicator of ownership or jurisdiction.

**Verification Type:** [Semantic] — This requires parsing the Tail's definition for location phrases and matching them to the Head's name, which may require some normalization (e.g., "Puerto Rico" matches "Puerto Rico Ports Authority").

**Verification Query:** Does the Tail's definition contain a phrase like "located in" or "based in" followed by a location name that is identical to or contained within the Head's entity name?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's description explicitly states it is located within the geographical or administrative scope of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Luis Muñoz Marín International Airport`): The Tail's description is "Luis Muñoz Marín International Airport is a major international airport **located in Carolina, Puerto Rico**...". The Head is `Puerto Rico Ports Authority`. — Hard Negative contrast: The hard negative `Henry E. Rohlsen Airport` is described as "located on the island of St. Croix in the **U.S. Virgin Islands**," which does not match the Head's scope of "Puerto Rico".

**Rationale:** This pattern reliably identifies cases where an organization or piece of infrastructure (the Tail) falls under the jurisdiction or is considered part of a larger entity (the Head). The location information in the definition is a primary signal.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying `isLocatedIn` Relationship

**Signal:** [Negative] — The existence of an `isLocatedIn` relation between the Tail and Head is a strong indicator that `owns` is the incorrect relation, as these appear to be mutually exclusive in the dataset.

**Confidence:** [High] — This pattern reflects a clear modeling choice in the KG to separate geographical containment (`isLocatedIn`) from ownership/association (`owns`).

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between the two entities.

**Verification Query:** Does an `isLocatedIn` edge exist from the Tail entity to the Head entity?

**Where to Check:** The graph for an edge `(Tail, isLocatedIn, Head)`. This is equivalent to checking the Head's neighbors for `isLocatedIn_inv -> Tail`.

**Accept if:** The edge `(Tail, isLocatedIn, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`New York City`): The entity dictionary for `United States` would contain an `isLocatedIn_inv -> New York City` edge, meaning the disqualifying edge `(New York City, isLocatedIn, United States)` exists. — Correct answer contrast: For the correct answer `Boston Bulldogs (soccer)`, no such `isLocatedIn` edge to `United States` exists.

**Rationale:** This pattern is a powerful filter that removes candidates that are geographical subdivisions of the Head. For example, a country `owns` a team located within it, but it does not `own` a city located within it; the city `isLocatedIn` the country.

### Pattern 3.2: Shared Organizational Members

**Signal:** [Positive] — This pattern captures the "membership" sense of ownership, where a country "owns" part of an international organization by being a member.

**Confidence:** [Medium] — When it fires, it's a good signal, but it relies on the graph having rich information about partnerships and memberships for both entities.

**Verification Type:** [Semantic] — It requires matching entities across different, but semantically related, relation types (e.g., `dealsWith`, `owns_inv`).

**Verification Query:** Do the Head and Tail share common neighbors, where those neighbors are countries connected via relations indicating partnership or membership?

**Where to Check:** The 1-hop neighbors of the Head and Tail.

**Accept if:** The Head and Tail have a non-trivial number of shared neighbors that are countries, connected via relations like `dealsWith` or `owns_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`European Space Agency`): Head `Finland` has `dealsWith -> Germany`. Tail `European Space Agency` has `owns_inv -> Germany`. `Germany` is a shared neighbor indicating partnership. — Hard Negative contrast: The hard negative `Jyväskylä`'s neighbors (`Central Finland`, `JYP Jyväskylä`, etc.) have no overlap with the member countries of the `European Space Agency`.

**Rationale:** When a country and an international organization share many other countries as neighbors through partnership-style relations, it strongly implies the country is a member of that organization, which is one of the meanings of `owns` in this dataset.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Containment

**Signal:** [Positive] — This pattern provides the necessary world knowledge to connect a specific location (e.g., a city) to a broader one (e.g., a country), which is essential when a direct text match is not possible.

**Confidence:** [High] — The principle that an entity located in a city is also located in that city's country is fundamental and universally applicable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographic knowledge, is the location mentioned in the Tail's definition (e.g., "Boston, Massachusetts") a part of the territory represented by the Head entity (e.g., "United States")?

**Where to Apply:** This reasoning is applied when a textual pattern (like 2.2) finds a location in the Tail's definition that does not exactly match the Head's name.

**Accept if:** The location identified in the Tail's definition is geographically or administratively part of the Head entity.

**Concrete Example:**
- For `[Positive]`: Principle: "An entity is 'owned' by a country if it is based within that country's borders." — Correct answer type: For the query (`United States`, `owns`, `Boston Bulldogs (soccer)`), the team's definition says it is "based in Boston, Massachusetts". General knowledge confirms that Massachusetts is a state within the United States. — Hard Negative contrast: For a candidate like `London`, general knowledge confirms it is in the United Kingdom, not the United States.

**Rationale:** This pattern is crucial because entity definitions often provide specific locations (cities, states) while the query Head may be a larger region (a country). This general knowledge bridge is necessary to connect the specific evidence in the text to the broader query context.

### Pattern 4.2: Representation/Home Base

**Signal:** [Positive] — This pattern explains the specific, non-literal use of `owns` to mean "is the home base for" or "represents," particularly for sports teams and cities.

**Confidence:** [Medium] — This is a strong semantic pattern for specific entity types (teams, clubs) but is not universally applicable to all `owns` relations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a type of organization (e.g., a sports club) that is typically identified by a single home city, and is the Tail that city?

**Where to Apply:** When the Head is an organization (especially a sports team) and the Tail is a geographical location (especially a city).

**Accept if:** The Head is a type of entity known to have a "home city" and the Tail is a plausible candidate for that city.

**Concrete Example:**
- For `[Positive]`: Principle: "In this knowledge graph, a sports club 'owns' its home city." — Correct answer type: For the query (`Gençlerbirliği S.K.`, `owns`, `Ankara`), `Gençlerbirliği S.K.` is a football club, an entity type that has a home city. `Ankara` is a city and is indeed its home base. — Hard Negative contrast: A candidate like `Daniel Addo (footballer born 1987)` is a person, not a city, so a club cannot have a person as its home base.

**Rationale:** This pattern captures a specific convention within the knowledge graph where the `owns` relation is used to encode the strong representative bond between a team and its city. This reasoning is not based on literal ownership but on a common real-world association, making it a general knowledge pattern.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter candidates that are geographical parts of the Head. |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Head's definition explicitly states it is based in the Tail.      |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | When the Tail's definition explicitly states it is based in the Head.      |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fallback for 2.2, using world knowledge to link locations.            |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a fallback for 2.1, to identify team/city "home base" relationships.    |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | To identify "membership" relationships between countries and organizations.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is a high-confidence, deterministic negative filter that clarifies a key modeling distinction in the KG. Applying it first removes many common-sense but incorrect candidates.
- **Rank 2 & 3 (Patterns 2.1 & 2.2):** These are high-precision positive patterns based on direct textual evidence in entity definitions. They are ranked highly because they require no inference beyond parsing the provided text.
- **Rank 4 & 5 (Patterns 4.1 & 4.2):** These general knowledge patterns are essential extensions of the textual patterns. They are ranked below direct textual matches because they require external knowledge, but they are crucial for handling cases where names don't align perfectly or to understand domain-specific conventions (team/city).
- **Rank 6 (Pattern 3.2):** This structural pattern is ranked last as it addresses a specific, less frequent "membership" sense of the `owns` relation. It is a valuable fallback when location-based textual signals are not present, as seen in the `(Finland, owns, European Space Agency)` case.