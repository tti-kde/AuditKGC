# Relation Analysis: `imports_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a product or commodity that is imported by the Tail, which is typically a country or region. This is the inverse of the `imports` relation, so `(Head, imports_inv, Tail)` is equivalent to `(Tail, imports, Head)`.

---

## 2. Textual Patterns

N/A

The entity names and descriptions for both correct answers and hard negatives (all of which are countries) are too generic to provide a reliable, discriminative signal. For example, descriptions typically state "[Entity] is a country located in [Region] known for..." without detailing specific imports or economic activities in a way that distinguishes them from other countries.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Commodity Trade (Export/Import)

**Signal:** [Positive] — A country that exports a commodity is highly likely to be involved in its trade network, making it a plausible importer as well (e.g., importing crude and exporting refined products, or vice-versa).

**Confidence:** [High] — This pattern relies on a direct, observed trade relationship (`exports`) involving the exact same commodity, which is a very strong signal.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of an edge in the graph.

**Verification Query:** Does the Head entity have an `exports_inv` edge pointing to the Tail candidate?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `exports_inv -> [Tail]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bulgaria`): The Head entity `wordnet fuel 114875077` has the neighbor `- exports_inv -> Bulgaria`. — Hard Negative contrast: For the hard negative `Nicaragua`, the Head entity's neighbor list does not contain an `exports_inv -> Nicaragua` edge.

**Rationale:** This pattern identifies candidates that are known exporters of the Head commodity. In global trade, it is common for countries to both export and import the same category of goods. This is a highly precise indicator of the candidate's participation in the market for that commodity.

### Pattern 3.2: Indirect Trade via Common Partner

**Signal:** [Positive] — If a country is a trade partner of a known exporter of a commodity, it is a plausible destination for that commodity.

**Confidence:** [Medium] — This is a 2-hop path inference. While logical, it is less direct than a direct trade link and assumes that `dealsWith` implies a trade relationship relevant to the specific commodity.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path composed of two existing edges.

**Verification Query:** Does the Tail candidate have a `dealsWith_inv` edge to an entity that is also an `exports_inv` neighbor of the Head?

**Where to Check:** The neighbor lists of both the Tail candidate and the Head entity.

**Accept if:** There exists a common neighbor entity `X` such that the Tail has an edge `dealsWith_inv -> X` AND the Head has an edge `exports_inv -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Spain`): `- dealsWith_inv -> Bulgaria`. The Head entity `wordnet fuel 114875077` has the neighbor `- exports_inv -> Bulgaria`. The common neighbor is `Bulgaria`. — Hard Negative contrast: The hard negative `Nicaragua` has `dealsWith_inv` edges to `El Salvador` and `Guatemala`, but neither of these are `exports_inv` neighbors of the Head.

**Rationale:** This pattern models a supply chain: `Tail <- dealsWith - Trade_Partner - exports -> Head`. It suggests that the candidate country (`Tail`) has a general trade relationship with a country (`Trade_Partner`) that is a known exporter of the commodity in question (`Head`), making the candidate a likely importer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Compatibility

**Signal:** [Positive] — This pattern enforces the basic semantic constraint that the `imports` relation connects a geopolitical entity to a tradable product.

**Confidence:** [Low] — This is a fundamental sanity check. It is not discriminative among the provided candidates (which are all countries) but is essential for filtering out entirely incorrect entity types in a broader search.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a product/commodity and is the Tail a geopolitical entity capable of international trade?

**Where to Apply:** Entity names and descriptions.

**Accept if:** The Head's name or description identifies it as a product or commodity (e.g., a WordNet synset), and the Tail's description identifies it as a "country," "nation," "territory," or similar entity.

**Concrete Example:**
- For `[Positive]`: Principle: "The `imports` relation connects a country/region to a product." — Correct answer type: `Israel` is described as a "country". The Head `wordnet fuel 114875077` is a commodity. — Hard Negative contrast: This condition also holds for hard negatives like `Nicaragua` (a "country"), making it a necessary but not sufficient condition for this specific query.

**Rationale:** This pattern ensures that the candidate triple `(Tail, imports, Head)` is semantically plausible. While it doesn't distinguish between different countries for a common commodity like fuel, it is a crucial first-pass filter in a general setting to prune the search space of invalid candidates like persons, organizations, or events.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest signal of a direct trade link.   |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply if Pattern 3.1 does not fire. Identifies a plausible indirect trade link. |
| 3    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a general sanity check or when no structural patterns fire.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it identifies a direct, observed trade relationship (`exports`) for the exact same commodity. This is the most precise and reliable evidence available in the graph.
- **Pattern 3.2 is ranked second** as it relies on a 2-hop structural path. This is a strong logical inference about trade networks (`Tail <- dealsWith - Exporter -> Head`) but is inherently less certain than the direct link in Pattern 3.1.
- **Pattern 4.1 is ranked last** because it provides the most general and least discriminative signal. It validates the fundamental types of the entities involved (`Country`, `Commodity`) but does not distinguish between plausible and implausible country candidates, serving as a basic filter rather than a strong predictor.