# Relation Analysis: `imports`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country) purchases and brings in the Tail entity (a commodity or product) from the international market.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Mutually Exclusive Export Relationship

**Signal:** [Negative] — A country that exports a specific commodity is highly unlikely to be a net importer of that same commodity.

**Confidence:** [High] — This represents a direct economic contradiction. While some re-exporting occurs, this is a very strong signal against a primary import relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, contradictory edge in the graph.

**Verification Query:** Does the Tail have an `exports_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's neighbor list for an `exports_inv` relation.

**Accept if:** The Tail's neighbor list contains the entry `exports_inv -> {Head_entity_name}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`wordnet chemical 114806838`): The sample data for the query `(Israel, imports, ?)` explicitly notes for this candidate: "Existing relations with Head: [exports]". This indicates the presence of the edge `(Israel, exports, wordnet chemical 114806838)`, which is a strong disqualifier for an `imports` relationship. — Correct answer contrast: Correct answers like `(Israel, imports, wordnet fuel 114875077)` do not have a pre-existing `exports` relationship with the head `Israel`.

**Rationale:** The relations `imports` and `exports` between the same country-commodity pair are largely mutually exclusive. The presence of an `exports` relationship is a strong, precise piece of evidence against an `imports` relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Import Necessity based on National Profile

**Signal:** [Positive] — This pattern identifies plausible import relationships based on a country's known resource deficits or industrial needs.

**Confidence:** [Medium] — This reasoning is generally reliable for primary goods and resources but can be less certain for complex manufactured goods. It requires external knowledge about a country's economy and geography.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head country's geography, climate, and economic structure, is it known to lack self-sufficiency in the commodity class represented by the Tail?

**Where to Apply:** The names of the Head (country) and Tail (commodity) entities.

**Accept if:** The Head country is known to lack the natural resources, climate, or industrial base to produce the Tail commodity sufficiently, or if it has a major industry that is a known consumer of the Tail commodity as a raw material.

**Concrete Example:**
- For `[Positive]`: Principle: "Countries import goods they cannot produce sufficiently themselves due to geographic, climatic, or industrial limitations." — Correct answer type: The relationship `(Bangladesh, imports, wordnet cotton)` is highly plausible. Bangladesh has a world-leading garment manufacturing industry but lacks sufficient domestic cotton production, making it one of the world's largest cotton importers. — Hard Negative contrast: The relationship `(Bangladesh, imports, wordnet rice)` is less likely. Bangladesh is one of the world's top producers of rice, so while some trade may occur, it's not a defining import need in the same way as cotton.

**Rationale:** This pattern captures the fundamental economic driver of international trade: need. When structural signals are ambiguous, reasoning about a country's profile provides a strong heuristic for why an import relationship would exist.

### Pattern 4.2: Unlikely Import due to Domestic Abundance

**Signal:** [Negative] — This pattern uses domain knowledge to identify and penalize candidates representing commodities that the Head country is known to produce in abundance.

**Confidence:** [Medium] — This is a strong heuristic, but exceptions exist (e.g., importing different grades of a commodity). It relies on external knowledge that may not be universally known.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head country a significant producer or exporter of the commodity class represented by the Tail?

**Where to Apply:** The names of the Head (country) and Tail (commodity) entities.

**Accept if:** The Head country is widely recognized as a major producer or net exporter of the commodity represented by the Tail.

**Concrete Example:**
- For `[Negative]`: Principle: "Countries typically do not need to import commodities for which they have significant domestic production." — Hard Negative type: The candidate `(Gabon, imports, wordnet coffee bean)` is unlikely. Gabon is located in Africa's "Bean Belt" and has a suitable climate for coffee cultivation. Neighboring countries like Cameroon are known coffee exporters. Thus, it is not a commodity Gabon would be expected to import on a large scale. — Correct answer contrast: The relationship `(Gabon, imports, wordnet foodstuff)` is plausible, as many developing nations, even those with strong agricultural sectors, often import a wide variety of processed foods and staples to ensure food security and variety.

**Rationale:** This pattern is the inverse of 4.1 and serves as a robust check against implausible candidates. It is particularly useful when a specific `exports` edge is missing in the graph (Pattern 3.1 does not fire), but the real-world production profile of the country strongly suggests the import relationship is incorrect.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates with a contradictory `exports` edge. |
| 2    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply to prune candidates that are implausible based on domain knowledge.  |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply to remaining candidates to find positive evidence based on domain knowledge. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-confidence negative signal based on explicit graph structure. If a country is known to export a good, it is the strongest possible evidence against it being a net importer of that same good.
- **Pattern 4.2 is ranked second** as it is the semantic counterpart to 3.1. It provides a strong negative signal based on real-world knowledge, which is useful for pruning unlikely candidates even when the explicit `exports` edge is missing from the graph. Negative, disqualifying patterns are prioritized for their precision.
- **Pattern 4.1 is ranked third** as it is the primary positive signal. It requires semantic reasoning about economics and geography, making it less precise than the negative patterns. It is best used as the main heuristic for identifying correct answers after the most definitively incorrect candidates have been filtered out.