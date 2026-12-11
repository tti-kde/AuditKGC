# Relation Analysis: `hasWonPrize_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a prize, award, or honor, and the Tail is a person or entity that has received it.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Person

**Signal:** [Positive] — The vast majority of prizes are awarded to individual people.

**Confidence:** [Medium] — This is a strong heuristic, but some awards can be given to organizations, groups, or even creative works. It effectively filters out invalid entity types like geographical locations.

**Verification Type:** [Semantic] — This requires interpreting the description to identify human-related roles, pronouns, or life events, rather than matching a fixed set of strings.

**Verification Query:** Does the Tail's description or name indicate it is a person?

**Where to Look:** The Tail's description and name.

**Accept if:** The description contains a profession (e.g., "actor", "novelist", "physicist"), a pronoun ("he", "she"), or biographical details ("born in"), or the name includes a personal title.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jack Thompson (actor)`): "Jack Thompson (actor) is an Australian actor known for his versatile performances..." — Hard Negative contrast: `Czech Republic national under-18 football team` is described as a "youth national football team," which is an organization, not an individual person.

**Rationale:** This pattern acts as a basic type check. Since most prizes are awarded to individuals, confirming the candidate is a person is a fundamental first step that filters out many incorrect entity types.

### Pattern 2.2: Domain Keyword Match

**Signal:** [Positive] — A recipient of a prize must be active in the domain for which the prize is awarded.

**Confidence:** [High] — This is a core logical constraint of the relationship. A literary prize is won by a writer, a science prize by a scientist, etc.

**Verification Type:** [Semantic] — This requires matching concepts between the prize's domain and the recipient's profession (e.g., "literary" and "novelist").

**Verification Query:** Does the Tail's description contain keywords that align with the domain or field mentioned in the Head's description?

**Where to Look:** The Head's description for the prize domain (e.g., "literary", "physics", "military") and the Tail's description for their profession or field of work.

**Accept if:** A domain keyword from the Head's description (e.g., "literary") corresponds to a role keyword in the Tail's description (e.g., "novelist", "author", "poet").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alan Hollinghurst` for `Man Booker Prize`): Head description: "...prestigious literary award...". Tail description: "...award-winning British novelist and poet...". The domain "literary" matches the profession "novelist and poet". — Hard Negative contrast: For the `Logie Awards` ("Australian television industry"), the hard negative `Czech Republic national under-18 football team` is a "football team," which has no connection to the "television industry."

**Rationale:** This pattern enforces a strong logical consistency between the prize and the winner. It is highly effective at eliminating candidates who, while perhaps famous, are not active in the specific field of the award.

### Pattern 2.3: Name Suffix Indicates Type

**Signal:** [Positive] — A disambiguation suffix in an entity's name is a direct, explicit statement of its primary role.

**Confidence:** [High] — When present, this suffix is a very reliable indicator of the entity's type and field, often added to the knowledge graph specifically to resolve ambiguity.

**Verification Type:** [Deterministic] — This pattern relies on a literal string match for a suffix in the entity's name.

**Verification Query:** Does the Tail's name contain a disambiguation suffix (e.g., "(actor)", "(novelist)", "(SS officer)") that matches the domain of the Head prize?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains a parenthetical suffix that aligns with the Head prize's domain (e.g., `(actor)` for a film award, `(SS officer)` for a WWII German military medal).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Albert Frey (SS officer)` for `Infantry Assault Badge`): The Tail's name is "`Albert Frey (SS officer)`". The suffix `(SS officer)` directly aligns with the Head's domain as a "military decoration awarded to German Army soldiers during World War II." — Hard Negative contrast: For the same query, the hard negative `Helmuth Schreiber` has no such disambiguating suffix in his name, making his role less immediately obvious from the name alone.

**Rationale:** Disambiguation suffixes are high-precision metadata embedded in entity names. This pattern leverages that explicit information to strongly verify a candidate's suitability for a prize in a specific, sometimes narrow, domain.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate has won a similar prize

**Signal:** [Positive] — Winning one prize from a specific family or series makes it much more likely that a person has won other, similar prizes.

**Confidence:** [High] — This is a very strong signal for discriminating between plausible candidates, as prize-winning is often clustered.

**Verification Type:** [Semantic] — "Similar" can be judged by textual similarity of prize names, which is a strong proxy for being in the same category.

**Verification Query:** Does the Tail candidate have an outgoing `hasWonPrize` edge to an entity whose name is textually similar to the Head entity's name?

**Where to Look:** The Tail's outgoing `hasWonPrize` neighbors.

**Accept if:** The Tail has an edge `hasWonPrize -> P`, where `P` is another prize, and the name of `P` shares a key component with the name of the Head prize (e.g., `Booker Prize` vs. `Man Booker Prize`, or `Pulitzer Prize` vs. `Pulitzer Prize for Fiction`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Graham Swift` for `Man Booker Prize`): `Graham Swift` has the neighbor `- hasWonPrize -> \`Booker Prize\``. The name "Booker Prize" is highly similar to the Head "Man Booker Prize". — Hard Negative contrast: `Doris Lessing`, a hard negative for the same query, has won the `Nobel Prize in Literature`, which is in the same broad domain but does not share a name component, making the signal weaker than for `Graham Swift`.

**Rationale:** This pattern identifies candidates who are not just in the right domain, but are recognized by the same or closely related awarding bodies. This is an extremely precise method for ranking highly plausible candidates.

### Pattern 3.2: Tail's Relational Profile Matches Prize Domain

**Signal:** [Positive] — The types of relationships an entity has are a strong indicator of its profession, which must align with the prize's domain.

**Confidence:** [Medium] — This is a good heuristic for entity typing, especially when textual descriptions are sparse or ambiguous. It's less direct than a keyword match but has broader applicability.

**Verification Type:** [Semantic] — This pattern requires a mapping from a prize domain (e.g., "science") to a set of characteristic relations (e.g., `worksAt`, `hasAcademicAdvisor`).

**Verification Query:** Does the Tail candidate have outgoing edges of a relation type that is characteristic of the Head prize's domain?

**Where to Check:** The Tail's list of outgoing relations.

**Accept if:** The Tail's relations match the expected profile for the prize domain. For example:
- Literary prize: Tail has `influences`, `influences_inv`, or `created` edges.
- Science prize: Tail has `worksAt`, `graduatedFrom`, or `hasAcademicAdvisor` edges.
- Acting prize: Tail has `actedIn` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`J. M. Coetzee` for `Man Booker Prize`): The `Man Booker Prize` is a literary award. `J. M. Coetzee` has numerous `influences_inv` edges, such as `- influences_inv -> \`Daniel Defoe\``, which is characteristic of an author. — Hard Negative contrast: For the `Logie Awards` (television), the hard negative `Czech Republic national under-18 football team` has `playsFor_inv` edges, a profile that clearly indicates a sports team, not an actor.

**Rationale:** An entity's "relational fingerprint" provides strong clues about its fundamental type and role in the world. This pattern uses that structural information to verify that the candidate's role aligns with the prize's domain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Entity Type

**Signal:** [Positive] — This pattern enforces a basic sanity check that the candidate is of a type that can, in principle, receive an award.

**Confidence:** [High] — This is a fundamental ontological constraint that can override spurious data associations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity of a type that can receive an award (e.g., a person, an organization), as opposed to a type that cannot (e.g., a geographical province, a concept)?

**Where to Apply:** The entity type of the Tail, inferred from its name and description.

**Accept if:** The Tail is a person, a group of people (like a band or team), an organization, or a specific creative work. Do not accept if it is a geographical feature, an abstract concept, or a species, unless the prize is specifically for that category.

**Concrete Example:**
- For `[Positive]`: Principle: "Prizes for scientific achievement are awarded to people or research groups, not to administrative regions." — Correct answer type: For the `Flavelle Medal` ("contributions to biological science in Canada"), a person like `Anthony Pawson` ("Canadian biochemist") is a plausible recipient. — Hard Negative contrast: The entity `Arkhangai Province` ("landlocked province in central Mongolia") is not a plausible recipient for a science medal, even if the dataset erroneously lists it as a correct answer. This pattern serves to correct such data errors.

**Rationale:** This pattern uses common-sense reasoning to filter out candidates that are nonsensical, regardless of what the local graph structure or text might suggest. It is particularly useful for improving robustness against data quality issues.

### Pattern 4.2: Geographic/National Scope

**Signal:** [Positive] — Many prizes are explicitly limited to a specific country or region.

**Confidence:** [High] — When a prize's description specifies a nationality or location, it acts as a powerful and precise filter.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail candidate's nationality or primary location of work, as inferred from its description, graph neighbors (`isCitizenOf`), or general knowledge, match the geographic scope mentioned in the Head prize's description?

**Where to Apply:** Match geographic adjectives in the Head's description (e.g., "Australian", "Canadian", "German", "United States") with the Tail's nationality or location.

**Accept if:** The Head's description specifies a country, and the Tail is known to be a citizen of, a native of, or primarily active in that country.

**Concrete Example:**
- For `[Positive]`: Principle: "Prizes for a national industry are awarded to participants in that industry." — Correct answer type: For the `Logie Awards` ("Australian television industry awards ceremony"), an Australian actor like `Jack Thompson (actor)` is a valid candidate. — Hard Negative contrast: For the same query, the `Czech Republic national under-18 football team` is not Australian and therefore an invalid candidate for an Australian-specific award.

**Rationale:** This pattern leverages explicit constraints in the prize's definition to dramatically narrow the field of plausible candidates. It is often one of the most discriminative signals available.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.2        | [Positive] | High       | Semantic          | When the prize description specifies a nationality or region.              |
| 2    | 2.2        | [Positive] | High       | Semantic          | Always; match prize domain (e.g., "literary") to winner's role ("author"). |
| 3    | 3.1        | [Positive] | High       | Semantic          | When a candidate has won other prizes; check for similar prize names.      |
| 4    | 2.3        | [Positive] | High       | Deterministic     | When a candidate's name has a disambiguation suffix (e.g., "(actor)").     |
| 5    | 3.2        | [Positive] | Medium     | Semantic          | To infer a candidate's role from its graph relations (e.g., `actedIn`).    |
| 6    | 2.1        | [Positive] | Medium     | Semantic          | As a general filter to ensure the candidate is a person.                   |
| 7    | 4.1        | [Positive] | High       | Semantic          | As a final sanity check to exclude nonsensical entity types (e.g., a province). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Rank 1 (4.2 - Geographic Scope):** This is ranked first because when a prize has a national scope (e.g., "Australian"), it's an extremely precise, non-negotiable filter.
-   **Rank 2 (2.2 - Domain Match):** This is the next most fundamental constraint. A candidate must work in the prize's field. It's a high-precision filter that applies almost universally.
-   **Rank 3 (3.1 - Similar Prize):** This pattern is ranked high because it's excellent for discriminating between several plausible candidates who all match on domain and geography. Winning a `Booker Prize` is a stronger signal for the `Man Booker Prize` than just being an author.
-   **Rank 4 (2.3 - Name Suffix):** This is a deterministic and highly reliable signal when present. It's ranked below the core semantic matches but above more general heuristics.
-   **Rank 5 (3.2 - Relational Profile):** This is a broader, structural way to infer domain, making it a good complement to textual domain matching but less precise.
-   **Rank 6 (2.1 - Is a Person):** This is a basic but essential filter. It's ranked lower because most other patterns implicitly assume it, but it's useful for filtering out organizations or other non-person entities early.
-   **Rank 7 (4.1 - Plausible Type):** This is the ultimate fallback and sanity check. It's ranked last because it addresses fundamental real-world constraints and is most useful for handling data errors or highly anomalous cases that slip past other filters.