# Relation Analysis: `owns`

## 1. Basic Properties

**Core Meaning:** The Head entity has a relationship of ownership, control, membership, or primary affiliation with the Tail entity. This relation is used broadly in the dataset, covering corporate ownership of assets, government authority over infrastructure, national membership in organizations, and sports teams' affiliation with their home city.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail City

**Signal:** [Positive] — This pattern indicates that the Head entity (an organization) is explicitly defined as being based in the Tail entity (a city), which is a strong signal for the `isBasedIn` sense of the `owns` relation.

**Confidence:** [High] — This is a direct textual match in the Head's definition, making it a very precise and reliable signal when it occurs.

**Verification Type:** [Deterministic] — The check is a direct substring match in the definition text, which has a binary outcome.

**Verification Query:** Does the Head's definition text contain the Tail's entity name, where the Tail is a city?

**Where to Look:** The Head entity's definition text and the Tail entity's name.

**Accept if:** The full name of the Tail entity appears as a substring within the Head entity's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ankara`): `Gençlerbirliği S.K.` definition: "Gençlerbirliği S.K. is a professional football club based in **Ankara**, Turkey, known for its presence in the Turkish Süper Lig and its passionate fan base." — Hard Negative contrast: "The definition of `Gençlerbirliği S.K.` does not contain the name 'Istanbul'."

**Rationale:** This pattern captures the "reversed" `isBasedIn` relationship that `owns` is sometimes used for in this dataset. When a team's official description explicitly names its home city, it's a very strong indicator of this specific type of affiliation.

### Pattern 2.2: Jurisdictional Match

**Signal:** [Positive] — This pattern suggests the Head is a geographically-scoped authority and the Tail is an asset located within that jurisdiction.

**Confidence:** [High] — This pattern is highly precise because it aligns the Head's operational scope (e.g., "Puerto Rico") with the Tail's physical location, a strong indicator of ownership by a public authority.

**Verification Type:** [Semantic] — It requires matching a location name from the Head's name to a location mentioned in the Tail's definition.

**Verification Query:** Does the Tail's definition mention a geographical location that is also part of the Head's name?

**Where to Look:** The Head entity's name and the Tail entity's definition.

**Accept if:** A significant location keyword (e.g., a country, state, or island name) from the Head's name is also found in the Tail's definition text describing its location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Luis Muñoz Marín International Airport`): Definition contains "...located in Carolina, **Puerto Rico**...". The Head is `Puerto Rico Ports Authority`. — Hard Negative contrast: "The definition of `Henry E. Rohlsen Airport` mentions 'U.S. Virgin Islands', which does not match 'Puerto Rico' from the Head's name."

**Rationale:** Government agencies and public authorities are often named for the region they serve and own assets within that region. This pattern effectively identifies candidates that fall under the Head's specific geographic jurisdiction.

### Pattern 2.3: Tail is an Organization or Infrastructure

**Signal:** [Positive] — This pattern helps distinguish plausible owned entities (like teams, agencies, airports) from simple geographical subdivisions (like cities), which are more likely related by `isLocatedIn`.

**Confidence:** [Medium] — This pattern has broad coverage across several senses of `owns` but is not always sufficient to distinguish the correct answer from other hard negatives of the same type (e.g., other airports).

**Verification Type:** [Semantic] — It requires interpreting the Tail's name and definition to classify its entity type.

**Verification Query:** Does the Tail's name or definition indicate it is a man-made organization or piece of infrastructure, rather than a natural or administrative geographical area?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "Airport", "Agency", "S.K.", "(soccer)", or its definition describes it as a team, company, organization, or facility.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Boston Bulldogs (soccer)`): Definition: "Boston Bulldogs (soccer) is a semi-professional **soccer team**..." — Hard Negative contrast: "The definition of `New York City` describes it as a 'bustling metropolis', which is a geographical area, not a specific organization or piece of infrastructure."

**Rationale:** The `owns` relation typically links a principal (like a country or company) to a specific, subordinate asset or affiliate. Geographical regions like cities are usually related by containment (`isLocatedIn`) rather than ownership. This pattern captures the correct entity type for the Tail.

### Pattern 2.4: Tail is a Person

**Signal:** [Negative] — This pattern identifies a clear type mismatch, as the `owns` relation in this dataset does not connect organizations or locations to people in this direction.

**Confidence:** [High] — It is a very reliable rule for disqualifying incorrect candidates, as owning a person is not a valid interpretation of this relation in a general knowledge context.

**Verification Type:** [Semantic] — It requires identifying an entity as a person based on its name format or definition.

**Verification Query:** Does the Tail's name or definition identify it as a person?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name has a common format for people (e.g., `(footballer born YYYY)`) or its definition explicitly states it is a person (e.g., "is a ... footballer").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Daniel Addo (footballer born 1987)`): Definition: "...is a Ghanaian professional **footballer** who plays as a defender." — Correct answer contrast: "The correct answer `Ankara` is a city, not a person."

**Rationale:** This is a strong ontological constraint. While a person can own things, an organization or location cannot `own` a person. This pattern prevents a common type of incorrect inference.

---

## 3. Structural Patterns

### Pattern 3.1: Head `isLocatedIn` Tail (Negative)

**Signal:** [Negative] — This pattern indicates that the relationship is simple location containment, which is a strong alternative to `owns` and thus evidence against it.

**Confidence:** [High] — The existence of a direct `isLocatedIn` edge is a deterministic and highly precise signal that a different, more specific relation already defines the connection.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a direct `isLocatedIn` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The graph contains the triple `(Head, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Osaka`): `Panasonic`: `- isLocatedIn -> \`Osaka\`` — Correct answer contrast: "The entity dictionary for `Panasonic` shows no `isLocatedIn` edge to the correct answer `Gamba Osaka`."

**Rationale:** If a company (Head) is located in a city (Tail), the relation is `isLocatedIn`. The `owns` relation implies a different type of control or affiliation. This pattern correctly disqualifies the city in favor of the team that the company owns, which is also located in that city.

### Pattern 3.2: Tail `isLocatedIn` Head (Negative)

**Signal:** [Negative] — This pattern indicates the Tail is a geographical part of the Head, a relationship better described by `isLocatedIn`. The `owns` relation in this dataset is used for more specific affiliations.

**Confidence:** [High] — Like 3.1, this is a deterministic graph check that provides a strong alternative explanation for the relationship between the entities, making `owns` unlikely.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a direct `isLocatedIn` edge exist from the Tail to the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** The graph contains the triple `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jyväskylä`): `Jyväskylä`: `- isLocatedIn -> \`Finland\`` — Correct answer contrast: "The entity dictionary for `European Space Agency` shows no `isLocatedIn` edge to the head `Finland`."

**Rationale:** When a country (Head) is the subject, its constituent cities (Tails) are related by `isLocatedIn`. The `owns` relation is reserved for other relationships, such as membership in an international agency or affiliation with a national team. This pattern effectively filters out the simple containment relationship.

---

## 4. General Knowledge Patterns

N/A — The `owns` relation, despite its semantic diversity, can be reliably constrained by the textual and structural patterns above. The negative structural patterns (3.1, 3.2) effectively handle the main ambiguity with the `isLocatedIn` relation, making a separate general knowledge pattern for this distinction redundant.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | When the Head is an organization and the Tail is a city.                   |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | When the Head is a geographically-scoped authority (e.g., "... Authority"). |
| 3    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always; strong disqualifier for `isLocatedIn` confusion.                   |
| 4    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always; strong disqualifier for `isLocatedIn` confusion.                   |
| 5    | 2.4        | [Negative] | [High]     | [Semantic]        | Always; strong disqualifier for entity type mismatch (person).             |
| 6    | 2.3        | [Positive] | [Medium]   | [Semantic]        | As a general positive signal when more specific patterns do not apply.     |

**Application order:** Apply patterns top-down. The high-confidence positive and negative patterns (Ranks 1-5) should be used first to identify clear matches or disqualifications. Pattern 2.3 (Rank 6) is a broader, more general pattern useful for identifying the correct *type* of candidate when the more precise signals are absent.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** Highest precision. A deterministic textual match in a definition is extremely strong evidence for the specific "is based in" sense of `owns`.
- **Rank 2 (Pattern 2.2):** Very high precision. It solves a specific, common ownership paradigm (public authority owning local infrastructure) with a clear, verifiable signal.
- **Ranks 3 & 4 (Patterns 3.1, 3.2):** These deterministic, negative structural patterns are ranked high because they cleanly resolve the most common ambiguity of the `owns` relation—its overlap with `isLocatedIn`. They are extremely effective at pruning incorrect candidates.
- **Rank 5 (Pattern 2.4):** A high-confidence negative pattern based on a fundamental ontological constraint (organizations don't own people). It is a simple and effective filter.
- **Rank 6 (Pattern 2.3):** This pattern is ranked last because it is the most general. While it correctly identifies the type of entity that can be owned, its confidence is lower because it may fire on multiple candidates (both correct and incorrect) of the same type. It serves as a good general filter when more precise signals are unavailable.