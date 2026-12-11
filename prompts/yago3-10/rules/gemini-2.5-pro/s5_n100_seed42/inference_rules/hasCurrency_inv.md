# Relation Analysis: `hasCurrency_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a country, state, or polity) uses or used the Head entity (a currency) as its official currency. This is the inverse of the `hasCurrency` relation.

---

## 2. Textual Patterns

### Pattern 2.1: Demonym Match

**Signal:** [Positive] — The name of a currency often includes the demonym of the nation that issues it, creating a strong link.

**Confidence:** [High] — This is a very common and reliable naming convention for currencies, directly linking them to a specific country or historical empire.

**Verification Type:** [Deterministic] — This pattern checks for a direct string match between a word in the Head's name and a word in the Tail's name.

**Verification Query:** Does the Head entity's name contain a demonym (e.g., "Russian", "French") that is an adjectival form of the Tail entity's name (e.g., "Russia", "French Republic")?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head's name contains a word that is the adjectival form of the nation/region in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russia`): "The Head `Russian ruble` contains 'Russian', which is the demonym for the Tail `Russia`." — Hard Negative contrast: For the hard negative `Soviet Union`, the demonym 'Russian' in `Russian ruble` does not match 'Soviet'.

**Rationale:** This pattern captures the most common and explicit way currencies are named. The presence of a national adjective in the currency's name is strong evidence that a state with the corresponding noun form uses it.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Already Has a Currency

**Signal:** [Negative] — A polity that already has a defined currency in the graph is unlikely to use a different one simultaneously.

**Confidence:** [High] — Assuming a polity has one primary currency at a time, the existence of a `hasCurrency` edge is a strong disqualifier for adding another, different one.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type originating from the candidate Tail.

**Verification Query:** Does the Tail candidate have an outgoing `hasCurrency` edge to any other entity?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The Tail candidate has an outgoing `hasCurrency` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Soviet Union`): `- hasCurrency -> \`Soviet ruble\`` — Correct answer contrast: For the query `(Russian ruble, hasCurrency_inv, ?)`, the correct answer `Russia` does not have a `hasCurrency` edge in its provided dictionary entry, so the negative pattern does not fire.

**Rationale:** This pattern effectively prunes candidates that are known to use a different currency. For example, the `Soviet Union` used the `Soviet ruble`, so it is correctly identified as a negative candidate for the `Russian ruble`. This also explains why `Belgium` is a hard negative for `ISO 4217`; the graph already states its currency is `Euro sign`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical Association

**Signal:** [Positive] — A polity is likely to use the currency of a larger or historically dominant entity it is or was a part of.

**Confidence:** [Medium] — This is a strong principle of how currency usage works (e.g., in empires, federations, or colonial territories), but it requires external knowledge and there can be exceptions or nuances not captured in the graph.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of history and politics, is the Tail entity a predecessor, successor, constituent state, or colonial territory of the nation identified by the Head currency's demonym?

**Where to Apply:** Entity names and descriptions, interpreted with general historical and political knowledge.

**Accept if:** The Tail entity is a polity known to be historically or politically subordinate to, or a past/future version of, the nation represented by the currency's demonym.

**Concrete Example:**
- For `[Positive]`: Principle: "Currencies are used by the political entities that issue them, including their historical forms and dependent territories." — Correct answer type: For the query `(Italian lira, hasCurrency_inv, ?)`, a correct answer like `Italian Somaliland` is valid because it was an Italian colony and thus used the lira. — Hard Negative contrast: `British Raj` is a hard negative because it was part of the British Empire, not the Italian one, and would not have used the Italian lira.

**Rationale:** This pattern generalizes the Demonym Match (2.1). It handles cases where the names don't align perfectly but the political relationship is clear, such as a constituent republic (`Socialist Republic of Serbia`) using the currency of its federation (`Yugoslav dinar`).

### Pattern 4.2: Modern Polity for ISO Standard

**Signal:** [Positive] — The relation `(X, hasCurrency, ISO 4217)` appears to function as a type assertion, identifying modern polities.

**Confidence:** [Medium] — This pattern is highly effective for the specific case of `ISO 4217` but relies on interpreting the relation's function as a type label rather than its literal meaning. Its effectiveness depends on the structural negative pattern (3.1) to filter exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is a currency standard like 'ISO 4217', is the Tail a currently existing geopolitical entity?

**Where to Apply:** The Head entity's name, and the Tail entity's name and description, interpreted with general knowledge about world geography and history.

**Accept if:** The Head entity is a currency standard (e.g., `ISO 4217`), and the Tail is a modern, currently existing country, constituent country, or major city.

**Concrete Example:**
- For `[Positive]`: Principle: "The relation involving `ISO 4217` is used to mark modern polities whose currencies are part of this international standard." — Correct answer type: `France` and `Netherlands` are modern sovereign states whose currencies (the Euro) are in the ISO 4217 standard. — Hard Negative contrast: `United Kingdom of the Netherlands` is a historical state (1815-1839) that no longer exists and is therefore not a valid candidate.

**Rationale:** This pattern addresses the anomalous case of `ISO 4217`. It correctly identifies that the relation is being used to associate the standard with modern entities. It works in tandem with Pattern 3.1, which explains why a modern country like `Belgium` is a hard negative (it already has a currency specified).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a strong disqualifier.                               |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when the Head is a currency with a clear national demonym in its name. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply when Pattern 2.1 does not fire but a clear historical link exists.     |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Apply only when the Head is a currency standard like `ISO 4217`.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a high-confidence, deterministic negative signal. If a candidate is already known to have a different currency, it can be disqualified immediately with high accuracy.
- **Pattern 2.1 is ranked second** as it is the most precise positive signal. A direct match between the currency's demonym and the polity's name is extremely strong evidence.
- **Pattern 4.1 is ranked third** because it is a semantic generalization of 2.1. It covers more cases by using world knowledge but is less precise and more open to interpretation than a direct string match, making it a good fallback.
- **Pattern 4.2 is ranked last** as it is a highly specialized rule for an edge case (`ISO 4217`). It provides positive evidence for a broad class of "modern" entities and relies on the higher-ranked Pattern 3.1 to filter out false positives.