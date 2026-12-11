# Relation Analysis: `imports`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country) imports the Tail entity (a commodity or product).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a WordNet Commodity

**Signal:** [Positive] — This pattern identifies that the candidate Tail is of the correct entity type (a commodity) for this relation.

**Confidence:** [High] — All observed correct and hard negative examples for the Tail entity adhere to this naming convention, making it a reliable type filter.

**Verification Type:** [Deterministic] — The check is a simple, unambiguous prefix match on the entity name.

**Verification Query:** Does the Tail entity's name start with the prefix "wordnet "?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name begins with the string "wordnet ".

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet chemical 114806838`): "wordnet chemical 114806838" — Hard Negative contrast: A hypothetical candidate like `Global Petrochem Inc.` would fail this check. All provided hard negatives also pass this filter, indicating it's a necessary but not sufficient condition for ranking.

**Rationale:** The `imports` relation in this knowledge graph connects countries to commodities. The commodities are consistently represented by entities from WordNet, identified by the `wordnet` prefix. This pattern serves as a fundamental type check to filter out irrelevant entity types.

---

## 3. Structural Patterns

### Pattern 3.1: Intra-Industry Trade

**Signal:** [Positive] — The existence of an `exports` relation for the same Head-Tail pair suggests the Head country is deeply integrated into the global market for that commodity, often importing components or specific grades while exporting others.

**Confidence:** [Medium] — This pattern identifies several correct answers across different samples, but it does not apply to all of them and appears in at least one hard negative, indicating it's a useful but not perfectly precise signal.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does an `exports` edge exist from the Head to the Tail entity?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** The graph contains the triple `(Head, exports, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet electronics 106099269`): For the query `(Taiwan, imports, ?)`, Sample Case 2 notes for this correct answer: "Existing relations with Head: [exports]". — Hard Negative contrast: For the same query, the hard negative `wordnet chemical 114806838` has no such noted `exports` relation with `Taiwan`.

**Rationale:** Contrary to a simplistic view, countries often both import and export goods within the same category. This phenomenon, known as intra-industry trade, is common for complex goods like chemicals, machinery, and electronics. The presence of an `(Head, exports, Tail)` edge is therefore evidence that the Head country is an active participant in the market for the Tail commodity, making it a plausible importer as well.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Resource Scarcity

**Signal:** [Positive] — This pattern leverages the fundamental economic principle that nations import commodities they cannot produce domestically due to geographical, geological, or industrial limitations.

**Confidence:** [High] — When a country's lack of a specific resource or industrial capacity is well-known, it is a very strong predictor of its import needs.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head country's geography and economy, does it lack the natural resources or industrial base to produce the Tail commodity at scale?

**Where to Apply:** The Head entity's known economic and geographic profile in relation to the general category of the Tail commodity.

**Accept if:** The Head country is known to be a net importer of the Tail commodity type due to a lack of domestic production capacity (e.g., no oil reserves, limited farmland, non-industrialized economy).

**Concrete Example:**
- For `[Positive]`: Principle: "Countries import commodities they cannot produce domestically in sufficient quantities." — Correct answer type: `(Guyana, imports, wordnet petroleum)`. Historically, Guyana has not had significant oil production and has relied on imports for its fuel needs. — Hard Negative contrast: The triple `(Saudi Arabia, imports, wordnet petroleum)` would be strongly disfavored by this principle, as general knowledge dictates Saudi Arabia is a leading world exporter, not importer, of petroleum.

**Rationale:** This pattern captures the primary driver for a large portion of international trade. It is particularly effective for raw materials, agricultural products, and energy resources where production is heavily dependent on geography and geology. It provides a strong signal that is independent of the specific graph structure.

### Pattern 4.2: Staple Commodity Plausibility

**Signal:** [Positive] — This pattern recognizes that certain goods are fundamental to any modern economy, making them plausible imports for almost any country, especially in the absence of stronger signals.

**Confidence:** [Low] — While this pattern has high coverage (it applies to many candidates), it has low precision because it doesn't effectively discriminate between different staple goods or from hard negatives of the same type.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a staple commodity (e.g., food, fuel, basic industrial chemicals) that nearly all countries import to some degree?

**Where to Apply:** The general category of the Tail commodity.

**Accept if:** The Tail entity represents a foundational commodity like "foodstuff", "fuel", or "chemical" that is required for a national economy to function.

**Concrete Example:**
- For `[Positive]`: Principle: "Basic commodities are essential for all countries and are thus common and plausible imports." — Correct answer type: `(Western Sahara, imports, wordnet foodstuff)`. As a largely desert territory with limited arable land, Western Sahara's need to import food is a near certainty. — Hard Negative contrast: A candidate like `(Western Sahara, imports, wordnet semiconductor manufacturing equipment)` would be highly implausible, as the region lacks the high-tech industrial base to utilize such specialized equipment.

**Rationale:** Some goods are universally traded. Identifying a candidate as a staple commodity provides a baseline level of plausibility. This pattern is useful as a fallback or a weak confirmation when more specific textual, structural, or resource-based signals are unavailable. It helps explain why entities like `wordnet foodstuff` and `wordnet chemical` appear so frequently as correct answers.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | When a direct `(Head, exports, Tail)` edge exists.                         |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | When the Head country is known to lack the resources to produce the Tail.  |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | As a mandatory filter: the Tail must be a `wordnet` entity.                |
| 4    | 4.2        | [Positive] | [Low]      | [Semantic]        | As a fallback when the Tail is a staple good and no other signals apply. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it relies on a specific, observable structural link in the graph. While its coverage is not complete, its presence is a strong, data-driven indicator of the complex trade relationships that lead to a country both importing and exporting the same class of goods.
- **Pattern 4.1 is ranked second** because it is based on a fundamental and highly reliable real-world economic principle. When a country's resource scarcity is clear (e.g., Japan importing oil), the inference is very strong. It is ranked below 3.1 only because it requires external knowledge.
- **Pattern 2.1 is ranked third** not because it is weak, but because it functions as an essential prerequisite filter rather than a competitive ranking signal. It must be satisfied for any candidate to be considered, but it does not help distinguish between candidates that all satisfy it.
- **Pattern 4.2 is ranked last** because it is the most general and least precise. It correctly identifies that staple goods are plausible imports for anyone, but it offers little discriminatory power between candidates and serves best as a weak justification when no other evidence is available.