# Relation Analysis: `imports`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country) purchases or brings in the Tail entity (a commodity or product) from foreign sources.

---

## 2. Textual Patterns

### Pattern 2.1: Entity Type Match

**Signal:** [Positive] — This pattern validates that the candidate pair has the correct fundamental types for this economic relation.

**Confidence:** [Low] — This is a necessary but not sufficient condition. It filters out invalid candidate types but does not discriminate between plausible and implausible commodities for a given country, as all provided hard negatives also pass this check.

**Verification Type:** [Deterministic] — The check involves a simple keyword match in the description and a prefix match in the name.

**Verification Query:** Does the Head's description contain the word "country" or "state", and does the Tail's entity name begin with the prefix "wordnet"?

**Where to Look:** The Head entity's description and the Tail entity's name.

**Accept if:** The Head's description contains "country" or "state" AND the Tail's name starts with "wordnet".

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet fabric 103309808` for `Iceland`): Head `Iceland` description: "Iceland is a Nordic island country...". Tail name: "wordnet fabric 103309808". — Hard Negative contrast: All hard negatives also satisfy this condition (e.g., Head `Iceland` is a country, Tail `wordnet chemical 114806838` starts with "wordnet"), which is why confidence is low. A hypothetical incorrect candidate like `(Iceland, imports, Paris)` would be filtered out.

**Rationale:** This pattern establishes the basic semantic types required for the `imports` relation: a geographic/political entity imports a product/commodity. While not highly discriminative among the provided candidates, it's a crucial first-pass filter in a larger graph.

### Pattern 2.2: Head Description Indicates Production Capability

**Signal:** [Negative] — A country is unlikely to be a major importer of a commodity it is known to produce in significant quantities.

**Confidence:** [Medium] — This signal is reliable when production-related keywords are present in the description, but such descriptions are not always available or complete.

**Verification Type:** [Semantic] — It requires matching the commodity type from the Tail's name (e.g., "petroleum") with related production terms in the Head's description (e.g., "oil reserves").

**Verification Query:** Does the Head's description contain keywords indicating it is a producer of the commodity type named in the Tail entity?

**Where to Look:** The Head entity's description and the commodity name within the Tail entity's name.

**Accept if:** The Head's description contains terms like "reserves", "producer", or other synonyms related to the commodity in the Tail's name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`wordnet petroleum 114980579` for `Gabon`): Head `Gabon` description: "significant oil reserves" — Correct answer contrast: The correct answer `(Israel, imports, wordnet petroleum 114980579)` is valid because Israel's description does not mention oil production, aligning with its known status as a net energy importer.

**Rationale:** This pattern leverages information encoded in entity descriptions to identify conflicts with the `imports` relation. If a country's description highlights its natural resources or production capacity for a certain commodity, it is more likely to be an exporter than an importer of that commodity.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Inverse `imports_inv` Edge

**Signal:** [Positive] — The presence of a direct `imports_inv` edge is explicit, recorded evidence of the `imports` relationship.

**Confidence:** [High] — This is a deterministic check for a recorded fact in the knowledge graph. Its presence is definitive proof.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific edge type between the Tail and the Head.

**Verification Query:** Does the Tail entity have an `imports_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's list of neighboring edges.

**Accept if:** An edge of the form `- imports_inv -> \`{Head_entity_name}\`` exists in the Tail's neighbor list.

**Concrete Example:**
- For `[Positive]`: Correct answer (`wordnet cotton 114870078` for `Bangladesh`): In the `wordnet cotton 114870078` entry: "- imports_inv -> `Bangladesh`" — Hard Negative contrast: For the hard negative `wordnet machinery 103701640`, its neighbor list shows `imports_inv` edges to many countries, but `Bangladesh` is not among them.

**Rationale:** This pattern directly confirms the relation by finding its inverse, which is explicitly stored in the graph. It is the most reliable positive signal available.

### Pattern 3.2: Conflicting `exports` or `exports_inv` Edge

**Signal:** [Negative] — A country cannot simultaneously be a major importer and exporter of the same bulk commodity in this dataset's context. An existing `exports` relation strongly conflicts with an `imports` relation.

**Confidence:** [High] — This is a deterministic check for a mutually exclusive relationship. Its presence is a strong disqualifier.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific `exports_inv` edge between the Tail and the Head.

**Verification Query:** Does the Tail entity have an `exports_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's list of neighboring edges.

**Accept if:** An edge of the form `- exports_inv -> \`{Head_entity_name}\`` exists in the Tail's neighbor list.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`wordnet chemical 114806838` for `Israel`): In the `wordnet chemical 114806838` entry: "- exports_inv -> `Israel`" — Correct answer contrast: For the correct answer `wordnet fuel 114875077`, its neighbor list does not contain an `exports_inv` edge pointing to `Israel`.

**Rationale:** The `exports` relation is the semantic opposite of `imports`. Finding an `exports` link between the Head and Tail is a strong indicator that an `imports` link is incorrect.

---

## 4. General Knowledge Patterns

### Pattern 4.1: National Scarcity

**Signal:** [Positive] — This pattern captures the fundamental economic principle that nations import goods they cannot produce domestically in sufficient quantities due to limitations in geography, climate, or natural resources.

**Confidence:** [Medium] — This principle is broadly true but requires external domain knowledge about a country's economy and geography, which can be nuanced. It serves as a powerful heuristic when direct graph evidence is missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head country's geography, climate, and economy, is it known to lack the resources or industrial capacity to produce the commodity named in the Tail entity?

**Where to Apply:** The Head entity's known real-world characteristics (e.g., location, climate, resource endowments) in relation to the Tail commodity type.

**Accept if:** The Head country is known to have a natural or economic deficit in the production of the Tail commodity.

**Concrete Example:**
- For `[Positive]`: Principle: "Countries import what they lack." — Correct answer type: `(Iceland, imports, wordnet foodstuff)`. Iceland is a subarctic island with a short growing season and limited arable land, making it reliant on imports for a wide variety of foodstuffs. — Hard Negative contrast: `(Gabon, imports, wordnet petroleum)`. Gabon is an oil-rich country and a member of OPEC; it is a major exporter of petroleum, not an importer.

**Rationale:** This pattern provides a robust reasoning framework for cases where textual and structural signals are sparse, such as for `(San Marino, imports, wordnet food)`. It explains the underlying economic driver for the `imports` relation based on a country's intrinsic characteristics.

### Pattern 4.2: Industrial Input Requirement

**Signal:** [Positive] — This pattern identifies a more complex trade dynamic where a country imports raw materials or intermediate goods specifically to supply its major export-oriented industries.

**Confidence:** [Medium] — This is a reliable signal but requires specific knowledge of a country's industrial structure (e.g., knowing Bangladesh is a garment hub). It explains cases that might otherwise seem contradictory.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail commodity a known input for one of the Head country's major manufacturing or export industries?

**Where to Apply:** The Head entity's known industrial base in relation to the Tail commodity's role as a production input.

**Accept if:** The Tail commodity is a raw material or intermediate good used in a key industry of the Head country.

**Concrete Example:**
- For `[Positive]`: Principle: "Countries import inputs for their export industries." — Correct answer type: `(Bangladesh, imports, wordnet cotton)`. Bangladesh has a massive ready-made garment industry that is a cornerstone of its economy. It imports vast quantities of raw cotton and fabric to supply these factories for export production. — Hard Negative contrast: A country like Bangladesh would be a major exporter of finished `clothing`, making it an unlikely candidate for large-scale clothing imports.

**Rationale:** This pattern explains why a country might import a commodity from a sector where it is globally competitive (e.g., a textile giant importing textiles). It correctly identifies imports that are part of a global value chain, a nuance that simpler scarcity models might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first; a strong, deterministic disqualifier.                  |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply; a definitive confirmation if the inverse edge exists.        |
| 3    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Apply when Head description is available to find production conflicts.      |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Use GK to check if Tail is an input for Head's key industries.             |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use GK to check for national scarcity as a general-purpose fallback.       |
| 6    | 2.1        | [Positive] | [Low]      | [Deterministic]   | As a basic sanity check for entity types if other signals are inconclusive. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** The `exports` relation is mutually exclusive with `imports` in this context. This deterministic negative filter is the most precise way to eliminate incorrect candidates.
- **Rank 2 (Pattern 3.1):** Finding the explicit `imports_inv` edge is the most reliable positive evidence. It is ranked just below the negative filter as it's often better to prune the search space first.
- **Rank 3 (Pattern 2.2):** This is a semantic version of the `exports` conflict, using textual clues instead of graph edges. It's a strong negative signal, ranked just below the deterministic graph patterns.
- **Rank 4 (Pattern 4.2):** This General Knowledge pattern is ranked highly because it explains complex, non-obvious trade relationships (e.g., Bangladesh importing cotton) with high precision, making it more valuable than the more general scarcity principle.
- **Rank 5 (Pattern 4.1):** The "national scarcity" principle is a powerful and broadly applicable heuristic, serving as an excellent fallback when more specific textual, structural, or industrial patterns do not apply.
- **Rank 6 (Pattern 2.1):** The entity type check is fundamental but has the lowest rank because it does not help discriminate among the already-plausible candidates provided in the samples. It is a prerequisite for all other patterns.