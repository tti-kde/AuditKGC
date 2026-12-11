# Relation Analysis: `hasCurrency`

## 1. Basic Properties

**Core Meaning:** The Head entity (a geopolitical entity like a country, empire, or territory) uses or used the Tail entity (a currency) as its official medium of exchange.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Currency Entity Type

**Signal:** [Negative] — This is a strong disqualifier, as the relation `hasCurrency` requires the Tail to be a currency.

**Confidence:** [High] — An entity defined as a non-currency type, such as a musical instrument or a lexical concept, cannot be a valid tail for this relation.

**Verification Type:** [Semantic] — This requires interpreting the definition to understand the entity's fundamental type.

**Verification Query:** Does the Tail's name or definition explicitly identify it as a non-currency type, such as a WordNet concept, a musical instrument, or a metadata standard?

**Where to Look:** The Tail's name and definition.

**Accept if:** The Tail's name starts with "wordnet", or its definition contains phrases like "is a musical instrument", "is a lexical database", or "is a standard".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`wordnet guitar 103467517`): "Wordnet guitar 103467517 is a musical instrument with six strings..." — Correct answer contrast: The definition for a valid currency like `United States dollar` ("is the official currency of the United States") clearly identifies it as a currency.

**Rationale:** This pattern provides a highly reliable method for filtering out candidates that are fundamentally the wrong type of entity. The `hasCurrency` relation has a very strong type constraint on its tail argument.

### Pattern 2.2: Geographic/Demonym Match

**Signal:** [Positive] — The currency is often explicitly named after the country, region, or people that use it.

**Confidence:** [High] — When a demonym or geographic name in the currency matches the geopolitical entity, it is a very strong indicator of a correct relationship, especially for historical entities.

**Verification Type:** [Deterministic] — This pattern checks for a direct substring match between the names of the Head and Tail entities.

**Verification Query:** Does the Tail's name contain a geographic name or demonym (e.g., "Russian", "French") that corresponds to the Head's name?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** A significant word from the Head's name (or its adjectival form) is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russian ruble`): The Head `Tsardom of Russia` contains "Russia", and the Tail `Russian ruble` contains the demonym "Russian". — Hard Negative contrast: For the same query, the hard negative `Soviet ruble` contains "Soviet", which is a less direct historical match for "Tsardom" than "Russian".

**Rationale:** This pattern captures a common naming convention for currencies. It is particularly effective for distinguishing between historically or geographically related currencies (e.g., `Russian ruble` vs. `Soviet ruble`) and is often the primary signal for historical entities where structural data is sparse.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Neighbor via Strong Geopolitical Tie

**Signal:** [Positive] — This indicates that the Head entity is part of a bloc of countries that share the Tail currency, connected by strong relationships like being neighbors or part of the same territory.

**Confidence:** [High] — A shared neighbor link through a `hasNeighbor` or `isLocatedIn` relation is a much stronger signal than a weaker tie like `dealsWith`, as it points to deep geographic and political integration.

**Verification Type:** [Semantic] — This pattern requires identifying a specific multi-hop path with semantically constrained relation types (`hasNeighbor`, `isLocatedIn`).

**Verification Query:** Does the Head share a common neighbor `X` with the Tail, where the Head is connected to `X` by a `hasNeighbor` or `isLocatedIn` relation, and the Tail is connected to `X` by a `hasCurrency_inv` relation?

**Where to Check:** The 1-hop neighbors of the Head and Tail entities.

**Accept if:** There exists an entity `X` such that `(Head, R, X)` and `(Tail, hasCurrency_inv, X)` are present in the graph, where `R` is either `hasNeighbor` or `isLocatedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): For the query `(Benin, hasCurrency, ?)`, the graph contains `Benin`: `- hasNeighbor -> \`\_\_Niger\`` and `West African CFA franc`: `- hasCurrency_inv -> \`\_\_Niger\``. — Hard Negative contrast: The hard negative `United States dollar` shares a neighbor `United States` with `Benin`, but the link is `Benin`: `- dealsWith -> \`\_\_United States\``, which is a weaker tie and does not fire this high-precision pattern.

**Rationale:** This pattern effectively models currency areas and monetary unions. Countries that are physically neighbors or where one is located in the other are very likely to share a currency if they are part of the same economic bloc. This is more precise than looking at any shared neighbor.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Shared Historical/Cultural Context

**Signal:** [Positive] — This captures the principle that historical empires and states used currencies that arose from the same cultural and historical milieu.

**Confidence:** [Medium] — This is a powerful heuristic for historical entities where graph data is sparse, but it relies on descriptive keywords in the definitions which can sometimes be absent or ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the definitions of the Head (a historical state) and the Tail (a historical currency) share a specific, non-trivial keyword related to a culture, religion, or historical period?

**Where to Apply:** The entity definitions for the Head and Tail, looking for shared thematic keywords like "Islamic," "Roman," "Soviet," etc.

**Accept if:** A shared, descriptive keyword that indicates a common historical or cultural sphere is present in both the Head's and Tail's definitions.

**Concrete Example:**
- For `[Positive]`: Principle: "Historical entities use currencies from the same cultural sphere." — Correct answer type: For the query `(Abbasid Caliphate, hasCurrency, Gold dinar)`, the Head's definition is "Abbasid Caliphate was a powerful Islamic empire..." and the Tail's definition is "Gold dinar is a historical Islamic currency...". The shared keyword "Islamic" provides the crucial link. — Hard Negative contrast: A candidate like `Ancient Chinese coinage` would be rejected because its context ("China", "dynasties") does not match the "Islamic" context of the `Abbasid Caliphate`.

**Rationale:** This pattern provides a crucial fallback when textual name matching (Pattern 2.2) and structural patterns (Pattern 3.1) fail, which is common for ancient or historical entities with sparse graph connectivity. It formalizes the expert intuition of checking for historical and cultural consistency.

### Pattern 4.2: Geopolitical Union Membership

**Signal:** [Positive] — A country's currency is often determined by its membership in a modern economic or political union (e.g., the European Union, WAEMU).

**Confidence:** [Medium] — This is a strong real-world principle, but its application depends on the entity definitions mentioning the union. If the membership is not stated, the pattern won't fire.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's definition identify it as the currency of a specific geopolitical union, and is the Head entity known to be a member of that union or located in that region?

**Where to Apply:** The Head and Tail definitions, looking for names of geopolitical unions (e.g., "European Union") and corresponding locations ("European country").

**Accept if:** The Tail is defined as the currency of a union (e.g., "European Union"), and the Head is described as being part of that union or its corresponding geographic region (e.g., "European country").

**Concrete Example:**
- For `[Positive]`: Principle: "Members of a currency union use the union's currency." — Correct answer type: For `(Germany, hasCurrency, Euro sign)`, the Head `Germany` is a "European country" and a key member of the EU. The Tail `Euro sign` is defined as the "currency of the European Union". This shared geopolitical context provides the link. — Hard Negative contrast: A candidate like `Russian ruble` would be rejected because Russia is not part of the European Union, and its currency is not associated with that bloc.

**Rationale:** This pattern explains the use of transnational currencies like the Euro. It moves beyond direct neighbor relations to capture the broader political and economic context that dictates currency usage, which might not be explicitly modeled with `isMemberOf` edges in the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out candidates of a fundamentally wrong type. |
| 2    | 2.2        | [Positive] | [High]     | [Deterministic]   | When the currency name contains a demonym matching the Head entity name.   |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | For modern entities, to check for strong geopolitical ties to other users. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | For historical entities when textual/structural signals are sparse.        |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | When the currency belongs to a modern geopolitical union (e.g., EU, WAEMU). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-precision negative filter that removes invalid candidates based on a fundamental type mismatch, cleaning the candidate pool for other patterns.
- **Pattern 2.2** is ranked second due to its high precision. A direct name match is one of the strongest possible positive signals when it occurs.
- **Pattern 3.1** is ranked third. It is also a high-precision positive signal based on strong, observable graph structure (`hasNeighbor`/`isLocatedIn`), which is more reliable than weaker ties like `dealsWith`.
- **Pattern 4.1** is ranked fourth as it provides a necessary fallback for historical entities, which often lack the rich structural links or clear name matches that modern entities have. Its precision depends on the quality of definitions.
- **Pattern 4.2** is ranked last. While it captures an important real-world concept (currency unions), it serves a similar purpose to Pattern 3.1 but relies more on general knowledge and definition text rather than direct graph structure, making it a good confirmatory pattern or fallback.