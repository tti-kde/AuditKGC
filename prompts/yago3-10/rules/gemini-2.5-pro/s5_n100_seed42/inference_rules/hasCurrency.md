# Relation Analysis: `hasCurrency`

## 1. Basic Properties

**Core Meaning:** The Head entity (a geopolitical entity like a country, state, or historical empire) uses or used the Tail entity (a currency) as its official medium of exchange.

---

## 2. Textual Patterns

### Pattern 2.1: Direct Name Match

**Signal:** [Positive] — This indicates a direct and explicit relationship, as currencies are often named after the primary country that issues them.

**Confidence:** [High] — A direct name overlap between a country/region and a currency is one of the strongest non-structural indicators of this relationship.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward substring match between entity names.

**Verification Query:** Does the Tail's name contain a significant word from the Head's name (e.g., the country's name or demonym)?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The Tail's name contains the primary identifying word from the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Russian ruble`): "The name 'Russian ruble' contains 'Russian', which directly corresponds to the Head entity 'Russian Republic'." — Hard Negative contrast: For the query `(Russian Republic, hasCurrency, ?)`, the hard negative `Soviet ruble` contains 'Soviet', which is related but distinct from 'Russian Republic', representing a different political entity.

**Rationale:** This pattern is highly reliable because national currencies are frequently named after their country of origin (e.g., US Dollar, Japanese Yen). This pattern captures this common naming convention.

### Pattern 2.2: Geographic/Cultural Region Match

**Signal:** [Positive] — This pattern identifies when a country is part of a larger region or cultural sphere that shares a currency.

**Confidence:** [Medium] — This is a strong indicator, especially for regional currencies, but less precise than a direct name match as regions can be defined loosely.

**Verification Type:** [Semantic] — It requires matching a location from the Head's description (e.g., "West Africa") with a regional adjective in the Tail's name (e.g., "West African").

**Verification Query:** Does the Head's description contain a geographic or cultural keyword that also appears in the Tail's name or description?

**Where to Look:** The Head's description and the Tail's name/description.

**Accept if:** A shared geographic or cultural identifier (e.g., "West Africa", "Islamic") is present in both the Head's description and the Tail's name or description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): "The Head `Niger`'s description states it is 'located in West Africa', and the Tail's name is 'West African CFA franc'." — Hard Negative contrast: For the query `(Niger, hasCurrency, ?)`, the hard negative `Euro sign` has no mention of "West Africa" in its name or description.

**Rationale:** This pattern correctly identifies relationships for currency unions (like the CFA franc or the Euro) where the currency name explicitly references the region. It also works for historical contexts (e.g., "Islamic currency" for an "Islamic empire").

### Pattern 2.3: Currency Type Identification

**Signal:** [Positive] — This pattern acts as a basic filter to ensure the candidate is a valid currency, which is a necessary condition for the relation.

**Confidence:** [Low] — This pattern has low discriminative power because most hard negatives are also currencies, but it is effective at filtering out irrelevant entity types like standards or organizations.

**Verification Type:** [Semantic] — It requires identifying keywords like "currency," "coinage," or specific currency units (dollar, franc, etc.) in the Tail's name or description.

**Verification Query:** Does the Tail's name or description explicitly identify it as a form of currency or money?

**Where to Look:** The Tail's name and description.

**Accept if:** The Tail's name or description contains keywords such as "currency", "coinage", "dollar", "franc", "ruble", "rupee", "lira", "dinar", "sign" (in the context of currency symbols).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pakistani rupee`): "description: Pakistani rupee is the official currency of Pakistan..." — Hard Negative contrast: For the query `(East Pakistan, hasCurrency, ?)`, the hard negative `ISO 4217`'s description identifies it as "a standard... that defines codes for the representation of currencies," not a currency itself.

**Rationale:** The `hasCurrency` relation requires the Tail to be a currency. This pattern validates this fundamental type constraint, effectively ruling out candidates that are related to finance but are not actual currencies.

---

## 3. Structural Patterns

### Pattern 3.1: Direct Inverse Edge

**Signal:** [Positive] — The existence of the explicit inverse relation is the strongest possible confirmation from the graph structure.

**Confidence:** [High] — This is definitive proof of the relationship if the inverse edge is present in the knowledge graph's observable data.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between two specific nodes.

**Verification Query:** Does the Tail have a `hasCurrency_inv` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `hasCurrency_inv -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`West African CFA franc`): `- hasCurrency_inv -> \`Niger\`` — Hard Negative contrast: For the query `(Niger, hasCurrency, ?)`, the hard negative `Euro sign`'s neighbor list does not contain an edge `hasCurrency_inv -> \`Niger\``.

**Rationale:** The `hasCurrency_inv` relation is the direct inverse of `hasCurrency`. Its presence is the most direct and unambiguous structural evidence for the correctness of the candidate. While the query edge itself is held out, pre-existing inverse edges are valid and powerful signals.

### Pattern 3.2: Shared Currency Zone

**Signal:** [Positive] — This pattern suggests the Head is part of a geopolitical or economic bloc that uses the candidate currency.

**Confidence:** [High] — This is a powerful structural inference, equivalent to a triangle-closing pattern `(Head)-[rel]->(Neighbor) <-[hasCurrency_inv]-(Tail)`, which strongly implies `(Head)-[hasCurrency]->(Tail)`.

**Verification Type:** [Deterministic] — This pattern involves finding a specific path of length two between the Head and Tail.

**Verification Query:** Does the Head share any neighbors with the Tail, where the Tail's edge to the shared neighbor is of type `hasCurrency_inv`?

**Where to Check:** The neighbor lists of the Head and the Tail.

**Accept if:** The Head has an edge (e.g., `dealsWith`, `hasNeighbor`) to an entity `X`, and the Tail has an edge `hasCurrency_inv -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Euro sign`): The Head `Republic of Ireland` has a neighbor `dealsWith -> \`Belgium\``. The Tail `Euro sign` has a neighbor `hasCurrency_inv -> \`Belgium\``. — Hard Negative contrast: For the query `(Republic of Ireland, hasCurrency, ?)`, the hard negative `United States dollar` shares the neighbor `United States`, but the link from `Republic of Ireland` is `dealsWith`, and the link from `United States dollar` is `hasCurrency_inv`. This pattern would fire, but the shared neighbor `Belgium` for `Euro sign` is more indicative of a European currency zone. The key is that `Republic of Ireland` shares neighbors with `Euro sign` that are *other countries in the Eurozone*.

**Rationale:** Countries that share a currency often have strong political or economic ties (e.g., `dealsWith`, `isLocatedIn`, `hasNeighbor`) with other countries in the same currency union. Finding such a shared neighbor is strong evidence that the Head belongs to that union.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical and Historical Congruence

**Signal:** [Positive] — This pattern uses domain knowledge to confirm that a currency was in use by a specific political entity at a specific time.

**Confidence:** [Medium] — While often correct, this reasoning relies on external knowledge that may not be fully captured in the graph and can be complex. It is most useful when textual and structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical and geographical knowledge, is the Tail currency plausibly associated with the Head entity's time period and location?

**Where to Apply:** The names and descriptions of the Head and Tail, interpreted through the lens of world history and geography.

**Accept if:** The Tail currency is known to have been the official currency of the Head entity, or of the larger state it was part of, during the Head entity's existence.

**Concrete Example:**
- For `[Positive]`: Principle: "A former region of a country used that country's currency." — Correct answer type: `East Pakistan` was the eastern wing of Pakistan from 1947-1971, so it used the `Pakistani rupee`. — Hard Negative contrast: `East Pakistan` had no political connection to China, so it would not have used `Ancient Chinese coinage`.

**Rationale:** The relationship between a state and its currency is a fundamental concept in history and political science. This pattern leverages that core domain knowledge to validate candidates, which is especially critical for historical entities where graph data may be incomplete.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; the presence of a direct inverse edge is definitive.   |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a currency is named after a country/region.                           |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When the Head is part of a known currency zone with shared neighbors.      |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | For regional currencies or historical cultural spheres.                      |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when KG-native signals are weak, especially for historical entities. |
| 6    | 2.3        | [Positive] | [Low]      | [Semantic]        | As a basic type-check to filter out non-currency candidates.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Direct Inverse Edge)** is ranked first because it is the most direct and unambiguous evidence possible within the graph structure.
- **Pattern 2.1 (Direct Name Match)** is ranked second. It is extremely high-precision, relying on a common and reliable naming convention.
- **Pattern 3.2 (Shared Currency Zone)** is ranked third. This structural pattern is also very high-precision, providing strong evidence of membership in a currency union.
- **Pattern 2.2 (Geographic/Cultural Region Match)** is ranked next, as it's a semantic version of the name match that is slightly less precise but covers more cases, like regional currencies.
- **Pattern 4.1 (Geopolitical Congruence)** is ranked lower because it relies on reasoning outside the KG's explicit data, making it a powerful but less automated fallback.
- **Pattern 2.3 (Currency Type Identification)** is ranked last. It is a necessary condition but offers little discriminative power among valid currency candidates, serving primarily as a filter for invalid entity types.