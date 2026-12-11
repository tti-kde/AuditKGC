# Relation Analysis: `hasCurrency_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a geopolitical entity (e.g., a country, empire, or republic) that officially uses or used the Head entity (a currency).

---

## 2. Textual Patterns

### Pattern 2.1: Head Description Match

**Signal:** [Positive] — The definition of a currency often explicitly names the state that issued it, providing a direct and reliable link.

**Confidence:** [High] — This pattern relies on a direct statement in the Head's definition, which is a very strong form of evidence.

**Verification Type:** [Semantic] — This requires matching the name of the Tail entity within the Head's definition text, which may involve resolving slight name variations.

**Verification Query:** Does the Head entity's description contain the name of the Tail entity?

**Where to Look:** The full text of the Head entity's description.

**Accept if:** The name of the Tail entity is present in the description of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Socialist Federal Republic of Yugoslavia` for Head `Yugoslav dinar`): "Yugoslav dinar was the official currency of the Socialist Federal Republic of Yugoslavia from 1944 until 1992..." — Hard Negative contrast: The description does not mention the more general entity `Yugoslavia` or other hard negatives like `Croatia`.

**Rationale:** This pattern is highly reliable because the definition of a currency is fundamentally tied to the polity that used it. When this information is present, it is one of the most direct signals available.

### Pattern 2.2: Demonym/Country Name Match

**Signal:** [Positive] — Currencies are very frequently named after the country, region, or people that use them.

**Confidence:** [High] — The correlation between a currency's name (e.g., "French franc") and the associated country's name ("France") is extremely common and reliable.

**Verification Type:** [Deterministic] — This pattern can be implemented as a straightforward substring search.

**Verification Query:** Does the Tail entity's name contain the demonym or country name found in the Head entity's name?

**Where to Look:** The Head entity's name (to extract the demonym, e.g., "French" from "French franc") and the Tail entity's name.

**Accept if:** The demonym or country name from the Head's name appears as a substring in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Second French Empire` for Head `French franc`): "French" — Hard Negative contrast: The name `Kingdom of Bavaria` does not contain "French".

**Rationale:** This pattern leverages a strong and common naming convention for currencies. It is broadly applicable across many historical and modern examples and is highly effective at filtering out geographically and politically unrelated candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Exclusive Currency Constraint

**Signal:** [Negative] — A candidate entity is very unlikely to be correct if the knowledge graph already states it has a different currency.

**Confidence:** [High] — With few exceptions (like dual currency periods), a geopolitical entity has one official currency at a time. An existing, different `hasCurrency` relation is a strong disqualifier.

**Verification Type:** [Deterministic] — This is a direct check of a specific edge type for the candidate entity.

**Verification Query:** Does the Tail have an outgoing `hasCurrency` edge to an entity that is not the Head?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** The Tail has an edge of the form `hasCurrency -> [Some Other Currency]`, where `[Some Other Currency]` is not the Head entity of the query.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Soviet Union` for Head `Russian ruble`): `- hasCurrency -> \`Soviet ruble\`` — Correct answer contrast: Correct answers like `Russian Empire` do not have a `hasCurrency` edge to a different currency in the provided data, so the pattern does not fire on them.

**Rationale:** This pattern operationalizes the common-sense rule that a country has one currency. It is extremely effective at pruning hard negatives that are themselves valid geopolitical entities but are associated with a different currency in the graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical Association

**Signal:** [Positive] — This captures the real-world principle that a currency's use can extend beyond the primary nation-state to its predecessors, successors, or dependent territories.

**Confidence:** [Medium] — This requires external domain knowledge, which is reliable but less directly verifiable from the graph data alone. It's a powerful fallback when name matching fails.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical and political knowledge, is the Tail entity a successor state, predecessor state, or a politically/economically dependent territory of the primary nation associated with the Head currency?

**Where to Apply:** Use when textual name matching (Pattern 2.2) fails. Identify the primary nation for the currency (e.g., Russia for the ruble) and evaluate the candidate's historical/political relationship to it.

**Accept if:** The Tail is a known historical predecessor, successor, or politically/economically dependent territory of the nation primarily associated with the Head currency.

**Concrete Example:**
- For `[Positive]`: Principle: "A currency is used by its primary nation and its dependent territories." — Correct answer type: "For the `Russian ruble`, `South Ossetia` is a correct answer. It is a breakaway state that is economically integrated with and politically supported by Russia, and it uses the ruble as its currency." — Hard Negative contrast: "`Georgia (country)` is a hard negative. It is a sovereign state with its own currency (the lari) and is not politically or economically integrated with Russia in a way that would lead to using the ruble."

**Rationale:** This pattern is crucial for handling cases not covered by simple name matching. Geopolitical relationships like protectorates, client states, or historical empires and their successor states often share a currency, and this pattern captures that domain knowledge.

### Pattern 4.2: Entity Scope Mismatch

**Signal:** [Negative] — This pattern helps distinguish between a correct, specific historical entity and an incorrect, overly broad or ambiguous one.

**Confidence:** [Medium] — This requires careful interpretation of historical context and entity definitions to identify when a candidate is at the wrong level of granularity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a more general or ambiguous concept compared to other, more specific candidates that precisely match the historical context of the Head currency?

**Where to Apply:** When a candidate seems plausible but is a hard negative, especially when it's a "parent" concept to a correct answer (e.g., `Yugoslavia` vs. `Socialist Federal Republic of Yugoslavia`).

**Accept if:** The Tail entity represents a broad period or concept that spans multiple distinct currency regimes, while more specific entities exist that align precisely with the currency's lifespan.

**Concrete Example:**
- For `[Negative]`: Principle: "Currencies are tied to specific state incarnations, not overly broad historical labels." — Hard Negative type: "For the `Yugoslav dinar` (defined as the 1944-1992 currency), the entity `Yugoslavia` (defined as 1918-1992) is a hard negative because it is too broad, also covering the pre-1944 Kingdom which used a different currency." — Correct answer contrast: "`Socialist Federal Republic of Yugoslavia` is a correct answer because it is the specific state that existed from 1945-1992 and whose official currency was the one in the query, as confirmed by the Head's description."

**Rationale:** This pattern provides a crucial tool for disambiguation. KGs often contain entities at multiple levels of abstraction (e.g., "Roman Empire" vs. "Principate" vs. "Dominate"). This rule helps select the entity with the correct historical scope for the specific currency in question, pruning near-misses that are conceptually related but factually incorrect for the given relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; strong evidence against a candidate.                   |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when Head has a detailed description; very reliable.                 |
| 3    | 2.2        | [Positive] | [High]     | [Deterministic]   | The primary pattern for most cases where the currency name includes a demonym. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback for when name matching fails but a known political link exists.   |
| 5    | 4.2        | [Negative] | [Medium]   | [Semantic]        | A refinement rule to disqualify candidates that are too general or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This negative, deterministic structural check is ranked first due to its extremely high precision. If a candidate is known to use a different currency, it is almost certainly incorrect. This is the most effective filter.
- **Rank 2 (Pattern 2.1):** A direct mention in the Head's definition is explicit, high-quality evidence. It is ranked just below the structural exclusion rule because it's slightly less common but equally decisive when present.
- **Rank 3 (Pattern 2.2):** Demonym matching is the workhorse pattern, covering a large number of cases with high accuracy. It's ranked below the first two because it relies on a naming convention that, while strong, is not as definitive as a structural constraint or an explicit definition.
- **Rank 4 (Pattern 4.1):** This general knowledge pattern is ranked lower because it relies on external information and is less precise than direct textual or structural signals. It serves as a crucial fallback to find correct answers that don't follow standard naming conventions.
- **Rank 5 (Pattern 4.2):** This negative pattern is a final, subtle check. It's used to resolve ambiguity between closely related candidates and is ranked last because it requires the most nuanced interpretation and is applied after other signals have been considered.