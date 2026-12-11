# Relation Analysis: `isCitizenOf`

## 1. Basic Properties

**Core Meaning:** The Head (a person) holds citizenship in the Tail (a country or sovereign state).

---

## 2. Textual Patterns

### Pattern 2.1: Demonym in Head's Description

**Signal:** [Positive] — The presence of a nationality adjective (demonym) in the head entity's description is a very strong indicator of their citizenship.

**Confidence:** [High] — This pattern is highly reliable and has broad coverage across the samples, often appearing in the first sentence of a person's biography.

**Verification Type:** [Semantic] — This requires mapping a demonym (e.g., "Spanish", "American", "British") to a country name (e.g., "Spain", "United States", "United Kingdom"), which is an interpretive step.

**Verification Query:** Does the Head's description contain a demonym (e.g., "Spanish", "American", "French") that corresponds to the Tail entity's name?

**Where to Look:** The first sentence of the Head entity's description.

**Accept if:** The Head's description contains a demonym that matches the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Spain`): For head `Alberto Ruiz-Gallardón`, the description is "[**Spanish** politician...]" — Hard Negative contrast: The hard negative `Community of Madrid` is a region, not a country, and the demonym "Spanish" does not refer to it.

**Rationale:** Biographical descriptions standardly introduce a person by their nationality, making this a very direct and intentional signal for citizenship.

### Pattern 2.2: Tail is a Sub-national Entity

**Signal:** [Negative] — This pattern fires on candidates that are geographically nested within the correct answer, such as states, provinces, or cities, which do not grant citizenship themselves.

**Confidence:** [High] — Citizenship is a concept tied to sovereign nations. Sub-national entities are almost always incorrect answers for this relation.

**Verification Type:** [Semantic] — Identifying an entity as "sub-national" requires interpreting its description for keywords like "state," "region," "city," or "province."

**Verification Query:** Does the Tail's description identify it as a sub-national entity (e.g., state, province, region, city) rather than a sovereign country?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description contains keywords like "state", "region", "community", "city", "province", "county".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Queensland`): "Queensland is a **state** located in northeastern Australia..." — Correct answer contrast: The correct answer for `Thea Astley` is `Australia`, whose description reads "Australia is a **country**...".

**Rationale:** This pattern correctly disqualifies geographically related but ontologically incorrect entities. It is crucial for distinguishing the correct country from its internal administrative divisions, which are common hard negatives.

### Pattern 2.3: Tail is a Historical Entity

**Signal:** [Negative] — This pattern identifies candidates that are historical predecessors to modern states. Citizenship is typically held with a contemporary sovereign entity.

**Confidence:** [High] — While a person may have been a citizen of a now-defunct state, the `isCitizenOf` relation in this knowledge graph overwhelmingly connects people to modern countries.

**Verification Type:** [Semantic] — This requires reading the Tail's description for past-tense verbs ("was a...") or explicit date ranges indicating the entity no longer exists.

**Verification Query:** Does the Tail's description indicate it is a historical, defunct, or former state (e.g., using past tense verbs like "was", or providing an end date)?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description uses past-tense phrasing like "was a..." or provides a specific end date for its existence (e.g., "from 1867 to 1918").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Austria-Hungary`): "Austria-Hungary **was** a dual monarchy in Central Europe from 1867 to 1918..." — Correct answer contrast: The correct answer for a modern person would be a contemporary state like `Austria`, whose description reads "Austria **is** a landlocked country...".

**Rationale:** This pattern correctly filters out historical entities that are often related to a person's birthplace or heritage but are not their country of citizenship in the modern sense.

### Pattern 2.4: Tail is Not a Geopolitical Entity

**Signal:** [Negative] — This pattern provides a basic type check, disqualifying candidates that are not countries or states at all.

**Confidence:** [High] — The relation `isCitizenOf` has a strict type constraint on the tail entity (it must be a country). Any candidate that violates this is incorrect.

**Verification Type:** [Semantic] — Requires understanding from the description that the entity is of a fundamentally different type, like a currency.

**Verification Query:** Does the Tail's description identify it as something other than a geopolitical entity, such as a currency, person, or event?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description identifies it as a non-geopolitical entity type.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`South African rand`): "South African rand is the official **currency** of South Africa..." — Correct answer contrast: The correct answer for a citizen of that region would be `South Africa`, described as "South Africa is a diverse **country**...".

**Rationale:** This is a fundamental type-checking rule that filters out nonsensical candidates with high precision.

---

## 3. Structural Patterns

### Pattern 3.1: Birthplace Location Path

**Signal:** [Positive] — A person is often a citizen of the country where they were born (jus soli). This pattern traces the location of a person's birthplace up to the country level.

**Confidence:** [High] — This is a very strong and common indicator for citizenship. While exceptions exist (e.g., jus sanguinis, birth abroad), it is a powerful heuristic, especially when a textual demonym is absent.

**Verification Type:** [Deterministic] — This pattern follows a concrete path of edges in the graph.

**Verification Query:** Does the Head have a `wasBornIn` edge to a place, which in turn has a direct or multi-hop `isLocatedIn` path to the Tail?

**Where to Check:** The Head's `wasBornIn` edge and the subsequent `isLocatedIn` edges of the birthplace entity.

**Accept if:** A path `(Head) -wasBornIn-> (Place) -isLocatedIn*-> (Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Australia`): For head `Thea Astley`: `- wasBornIn -> \`Brisbane\``. In the `Brisbane` entity dictionary: `- isLocatedIn -> \`Australia\``. — Hard Negative contrast: The hard negative `United Kingdom` has no such path from `Thea Astley`'s birthplace.

**Rationale:** This structural path formalizes the common-sense rule that birthplace is strongly correlated with citizenship. It is a reliable way to infer citizenship when direct textual clues are missing.

### Pattern 3.2: Politician Of Country

**Signal:** [Positive] — Serving as a politician for a country is exceptionally strong evidence of citizenship in that country.

**Confidence:** [High] — It is nearly always a requirement to be a citizen to hold political office at a national level. This signal is more precise than a demonym but has lower coverage.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does the Head have an `isPoliticianOf` edge pointing directly to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The edge `(Head) -isPoliticianOf-> (Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Germany`): For head `Walter Wallmann`: `- isPoliticianOf -> \`Germany\`` — Hard Negative contrast: Hard negatives like `Prussia` or `Weimar Republic` do not have this direct structural link.

**Rationale:** This pattern captures a direct, formal relationship between a person and a state that strongly implies citizenship. Its precision is extremely high.

### Pattern 3.3: Workplace/Education Location Path

**Signal:** [Positive] — The country where a person works or studies, especially at prominent institutions, can be an indicator of citizenship, particularly for naturalized citizens or when other signals are absent.

**Confidence:** [Low] — This is the weakest signal, as people frequently work or study abroad without being citizens. However, it can provide a useful hint when all other signals are missing, especially if multiple such links point to the same country.

**Verification Type:** [Deterministic] — This pattern follows a concrete path of edges in the graph.

**Verification Query:** Does the Head have a `worksAt` or `graduatedFrom` edge to an institution, which in turn has a direct or multi-hop `isLocatedIn` path to the Tail?

**Where to Check:** The Head's `worksAt` and `graduatedFrom` edges, and the subsequent `isLocatedIn` paths of those institutions.

**Accept if:** A path `(Head) -[worksAt|graduatedFrom]-> (Institution) -isLocatedIn*-> (Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): For head `Kurt Lewin`: `- worksAt -> \`Cornell University\``, `- worksAt -> \`Duke University\``, etc. These institutions are located in the `United States`. — Hard Negative contrast: The hard negative `Poland` is linked only by a `wasBornIn` edge to a town that was historically part of the German Empire, making the workplace signal in the US more indicative of his later citizenship.

**Rationale:** While not a primary signal, this pattern can help resolve cases of immigration and naturalization, like with `Kurt Lewin`, where birthplace is misleading and the description lacks a demonym.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Sovereignty Principle

**Signal:** [Positive] — This pattern applies the real-world principle that citizenship is a formal relationship with a sovereign nation-state, not its subdivisions.

**Confidence:** [High] — This ontological rule is fundamental to the concept of citizenship and is essential for disambiguating candidates within a geographic hierarchy.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a sovereign nation-state, as opposed to a constituent country (like England within the UK), a sub-national administrative division (like Utah within the US), or a historical entity?

**Where to Apply:** The Tail entity's name and description, evaluated against general geopolitical knowledge.

**Accept if:** The Tail is a contemporary, internationally recognized sovereign state.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship is granted by sovereign states, not their internal divisions." — Correct answer type: In the query for `Thea Astley`, `Australia` is a sovereign state. — Hard Negative contrast: `Queensland` and `Brisbane` are a state and city within Australia, respectively, and do not grant their own citizenship. This principle selects `Australia` as the correct level of granularity.

**Rationale:** This pattern is crucial when structural or textual signals point to multiple entities in a hierarchy (e.g., city, state, and country). It provides the necessary context to select the candidate at the correct ontological level (the sovereign nation), resolving ambiguity that purely data-driven patterns cannot.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | High       | Semantic          | Always apply first to filter out sub-national entities (states, cities).   |
| 2    | 2.3        | [Negative] | High       | Semantic          | Always apply first to filter out historical/defunct states.                |
| 3    | 2.4        | [Negative] | High       | Semantic          | Always apply first to filter out candidates that are not geopolitical entities. |
| 4    | 3.2        | [Positive] | High       | Deterministic     | When the Head is a politician, this is a near-certain indicator.           |
| 5    | 2.1        | [Positive] | High       | Semantic          | The most reliable and common positive signal, based on the Head's description. |
| 6    | 3.1        | [Positive] | High       | Deterministic     | A strong structural fallback when a demonym is absent.                     |
| 7    | 4.1        | [Positive] | High       | Semantic          | To disambiguate between a country and its sub-regions when both are candidates. |
| 8    | 3.3        | [Positive] | Low        | Deterministic     | As a weak, corroborating signal, useful for immigrants or when other clues fail. |

**Application order:** Apply patterns top-down. The negative filters (Ranks 1-3) should be used first to eliminate invalid candidates. Then, evaluate the high-confidence positive patterns (Ranks 4-6). The General Knowledge pattern (Rank 7) is critical for resolving ambiguity between valid-seeming candidates (e.g., a country vs. its state). The lowest-ranked pattern (Rank 8) should only be used for corroboration or as a last resort.

**Priority rationale:**

- **Ranks 1-3 (Negative Filters):** These patterns (`2.2`, `2.3`, `2.4`) are ranked first because they are high-precision, low-cost filters that remove entire classes of incorrect candidates based on their type (sub-national, historical, non-geopolitical). This significantly narrows the search space.
- **Rank 4 (Pattern 3.2):** `isPoliticianOf` is ranked as the top positive signal due to its extremely high precision. It represents a formal, structural link that is less ambiguous than text.
- **Rank 5 (Pattern 2.1):** The demonym pattern is ranked next. It has wider coverage than `isPoliticianOf` and is also highly precise.
- **Rank 6 (Pattern 3.1):** The `wasBornIn` path is a powerful heuristic but is ranked below the demonym because birthplace does not guarantee citizenship in all cases (e.g., `Kurt Lewin`).
- **Rank 7 (Pattern 4.1):** The Sovereignty Principle is a meta-rule for disambiguation. It's ranked after the primary evidence-gathering patterns because its main role is to select the correct entity from a set of plausible candidates (e.g., `Australia` over `Queensland`).
- **Rank 8 (Pattern 3.3):** The workplace/education path is ranked last because it is the least reliable signal. Living, working, or studying in a country is common for non-citizens and can often point to hard negatives. It is only useful in the absence of stronger evidence.