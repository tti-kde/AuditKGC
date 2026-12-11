# Relation Analysis: `hasCurrency`

## 1. Basic Properties

**Core Meaning:** The Head (a geopolitical entity, like a country or territory) uses the Tail (a currency) as its official or de facto medium of exchange.

---

## 2. Textual Patterns

### Pattern 2.1: Country Name Prefix Match

**Signal:** [Positive] — This is a strong positive signal because currencies are very often named after the country that issues them.

**Confidence:** [High] — This naming convention is extremely common and provides a direct, unambiguous link between the country and the currency.

**Verification Type:** [Deterministic] — This is a simple string prefix match that does not require semantic interpretation.

**Verification Query:** Does the Tail's name start with the Head's full name, followed by a space?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** `Tail.name.startsWith(Head.name + " ")`

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States dollar`): "United States dollar" — Hard Negative contrast: The name "French franc" does not start with "United States".

**Rationale:** This pattern captures the most common and explicit naming convention for currencies, where the country's name is used as a direct prefix for the currency name (e.g., United States dollar, Canadian dollar). When it fires, it is a highly reliable indicator.

### Pattern 2.2: Definitional Confirmation

**Signal:** [Positive] — This is a strong positive signal as the definition of a currency explicitly states its primary user.

**Confidence:** [High] — The primary purpose of a currency's definition is to state where it is used. This is a core, defining property.

**Verification Type:** [Semantic] — It requires understanding phrases like "currency of" and matching the entity name, which may have variations (e.g., "the United States" vs. "United States").

**Verification Query:** Does the Tail's definition state that it is the currency of the Head entity?

**Where to Look:** The Tail's definition text.

**Accept if:** The Tail's definition contains a phrase such as "currency of [Head Name]" or "official currency of [Head Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States dollar`): "United States dollar is the official currency of the United States..." — Hard Negative contrast: The definition for `Italian lira` states it was the "official currency of Italy", not the United States.

**Rationale:** An entity's definition provides its essential context. For a currency, this context is almost always the country or region that uses it. This pattern leverages that fundamental descriptive information.

### Pattern 2.3: Non-Currency Type Rejection

**Signal:** [Negative] — This pattern identifies candidates that are semantically the wrong type to be a currency.

**Confidence:** [Medium] — It's effective at filtering out irrelevant candidates but does not help distinguish between multiple valid currency candidates.

**Verification Type:** [Semantic] — It requires interpreting the definition to understand the entity's core type (e.g., "standard", "symbol" vs. "currency").

**Verification Query:** Does the Tail's definition describe it as something other than a currency, such as a "standard" or a "symbol"?

**Where to Look:** The Tail's definition text.

**Accept if:** The Tail's definition contains keywords like "standard", "symbol", "code", or "sign" instead of "currency".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`ISO 4217`): "ISO 4217 is a standard published by the International Organization for Standardization that defines codes for the representation of currencies and funds." — Correct answer contrast: The definition for `United States dollar` explicitly identifies it as the "official currency".

**Rationale:** The `hasCurrency` relation must point to an entity that is a currency. This pattern acts as a basic type-check, disqualifying candidates that are related to currency but are not currencies themselves (e.g., standards, symbols, or economic concepts).

---

## 3. Structural Patterns

N/A

**Rationale:** The primary structural signal available in the sample data, shared neighbors, is not discriminative. For the query `(United States, hasCurrency, ?)`, both the correct answer (`United States dollar`) and a hard negative (`Euro sign`) share multiple neighbors with the head entity (`United States`). The correct answer shares neighbors that are US territories, while the hard negative shares neighbors that are European trading partners. Distinguishing these requires semantic understanding of the neighbors, not just their existence, making a purely structural pattern unreliable.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Demonym Adjective Match

**Signal:** [Positive] — This is a positive signal because it captures a common currency naming convention not covered by exact string matching.

**Confidence:** [High] — Many currencies are named using the adjectival form (demonym) of the country's name. This is a very reliable linguistic pattern.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires external knowledge of demonyms (e.g., France -> French, Switzerland -> Swiss).

**Verification Query:** Does the Tail's name contain the demonym (adjectival form) corresponding to the Head entity's country name?

**Where to Apply:** The Head entity name and the Tail entity name, using general knowledge of how country names are converted to adjectives.

**Accept if:** A word in the Tail's name is the known demonym for the Head country.

**Concrete Example:**
- For `[Positive]`: Principle: "Currencies are often named using the demonym of the country that issues them." — Correct answer type: For a head like `France`, the currency `French franc` contains the demonym "French". For `Italy`, the currency `Italian lira` contains "Italian". — Hard Negative contrast: For the head `United States`, a candidate like `French franc` is a poor match because "French" is the demonym for France, not the United States.

**Rationale:** This pattern generalizes the exact name matching of Pattern 2.1. It allows the system to correctly identify relationships like `(France, hasCurrency, French franc)` where a strict prefix match would fail. It encodes a common-sense linguistic rule about how countries and their associated concepts are named.

### Pattern 4.2: Temporal Inconsistency

**Signal:** [Negative] — This pattern identifies a strong disqualifying feature based on temporal logic.

**Confidence:** [High] — A contemporary country cannot have a historical, defunct currency as its current official currency.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires interpreting words like "former" and knowing the Head entity's current status.

**Verification Query:** Is the Tail described as a "former" or "historical" currency, while the Head is a currently existing geopolitical entity?

**Where to Apply:** The Tail's definition and general knowledge about the Head's status (contemporary vs. historical).

**Accept if:** The Tail's definition contains keywords like "former", "historical", "replaced by", or "used until [year]", and the Head is a contemporary entity.

**Concrete Example:**
- For `[Negative]`: Principle: "A contemporary geopolitical entity uses a contemporary currency, not a historical one." — Hard Negative type: `French franc` is described as a "former currency ... replaced by the euro in 2002." This makes it an invalid candidate for a contemporary entity like `United States`. — Correct answer contrast: `United States dollar` is described as the "official currency", implying current use, which is consistent with the contemporary status of the `United States`.

**Rationale:** This pattern applies real-world temporal reasoning. The `hasCurrency` relation implies current use for contemporary entities. By identifying currencies explicitly marked as historical, this pattern can effectively and accurately prune a large class of incorrect candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a direct name prefix match is the strongest signal.    |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply if 2.1 fails; check for explicit confirmation in the definition.     |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply if 2.1/2.2 fail; generalizes name matching to include demonyms.      |
| 4    | 4.2        | [Negative] | [High]     | [Semantic]        | Apply to filter candidates; disqualify any that are historical/former.     |
| 5    | 2.3        | [Negative] | [Medium]   | [Semantic]        | Apply as a filter; disqualify candidates that are not currency types.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) are ranked highly here because they encode core, reliable domain knowledge about currency naming and usage that is as precise as the textual signals.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** Ranked first for its high precision and deterministic nature. An exact prefix match is the most unambiguous signal possible.
- **Rank 2 (Pattern 2.2):** Ranked second as it provides equally strong evidence as 2.1 but requires semantic parsing of the definition, making it slightly less direct.
- **Rank 3 (Pattern 4.1):** A powerful generalization of 2.1 that captures a very common naming convention (demonyms). It's ranked after the direct textual matches but is essential for cases they miss.
- **Rank 4 (Pattern 4.2):** A highly precise negative filter. It's ranked after the primary positive patterns because its role is to prune the candidate set, which is most effective after plausible candidates have been identified.
- **Rank 5 (Pattern 2.3):** Ranked last because it's a broad type-check. While useful for eliminating obviously wrong candidates, it has low precision for distinguishing between multiple valid currency candidates.