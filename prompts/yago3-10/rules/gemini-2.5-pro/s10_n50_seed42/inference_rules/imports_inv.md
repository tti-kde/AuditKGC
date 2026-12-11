# Relation Analysis: `imports_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a commodity, and the Tail is a country or region that imports that commodity. This relation answers the question: "Which countries/regions import [Head commodity]?"

---

## 2. Textual Patterns

N/A

**Rationale:** The names of Head entities (e.g., `wordnet fish 102512053`) and Tail entities (e.g., `France`) clearly define the entity types as commodities and geographical locations, respectively. However, the textual descriptions of these entities do not contain specific, discriminative information to determine if a particular country imports a particular commodity. Both correct answers and hard negatives are typically countries or regions, making simple type-checking insufficient. The core information for this relation is structural and economic, which is not captured in the high-level text descriptions.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Imports Other Goods

**Signal:** [Positive] — A candidate that is already known to import some goods is a more plausible importer of the Head commodity than a candidate with no known imports.

**Confidence:** [Medium] — This is a strong indicator of being an active participant in global trade, but it does not guarantee the import of a specific commodity. Many hard negatives also exhibit this property, limiting its precision.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of `imports` edges in the graph.

**Verification Query:** Does the Tail have at least one outgoing `imports` edge to any entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one line that starts with `- imports ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Belize`): "- imports -> `wordnet chemical 114806838`" — Hard Negative contrast: While many hard negatives also have this property, a candidate with no `imports` edges at all (e.g., a newly added entity) would be a much less likely answer. For instance, `Georgia (country)` is a correct answer for importing sugar (Sample 9) but has no `imports` edges listed in its dictionary entry, showing this pattern has good but not perfect coverage.

**Rationale:** This pattern establishes the candidate's role as an importer in the knowledge graph. While not specific to the Head commodity, it's a fundamental prerequisite for plausibility. A country that imports many categories of goods is statistically more likely to import the Head commodity than a country with a very narrow or unknown import profile.

### Pattern 3.2: Candidate Exports the Commodity

**Signal:** [Negative] — A country that is a known exporter of a commodity is less likely to be a net importer of that same commodity.

**Confidence:** [Medium] — This is a strong negative signal, as countries typically import what they lack and export their surplus. However, it is not High confidence because some countries (e.g., `Armenia` with diamonds) both import and export the same commodity, often due to processing or re-exporting activities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `exports` edge.

**Verification Query:** Does the Tail have an outgoing `exports` edge to the Head entity?

**Where to Check:** The Tail's neighbor list for an `exports -> Head` edge, or, as per the sample data format, the Head's neighbor list for an `exports_inv -> Tail` edge.

**Accept if:** The Tail entity appears as a neighbor of the Head entity with the relation `exports_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cambodia` for query on `wordnet tobacco...`): The sample data notes `Existing relations with Head: [exports_inv]`. The dictionary for `wordnet tobacco 104442831` confirms this with the entry: "- exports_inv -> `Cambodia`". — Correct answer contrast: The correct answers for that query, `Belize` and `Paraguay`, do not appear in the `exports_inv` list for `wordnet tobacco 104442831`.

**Rationale:** This pattern captures a fundamental economic principle of specialization and trade. While exceptions for processing industries exist, a country being a known exporter of a good is strong evidence against it also being a significant importer of that same good.

### Pattern 3.3: Candidate has Trade Partnership with Exporter

**Signal:** [Positive] — A country that has a `dealsWith` relationship with a known exporter of the Head commodity is part of a trade network where the commodity is present, making it a more plausible importer.

**Confidence:** [Low] — This pattern has broad coverage but low precision. The `dealsWith` relation is very general, and many countries have trade relationships, so this signal often fires for both correct answers and hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for a 2-hop path through the graph.

**Verification Query:** Does the Tail have a `dealsWith` or `dealsWith_inv` edge to any entity `Z` that has an `exports` edge to the Head?

**Where to Check:** The Tail's neighbor list for `dealsWith`/`dealsWith_inv` edges, and the Head's neighbor list for `exports_inv` edges.

**Accept if:** There exists an entity `Z` such that `(Tail, dealsWith, Z)` or `(Tail, dealsWith_inv, Z)` is true, and `(Z, exports, Head)` is also true.

**Concrete Example:**
- For `[Positive]`: Correct answer (`India` for query on `wordnet petroleum...`): The dictionary shows `India` has `- dealsWith -> \`United Arab Emirates\``. The dictionary for `wordnet petroleum 114980579` shows `- exports_inv -> \`United Arab Emirates\`` (meaning UAE exports petroleum). — Hard Negative contrast: For the same query, the hard negative `Nicaragua` has `- dealsWith -> \`Venezuela\``, and Venezuela is a known exporter of petroleum. This demonstrates that the pattern is not highly discriminative and should be weighted accordingly.

**Rationale:** This pattern models weak evidence from trade networks. Being connected to an exporter of a good increases the chance of being an importer, but it's a much weaker signal than direct import/export activity due to the generic nature of the `dealsWith` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Resource Scarcity

**Signal:** [Positive] — This is a strong positive signal based on the fundamental economic principle that countries import what they cannot produce domestically.

**Confidence:** [High] — When a country is known to lack a specific natural resource that is essential for its economy, it is almost certain to be an importer.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Tail's geography and climate, is it highly improbable for the Tail to have significant domestic production of the Head commodity?

**Where to Apply:** The entity names and descriptions, combined with external domain knowledge about geography, geology, and climate.

**Accept if:** The Head is a natural resource (e.g., petroleum, natural gas, minerals) and the Tail is known to lack significant reserves, or the Head is an agricultural product and the Tail's climate is unsuitable for its cultivation.

**Concrete Example:**
- For `[Positive]`: Principle: "Industrialized or developed nations with negligible domestic oil reserves must import petroleum to power their economies." — Correct answer type: `Israel` (a correct answer for importing petroleum in Sample 6) is an industrialized nation with very little domestic oil production, making it a highly probable importer. — Hard Negative contrast: A major oil-producing nation like `Venezuela` or `Saudi Arabia` would be an extremely unlikely importer of petroleum, so this principle would not apply to them.

**Rationale:** This pattern uses first-principles reasoning about physical and economic necessity. It provides a very strong signal that is independent of what might be currently encoded in the graph, making it excellent for handling cases with sparse structural data.

### Pattern 4.2: Role as a Global Trade Hub

**Signal:** [Positive] — This signal identifies countries that are likely to import a wide variety of goods due to their special economic role.

**Confidence:** [Medium] — Being a trade hub makes a country a plausible importer for almost any commodity, but it doesn't guarantee it for a specific one. The signal is strong but not as definitive as resource scarcity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity generally known as a major international trade hub, transshipment point, or free-trade zone?

**Where to Apply:** The Tail's description and general economic knowledge. Look for mentions of major ports, strategic location, or a focus on trade and logistics.

**Accept if:** The Tail is an entity widely recognized for its role in global logistics and trade, such as Singapore, the Netherlands (Rotterdam), the UAE (Dubai), or Panama.

**Concrete Example:**
- For `[Positive]`: Principle: "Countries with major international ports and liberal trade policies often import a vast array of goods for both domestic consumption and re-export." — Correct answer type: The `Netherlands` (a correct answer for importing clothing in Sample 3) hosts the Port of Rotterdam, one of the world's largest ports, and serves as a gateway to Europe. This role makes it a highly plausible importer of a wide range of consumer goods. — Hard Negative contrast: A landlocked, less-developed country like `Burundi` (a hard negative in Sample 6) is not a trade hub and would be expected to have a more limited and specific import profile.

**Rationale:** This pattern accounts for the economic structure of certain countries that leads to an unusually high volume and variety of imports. It helps explain why these countries appear as importers for many different commodities, providing a signal beyond simple domestic need.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Positive] | [High]     | [Semantic]        | When the Head is a natural resource and the Tail's geography is known.     |
| 2    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | As a strong (but not absolute) filter to disqualify candidates.            |
| 3    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | As a general baseline to confirm a candidate is an active importer.        |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | To identify candidates that are plausible importers of many goods.         |
| 5    | 3.3        | [Positive] | [Low]      | [Deterministic]   | As a weak signal when other, stronger patterns do not provide a clear answer. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1 is ranked first** because it is based on real-world, physical constraints. If a country cannot produce a resource, it must import it to use it. This is the most precise and reliable positive signal.
- **Pattern 3.2 is ranked second** as it is the most precise negative signal. While it has exceptions (processing countries), a candidate exporting the head commodity is a strong sign it is not an importer. Its deterministic nature makes it easy to apply.
- **Pattern 3.1 is ranked third** as a strong, general-purpose positive signal. It establishes a candidate's basic plausibility as an importer. It is less precise than the top two patterns but has very broad applicability.
- **Pattern 4.2 is ranked fourth** as a useful semantic pattern that explains a specific class of high-volume importers (trade hubs). It is less general than 3.1 and less physically necessary than 4.1.
- **Pattern 3.3 is ranked last** because it has the lowest precision. The `dealsWith` relation is very broad, causing this pattern to fire on many hard negatives, so it should only be used to provide weak, confirmatory evidence.