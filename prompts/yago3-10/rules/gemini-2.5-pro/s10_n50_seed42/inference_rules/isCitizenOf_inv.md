# Relation Analysis: `isCitizenOf_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a country or geopolitical state, and the Tail is a person who is a citizen of the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Nationality Adjective in Description

**Signal:** [Positive] — The description explicitly states the person's nationality, which is a primary attribute related to citizenship.

**Confidence:** [High] — An entity's description is a curated summary of its key attributes. A nationality adjective is a very strong and direct signal for citizenship.

**Verification Type:** [Semantic] — This requires mapping the Head entity's name (e.g., "Turkey") to its adjectival form (e.g., "Turkish"), which is a semantic task.

**Verification Query:** Does the Tail's description contain the nationality adjective corresponding to the Head entity's name (e.g., 'Serbian' for 'Serbia', 'Turkish' for 'Turkey')?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The description contains the adjectival form of the Head's name, including in hyphenated forms like "Turkish-American".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Behram Kurşunoğlu` for Head `Turkey`): "Behram Kurşunoğlu is a **Turkish**-American theoretical physicist..." — Hard Negative contrast: For the same query, `Yitzhak Ben-Zvi`'s description is "Yitzhak Ben-Zvi was an Israeli historian...", which does not contain "Turkish".

**Rationale:** Descriptions often lead with the most salient facts about a person, including their nationality. This pattern directly captures this core identifying information. While it can fire on hard negatives that are likely missing edges in the KG, it is an overwhelmingly strong positive signal.

### Pattern 2.2: Politician of a Different Country

**Signal:** [Negative] — Being a politician of one country makes it highly unlikely for that person to be a citizen of a different country, as high political office usually requires exclusive citizenship.

**Confidence:** [High] — This is a strong real-world constraint. While dual citizenship exists, holding political office in one country generally precludes citizenship claims in another for the purpose of KG relations.

**Verification Type:** [Semantic] — This requires identifying a country name in the description and confirming it is different from the Head entity.

**Verification Query:** Does the Tail's description identify them as a politician, leader, president, or prime minister of a country that is not the Head entity?

**Where to Look:** The Tail's description.

**Accept if:** The description contains a phrase like "[Nationality Adjective] politician" or "President/Prime Minister of [Country Name]", where the country is not the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Agathe Uwilingiyimana` for Head `South Sudan`): "Agathe Uwilingiyimana was a **Rwandan politician**..." — Correct answer contrast: The correct answer `Riek Machar` is described as a "South Sudanese politician", where the nationality matches the Head.

**Rationale:** This pattern leverages the strong real-world rule of political exclusivity. It is a reliable way to disqualify candidates who have a clear and strong affiliation with a different nation-state.

---

## 3. Structural Patterns

### Pattern 3.1: Politician or Leader of Head Country

**Signal:** [Positive] — A person holding a political or leadership role in a country is almost certainly a citizen of that country.

**Confidence:** [High] — This is a definitional requirement in most countries. The `isPoliticianOf` and `isLeaderOf` relations are strong proxies for citizenship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicit edges in the graph.

**Verification Query:** Does the Tail have an `isPoliticianOf` or `isLeaderOf` edge pointing to the Head entity?

**Where to Check:** The Tail's outgoing edges, or equivalently, the Head's incoming `isPoliticianOf_inv` or `isLeaderOf_inv` edges.

**Accept if:** An edge `(Tail, isPoliticianOf, Head)` or `(Tail, isLeaderOf, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hun Sen` for Head `Cambodia`): The `Cambodia` entity has the neighbor `- isPoliticianOf_inv -> \`Hun Sen\``. — Hard Negative contrast: For the same query, `Jayavarman VII` has no `isPoliticianOf` or `isLeaderOf` edge pointing to `Cambodia`.

**Rationale:** This pattern captures a direct, functional relationship that implies citizenship. While some hard negatives also show this pattern (likely due to incomplete KG data), its absence is a strong negative indicator and its presence is a very strong positive one.

### Pattern 3.2: Shared Birthplace City

**Signal:** [Positive] — A person born in a major city of a country, especially its capital, is often a citizen by birth (`jus soli`).

**Confidence:** [Medium] — This is a strong heuristic but not a guarantee, as people can be born in a country without becoming citizens, or can change citizenship later. It has high coverage but lower precision than political roles.

**Verification Type:** [Deterministic] — This pattern checks for a specific common neighbor between the Head and the Tail.

**Verification Query:** Does the Tail have a `wasBornIn` edge to a location that the Head has a `hasCapital` or `isLocatedIn_inv` edge to?

**Where to Check:** The common neighbors between the Head and the Tail, specifically looking for a location connected via `wasBornIn` from the Tail and `hasCapital` or `isLocatedIn_inv` from the Head.

**Accept if:** The Head and Tail share a common neighbor `L` such that the path `Tail -[wasBornIn]-> L <-[hasCapital | isLocatedIn_inv]- Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sam Rainsy` for Head `Cambodia`): `Sam Rainsy` has the neighbor `- wasBornIn -> \`Phnom Penh\`` and `Cambodia` has the neighbor `- hasCapital -> \`Phnom Penh\``. — Hard Negative contrast: For the same query, `Sisavang Vatthana` was born in `Luang Prabang`, which is not listed as a capital or location within `Cambodia`.

**Rationale:** This pattern formalizes the "born there, citizen there" heuristic. It's a valuable signal, especially when more precise signals like political office are absent. Its lower confidence reflects the reality of migration and complex citizenship laws.

### Pattern 3.3: Dual Citizenship via `dealsWith`

**Signal:** [Positive] — This pattern identifies potential dual citizens, like celebrities or humanitarians, who hold citizenship in their primary country and are granted citizenship by another country with which the primary country has relations.

**Confidence:** [Low] — This is a very specific pattern for a niche case. The `dealsWith` relation is a weak proxy for diplomatic ties that might lead to such citizenships, so this pattern is more correlational than causal.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure.

**Verification Query:** Does the Tail have an `isCitizenOf` edge to a country `C`, which the Head has a `dealsWith` edge to?

**Where to Check:** The 2-hop neighborhood of the Head and Tail.

**Accept if:** A path `Tail -[isCitizenOf]-> Country_C <-[dealsWith]- Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Angelina Jolie` for Head `Cambodia`): `Angelina Jolie` has the neighbor `- isCitizenOf -> \`United States\`` and `Cambodia` has the neighbor `- dealsWith -> \`United States\``. — Hard Negative contrast: For the same query, `Hun Sen` does not have an `isCitizenOf` edge to a country that `Cambodia` `dealsWith`.

**Rationale:** This pattern captures a specific scenario observed in the data (e.g., Angelina Jolie, Sidney Poitier). It's not a general rule but can explain specific, otherwise anomalous-looking correct answers. Its low confidence reflects its narrow applicability.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Historical Lifespan Overlap

**Signal:** [Positive] — A person can only be a citizen of a state if their life overlapped with the period of the state's existence.

**Confidence:** [High] — This is a logically necessary condition. It is extremely effective for filtering candidates for historical states like the `Weimar Republic` or `German Empire`.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires looking up or parsing historical date ranges from descriptions and comparing them.

**Verification Query:** Based on the Head's period of existence (from its description) and the Tail's lifespan (from birth/death dates in their description or graph edges), was the Tail alive at any point while the Head existed?

**Where to Apply:** The descriptions of the Head and Tail entities, and the Tail's `wasBornIn` and `diedIn` properties.

**Accept if:** The interval of the Tail's life `[birth_year, death_year]` has a non-empty intersection with the interval of the Head's existence `[start_year, end_year]`.

**Concrete Example:**
- For `[Positive]`: Principle: "A person's life must overlap with the state's existence." — Correct answer type: `Anne Frank` (born 1929) was alive during the `Weimar Republic` (1918-1933). — Hard Negative contrast: `Laurent de Gouvion Saint-Cyr` (died 1830) was not alive during the `Weimar Republic`, so he cannot have been a citizen.

**Rationale:** This pattern applies a fundamental logical and temporal constraint. It is a highly precise filter that can definitively rule out anachronistic candidates, providing a signal that is orthogonal to simple textual or structural similarity.

### Pattern 4.2: Entity Type Constraint

**Signal:** [Positive] — The relation `isCitizenOf` (and its inverse) has a strict ontological signature: it connects a person to a geopolitical entity.

**Confidence:** [High] — This is a definitional constraint of the relation itself. Any candidate pair that violates this is incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; it requires recognizing the types of the entities involved.

**Verification Query:** Is the Head entity a country, empire, or other form of state, and is the Tail entity a person?

**Where to Apply:** The entity names and descriptions.

**Accept if:** The Head is identifiable as a state and the Tail is identifiable as a person.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship relates a person to a state." — Correct answer type: `Albert Einstein` is a person and `Weimar Republic` was a state. — Hard Negative contrast: A hypothetical hard negative like `University of Göttingen` would be invalid because it is a university, not a person.

**Rationale:** This pattern serves as a foundational sanity check. While most plausible candidates will already satisfy this, it formally encodes the selectional preferences of the relation, preventing type errors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Positive] | [High]     | [Semantic]        | Always, as a high-precision filter for queries involving historical states.  |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Always, to disqualify candidates with a clear political role in another nation. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When checking for the strongest structural evidence of citizenship.          |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Tail's description is available and detailed.                     |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As a strong, common-sense heuristic when other signals are absent.         |
| 6    | 3.3        | [Positive] | [Low]      | [Deterministic]   | To identify niche cases of dual citizenship, especially for celebrities.     |
| 7    | 4.2        | [Positive] | [High]     | [Semantic]        | As a fundamental sanity check on the types of the Head and Tail entities.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it is a logical necessity. If the lifespans do not overlap, the relationship is impossible. This is the most precise filter, especially for historical entities.
- **Pattern 2.2** is ranked second. It is a highly precise negative filter based on strong real-world constraints of political office.
- **Pattern 3.1** is ranked third as it represents the strongest possible structural evidence (`isPoliticianOf`), which is nearly synonymous with citizenship for the individuals involved.
- **Pattern 2.1** is ranked fourth. Direct textual mention of nationality is extremely strong evidence, only slightly less definitive than holding political office.
- **Pattern 3.2** (Shared Birthplace) is ranked lower because, while a good heuristic, it is less precise than the patterns above it and can be overruled by changes in citizenship.
- **Pattern 3.3** is ranked next as it is a very specific, low-coverage pattern designed to catch specific edge cases.
- **Pattern 4.2** is ranked last. While it has the highest possible precision (it's a definitional rule), it has the lowest discriminative power among plausible candidates (which are almost always of the correct type), making it a final sanity check rather than a primary decision tool.