# Relation Analysis: `imports`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country or region) purchases and brings in the Tail entity (a product category or commodity) from the international market.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Company, Not a Product

**Signal:** [Negative] — A country imports products or commodities, not the corporate entities that might produce them.

**Confidence:** [High] — This identifies a fundamental ontological mismatch for the tail of an `imports` relation.

**Verification Type:** [Semantic] — It requires interpreting the definition to identify if the entity represents a company.

**Verification Query:** Does the Tail's definition describe it as a "company" or a corporate entity?

**Where to Look:** The Tail's definition text.

**Accept if:** The definition contains phrases such as "is a ... company" or "specializing in the development and production".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`wordnet pharmaceutical 103920989`): "is a pharmaceutical company specializing in the development and production of various medications and healthcare products." — Correct answer contrast: The definition for `wordnet machinery 103701640` describes it as part of a "lexical database," not a company.

**Rationale:** The `imports` relation connects a geopolitical entity to a class of goods. An entity that is explicitly defined as a company is the wrong type for the product/commodity role in this relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Head Exports the Candidate Product

**Signal:** [Positive] — A country that exports a product category is often deeply involved in that market and is also likely to import differentiated goods within the same category (intra-industry trade).

**Confidence:** [High] — While not always true, the presence of an `exports` link for the same head-tail pair is a very strong indicator of a significant trade relationship in that product category.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does an edge `(Head, exports, Tail)` exist in the graph?

**Where to Check:** The existing edges connected to the Head entity.

**Accept if:** The relation `(Head, exports, Tail)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet machinery 103701640`): The sample data notes "Existing relations with Head: [exports]", which corresponds to the edge `(Switzerland, exports, wordnet machinery 103701640)`. — Hard Negative contrast: For `wordnet foodstuff 107566340`, no such `exports` relation with `Switzerland` is mentioned in the samples, so this pattern does not fire.

**Rationale:** The existence of an `exports` relationship for the same (country, product) pair is a strong signal of intra-industry trade. This happens when a country both imports and exports goods in the same category, indicating a high level of specialization and integration into the global market for that product.

### Pattern 3.2: Importer Profile Matching

**Signal:** [Positive] — A developed country like the Head is more likely to import products that are also imported by other developed countries.

**Confidence:** [Medium] — This is a strong heuristic based on economic principles, but requires a semantic judgment about the economic status of the neighboring countries.

**Verification Type:** [Semantic] — It requires classifying the countries in the Tail's `imports_inv` list as "developed" or "developing" based on general knowledge.

**Verification Query:** Are the countries that have an `imports_inv` edge from the Tail predominantly developed economies similar to the Head?

**Where to Check:** The list of neighbors connected to the Tail via the `imports_inv` relation.

**Accept if:** A significant portion of the countries listed as importers of the Tail are developed economies (e.g., EU members, OECD members).

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet chemical 114806838`): `- imports_inv -> Germany`, `- imports_inv -> France`, `- imports_inv -> Belgium`, `- imports_inv -> Netherlands`, `- imports_inv -> Spain`, `- imports_inv -> Sweden`. These are overwhelmingly developed economies, similar to `Switzerland`. — Hard Negative contrast: `wordnet food 100021265` has `imports_inv` neighbors like `Afghanistan`, `Angola`, `Haiti`, `Liberia`, `Sierra Leone`, `Somalia`. These are predominantly developing nations, indicating a trade profile that does not match Switzerland's.

**Rationale:** The import needs of a highly developed, industrialized economy are more likely to align with those of other developed economies (e.g., high-tech goods, specialized components) than with the typical import profile of developing nations (e.g., basic foodstuffs, raw materials).

### Pattern 3.3: Shared Trading Partner Path

**Signal:** [Positive] — If a country that the Head trades with also imports or exports the candidate product, it suggests the product is part of a trade network relevant to the Head.

**Confidence:** [Low] — This pattern has high recall, as it fires for most plausible candidates (including correct answers and hard negatives), but its low precision means it's not a strong discriminator on its own. It serves as a weak confirmation.

**Verification Type:** [Deterministic] — This is a check for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have a `dealsWith` or `hasNeighbor` edge to a country that also has an `imports_inv` or `exports_inv` edge from the Tail?

**Where to Check:** The 1-hop neighbors of the Head and the Tail.

**Accept if:** There exists an entity `C` such that `(Head, dealsWith, C)` or `(Head, hasNeighbor, C)`, AND `(Tail, imports_inv, C)` or `(Tail, exports_inv, C)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet fabric 103309808`): Head `Switzerland` has `dealsWith -> Austria`. Tail `wordnet fabric 103309808` has `exports_inv -> Austria`. The shared trading partner is `Austria`. — Hard Negative contrast: This pattern also fires for many hard negatives. For example, `wordnet foodstuff 107566340` shares `Germany` as a trading partner with `Switzerland`. This demonstrates the pattern's low discriminative power.

**Rationale:** This pattern establishes that the product is traded by the Head's partners. While this is a logical prerequisite for trade, it's too general to be a strong signal, as major trading partners deal in a vast array of goods.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Industrial Profile Compatibility

**Signal:** [Positive] — A highly industrialized, developed country is likely to import goods that are either sophisticated manufactured products themselves or are inputs for its high-tech industries.

**Confidence:** [Medium] — This is a sound economic heuristic but can be subjective and may not cover all valid imports (e.g., necessary raw materials). It's best used when structural signals are weak.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general economic knowledge, is the Tail a product category that represents a high-value manufactured good or a key input for advanced industries characteristic of the Head's economy?

**Where to Apply:** The entity names of the Head and Tail, combined with general knowledge about national economies.

**Accept if:** The Tail represents a category like `machinery`, `chemicals`, or `vehicles`, which are characteristic imports for a developed economy like Switzerland, known for finance, pharmaceuticals, and precision engineering.

**Concrete Example:**
- For `[Positive]`: Principle: "Developed, industrialized nations' imports are dominated by sophisticated manufactured goods and industrial inputs." — Correct answer type: `machinery` and `chemical` are core to Switzerland's high-tech industrial base. `vehicle` is a sophisticated manufactured good that Switzerland does not mass-produce domestically. — Hard Negative contrast: `foodstuff` represents a more basic commodity. While Switzerland imports food, this category is less characteristic of its high-tech import profile than machinery or chemicals.

**Rationale:** This pattern uses domain knowledge about the Head's economic structure to assess the plausibility of the Tail as an import. It provides a reasoning path when structural signals are sparse or ambiguous, focusing on the semantic fit between the country's economic profile and the product type.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first; a strong filter for ontologically incorrect candidates. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When a direct `exports` edge exists; a very strong positive signal.        |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | As a primary discriminator; checks if the product's importers are peers.   |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when structural signals are weak or ambiguous.               |
| 5    | 3.3        | [Positive] | [Low]      | [Deterministic]   | As a weak confirmation or for filtering out completely unrelated candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence negative filter that identifies a fundamental type mismatch. Removing invalid candidates early is most efficient.
- **Pattern 3.1** is ranked second because it points to direct, highly relevant structural evidence (`exports` edge). When it fires, it's one of the strongest possible positive signals for this relation.
- **Pattern 3.2** is ranked third as it is the most powerful and broadly applicable discriminating pattern. It leverages the graph structure semantically to compare economic profiles, which effectively separates correct answers from many hard negatives in the sample.
- **Pattern 4.1** is ranked fourth. It is the general knowledge equivalent of Pattern 3.2 and serves as a useful fallback when the graph structure is not rich enough to make a determination.
- **Pattern 3.3** is ranked last because of its low precision. While it establishes a necessary connection through the trade network, it fails to discriminate between correct answers and hard negatives, making it useful only as a weak signal or a basic sanity check.