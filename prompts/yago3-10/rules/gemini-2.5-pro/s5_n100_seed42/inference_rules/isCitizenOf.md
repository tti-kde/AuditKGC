# Relation Analysis: `isCitizenOf`

## 1. Basic Properties

**Core Meaning:** The Head (a person) has citizenship in the Tail (a geopolitical entity, typically a sovereign country).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Modern Country

**Signal:** [Positive] — This is a strong positive signal because citizenship is a relationship between a person and a modern, sovereign nation, not a historical state, a sub-national region, or a continent.

**Confidence:** [High] — This pattern effectively filters out common hard negatives like historical empires (e.g., `Roman Empire`) and sub-national regions (e.g., `California`), which are frequent incorrect candidates.

**Verification Type:** [Semantic] — It requires interpreting the Tail's description to distinguish between entity types like "country," "region," "historical state," etc.

**Verification Query:** Does the Tail's description identify it as a modern, sovereign country and not a historical entity, a sub-national region, or a province?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains phrases like "is a country" or "is a federal republic" and lacks disqualifying terms like "historical state," "region," or "province."

**Concrete Example:**
- For `[Positive]`: Correct answer (`Germany`): "Germany is a European country known for its rich history, strong economy, and cultural contributions to the world." — Hard Negative contrast: The hard negative `German Empire` is described as a "historical state," and `Emilia-Romagna` is described as a "region."

**Rationale:** The `isCitizenOf` relation specifically applies to contemporary or near-contemporary sovereign nations. This pattern correctly identifies the appropriate type of entity for the Tail, excluding entities that are at the wrong level of geopolitical granularity (regions, provinces) or from the wrong time period (historical empires).

### Pattern 2.2: Head's Demonym Matches Tail

**Signal:** [Positive] — An explicit demonym (e.g., "Italian," "German," "American") in a person's biography is a direct statement of their nationality.

**Confidence:** [High] — When present, this is one of the most reliable indicators of citizenship, as it's a direct textual assertion of the relationship.

**Verification Type:** [Semantic] — This requires mapping a demonym (e.g., "Italian") to its corresponding country entity (`Italy`).

**Verification Query:** Does the Head's description contain a demonym that corresponds to the Tail entity name?

**Where to Look:** The first sentence of the Head entity's description.

**Accept if:** A demonym found in the Head's description corresponds to the Tail country.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Italy`): The Head, `Annibale Carracci`, is described as an "Italian Baroque painter." — Hard Negative contrast: This pattern does not fire for `Alan Sokal`, whose description "is a physicist, mathematician..." lacks a demonym, allowing other patterns to determine the correct answer.

**Rationale:** Biographical descriptions often lead with a person's nationality, especially for figures known within a national context (e.g., artists, politicians). This pattern captures this explicit textual evidence.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Politician of Tail

**Signal:** [Positive] — Serving as a politician for a country almost universally requires citizenship of that country.

**Confidence:** [High] — This is a near-definitional relationship and is extremely unlikely to be incorrect. It is one of the strongest possible structural signals.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head have an `isPoliticianOf` edge pointing to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The edge `(Head, isPoliticianOf, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Spain`): `José García-Margallo y Marfil`: `- isPoliticianOf -> \`Spain\`` — Hard Negative contrast: For the same query, the Head has no `isPoliticianOf` edge pointing to hard negatives like `Community of Madrid` or `Second Spanish Republic`.

**Rationale:** The formal political relationship `isPoliticianOf` implies a legal and civic connection that includes citizenship. This provides a direct and unambiguous structural link.

### Pattern 3.2: Born in Tail's Location Hierarchy

**Signal:** [Positive] — A person's country of birth is a primary and very common basis for citizenship (jus soli).

**Confidence:** [High] — While people can change citizenship, birthplace is a very strong and stable predictor. This pattern correctly identifies citizenship in many cases where other signals might be absent or ambiguous.

**Verification Type:** [Semantic] — It requires traversing a path of `isLocatedIn` relations, which represents a semantic hierarchy of locations.

**Verification Query:** Does the Head have a `wasBornIn` edge to a location that is part of the Tail's geographical hierarchy?

**Where to Check:** The Head's `wasBornIn` edge and the `isLocatedIn` / `isLocatedIn_inv` edges of the resulting location and the Tail.

**Accept if:** There is a path `Head -[wasBornIn]-> LocationX` and a corresponding path `LocationX -[isLocatedIn*]-> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Italy`): `Annibale Carracci`: `- wasBornIn -> \`Bologna\``. The Tail, `Italy`, has the corresponding neighbor: `- isLocatedIn_inv -> \`Bologna\``. — Hard Negative contrast: For the query on `Alan Sokal`, this pattern supports `United States` (via `Boston`) but not the hard negative `Nicaragua`, as his birthplace is not in Nicaragua.

**Rationale:** This pattern operationalizes the principle of birthright citizenship. By tracing the location hierarchy from a birthplace (city/town) up to the containing country, it robustly connects a person to their nation of origin.

### Pattern 3.3: Tail is a Sub-Region

**Signal:** [Negative] — This pattern fires on candidates that are sub-national entities (states, provinces, regions), which are the wrong level of granularity for the `isCitizenOf` relation.

**Confidence:** [High] — This is a very effective rule for disqualifying a large and common class of hard negatives. A person is a citizen of a country, not its constituent state or province.

**Verification Type:** [Deterministic] — It checks for a specific outgoing edge type on the Tail candidate.

**Verification Query:** Does the Tail have an outgoing `isLocatedIn` edge pointing to another geopolitical entity?

**Where to Check:** The Tail candidate's outgoing edges.

**Accept if:** The Tail has an edge of the form `(Tail, isLocatedIn, AnotherEntity)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`California`): `- isLocatedIn -> \`United States\`` — Correct answer contrast: The correct answer for that query, `United States`, does not have an outgoing `isLocatedIn` edge to a parent country, so the pattern does not fire.

**Rationale:** Sovereign nations are the top level of the `isLocatedIn` hierarchy for political entities. If a candidate is located *in* another entity, it is by definition a sub-part and not the sovereign nation itself, making it an incorrect answer for `isCitizenOf`.

### Pattern 3.4: Head Lives In Tail

**Signal:** [Positive] — A person's country of residence is often their country of citizenship.

**Confidence:** [Medium] — This is a useful heuristic but is not always correct, as people can be expatriates, residents, or have multiple homes. Its confidence is lower than `wasBornIn`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge.

**Verification Query:** Does the Head have a `livesIn` edge pointing to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The edge `(Head, livesIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): `Alan Sokal`: `- livesIn -> \`United States\`` — Hard Negative contrast: This pattern also fires for the hard negative `Nicaragua` for the same Head, demonstrating its ambiguity and justifying the Medium confidence. However, it provides a positive signal that is absent for other hard negatives like `United Kingdom`.

**Rationale:** While not perfectly reliable, `livesIn` provides a strong correlation with citizenship. It is a valuable signal, especially when `wasBornIn` information is missing, but it must be weighted less heavily than more definitive signals.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Principle of Geographic Centroid

**Signal:** [Positive] — This pattern supports a candidate country that serves as the geographical center for a person's major life events.

**Confidence:** [Medium] — This is a strong general heuristic for inferring nationality from a person's life trajectory, but it can be misled by individuals with highly international careers or lives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail the country that contains the most locations associated with the Head's significant life events (e.g., birth, education, work, death)?

**Where to Apply:** Examine the Head's neighbors connected by relations like `wasBornIn`, `diedIn`, `graduatedFrom`, and `worksAt`. Check if the entities connected by these relations are geographically located within the Tail country.

**Accept if:** The Tail is the country that serves as the geographical container for the majority of locations associated with the Head's key life events recorded in the graph.

**Concrete Example:**
- For `[Positive]`: Principle: "People are typically citizens of the country where they are born, educated, work, and die." — Correct answer type: For `Annibale Carracci`, the correct answer `Italy` contains his birthplace (`Bologna`) and place of death (`Rome`). — Hard Negative contrast: A hard negative like `United States` would contain none of these key locations, and would thus be strongly disfavored by this principle.

**Rationale:** This pattern provides a robust fallback when high-precision textual or direct structural signals are absent. It aggregates multiple pieces of weaker, location-based evidence (`graduatedFrom`, `worksAt`, `diedIn`) into a single, stronger signal, reflecting the common-sense notion that a person's citizenship is tied to the country where they have spent their life.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head has an `isPoliticianOf` edge; this is nearly a perfect signal.   |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | When Head's description contains a demonym (e.g., "Italian painter").      |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | When Head's birthplace is located within the Tail country.                 |
| 4    | 3.3        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are sub-regions of a country (e.g., states). |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | To confirm the Tail is a modern country, not a historical or regional one. |
| 6    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | When Head has a `livesIn` edge; a good but potentially ambiguous signal.   |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback to aggregate evidence from all location-based life events.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1 - isPoliticianOf):** Ranked first for its near-perfect precision. A formal political role is an unambiguous indicator of citizenship.
- **Rank 2 (Pattern 2.2 - Demonym):** Ranked second because an explicit demonym in a biography is a direct textual assertion of nationality, making it extremely reliable.
- **Rank 3 (Pattern 3.2 - Born In):** Birthplace is a primary, stable, and highly predictive indicator of citizenship, making it more reliable than residence.
- **Rank 4 (Pattern 3.3 - Sub-Region):** This high-precision negative pattern is ranked highly to quickly eliminate a very common class of incorrect candidates (states, provinces), simplifying the decision space.
- **Rank 5 (Pattern 2.1 - Modern Country):** This positive filter ensures the candidate is of the correct entity type. It's ranked below the more specific patterns but is crucial for establishing the basic validity of a candidate.
- **Rank 6 (Pattern 3.4 - Lives In):** Ranked lower due to its demonstrated ambiguity (e.g., expatriates). It is a useful signal but less reliable than birth or political affiliation.
- **Rank 7 (Pattern 4.1 - Geographic Centroid):** Ranked last as it is the most general heuristic. It serves as an excellent fallback and evidence aggregator when more direct, high-precision signals are unavailable or conflicting.