# Relation Analysis: `isCitizenOf`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) holds citizenship in the Tail entity (a country or sovereign state).

---

## 2. Textual Patterns

### Pattern 2.1: Demonym in Head's Description

**Signal:** [Positive] — A person's biography frequently mentions their nationality via a demonym, which directly corresponds to their country of citizenship.

**Confidence:** [High] — This is a standard and reliable way to convey nationality in biographical text.

**Verification Type:** [Semantic] — This requires mapping a demonym (e.g., "German") to a country name (e.g., "Germany").

**Verification Query:** Does the Head's description contain a demonym (e.g., "German", "Italian", "American") that corresponds to the Tail entity's name?

**Where to Look:** The first sentence of the Head entity's description.

**Accept if:** The Head's description contains a demonym that is the adjectival form of the Tail country name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Gebhard Müller`): "Gebhard Müller is a **German** politician..." — Hard Negative contrast: The description does not contain "Prussian" or "Austro-Hungarian", which would be needed to support the hard negatives `Prussia` or `Austria-Hungary`.

**Rationale:** Demonyms are explicit, high-precision indicators of nationality. When present, they are one of the most reliable signals for the `isCitizenOf` relation.

### Pattern 2.2: Tail is a Sub-national Region

**Signal:** [Negative] — Citizenship is a relationship with a sovereign nation, not a sub-national administrative division like a state, province, or region.

**Confidence:** [High] — This is a definitional distinction. An entity described as a region or state within a country cannot be the object of a citizenship relation.

**Verification Type:** [Semantic] — Identifying an entity as a sub-national region requires interpreting keywords in its description.

**Verification Query:** Does the Tail's name or description identify it as a sub-national entity like a state, province, or region?

**Where to Look:** The Tail entity's description and name.

**Accept if:** The Tail's description contains keywords like "region", "province", "state located in", "community", or "county".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Emilia-Romagna`): "Emilia-Romagna is a **region** in northern Italy..." — Correct answer contrast: The correct answer for the query, `Italy`, is described as a "European country", not a region.

**Rationale:** This pattern effectively filters out geographically related but incorrect candidates by enforcing the correct entity type (sovereign state) for the tail.

### Pattern 2.3: Tail is a Historical Polity

**Signal:** [Negative] — Citizenship is typically associated with a currently existing state. Historical entities are usually not the correct answer unless the Head lived exclusively within that time period and the KG does not normalize to a modern successor state.

**Confidence:** [High] — The sample data consistently prefers modern countries over their historical predecessors (e.g., `Germany` over `German Empire`, `Spain` over `Francoist Spain`).

**Verification Type:** [Semantic] — This requires identifying phrases that describe a non-extant entity.

**Verification Query:** Does the Tail's description indicate it is a historical, defunct state or empire?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description uses past tense verbs like "was a..." or specifies a date range that ends in the past (e.g., "existed from 1871 to 1918").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`German Empire`): "German Empire **was** a historical state that **existed from 1871 to 1918**..." — Correct answer contrast: The correct answer, `Germany`, is described in the present tense: "Germany **is** a European country...".

**Rationale:** This pattern filters out temporally incorrect candidates, reflecting the KG's apparent preference for mapping citizenship to modern geopolitical entities.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurring `isPoliticianOf` Relation

**Signal:** [Positive] — Being a politician of a country is a very strong indicator of citizenship.

**Confidence:** [High] — It is extremely rare for a non-citizen to hold a significant political office in a country. This is a highly precise signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the relation `(Head, isPoliticianOf, Tail)` already exist in the graph?

**Where to Check:** The existing edges between the Head and the Tail candidate.

**Accept if:** The triple `(Head, isPoliticianOf, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`José García-Margallo y Marfil`): `- isPoliticianOf -> \`Spain\`` — Hard Negative contrast: The hard negative `Community of Madrid` does not have an `isPoliticianOf` edge from the Head; the Head is a politician of the nation, not the specific community in this context.

**Rationale:** This pattern leverages a different but highly correlated relation to infer citizenship. Its precision is exceptionally high.

### Pattern 3.2: Tail has many `isCitizenOf_inv` edges

**Signal:** [Positive] — An entity that is a country will have many incoming `isCitizenOf` relations from its citizens. An entity that is not a country (e.g., a region, city) will have few or none.

**Confidence:** [High] — This is a powerful structural proxy for identifying the correct entity *type* for the tail position (i.e., a sovereign state).

**Verification Type:** [Deterministic] — This pattern relies on counting a specific edge type connected to the Tail.

**Verification Query:** Does the Tail have more than 5 incoming `isCitizenOf_inv` edges?

**Where to Check:** The Tail's neighbor list for the count of `isCitizenOf_inv` relations.

**Accept if:** The count of `isCitizenOf_inv` edges pointing to the Tail is greater than 5.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Germany`): `isCitizenOf_inv(198)` — Hard Negative contrast: The hard negative `Emilia-Romagna` has 0 `isCitizenOf_inv` edges. The hard negative `California` also has 0. This count-based feature effectively distinguishes countries from sub-national regions.

**Rationale:** This pattern uses the collective evidence of the graph to determine if a candidate is a plausible country of citizenship. A high count of existing citizens is strong evidence that the entity is a nation-state.

### Pattern 3.3: Birthplace Geolocation

**Signal:** [Positive] — A person's country of citizenship is frequently their country of birth (jus soli).

**Confidence:** [Medium] — This is a strong heuristic, but it's not universal (jus sanguinis, naturalization). It is also less precise because a birthplace can be located within multiple nested entities (city, state, country), requiring other patterns for disambiguation.

**Verification Type:** [Semantic] — This requires traversing a potential chain of `isLocatedIn` edges.

**Verification Query:** Does the Head have a `wasBornIn` edge to a location that is geographically contained within the Tail?

**Where to Check:** The Head's `wasBornIn` neighbors and the `isLocatedIn` hierarchy of that location.

**Accept if:** An entity `X`, where `(Head, wasBornIn, X)` exists, has a path of one or more `isLocatedIn` edges leading to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alan Sokal`): `wasBornIn -> \`Boston\``. The entity `Massachusetts` has an edge `isLocatedIn -> \`United States\`` and an incoming edge `isLocatedIn_inv -> \`Boston\``. This establishes the path `Boston` -> `Massachusetts` -> `United States`. — Hard Negative contrast: For the same query, the hard negative `United Kingdom` does not contain `Boston` in its geography, so no such path exists.

**Rationale:** This pattern formalizes the "right of soil" principle as a graph path. It is highly effective for discriminating between potential countries when the Head's birthplace is known.

### Pattern 3.4: Co-occurring `livesIn` Relation

**Signal:** [Positive] — A person's country of residence is often, but not always, their country of citizenship.

**Confidence:** [Medium] — This is a useful signal but less reliable than `isPoliticianOf` or `wasBornIn` due to the existence of expatriates, resident aliens, and dual citizens.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge.

**Verification Query:** Does the relation `(Head, livesIn, Tail)` already exist in the graph?

**Where to Check:** The existing edges between the Head and the Tail candidate.

**Accept if:** The triple `(Head, livesIn, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alan Sokal`): `livesIn -> \`United States\`` — Hard Negative contrast: `Alan Sokal` also has `livesIn -> \`Nicaragua\``, which is a hard negative. This demonstrates that the pattern is a helpful but not definitive signal, requiring corroboration from other patterns.

**Rationale:** While not perfectly precise, a `livesIn` edge provides a strong hint that can help distinguish between multiple plausible candidates, such as in cases where a person has lived in several countries.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Principle of Sovereignty

**Signal:** [Positive] — This pattern uses domain knowledge about political science to identify valid candidates.

**Confidence:** [High] — The principle that citizenship is granted by sovereign states is a fundamental and universally applicable rule for this relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of world geography and politics, is the Tail a currently recognized sovereign state?

**Where to Apply:** The Tail entity's name and description, interpreted with outside knowledge.

**Accept if:** The Tail entity is understood to be a modern country capable of granting citizenship, as opposed to a sub-national region, a historical entity, or another type of organization.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship is a legal status conferred by a sovereign nation." — Correct answer type: `United States` is a sovereign nation. — Hard Negative contrast: `California` is a constituent state within the U.S. and does not grant its own separate citizenship. `Ancient Rome` is a historical empire that no longer exists.

**Rationale:** This pattern captures the core real-world semantics of citizenship. It serves as a robust fallback when specific textual or structural signals in the KG are missing or ambiguous, allowing the system to reason from first principles about what kind of entity can be a country of citizenship.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head is a politician; this is an almost certain indicator.              |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | When Head's description contains a demonym; a very strong signal.          |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | To disqualify any candidate that is a sub-national region.                 |
| 4    | 2.3        | [Negative] | [High]     | [Semantic]        | To disqualify any candidate that is a historical, non-extant polity.       |
| 5    | 3.2        | [Positive] | [High]     | [Deterministic]   | To confirm the Tail is the correct *type* of entity (a country).           |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | When birthplace is known; strong but can be ambiguous without other rules. |
| 7    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | When residence is known; a good hint but less reliable than birthplace.    |
| 8    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fallback or confirmation when direct KG signals are sparse.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (3.1, 2.1):** These are the most precise positive signals based on direct evidence about the Head (`isPoliticianOf`, demonym). They are extremely likely to be correct when they fire.
- **Rank 3-4 (2.2, 2.3):** These are high-precision negative filters that prune the candidate space by eliminating entire classes of incorrect entities (regions, historical states). They are applied early to narrow down the search.
- **Rank 5 (3.2):** This structural pattern is a powerful heuristic for identifying the correct *type* of entity (a sovereign state) for the tail, making it a crucial filter.
- **Rank 6-7 (3.3, 3.4):** These patterns (`wasBornIn`, `livesIn`) provide strong circumstantial evidence but are less precise than the top-ranked patterns and can be ambiguous, so they are used to provide further support.
- **Rank 8 (4.1):** The general knowledge pattern is ranked last as it relies on reasoning outside the provided graph data. It is a powerful fallback but should only be used when more direct evidence is unavailable.