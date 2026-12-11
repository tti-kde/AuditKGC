# Relation Analysis: `isCitizenOf`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) holds citizenship in the Tail entity (a sovereign geopolitical entity, such as a country or a historical equivalent).

---

## 2. Textual Patterns

### Pattern 2.1: Head's Demonym in Description

**Signal:** [Positive] — The Head's description explicitly states their nationality, which directly corresponds to the Tail candidate.

**Confidence:** [High] — A direct textual statement of nationality is very strong and reliable evidence.

**Verification Type:** [Semantic] — This requires mapping a demonym (e.g., "German") to a country name (e.g., "Germany"), which is a semantic link.

**Verification Query:** Does the Head's description contain a demonym (adjectival form of a country name) that corresponds to the Tail candidate's name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains a word like "American", "Spanish", "German", "Italian", etc., that matches the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Italy`): The description for `Annibale Carracci` states he is an "**Italian** Baroque painter". — Hard Negative contrast: For the hard negative `Emilia-Romagna`, there is no corresponding demonym in the Head's description.

**Rationale:** Entity descriptions are often curated to include key biographical details like nationality. When present, this is one of the most direct forms of evidence for citizenship.

### Pattern 2.2: Tail is a Sub-national Entity

**Signal:** [Negative] — The pattern identifies candidates that are administrative divisions within a country, which are not entities that grant primary citizenship.

**Confidence:** [High] — If a candidate is explicitly described as a state, province, or region of a larger country, it cannot be the correct answer for `isCitizenOf`.

**Verification Type:** [Semantic] — It requires understanding phrases like "state located in", "region in", or "autonomous community in".

**Verification Query:** Does the Tail's description identify it as a "state", "province", "region", "community", or "county" that is part of a larger country?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's description contains phrases indicating it is a sub-national administrative area.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`California`): Its description states, "**California is a** diverse and populous **state located on the west coast of the United States**...". — Correct answer contrast: The description for `United States` identifies it as a "federal republic", not a subdivision of another entity.

**Rationale:** The `isCitizenOf` relation connects a person to a sovereign nation-state. Sub-national entities like states, provinces, or regions do not fit this role. This pattern effectively filters out a common class of incorrect candidates.

### Pattern 2.3: Tail is a Historical Movement or Period

**Signal:** [Negative] — This pattern disqualifies candidates that are abstract concepts like historical eras or cultural movements, not geopolitical entities.

**Confidence:** [High] — There is a fundamental type mismatch; one cannot be a citizen of a concept.

**Verification Type:** [Semantic] — It requires identifying keywords that describe abstract concepts rather than places.

**Verification Query:** Does the Tail's description identify it as a "movement", "period", "era", or "war"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's description defines it as a concept, event, or period in time.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Enlightenment in Spain`): Its description states, "**Enlightenment in Spain was a cultural and intellectual movement**...". — Correct answer contrast: The description for `Spain` identifies it as a "country", a valid geopolitical entity.

**Rationale:** This pattern prevents incorrect inferences by enforcing the constraint that the Tail must be a geopolitical entity capable of having citizens.

---

## 3. Structural Patterns

### Pattern 3.1: `isPoliticianOf` Link Exists

**Signal:** [Positive] — A person who is a politician of a country is almost certainly a citizen of that country.

**Confidence:** [High] — This relationship is a very strong and direct indicator of citizenship, with few exceptions.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an `isPoliticianOf` edge exist from the Head entity to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The graph contains the triple `(Head, isPoliticianOf, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Spain`): The entity dictionary for `José García-Margallo y Marfil` shows the edge: `- isPoliticianOf -> \`Spain\`` — Hard Negative contrast: For the hard negative `Community of Madrid`, no such `isPoliticianOf` edge exists from the Head.

**Rationale:** The `isPoliticianOf` relation provides strong, explicit evidence that directly supports the `isCitizenOf` relation. It is one of the most precise structural signals available.

### Pattern 3.2: Tail has `isLocatedIn` a Larger Country

**Signal:** [Negative] — If a candidate entity is structurally located within another larger geopolitical entity, it is a sub-national region and not a sovereign state for citizenship purposes.

**Confidence:** [High] — This is a deterministic structural rule that reliably identifies non-sovereign entities.

**Verification Type:** [Deterministic] — The pattern checks for the presence of a specific `isLocatedIn` edge type on the candidate entity.

**Verification Query:** Does the Tail candidate have an outgoing `isLocatedIn` edge to another entity that is a country?

**Where to Check:** The Tail candidate's outgoing edges.

**Accept if:** The graph contains a triple `(Tail, isLocatedIn, OtherEntity)`, where `OtherEntity` is a country.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`California`): The entity dictionary for `California` shows the edge: `- isLocatedIn -> \`United States\`` — Correct answer contrast: The entity dictionary for `United States` does not have an outgoing `isLocatedIn` edge to a larger country.

**Rationale:** This pattern structurally enforces the semantic constraint that citizenship is tied to a sovereign state. It is a highly precise way to eliminate candidates representing states, provinces, and regions.

### Pattern 3.3: Shared Birth or Death Location

**Signal:** [Positive] — A person's place of birth or death is often located within the country of their citizenship.

**Confidence:** [Medium] — This is a strong heuristic, but it can be ambiguous as it may also point to sub-national regions (e.g., a state or province) that contain the city.

**Verification Type:** [Semantic] — It requires identifying that the shared neighbor is a location and that the edge from the Head is `wasBornIn` or `diedIn`.

**Verification Query:** Do the Head and Tail candidate share a common neighbor entity, where the edge from the Head to that neighbor is either `wasBornIn` or `diedIn`?

**Where to Check:** The common neighbors between the Head and Tail, and the Head's outgoing edges.

**Accept if:** A common neighbor `X` exists, and the graph contains the triple `(Head, wasBornIn, X)` or `(Head, diedIn, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Italy`): For the query on `Annibale Carracci`, the sample data shows `Bologna` is a common neighbor. The entity dictionary for `Annibale Carracci` shows the edge: `- wasBornIn -> \`Bologna\`` — Hard Negative contrast: For the hard negative `United States`, there are no shared birth or death locations with `Annibale Carracci`.

**Rationale:** This pattern leverages key biographical locations as strong evidence. While not perfectly discriminative against sub-national regions, it is very effective at distinguishing between different countries.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Modern Person Implies Modern State

**Signal:** [Positive] — This pattern resolves ambiguity between contemporary nations and their historical predecessors.

**Confidence:** [High] — For modern individuals, citizenship applies to the current form of the state, not a historical one. This is a very reliable heuristic.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, if the Head is a modern figure (e.g., active in the 20th or 21st century), is the Tail candidate a currently existing sovereign state rather than a historical one?

**Where to Apply:** The Head's description to determine their era, and general knowledge about the Tail's status as a modern or historical state.

**Accept if:** The Head is identified as a modern person, and the Tail is a modern country.

**Concrete Example:**
- For `[Positive]`: Principle: "Modern people are citizens of modern countries." — Correct answer type: `Gebhard Müller`'s description mentions he served as Minister-President from 1978 to 1991, making him a modern figure. The correct answer, `Germany`, is a modern state. — Hard Negative contrast: Hard negatives like `German Empire`, `Prussia`, and `Austria-Hungary` are historical states that are not the correct entity for a modern person's citizenship.

**Rationale:** This pattern is crucial for discriminating between correct modern countries and their historical antecedents, which are a common source of plausible but incorrect hard negatives. It correctly models the temporal aspect of citizenship for contemporary figures.

### Pattern 4.2: Sovereign Geopolitical Entity Type

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that citizenship is a relationship between a person and a sovereign state.

**Confidence:** [High] — The validity of the `isCitizenOf` relation is entirely dependent on the Head being a person and the Tail being a sovereign state.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a person and is the Tail candidate a sovereign geopolitical entity (a country or a historical equivalent)?

**Where to Apply:** General knowledge about the types of the Head and Tail entities.

**Accept if:** The Head is a person and the Tail is a sovereign state (e.g., a country, kingdom, or empire), not a sub-national region, city, or abstract concept.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship is a legal status held by a person with respect to a sovereign state." — Correct answer type: The pair (`Alan Sokal`, `United States`) fits the `(Person, Country)` type. — Hard Negative contrast: The pair (`Annibale Carracci`, `Emilia-Romagna`) does not fit, as `Emilia-Romagna` is a region within Italy, not a sovereign state.

**Rationale:** This pattern serves as a foundational check on the semantic types of the entities. It provides a robust fallback when specific textual or structural signals are missing, ensuring that only valid types of entities are considered.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; provides the most direct structural evidence.                      |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Always; an explicit demonym in the description is highly reliable.         |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always; a structural `isLocatedIn` edge is a definitive disqualifier.      |
| 4    | 2.2        | [Negative] | [High]     | [Semantic]        | Always; a description as a "state" or "region" is a strong disqualifier.   |
| 5    | 2.3        | [Negative] | [High]     | [Semantic]        | Always; disqualifies candidates that are not geopolitical entities.        |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | When Head is a modern figure, to distinguish from historical states.       |
| 7    | 3.3        | [Positive] | [Medium]   | [Semantic]        | When direct evidence is lacking; strong signal for location.               |
| 8    | 4.2        | [Positive] | [High]     | [Semantic]        | As a fundamental check on entity types, especially if other signals fail.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** `isPoliticianOf` is ranked first because it's a deterministic, high-precision structural link that strongly implies citizenship.
- **Rank 2 (2.1):** A textual demonym is nearly as precise as the structural link and provides direct, explicit evidence.
- **Ranks 3-5 (3.2, 2.2, 2.3):** These are high-precision negative filters. They are ranked highly because definitively ruling out incorrect candidates is extremely valuable. The structural filter (3.2) is ranked just above the textual ones (2.2, 2.3) as it's less ambiguous than parsing natural language.
- **Rank 6 (4.1):** The "Modern Person" rule is a powerful heuristic that resolves a specific, common ambiguity (modern vs. historical states) with high confidence.
- **Rank 7 (3.3):** Shared birth/death place is a strong positive signal but is ranked lower because it can be ambiguous, pointing to both a country and its sub-regions. It's a powerful heuristic when more direct evidence is absent.
- **Rank 8 (4.2):** The basic entity type check is fundamental but ranked last because it's the most general principle. The higher-ranked patterns are more specific implementations of this general idea using concrete graph evidence. It acts as a final sanity check.