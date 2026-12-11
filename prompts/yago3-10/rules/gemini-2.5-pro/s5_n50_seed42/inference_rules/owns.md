# Relation Analysis: `owns`

## 1. Basic Properties

**Core Meaning:** The Head entity has a relationship of ownership, sponsorship, membership, or primary affiliation with the Tail entity. This is a heterogeneous relation, covering cases like a government authority owning infrastructure, a company sponsoring a sports team, a country being a member of an international organization, or a sports team being based in a city.

---

## 2. Textual Patterns

### Pattern 2.1: Head-Tail Location Match

**Signal:** [Positive] — This is a strong positive signal because ownership or primary affiliation is often constrained by geography; an entity named for a location is likely to own assets within that location.

**Confidence:** [High] — This pattern is highly reliable, especially for government authorities and infrastructure, as seen in the samples. It directly connects the owner's scope to the asset's location.

**Verification Type:** [Semantic] — This requires interpreting names and descriptions to identify and match geographic locations, which may not be simple string matches (e.g., matching a city to a province).

**Verification Query:** Does the Head entity's name or description contain a geographic location name that is also present in the Tail entity's name or description, or that geographically contains the Tail's location?

**Where to Look:** The Head entity's name and description, and the Tail entity's name and description.

**Accept if:** A location name (e.g., "Puerto Rico", "Ankara") is found in both the Head's identity/description and the Tail's location context.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ankara`): The Head entity `Gençlerbirliği S.K.` has a description containing "based in Ankara, Turkey." The Tail entity name is "Ankara". — Hard Negative contrast: For the hard negative `Istanbul`, the Head's description does not mention "Istanbul".

### Pattern 2.2: Tail is a Sports Team

**Signal:** [Positive] — This pattern identifies a common sense of the `owns` relation, where a company or a country has a sponsorship or affiliation relationship with a sports team.

**Confidence:** [Medium] — This is a good indicator for one subtype of the relation. Its confidence is medium because not all owners own sports teams, but if a candidate is a sports team, it's a plausible target for an owner like a company or country.

**Verification Type:** [Semantic] — Identifying a "sports team" requires recognizing keywords like "soccer", "S.K.", "F.C.", or mascot-style names from the entity name and description.

**Verification Query:** Does the Tail entity's name or description indicate that it is a sports team or club?

**Where to Look:** The Tail entity's name and description for keywords like "(soccer)", "S.K.", "Spurs", or phrases like "football club".

**Accept if:** The Tail entity is identified as a sports team.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Gamba Osaka`): The Tail's description is "Gamba Osaka is a professional football club...". — Hard Negative contrast: The hard negative `Osaka` is a city, its description starts with "Osaka is a bustling city in Japan...".

### Pattern 2.3: Head is a Sports Team and Tail is a City

**Signal:** [Positive] — This pattern captures the specific, inverted sense of "ownership" where a sports team is linked to its home city.

**Confidence:** [High] — When the entity types match (Head=Team, Tail=City), this is a very reliable indicator for this specific usage of `owns`, as it represents the team's home base.

**Verification Type:** [Semantic] — This requires identifying the entity types from their names and descriptions.

**Verification Query:** Does the Head entity's name or description indicate it is a sports team, and does the Tail entity's name or description indicate it is a city?

**Where to Look:** The Head and Tail entity names and descriptions.

**Accept if:** The Head is a sports team and the Tail is a city.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ankara`): The Head `Gençlerbirliği S.K.` is described as a "professional football club". The Tail `Ankara` is described as "the capital city of Turkey". — Hard Negative contrast: The hard negative `Daniel Addo (footballer born 1987)` is a person, not a city.

### Pattern 2.4: Negative: Tail is a Person

**Signal:** [Negative] — This is a strong negative signal because the `owns` relation in this knowledge graph does not apply to people; other relations like `playsFor` or `isAffiliatedTo` are used instead.

**Confidence:** [High] — It is highly unlikely for an organization or location to "own" a person in this context. Identifying a candidate as a person is a reliable disqualifier.

**Verification Type:** [Semantic] — Identifying a "person" involves looking for patterns like birth dates in the name, or descriptive terms like "footballer", "architect", etc., in the description.

**Verification Query:** Does the Tail entity's name or description indicate that it is a person?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains a disambiguator like "(footballer born 1987)" or the description identifies them as a person.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Daniel Addo (footballer born 1987)`): The name contains "(footballer born 1987)" and the description starts with "Daniel Addo ... is a Ghanaian professional footballer". — Correct answer contrast: The correct answer `Ankara` is a city, not a person.

---

## 3. Structural Patterns

### Pattern 3.1: Negative: Head is located in Tail

**Signal:** [Negative] — This is a strong negative signal because if an entity (Head) is located in a place (Tail), the relationship is `isLocatedIn`, not `owns`. For example, a company is located in a city; it doesn't own the city.

**Confidence:** [High] — This structural relationship typically precludes an `owns` relationship in the same direction. It's a reliable disqualifier.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Head entity have an `isLocatedIn` edge pointing to the Tail entity?

**Where to Check:** The Head entity's neighbor list for an outgoing `isLocatedIn` edge.

**Accept if:** An edge `Head -isLocatedIn-> Tail` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Osaka`): For the query `(Panasonic, owns, ?)`, the Head `Panasonic` has the edge `- isLocatedIn -> Osaka`. — Correct answer contrast: The correct answer `Gamba Osaka` does not have an incoming `isLocatedIn` edge from `Panasonic`.

### Pattern 3.2: Negative: Tail is a Sub-Location of Head

**Signal:** [Negative] — This is a strong negative signal for queries where the Head is a large geographic area (like a country). A country does not "own" its constituent cities in the same way it "owns" an affiliated organization. The relationship is `isLocatedIn`.

**Confidence:** [High] — This reliably filters out sub-locations, which are common hard negatives but represent a different kind of relationship (`isLocatedIn`) than `owns`.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Tail entity have an `isLocatedIn` edge pointing to the Head entity?

**Where to Check:** The Tail entity's neighbor list for an outgoing `isLocatedIn` edge to the Head.

**Accept if:** An edge `Tail -isLocatedIn-> Head` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jyväskylä`): For the query `(Finland, owns, ?)`, the hard negative `Jyväskylä` has the edge `- isLocatedIn -> Finland`. — Correct answer contrast: The correct answer `European Space Agency` does not have an `isLocatedIn -> Finland` edge.

### Pattern 3.3: Team's Home City Affiliation

**Signal:** [Positive] — This pattern captures the specific case where `(Head, isLocatedIn, Tail)` is evidence *for* `(Head, owns, Tail)`. This happens exclusively when a sports team (Head) "owns" its home city (Tail), representing a primary affiliation.

**Confidence:** [High] — This is a precise exception to the negative patterns (3.1, 3.2). When the entity types are Team and City, this structural link is a very strong confirmation.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Head entity have an `isLocatedIn` edge pointing to the Tail entity? (Note: This query is identical to 3.1, but the signal is positive due to entity types identified textually).

**Where to Check:** The Head entity's neighbor list for an outgoing `isLocatedIn` edge, or the Tail's list for an incoming `isLocatedIn_inv` edge.

**Accept if:** An edge `Head -isLocatedIn-> Tail` exists, and textual patterns have identified Head as a team and Tail as a city.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ankara`): For the query `(Gençlerbirliği S.K., owns, ?)`, the Tail `Ankara` has the edge `- isLocatedIn_inv -> Gençlerbirliği S.K.`, which is equivalent to `Gençlerbirliği S.K. -isLocatedIn-> Ankara`. — Hard Negative contrast: The hard negative `Istanbul` does not have an `isLocatedIn_inv` edge to `Gençlerbirliği S.K.`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Scope of Authority

**Signal:** [Positive] — This is a positive signal because, as a principle of world knowledge, organizations with geographically-bound names (like a "Ports Authority" for a specific place) operate on and own assets within that geography.

**Confidence:** [High] — This is a very reliable reasoning principle that holds true for government agencies, regional authorities, and geographically-named entities. It provides a robust way to find correct answers when structural signals are missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head an entity whose name specifies a geographic jurisdiction, and is the Tail an asset that, according to general knowledge, is located within that jurisdiction?

**Where to Apply:** The Head entity's name and the Tail entity's known real-world location.

**Accept if:** The Head's name defines a geographic scope (e.g., "Puerto Rico"), and the Tail is an asset (e.g., an airport) known to be located in that same geographic area.

**Concrete Example:**
- For `[Positive]`: Principle: "An authority named for a region owns assets within that region." — Correct answer type: The `Puerto Rico Ports Authority` owns airports like `Luis Muñoz Marín International Airport`, which is located in Puerto Rico. — Hard Negative contrast: Hard negatives like `Henry E. Rohlsen Airport` are located in the U.S. Virgin Islands, which is outside the Head's named jurisdiction.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.4        | [Negative] | [High]     | [Semantic]        | Always, as a primary filter. If the Tail is a person, it's almost certainly wrong. |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | When Head is not a sports team. Disqualifies candidates where `Head` is located in `Tail`. |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | When Head is a location. Disqualifies sub-locations as `owns` candidates.      |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Always. A strong positive signal when a location match is found.           |
| 5    | 3.3        | [Positive] | [High]     | [Deterministic]   | When Head is a team and Tail is a city. This is a specific, high-precision exception. |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | When Head's name implies a geographic scope (e.g., authorities, regional companies). |
| 7    | 2.3        | [Positive] | [High]     | [Semantic]        | Always. Helps identify the specific `Team -> City` ownership pattern.        |
| 8    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Always. Helps identify the `Owner -> Team` affiliation pattern.            |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.4, 3.1, 3.2) should be applied first to prune the candidate list. Then, apply the high-confidence positive patterns (2.1, 3.3, 4.1). Pattern 3.3 is ranked below the negative structural patterns because it represents a specific exception that should only be considered after the general rules are checked, typically guided by the textual typing patterns (2.2, 2.3). Lower-ranked patterns help confirm or provide evidence when higher-ranked ones are inconclusive.

**Priority rationale:**

- **Rank 1-3 (Negatives):** High-precision negative patterns (2.4, 3.1, 3.2) are ranked first because they can quickly and reliably eliminate incorrect candidates based on strong disqualifying evidence (wrong entity type or a conflicting `isLocatedIn` relationship).
- **Rank 4 (Location Match):** Pattern 2.1 is the highest-ranked positive pattern because a direct textual match on location is extremely strong evidence across multiple senses of the `owns` relation.
- **Rank 5 (Team's Home City):** Pattern 3.3 is ranked next. It's a highly precise structural pattern for a specific case. It acts as a powerful confirmation when textual patterns (like 2.3) suggest the `Team -> City` scenario, overriding the general negative signal of Pattern 3.1.
- **Rank 6 (GK Scope):** Pattern 4.1 is a semantic generalization of 2.1, making it a powerful fallback when a direct textual match is absent but the geographic relationship is known.
- **Rank 7-8 (Typing):** The textual typing patterns (2.3, 2.2) are ranked lower. They are crucial for identifying which sense of `owns` is active and guiding the application of structural patterns like 3.3, but they provide less direct evidence of the link itself compared to location matches.