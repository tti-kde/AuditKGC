# Relation Analysis: `imports`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country) purchases and brings in the Tail entity (a commodity) from other countries for consumption or processing.

---

## 2. Textual Patterns

N/A

**Rationale:** The entity names and definitions provide basic type information (Head is a country, Tail is a commodity prefixed with `wordnet`), but this is true for all correct answers and all hard negatives in the samples. Therefore, textual patterns based on this information are not discriminative for this relation and have been omitted.

---

## 3. Structural Patterns

### Pattern 3.1: Mutually Exclusive Export Relation

**Signal:** [Negative] — A country is highly unlikely to be a major importer of a raw commodity that it already exports.

**Confidence:** [High] — This represents a strong logical contradiction in international trade data; while re-exporting exists, it's a different pattern, and for base commodities, this is a reliable exclusion.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does an `(Head, exports, Tail)` edge exist in the knowledge graph?

**Where to Check:** The direct outgoing edges from the Head entity.

**Accept if:** An `exports` relation exists between the Head and the Tail candidate.

**Concrete Example:**
- Hard Negative (`wordnet chemical 114806838` for query `(Israel, imports, ?)`): The sample data notes "Existing relations with Head: [exports]", indicating the triple `(Israel, exports, wordnet chemical 114806838)` exists. — Correct answer contrast: None of the correct answers for the `Israel` query (e.g., `wordnet fuel 114875077`) have an existing `exports` relation with `Israel`.

**Rationale:** The `imports` and `exports` relations for the same pair of (Country, Commodity) entities are largely mutually exclusive. Finding an existing `exports` link is a strong piece of evidence against an `imports` link.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Import Necessity due to Geographic or Economic Profile

**Signal:** [Positive] — A country's intrinsic characteristics (e.g., geography, climate, size, level of industrialization) can create a fundamental dependency on importing certain categories of goods.

**Confidence:** [Medium] — This is a strong indicator for essential goods but can be subjective for others. It is most reliable when structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head country's known real-world profile (e.g., microstate, arid climate, island nation) indicate a strong dependency on importing goods of the Tail's category (e.g., food, fuel, raw materials)?

**Where to Apply:** The Head entity's description and name, and the Tail entity's name, interpreted with real-world geographic and economic knowledge.

**Accept if:** The Head country has a well-known characteristic that makes it a net importer of the commodity class represented by the Tail.

**Concrete Example:**
- Principle: "Small, non-industrialized, or resource-poor nations must import essential goods for survival and economic function." — Correct answer type: For the query `(San Marino, imports, ?)`, the candidate `wordnet food 100021265` is a strong match because San Marino is a landlocked microstate with negligible agriculture, making food importation a necessity. — Hard Negative contrast: A candidate like `wordnet machinery 103701640` is less likely. While San Marino imports machinery, it is not the same level of fundamental, non-negotiable necessity as food, making the signal weaker.

**Rationale:** This pattern captures fundamental economic realities that drive trade. It is especially useful for cases like `(San Marino, imports, wordnet food)` where structural signals (common neighbors) are absent, but the real-world logic is undeniable.

### Pattern 4.2: Local Production Contradiction

**Signal:** [Negative] — A country is unlikely to be a major importer of a commodity that it is known to produce in abundance, particularly agricultural goods suited to its climate and geography.

**Confidence:** [Medium] — This is a reliable heuristic, but can have exceptions (e.g., importing different varieties of a crop), and requires external knowledge about a country's primary industries and agricultural output.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head country a known major global or regional producer of the commodity represented by the Tail candidate, based on its geography, climate, and economy?

**Where to Apply:** The Head entity's name and the Tail entity's commodity type, interpreted with real-world knowledge of agriculture and resource production.

**Accept if:** The Head country is a well-known producer/exporter of the Tail commodity.

**Concrete Example:**
- Principle: "Countries that are major producers of a specific commodity are typically self-sufficient or net exporters, not importers." — Hard Negative type: For the query `(Bangladesh, imports, ?)`, the candidate `wordnet rice 107804323` is a poor fit. Bangladesh is one of the world's largest rice producers, so it would not be a primary importer. — Correct answer contrast: The candidate `wordnet cotton 114870078` is a correct answer for the same query. Despite its climate, Bangladesh's domestic cotton production is insufficient for its massive garment industry, making it one of the world's largest cotton importers. The pattern correctly disqualifies `rice` but not `cotton`.

**Rationale:** This pattern uses domain knowledge to identify logical contradictions in trade flows that are not explicitly captured by graph structure. It effectively filters out candidates where the Head country is a known producer, which is a common reason for a candidate to be a hard negative (e.g., `wordnet coffee bean` for `Gabon`, `wordnet rice` for `Bangladesh`).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first. If this pattern fires, the candidate should be strongly disfavored or excluded.       |
| 2    | 4.2        | Negative | Medium     | Semantic          | Apply as a strong negative signal when domain knowledge indicates the Head is a producer of the Tail.     |
| 3    | 4.1        | Positive | Medium     | Semantic          | Apply as a positive signal, especially when structural signals are weak or absent, to identify necessary imports. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-confidence structural rule. An existing `(Head, exports, Tail)` edge is the strongest possible evidence against an `imports` relation.
- **Pattern 4.2 is ranked second** as it provides a strong negative signal based on real-world logic. Identifying that a country produces a commodity is a very reliable reason to disqualify it as an importer of that same commodity. It is ranked below 3.1 because it requires semantic interpretation and external knowledge.
- **Pattern 4.1 is ranked third** because it is a positive, heuristic pattern. It is crucial for solving cases with sparse structural data (like San Marino) but is less precise than the negative exclusion rules. "Necessity" is more subjective than identifying an existing `exports` edge or a known domestic product, making it a lower-priority tie-breaker or discovery mechanism.