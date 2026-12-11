# Relation Analysis: `hasCurrency`

## 1. Basic Properties

**Core Meaning:** The Head (a geopolitical entity like a country, region, or historical state) uses or used the Tail (a currency or currency symbol) as its official medium of exchange.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Currency

**Signal:** [Positive] — This is a fundamental type constraint; a candidate must be a form of currency to be a valid answer for this relation.

**Confidence:** [High] — If a candidate is not a currency, it cannot be the correct answer. This is a necessary, though not sufficient, condition.

**Verification Type:** [Semantic] — This requires interpreting the definition to see if it describes a currency, coinage, or currency symbol, as the exact word "currency" may not always be present.

**Verification Query:** Does the Tail's name or definition explicitly identify it as a currency, coinage, or a symbol representing a currency?

**Where to Look:** The Tail entity's name and full definition text.

**Accept if:** The definition contains phrases like "is a currency", "is the official currency of", "form of currency", "historical ... currency", or "symbol used to represent the currency".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pakistani rupee`): "Pakistani rupee is the official **currency** of Pakistan, issued and regulated by the State Bank of Pakistan." — Hard Negative contrast: The definition for `ISO 4217` identifies it as a "standard", not a currency.

**Rationale:** This pattern establishes the correct semantic type for the Tail entity. It's effective at filtering out related but incorrect entity types, such as standards or organizations that deal with currency.

### Pattern 2.2: Geographic/Political Name Overlap

**Signal:** [Positive] — A shared name component between a country/region and a currency is a very strong indicator of a direct relationship.

**Confidence:** [High] — This pattern has very high precision. Currencies are often named after the nation that issues them.

**Verification Type:** [Deterministic] — This pattern checks for a literal string match of a geographic or political term.

**Verification Query:** Does the Tail's name contain a demonym, country name, or adjective that is also present in the Head's name?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** A non-trivial token (e.g., "Russian", "Pakistani", "African") is present in both the Head's name and the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russian ruble`): The name contains "Russian". The Head entity is `Russian Republic`. — Hard Negative contrast: For the query `(Russian Republic, hasCurrency, ?)`, the hard negative `Soviet ruble` contains "Soviet", which is a different political term and does not match "Russian".

**Rationale:** This pattern captures the common naming convention where a currency is explicitly tied to a nation-state or region. When this signal is present, it is one of the most reliable indicators of a correct answer.

### Pattern 2.3: Tail Definition Mentions Head's Group

**Signal:** [Positive] — If a currency's definition states it is used by a group (e.g., a union, a region) to which the Head belongs, it is a strong positive signal.

**Confidence:** [High] — This directly confirms the relationship, even if the Head entity itself is not mentioned by name.

**Verification Type:** [Semantic] — This requires understanding the group/region mentioned in the Tail's definition and knowing that the Head is a member.

**Verification Query:** Does the Tail's definition state that it is the currency of a supranational union, region, or historical movement that the Head entity is a known member of?

**Where to Look:** The Tail's definition text, in conjunction with general knowledge about the Head entity.

**Accept if:** The Tail's definition mentions a group (e.g., "European Union", "West African countries", "Islamic empires") and the Head is a member of that group.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Euro sign`): "Euro sign is a symbol used to represent the currency of the **European Union**..." The Head, `Republic of Ireland`, is a member of the European Union. — Hard Negative contrast: For the query `(Republic of Ireland, hasCurrency, ?)`, the hard negative `United States dollar`'s definition links it to the "United States", a country Ireland is not part of.

**Rationale:** This pattern covers monetary unions and historical currency zones where a direct name match is absent. It correctly links entities like `Republic of Ireland` to the `Euro sign` by identifying the mediating entity (`European Union`).

### Pattern 2.4: Tail is a Standard or Code

**Signal:** [Negative] — An entity that is a standard for representing currencies is not a currency itself and should be disqualified.

**Confidence:** [High] — This is a highly precise exclusion rule. Standards organizations and their products are a common source of confusion for models.

**Verification Type:** [Semantic] — This requires identifying keywords like "standard" or "code" in the entity's definition.

**Verification Query:** Does the Tail's name or definition identify it as a "standard" or "code"?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The definition contains the word "standard" or "codes".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`ISO 4217`): "ISO 4217 is a **standard** published by the International Organization for Standardization that defines **codes** for the representation of currencies and funds." — Correct answer contrast: The definition for the correct answer `Pakistani rupee` identifies it as a "currency", not a standard.

**Rationale:** This pattern is crucial for discriminating between a currency and a meta-level concept related to currencies. `ISO 4217` appears as a hard negative in every sample case, making this a very effective and necessary rule.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence via Shared Neighbors

**Signal:** [Positive] — If the Head entity shares neighbors (especially geographic or trade partners) with the Tail currency, it suggests they exist in the same geopolitical context.

**Confidence:** [Medium] — This is a strong signal when present, but not all correct pairs have shared neighbors in the graph. It can also fire weakly for hard negatives, but typically fires more strongly for correct answers.

**Verification Type:** [Deterministic] — This pattern relies on a direct check of common nodes in the 1-hop neighborhood of the Head and Tail.

**Verification Query:** Do the Head and Tail share one or more neighbors, where the Tail is connected to the shared neighbor via `hasCurrency_inv`?

**Where to Check:** The 1-hop neighbor lists of the Head and the Tail candidate.

**Accept if:** There is at least one entity `X` such that `(Head, r, X)` and `(Tail, hasCurrency_inv, X)` exist in the graph for some relation `r`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): `- hasCurrency_inv -> \`\_\_Benin\`` — The Head `Niger` has a neighbor `- hasNeighbor -> \`\_\_Benin\``. This shared neighbor `Benin` links the two. — Hard Negative contrast: For the query `(Niger, hasCurrency, ?)`, the hard negative `Italian lira` has no neighbors in common with `Niger`.

**Rationale:** This pattern formalizes the intuition that countries that are neighbors or trade partners often share economic ties, including currency unions. The shared neighbors are other countries that use the same currency, providing strong contextual evidence.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical and Historical Context

**Signal:** [Positive] — A currency is valid for a geopolitical entity if it was in use by that entity during its period of existence.

**Confidence:** [High] — This is a fundamental real-world constraint, but it requires external knowledge not always present in the graph's structure or text.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical and geographical knowledge, was the Tail currency the official or de facto currency of the Head entity?

**Where to Apply:** This reasoning applies to all Head-Tail pairs, but is most crucial when textual and structural signals are ambiguous or absent. It involves checking for historical (e.g., `East Pakistan`) or modern (e.g., `Republic of Ireland`) context.

**Accept if:** The Head entity is known to be part of the political, economic, or historical sphere where the Tail currency was used.

**Concrete Example:**
- For `[Positive]`: Principle: "A former political entity used the currency of the state it was part of." — Correct answer type: `East Pakistan` was a province of Pakistan from 1947 to 1971 and therefore used the `Pakistani rupee`. — Hard Negative contrast: The `Soviet ruble` has no historical connection to Pakistan and would be an anachronistic and geographically incorrect currency for `East Pakistan`.

**Rationale:** This pattern uses domain knowledge to resolve ambiguities that the KG data alone cannot. For example, it correctly links `Umayyad Caliphate` to `Gold dinar` based on the shared "Islamic" historical context, and `East Pakistan` to `Pakistani rupee` based on direct historical fact, even with no structural links in the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.4        | [Negative] | High       | Semantic          | Always apply first to filter out non-currency candidates like standards.   |
| 2    | 2.2        | [Positive] | High       | Deterministic     | When a currency's name contains the country's name/demonym.                |
| 3    | 2.3        | [Positive] | High       | Semantic          | When a currency's definition mentions a group/union the Head belongs to.   |
| 4    | 3.1        | [Positive] | Medium     | Deterministic     | When Head and Tail share neighbors, indicating a shared geopolitical sphere. |
| 5    | 2.1        | [Positive] | High       | Semantic          | As a basic check to ensure the candidate is a currency.                    |
| 6    | 4.1        | [Positive] | High       | Semantic          | As a fallback using historical/geopolitical knowledge when other signals fail. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.4):** A high-precision negative filter is the most efficient way to reduce the candidate space. Removing junk candidates like `ISO 4217` is a top priority.
- **Rank 2 (Pattern 2.2):** Direct name overlap is the most precise positive signal. It is deterministic and almost never wrong when it fires.
- **Rank 3 (Pattern 2.3):** Mention of the Head's group in the Tail's definition is also extremely high precision, covering cases like currency unions where name overlap doesn't apply.
- **Rank 4 (Pattern 3.1):** The structural signal of shared neighbors is strong evidence of a shared context, but ranked below textual patterns because it's less frequent and can sometimes fire for plausible but incorrect negatives.
- **Rank 5 (Pattern 2.1):** This is a basic sanity check. It's ranked lower because most hard negatives are also currencies, so it has less discriminative power than the patterns above it, but it's more fundamental than general knowledge.
- **Rank 6 (Pattern 4.1):** General knowledge is the ultimate fallback. It is powerful but requires external information, making it less preferable than signals directly observable in the KG. It is used to resolve cases where KG data is sparse.