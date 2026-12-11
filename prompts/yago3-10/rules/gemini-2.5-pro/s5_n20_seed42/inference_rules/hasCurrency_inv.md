# Relation Analysis: `hasCurrency_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a geopolitical entity (e.g., a country, empire, or republic) that uses or used the Head entity as its official currency.

---

## 2. Textual Patterns

### Pattern 2.1: Geographic Adjective Match in Name

**Signal:** [Positive] — This is a strong positive signal as currencies are very often named with an adjective corresponding to the primary nation that uses them.

**Confidence:** [High] — The correlation between a currency's adjectival name (e.g., "French") and the name of the polity that uses it (e.g., "French Republic") is extremely high and reliable.

**Verification Type:** [Deterministic] — This pattern involves a direct substring match between the names of the Head and Tail entities.

**Verification Query:** Does the Tail's name contain the geographic adjective found in the Head's name?

**Where to Look:** The first word of the Head entity's name and the full name of the Tail entity.

**Accept if:** The first word of the Head's name (e.g., "Russian", "French", "Italian") appears as a word or substring in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russian Empire`): The Head is `Russian ruble`. The word "Russian" from the Head's name is present in the Tail's name "Russian Empire". — Hard Negative contrast: For the same query, the hard negative `Soviet Union` does not contain the word "Russian" in its name.

**Rationale:** This pattern exploits a common naming convention where a currency is named for its country of origin. Historical and contemporary political entities of that nation often share the same adjectival prefix, making this a highly precise signal.

### Pattern 2.2: Geographic Name Match in Definition

**Signal:** [Positive] — This is a positive signal because a currency's definition often explicitly names the primary country that uses it.

**Confidence:** [Medium] — This pattern is reliable when the definition exists and is well-formed, but it has lower coverage than a direct name match, as it may not list all historical entities.

**Verification Type:** [Semantic] — It requires identifying a country name within the Head's definition text and matching it to the Tail's name, which may be a historical variant.

**Verification Query:** Does the Head's definition mention a country or region name that is also present in the Tail's name?

**Where to Look:** The Head entity's definition and the Tail entity's name.

**Accept if:** A proper noun identifying a country in the Head's definition (e.g., "Italy") is a substring of the Tail's name (e.g., "Kingdom of Italy").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kingdom of Italy`): The definition for the Head `Italian lira` is "Italian lira was the official currency of Italy...". The name of the Tail, "Kingdom of Italy", contains "Italy". — Hard Negative contrast: For the same query, the hard negative `British Raj` does not contain "Italy" in its name.

**Rationale:** This pattern leverages the descriptive text of the currency entity to establish a primary link to a nation-state. It can then identify candidate polities that are historical forms of that nation-state.

---

## 3. Structural Patterns

### Pattern 3.1: Has a Different Currency

**Signal:** [Negative] — This is a strong negative signal because a country or polity typically has only one official currency at a time.

**Confidence:** [High] — If the knowledge graph explicitly states that a candidate entity uses a different currency, it is very strong evidence to disqualify it.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `hasCurrency` edge to any entity that is not the Head?

**Where to Check:** The Tail candidate's list of outgoing edges.

**Accept if:** The Tail has an edge `(Tail, hasCurrency, OtherCurrency)` where `OtherCurrency` is not the Head entity of the original query.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Soviet Union`): For the query `(Russian ruble, hasCurrency_inv, ?)`, the entity `Soviet Union` has the edge `- hasCurrency -> \`Soviet ruble\``. Since `Soviet ruble` is not the query Head (`Russian ruble`), this pattern fires. — Correct answer contrast: The correct answer `Russian Empire` has no `hasCurrency` edge listed in the provided dictionary, so the disqualifying condition does not fire.

**Rationale:** This pattern acts as a strong exclusion criterion. The presence of a conflicting `hasCurrency` relation is a direct contradiction to the proposed candidate link, assuming the underlying data is accurate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical Adjacency

**Signal:** [Positive] — This is a positive signal because currency usage often persists across different historical governments within the same territory.

**Confidence:** [Medium] — This principle is generally true but can have exceptions (e.g., currency change after a revolution or occupation). Its application requires historical knowledge which can be nuanced.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From general historical knowledge, is the Tail entity a predecessor, successor, or closely related polity (e.g., puppet state, breakaway republic) to the main nation-state associated with the Head currency?

**Where to Apply:** Use the geographic component of the Head's name (e.g., "Russian" from `Russian ruble` -> Russia) to identify a primary nation. Then, assess the historical relationship of the Tail to that nation using general knowledge.

**Accept if:** The Tail is a known historical form, predecessor, successor, or closely affiliated state of the nation identified from the Head's name.

**Concrete Example:**
- For `[Positive]`: Principle: "Political entities that are historical predecessors or successors within the same core territory often share a currency or use a currency with the same name." — Correct answer type: `Grand Duchy of Moscow` is a direct historical predecessor to the `Tsardom of Russia` and modern `Russia`, the issuer of the `Russian ruble`. — Hard Negative contrast: `Polish-Lithuanian Commonwealth` is a distinct historical state with its own political and economic lineage, and is not a direct predecessor or successor to the Russian state.

**Rationale:** This pattern captures historical continuity that is not always explicit in entity names or the local graph structure. It explains why entities without a direct name match (like `Grand Duchy of Moscow` for `Russian ruble`) can be correct answers, serving as a fallback when textual patterns fail.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first. A strong, observable disqualifier.                     |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When the Head's name contains a geographic adjective.                      |
| 3    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When the Head's definition explicitly names a country.                     |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when textual patterns (2.1, 2.2) do not yield a clear signal. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative pattern. Finding an explicit, conflicting currency in the graph is the strongest possible evidence to reject a candidate, making it an excellent filter.
- **Pattern 2.1** is ranked second. It is a high-confidence, deterministic positive pattern based on a very reliable naming convention. It is slightly less powerful than the negative check in 3.1 but is the most precise positive signal.
- **Pattern 2.2** is ranked third. It is also a strong positive signal but relies on the presence and quality of definition text and a small semantic match, making it slightly less precise and deterministic than the direct name match in 2.1.
- **Pattern 4.1** is ranked last. It uses general knowledge as a fallback for cases where direct textual evidence is missing (e.g., connecting `Russian ruble` to `Grand Duchy of Moscow`). It is powerful for increasing coverage but is ranked lower because it is semantic and relies on external knowledge, making it inherently less precise than patterns based on direct KG evidence.