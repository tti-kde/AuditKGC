# Relation Analysis: `imports_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a country) imports the Head entity (a commodity). This is the inverse of the `imports` relation, so `(Tail, imports, Head)` is the underlying fact.

---

## 2. Textual Patterns

N/A

**Rationale:** The Head entities are WordNet synsets for commodities (e.g., `wordnet petroleum 114980579`), and the Tail entities are countries (e.g., `France`, `India`). While these entity types are consistent, their names and definitions do not offer discriminative signals to distinguish correct Tail candidates from hard negatives, as both groups typically consist of countries with general-purpose descriptions.

---

## 3. Structural Patterns

### Pattern 3.1: Trades With Known Exporter

**Signal:** [Positive] — A country is likely to import a commodity if it has established trade relations with a known exporter of that commodity.

**Confidence:** [Medium] — This pattern models a primary mechanism of international trade. However, its discriminative power is reduced when the exporters are major economies (like Germany or Russia) that trade with nearly all other candidates, making the signal less specific.

**Verification Type:** [Deterministic] — This pattern is verified by checking for specific 2-hop paths in the graph.

**Verification Query:** Does the Tail have a `dealsWith` or `dealsWith_inv` edge to any entity `X` that has an `exports_inv` edge to the Head?

**Where to Check:** The 1-hop neighbors of the Tail (for `dealsWith` and `dealsWith_inv` relations) and the 1-hop neighbors of the Head (for `exports_inv` relations).

**Accept if:** An entity `X` exists such that `(Head, exports_inv, X)` is true, and either `(Tail, dealsWith, X)` or `(Tail, dealsWith_inv, X)` is true.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Canada` for head `wordnet petroleum 114980579`): `- dealsWith_inv -> \`Algeria\`` — The graph shows Canada trades with Algeria. The head entity's neighbors show that Algeria is a known exporter of petroleum (`(wordnet petroleum 114980579, exports_inv, Algeria)`). Hard Negative contrast: For the same query, the hard negative `Honduras` has `dealsWith` edges to `El Salvador`, `Spain`, and `United States`, none of which are listed as exporters of petroleum in the head's neighbors.

**Rationale:** This pattern identifies a plausible supply chain: if country `X` exports a product, and the candidate country `Tail` has a trading relationship with `X`, it is reasonable to infer that the `Tail` might be an importer of that product. This is a strong indicator when the network of exporters is sparse and specific.

### Pattern 3.2: Candidate is a Known Exporter

**Signal:** [Negative] — A country known to export a specific commodity might be less likely to be a net importer of that same commodity, especially for finished goods.

**Confidence:** [Low] — This is a weak heuristic that is often violated. Many countries, especially large industrial economies, both import and export goods within the same category (e.g., importing raw materials and exporting finished products). This pattern should be applied with caution.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge.

**Verification Query:** Does the Tail entity appear as a neighbor of the Head entity with the relation `exports_inv`?

**Where to Check:** The `exports_inv` neighbors of the Head entity.

**Accept if:** The edge `(Head, exports_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Dominican Republic` for head `wordnet consumer goods 103093574`): The head entity `wordnet consumer goods 103093574` has the neighbor `- exports_inv -> \`Dominican Republic\``. Correct answer contrast: For the same query, none of the correct answers (e.g., `Laos`, `Denmark`, `Comoros`) appear in the head's `exports_inv` neighbor list, so the condition does not fire on them.

**Rationale:** This pattern captures the simple idea that an exporter of a good is not an importer. While overly simplistic and often incorrect for raw materials and complex economies (e.g., Germany both imports and exports `metallic element`), it can be a useful negative signal for more specialized products where a country is a known source, as seen with `Dominican Republic` and `consumer goods`. Its low confidence reflects its unreliability across different commodity types.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The relationship `imports_inv` is highly dependent on specific, factual economic data. While general principles like "countries import what they don't produce" are true, they are not discriminative enough to distinguish correct answers from the hard negatives provided in the samples, as most countries are plausible importers for common commodities like fuel or food. The most reliable signals are found in the graph's existing economic relationships (`dealsWith`, `exports_inv`), making structural patterns more effective than broad general knowledge.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | When checking if a candidate country has a trade link to a known source of the commodity.                 |
| 2    | 3.2        | [Negative] | [Low]      | [Deterministic]   | As a weak check, especially for finished goods, to see if the candidate is already a known exporter.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it models a fundamental, positive mechanism of trade. Establishing a direct trade link to a known supplier of the commodity is stronger evidence for an import relationship than the weak negative heuristic of Pattern 3.2. Even if its precision varies, it captures a core causal link.
- **Pattern 3.2 is ranked second** because it is an unreliable heuristic. The fact that a country exports a good is often not sufficient evidence to rule it out as an importer of the same good, especially for raw materials or in complex industrial economies. It should only be used as a weak signal, subordinate to the more direct evidence of trade partnerships from Pattern 3.1.