# Relation Analysis: `hasCurrency_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (typically a country, territory, or historical state) uses the Head entity (a currency) as its official or de facto currency.

---

## 2. Textual Patterns

### Pattern 2.1: Direct Demonym Match

**Signal:** [Positive] — A currency's name often contains the demonym of the primary nation that uses it, making this a highly reliable link.

**Confidence:** [High] — This pattern directly connects the currency to its country of origin, which is almost always a correct answer.

**Verification Type:** [Deterministic] — This is a straightforward string matching task between the demonym in the Head's name and the Tail's name.

**Verification Query:** Does the Head entity's name contain a demonym or country name (e.g., "Pakistani", "Australian", "United States") that is a substring of or matches the Tail entity's name?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** A demonym or country name extracted from the Head's name is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pakistan`): The Head `Pakistani rupee` contains the demonym "Pakistani", which directly corresponds to the Tail name "Pakistan". — Hard Negative contrast: For the same query, the hard negative `Bangladesh` does not contain "Pakistan" or "Pakistani".

**Rationale:** This pattern captures the most common and intuitive relationship between a currency and a country. National currencies are almost always named after the nation that issues them.

### Pattern 2.2: Definition Theme Match

**Signal:** [Positive] — When direct name matching is not possible (e.g., for historical or regional currencies), matching thematic keywords between definitions provides a strong semantic link.

**Confidence:** [Medium] — This pattern is effective for historical contexts but relies on semantic interpretation of definitions, which can be less precise than direct name matching.

**Verification Type:** [Semantic] — It requires interpreting the definitions to identify a shared thematic concept (like "dynasty" or "republic").

**Verification Query:** Does the Head's definition mention a type of entity (e.g., "dynasties", "republics") that is also used to describe the Tail in its own definition?

**Where to Look:** The full text of the Head and Tail entity definitions.

**Accept if:** A noun or noun phrase describing a type of political entity (e.g., "dynasty", "empire", "republic") is present in both the Head's and the Tail's definitions.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tang dynasty`): The Head `Ancient Chinese coinage` has a definition stating it was "used in China during various dynasties". The Tail `Tang dynasty` has a definition describing it as a "Chinese imperial dynasty". The shared theme "dynasty" connects them. — Hard Negative contrast: The hard negative `Xiangyang` is defined as a "prefecture-level city", which does not match the "dynasties" theme in the Head's definition.

**Rationale:** This pattern generalizes beyond simple name matching to capture the underlying relationship type, making it particularly useful for historical entities where naming conventions may not be as direct as for modern nation-states.

---

## 3. Structural Patterns

### Pattern 3.1: Component of Demonym-Matching Entity (`isLocatedIn`)

**Signal:** [Positive] — Territories, dependencies, and sub-national states use the currency of the parent nation they are part of.

**Confidence:** [High] — The `isLocatedIn` relation is a strong, explicit indicator of a hierarchical geopolitical relationship, which almost always implies a shared currency.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge type (`isLocatedIn`) pointing to a specific target entity.

**Verification Query:** Does the Tail have an `isLocatedIn` edge to another entity `X`, where `X`'s name directly matches the demonym or country name found in the Head's name?

**Where to Check:** The outgoing `isLocatedIn` edges from the Tail entity.

**Accept if:** The Tail has an edge `isLocatedIn -> X`, and `X` is the country identified by the demonym in the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Christmas Island`): `- isLocatedIn -> \`\_\_Australia\`` — The target entity `Australia` matches the demonym "Australian" in the Head `Australian dollar`. — Hard Negative contrast: The hard negative `Niue` has the edge `- isLocatedIn -> \`\_\_New Zealand\``, which does not match the demonym "Australian".

**Rationale:** This pattern correctly identifies that constituent parts of a nation (like territories or states) use the national currency, even if their own names do not match the currency's name.

### Pattern 3.2: Candidate Has a Different Currency

**Signal:** [Negative] — An entity cannot have two different official currencies simultaneously (with few exceptions like dual-currency systems, which are rare). Finding an existing, different currency is strong evidence against the candidate.

**Confidence:** [High] — This is a direct logical contradiction. If the graph states a country uses currency Y, it is very unlikely it also uses currency X.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge (`hasCurrency`) pointing to any entity other than the Head.

**Verification Query:** Does the Tail have an outgoing `hasCurrency` edge to any entity that is not the Head of the current query?

**Where to Check:** The outgoing `hasCurrency` edges from the Tail entity.

**Accept if:** The Tail has a `hasCurrency -> Y` edge, and `Y` is not the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Latvia`): `- hasCurrency -> \`\_\_Euro sign\`` — In the query for `Soviet ruble`, the hard negative `Latvia` is shown to have the `Euro sign` as its currency, which is not the `Soviet ruble`. — Correct answer contrast: For the same query, correct answers like `Soviet Union` have an outgoing edge `- hasCurrency -> \`\_\_Soviet ruble\``, which matches the head, or have no `hasCurrency` edge at all in the provided data, so the negative pattern does not fire.

**Rationale:** This pattern uses existing knowledge in the graph to create a powerful exclusion criterion. It is highly precise for disqualifying candidates that are known to have their own, different currency.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Sovereign Nation Status

**Signal:** [Positive] — from a domain knowledge perspective, currencies are primarily associated with sovereign nation-states.

**Confidence:** [Medium] — This principle holds true for the primary user of a currency but doesn't cover territories or dollarized economies. It's a strong heuristic for identifying the "main" answer.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general world knowledge, is the Tail a sovereign nation-state that is geographically and historically associated with the Head currency's name?

**Where to Apply:** Apply to Tail candidates to prioritize them. This involves checking if the entity is a recognized sovereign country, often the one matching the currency's demonym.

**Accept if:** The Tail is generally known to be a sovereign country, and its name or region corresponds to the currency's origin.

**Concrete Example:**
- For `[Positive]`: Principle: "National currencies are primarily issued and used by sovereign nation-states." — Correct answer type: For the query `(South African rand, hasCurrency_inv, ?)`, `South Africa` is the sovereign nation that issues and uses this currency. — Hard Negative contrast: `Orange Free State` was a historical Boer republic and a predecessor to modern South Africa; it is not the contemporary sovereign entity associated with the rand.

**Rationale:** This pattern helps prioritize the most likely primary user of a currency among a set of plausible candidates. While a state like `New South Wales` uses the Australian dollar, the sovereign nation `Australia` is the more fundamental answer. This is signal that is not always captured in the graph structure.

### Pattern 4.2: Membership in Monetary Union or Dollarization

**Signal:** [Positive] — from a domain knowledge perspective, some countries use a foreign or regional currency due to specific economic agreements or unilateral adoption.

**Confidence:** [Medium] — This is essential for explaining cases not covered by name matching or structural links, but it relies entirely on external domain knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of economics, is the Tail known to be part of a formal monetary union that uses the Head currency, or is it a country known to have "dollarized" by adopting this currency?

**Where to Apply:** Apply to Tail candidates that lack a direct textual or structural link to the Head. This requires knowledge of specific economic blocs (e.g., WAEMU) or policies (e.g., dollarization).

**Accept if:** The Tail is a country known to participate in a monetary union or has officially adopted the Head currency.

**Concrete Example:**
- For `[Positive]`: Principle: "A country may use a foreign currency through a monetary union or by unilateral adoption (dollarization)." — Correct answer type: For the query `(United States dollar, hasCurrency_inv, ?)`, `Ecuador` is a sovereign nation known to have officially adopted the USD. — Hard Negative contrast: A neighboring country like `Honduras` has not adopted the USD and maintains its own currency (the Lempira).

**Rationale:** This pattern is a crucial fallback that captures real-world economic relationships that are not represented by simple textual or structural graph properties. It explains why countries like `El Salvador` or `Ecuador` use the US Dollar, and why several West African nations use the `West African CFA franc`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.2 | [Negative] | [High] | [Deterministic] | Always apply first to prune incorrect candidates with a known different currency. |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | Apply to find the primary country via direct name match. |
| 3 | 3.1 | [Positive] | [High] | [Deterministic] | Apply to find territories/states of the primary country. |
| 4 | 2.2 | [Positive] | [Medium] | [Semantic] | Apply for historical currencies where definitions provide a thematic link. |
| 5 | 4.1 | [Positive] | [Medium] | [Semantic] | Use to prioritize sovereign nations over sub-national entities or other types. |
| 6 | 4.2 | [Positive] | [Medium] | [Semantic] | Use as a fallback for candidates with no other signal, based on economic knowledge. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a highly precise negative filter. Disqualifying a candidate based on a direct contradiction is the most reliable inference.
- **Pattern 2.1** is ranked second as it is the most precise positive pattern, directly identifying the primary nation for a currency via its name.
- **Pattern 3.1** is ranked third because it logically extends Pattern 2.1, using a high-confidence structural link (`isLocatedIn`) to find associated territories.
- **Pattern 2.2** is ranked fourth. It is a powerful tool for historical contexts but is ranked below deterministic patterns because its semantic nature makes it slightly less precise.
- **Pattern 4.1** is ranked fifth. It's a useful heuristic for prioritizing the most "important" or primary answer (the sovereign nation) but doesn't discover new links as effectively as the patterns above it.
- **Pattern 4.2** is ranked last because it relies on external world knowledge not present in the graph. It is essential for coverage on tricky cases (like dollarization) but should only be used when more direct, KG-internal signals are unavailable.