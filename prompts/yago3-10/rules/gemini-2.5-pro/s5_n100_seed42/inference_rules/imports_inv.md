# Relation Analysis: `imports_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a country) imports the Head entity (a commodity or product type).

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Country

**Signal:** [Positive] — The relation describes international trade, so the importing entity must be a country.

**Confidence:** [High] — This is a fundamental and necessary type constraint for the Tail entity.

**Verification Type:** [Semantic] — Identifying an entity as a country requires understanding the definition, not just a keyword match.

**Verification Query:** Does the Tail's description identify it as a country, nation, or sovereign state?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The Tail's description contains phrases such as "is a country", "is an island nation", or "is a microstate".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Norway`): "Norway is a Scandinavian country known for its rich history, picturesque landscapes, and high quality of life." — Hard Negative contrast: While all hard negatives in the samples are also countries, this pattern serves as a crucial baseline filter to exclude any non-country candidates that might be proposed by an embedding model.

**Rationale:** The `imports` relation, by definition in this knowledge graph, connects a country to a commodity it imports. Therefore, the Tail of `imports_inv` must be a country.

### Pattern 2.2: Candidate is a Historical Entity

**Signal:** [Negative] — A historical entity that no longer exists cannot participate in current trade activities.

**Confidence:** [High] — This is a definitive logical exclusion. If a country is defunct, it cannot be a current importer.

**Verification Type:** [Semantic] — This check requires interpreting the tense and meaning of the description to understand the entity's current status.

**Verification Query:** Does the Tail's description indicate it is a historical entity that no longer exists?

**Where to Look:** The Tail's description, paying close attention to verb tense and explicit dates of existence.

**Accept if:** The description uses past-tense verbs like "was a state" or provides a range of existence, such as "existed from 1922 to 1991".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Soviet Union`): "Soviet Union was a socialist state that existed from 1922 to 1991..." — Correct answer contrast: The description for `Germany` begins "Germany is a European country...", using the present tense "is" to indicate it is a current entity.

**Rationale:** The `imports` relation describes a contemporary economic activity. A political entity that has been dissolved cannot be an active participant in international trade. This is a high-precision filter for irrelevant historical entities.

---

## 3. Structural Patterns

### Pattern 3.1: High Number of Trade Links to Exporters

**Signal:** [Positive] — A country is more likely to import a commodity if it has established trade relationships with multiple countries that export that same commodity.

**Confidence:** [Medium] — This signal is more discriminative than a single trade link. While not definitive, having multiple such connections strengthens the likelihood of an import relationship.

**Verification Type:** [Semantic] — This pattern requires counting relationships, which is a quantitative assessment rather than a simple binary check.

**Verification Query:** How many distinct entities `Y` exist where the Tail has a `dealsWith` or `dealsWith_inv` edge to `Y`, and `Y` has an `exports` edge to the Head?

**Where to Check:** The Tail's `dealsWith` and `dealsWith_inv` neighbors, and the Head's `exports_inv` neighbors.

**Accept if:** The count of such entities `Y` is 2 or more.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Canada` for query `(wordnet petroleum 114980579, imports_inv, ?)`):
  - `- dealsWith_inv -> \`Algeria\``
  - `- dealsWith_inv -> \`Mongolia\``
  - `- dealsWith_inv -> \`Suriname\``
  The entity `wordnet petroleum 114980579` has `exports_inv` links to `Algeria`, `Mongolia`, and `Suriname`, meaning they are all exporters. The count is 3.
- Hard Negative contrast: For the same query, the hard negative `Honduras` has a `dealsWith_inv -> \`Guatemala\`` link, and `Guatemala` is an exporter of petroleum. However, the count is only 1, which is a weaker signal than the count of 3 for the correct answer `Canada`.

**Rationale:** A single trade link with an exporter is weak evidence, as the trade could be for other goods. However, having trade relationships with multiple exporters of a specific commodity suggests a deeper integration into that commodity's global supply chain, making an import relationship highly plausible.

### Pattern 3.2: Candidate is a Known Importer of Other Commodities

**Signal:** [Positive] — A country that is already known to import some goods is a more plausible candidate for importing other goods compared to a country with no import activity recorded.

**Confidence:** [Low] — This pattern has high recall but low precision. Many countries import goods, so this signal is present in both correct answers and hard negatives, making it a poor discriminator for ranking but a useful baseline indicator of economic activity.

**Verification Type:** [Deterministic] — This is a simple check for the existence of a specific edge type connected to the candidate.

**Verification Query:** Does the Tail have at least one outgoing `imports` edge to any entity?

**Where to Check:** The Tail's neighbor list in the entity dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the form `imports -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Canada` for query `(wordnet petroleum 114980579, imports_inv, ?)`): `- imports -> \`wordnet chemical 114806838\`` — Hard Negative contrast: The hard negative `Honduras` also has an imports edge: `- imports -> \`wordnet fuel 114875077\``. The pattern fires for both, demonstrating its low discriminative power.

**Rationale:** This pattern identifies the candidate as an active participant in global import markets. While not specific to the commodity in the query, it establishes the candidate's general role as an importer, making it more plausible than an entity with no recorded import activity.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided textual and structural patterns are sufficient to guide the completion task. The "Historical Entity" textual pattern (2.2) already incorporates a key piece of general knowledge with high precision. Other general knowledge principles, such as a country's level of industrialization or natural resource endowment, are not consistently represented in the entity descriptions and would require external data, making them unreliable for this specific dataset.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply first as a high-precision filter to eliminate invalid historical entities. |
| 2    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Apply as the primary signal for ranking plausible candidates (countries).      |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a fundamental type check to ensure the candidate is a country.        |
| 4    | 3.2        | [Positive] | [Low]      | [Deterministic]   | Use as a weak confirmation or a fallback signal if other patterns fail.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.2 (Candidate is a Historical Entity)** is ranked first because it is a high-precision negative filter. If it fires, the candidate can be confidently discarded, which is the most efficient first step.
- **Pattern 3.1 (High Number of Trade Links to Exporters)** is ranked second as it is the most effective positive signal for discriminating among plausible country candidates. It provides a quantitative measure to rank candidates based on the strength of their connection to the commodity's supply chain.
- **Pattern 2.1 (Candidate is a Country)** is ranked third. While its confidence as a type-check is high, its discriminative power for ranking is low since most candidates for this relation are already countries. It serves as a necessary condition but is less useful for ranking than Pattern 3.1.
- **Pattern 3.2 (Candidate is a Known Importer of Other Commodities)** is ranked last because it is the weakest signal. It is present for most correct answers and hard negatives, offering very little discriminative power, and should only be used as a low-confidence heuristic.