# Relation Analysis: `hasCurrency`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a geopolitical entity like a country or historical state, uses or used the Tail entity, a currency, as its official medium of exchange.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Demonym/Location Name

**Signal:** [Positive] — A shared name component between a place and its currency (e.g., Russia/Russian) is a very strong indicator of a direct relationship.

**Confidence:** [High] — This pattern is highly precise when it applies, as currencies are frequently named after the nations that issue them.

**Verification Type:** [Deterministic] — This is a direct string comparison of entity names for a shared, non-trivial token.

**Verification Query:** Does a non-stopword token from the Head entity's name appear in the Tail entity's name?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** A significant word (e.g., a country name or demonym) from the Head's name is present as a substring or token in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russian ruble`): "The name 'Russian ruble' contains the token 'Russian', which matches the Head entity `Russian Republic`." — Hard Negative contrast: The name `Soviet ruble` does not contain the token 'Russian' from `Russian Republic`.

**Rationale:** This pattern captures the common convention of naming a currency after its country of origin (e.g., Pakistani Rupee, Russian Ruble). It is a highly reliable and precise signal.

### Pattern 2.2: Geographic/Cultural Context Match

**Signal:** [Positive] — This indicates that the currency is relevant to the Head entity's specific geographic region or cultural sphere.

**Confidence:** [Medium] — While a good indicator, geographic terms can be broad, and this pattern is less precise than a direct name match.

**Verification Type:** [Semantic] — Requires interpreting terms like "West African" or "Islamic" and matching them to the context of the Head entity.

**Verification Query:** Does the Tail's name or description contain a geographic or cultural keyword that is also mentioned in the Head's name or description?

**Where to Look:** The Head's description and the Tail's name and description.

**Accept if:** The Tail's name or description contains a regional (e.g., "West African") or cultural (e.g., "Islamic") identifier that matches the known context of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): "The Tail name 'West African CFA franc' contains the regional identifier 'West African'. The Head entity `Niger`'s description states it is 'located in West Africa'." — Hard Negative contrast: The name `French franc` does not contain a regional identifier that matches `Niger`'s context.

**Rationale:** This pattern identifies regional currencies (like the CFA franc) or historical currencies tied to a cultural sphere (like the Gold dinar for an Islamic caliphate). It's effective when a direct name match is not possible.

### Pattern 2.3: Negative: Currency Standard

**Signal:** [Negative] — This pattern identifies entities that are related to currency but are not currencies themselves, making them invalid tails for this relation.

**Confidence:** [High] — An entity explicitly defined as a "standard" is definitively not a medium of exchange.

**Verification Type:** [Semantic] — Requires understanding the meaning of the word "standard" in the context of the entity's definition.

**Verification Query:** Does the Tail's description state that it is a "standard"?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description includes the phrase "is a standard" or similar wording indicating it is a classification system, not a currency.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`ISO 4217`): "ISO 4217 is a standard published by the International Organization for Standardization that defines codes for the representation of currencies..." — Correct answer contrast: The description for `Pakistani rupee` states it "is the official currency of Pakistan," confirming it is a currency, not a standard.

**Rationale:** Some hard negatives are meta-entities that describe or categorize currencies. This pattern effectively filters out these incorrect candidates, such as `ISO 4217`, by identifying disqualifying keywords in their definitions.

---

## 3. Structural Patterns

### Pattern 3.1: Regional Currency via Shared Neighbors

**Signal:** [Positive] — If a country's neighbors use a specific currency, it is strong evidence that the country is part of a regional currency union and uses the same currency.

**Confidence:** [High] — This pattern reflects real-world geopolitical structures like the West African CFA zone. The signal from multiple neighbors is much stronger than a single shared entity.

**Verification Type:** [Semantic] — It requires checking for a pattern across multiple neighbors, making it more than a single deterministic check.

**Verification Query:** Does the Head entity share at least two neighbors (via `hasNeighbor`) with the Tail entity (where neighbors of the Tail are entities linked by `hasCurrency_inv`)?

**Where to Check:** The `hasNeighbor` edges of the Head and the `hasCurrency_inv` edges of the Tail.

**Accept if:** There is a significant overlap in the set of the Head's neighbors and the set of entities that use the Tail currency.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): `Niger` has neighbors `- hasNeighbor -> \`Benin\`` and `- hasNeighbor -> \`Burkina Faso\``. The Tail `West African CFA franc` has users `- hasCurrency_inv -> \`Benin\`` and `- hasCurrency_inv -> \`Burkina Faso\``. — Hard Negative contrast: For the hard negative `Euro sign`, `Niger` has no neighbors that also have a `hasCurrency_inv` edge to `Euro sign`.

**Rationale:** This structural pattern is excellent at identifying currencies used by regional blocs. The path `Head -hasNeighbor-> X <-hasCurrency_inv- Tail` indicates a shared regional context, and when this pattern repeats for multiple neighbors (X), the evidence becomes compelling.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geotemporal Plausibility

**Signal:** [Positive] — This pattern acts as a sanity check, ensuring that the proposed currency could have plausibly been used by the head entity, given their respective time periods and geographic locations.

**Confidence:** [Medium] — This relies on general world knowledge, which can be ambiguous. However, it is very effective at eliminating anachronistic or geographically nonsensical candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical and geographical knowledge, is it plausible that the Head entity would have used the Tail currency?

**Where to Apply:** The names and descriptions of the Head and Tail, interpreted through the lens of general world knowledge about history and geography.

**Accept if:** The Tail currency originates from a time and place consistent with the Head entity's existence.

**Concrete Example:**
- For `[Positive]`: Principle: "Historical empires used currencies relevant to their time and region." — Correct answer type: For the Head `Umayyad Caliphate` (an early Islamic empire), the Tail `Gold dinar` ("a historical Islamic currency") is a geotemporally plausible currency. — Hard Negative contrast: The hard negative `Ancient Chinese coinage` is implausible, as Chinese currency was not used by a Middle Eastern caliphate.

**Rationale:** This pattern provides a crucial fallback when textual and structural signals are sparse. It leverages common-sense knowledge to prune candidates that are obviously incorrect due to historical or geographical mismatches, such as an ancient empire using a modern currency or a European state using an Asian one.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a currency is named after its country/region.                         |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | To filter out candidates that are standards/codes, not actual currencies.    |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | When the Head is part of a region with a shared currency (e.g., WAEMU).    |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | For regional or historical currencies not directly named after the Head.    |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general sanity check, especially when other signals are not present. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because the direct name match is the most precise and unambiguous positive signal available.
- **Pattern 2.3 is ranked second** as it is a highly reliable negative filter that removes a specific class of incorrect entities with high confidence.
- **Pattern 3.1 is ranked third** because evidence of a regional currency union from multiple neighbors is a very strong, structurally-grounded signal.
- **Pattern 2.2 is ranked fourth** as it provides good semantic coverage for cases not caught by direct name matching, though it is less precise than the higher-ranked patterns.
- **Pattern 4.1 is ranked last** because it is the most general and relies on implicit knowledge. It is a valuable fallback for pruning absurd candidates but is less precise for discriminating between plausible ones.