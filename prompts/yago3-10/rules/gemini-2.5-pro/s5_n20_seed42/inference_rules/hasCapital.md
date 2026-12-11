# Relation Analysis: `hasCapital`

## 1. Basic Properties

**Core Meaning:** The Head is a geopolitical or administrative region (e.g., country, province, district), and the Tail is the city or town that serves as its official administrative center.

---

## 2. Textual Patterns

### Pattern 2.1: Name Substring Match

**Signal:** [Positive] — This is a strong positive signal as administrative regions are very frequently named after their capital city.

**Confidence:** [High] — When the Head's name is a superset of the Tail's name (e.g., "X Province" and "X"), the correlation is extremely high.

**Verification Type:** [Deterministic] — This is a direct string comparison that does not require semantic interpretation.

**Verification Query:** Is the Tail's base name (the part of the name before any parenthetical disambiguator) an exact prefix or substring of the Head's name?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Tail's name is a substring of the Head's name, and the Head's name contains an additional word like "Province", "District", or "County".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Çankırı`): The name "Çankırı" is a substring of the Head's name `Çankırı Province`. — Hard Negative contrast: For the same query, the name of the hard negative `Eskişehir` is not a substring of `Çankırı Province`.

**Rationale:** This pattern reflects a common toponymic convention where an administrative area is named for its principal city, which is usually its capital. This provides a highly reliable, high-precision signal when it occurs.

### Pattern 2.2: Non-City/Town Candidate

**Signal:** [Negative] — This is a strong negative signal because a capital is, by definition, a city or town, not another large administrative region like a county or province.

**Confidence:** [High] — If a candidate's own description identifies it as a type of entity that contains cities, it cannot itself be the capital city of another peer-level entity.

**Verification Type:** [Semantic] — This requires parsing the candidate's description to identify its entity type.

**Verification Query:** Does the Tail's description explicitly identify it as a 'county', 'province', 'region', or 'district'?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The Tail's description contains keywords like "is a county", "is a province", or "is a region".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Wiltshire`): The description for `Wiltshire` begins "Wiltshire is a county...". This identifies it as a region, not a city, making it an invalid candidate for the capital of `South West England`. — Correct answer contrast: The description for the correct answer `Bristol` begins "Bristol is a city...", which is a valid type for a capital.

**Rationale:** This pattern uses basic ontological constraints. The `hasCapital` relation expects a city/town as its object. A candidate that is described as a different type of geographical entity (like a county) can be confidently disqualified.

---

## 3. Structural Patterns

### Pattern 3.1: Anomalous Inverse Location

**Signal:** [Positive] — This is a strong positive signal that appears to be a specific modeling choice in this knowledge graph to encode the capital relationship.

**Confidence:** [High] — In the provided samples, this pattern is perfectly discriminative when it appears, singling out the correct capital from other cities in the same region.

**Verification Type:** [Deterministic] — This is a direct check for a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `isLocatedIn_inv` edge pointing to the Head?

**Where to Check:** The Tail's list of outgoing edges.

**Accept if:** The graph contains the triple `(Tail, isLocatedIn_inv, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seville`): The entity dictionary for `Seville` shows the edge `- isLocatedIn_inv -> Andalusia`. The Head of the query is `Andalusia`. — Hard Negative contrast: For the same query, the hard negative `Málaga` is also a city in Andalusia, but its dictionary entry does not contain an `isLocatedIn_inv` edge pointing to `Andalusia`.

**Rationale:** While the edge `(City, isLocatedIn_inv, Region)` is semantically nonsensical (it would mean "Region is located in City"), its presence in the data appears to be a specific, high-precision proxy for the `isCapitalOf` relationship, likely due to a data modeling artifact or error. When this signal is present, it is highly reliable.

### Pattern 3.2: Tail is Located In Head

**Signal:** [Positive] — This is a strong positive signal as a capital city must be geographically located within the boundaries of the region it governs.

**Confidence:** [Medium] — This is often a necessary but not sufficient condition. While the true capital will have this relationship, other major cities in the same region will too, so it doesn't always discriminate between the correct answer and hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The Tail's list of outgoing edges.

**Accept if:** The graph contains the triple `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bristol`): The entity dictionary for `Bristol` shows the edge `- isLocatedIn -> South West England`. The Head of the query is `South West England`. — Hard Negative contrast: While many hard negatives also satisfy this (e.g., `Exeter` is also in `South West England`), a candidate lacking this edge would be strongly disfavored. For the query `(County of Holland, hasCapital, ?)`, the hard negative `Western Europe` is an ancestor, not a contained entity, and lacks this direct link.

**Rationale:** This pattern enforces a fundamental geographic constraint. It is an excellent filter for eliminating candidates that are not geographically part of the Head entity. Its precision is medium because it selects a set of valid candidates (all cities in the region) rather than the single capital.

### Pattern 3.3: Candidate is a Known Capital

**Signal:** [Positive] — This is a positive signal because a city that is already designated as a capital of one entity is a more plausible candidate to be a capital of another.

**Confidence:** [Medium] — This is a good heuristic, as prominent cities are often capitals at multiple administrative levels (e.g., of a province and a region). However, it's not a guarantee.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific relation type on the candidate entity.

**Verification Query:** Does the Tail have any outgoing `hasCapital_inv` edges to any other entity?

**Where to Check:** The Tail's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains at least one `hasCapital_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Hague`): The entity dictionary for `The Hague` shows multiple `hasCapital_inv` edges, such as `- hasCapital_inv -> Netherlands`. This indicates it is a prominent capital city. — Hard Negative contrast: For the same query `(County of Holland, hasCapital, ?)`, the hard negative `Vlaardingen` has no `hasCapital_inv` edges in its dictionary entry, making it a less plausible candidate for a capital.

**Rationale:** This pattern leverages existing facts in the graph. If the graph already knows a city serves as a capital, it increases the prior probability that it is the correct capital in the current query, especially when other signals are weak (e.g., for historical entities).

### Pattern 3.4: Candidate is a Container Region

**Signal:** [Negative] — This is a negative signal because a candidate that is itself a large administrative region containing multiple other named places is unlikely to be a single capital city.

**Confidence:** [Medium] — This is a good structural heuristic for disqualifying candidates that are the wrong entity type (regions vs. cities). It's not high confidence because some large capital cities might also be their own administrative region.

**Verification Type:** [Semantic] — This requires examining the neighbors of the candidate to infer its type.

**Verification Query:** Does the Tail have multiple `isLocatedIn_inv` edges pointing to other geographic places like towns or districts?

**Where to Check:** The Tail's outgoing `isLocatedIn_inv` edges.

**Accept if:** The Tail's neighbors via `isLocatedIn_inv` include multiple entities that appear to be towns, districts, or other sub-regions.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Wiltshire`): The dictionary for `Wiltshire` shows numerous `isLocatedIn_inv` edges to towns like `Calne`, `Chippenham`, `Devizes`, and `Swindon`. This structure indicates `Wiltshire` is a county that contains places, not a city itself. — Correct answer contrast: The correct answer `Bristol` has far fewer `isLocatedIn_inv` edges, and they point to specific entities like a football club or university, not a list of towns, which is characteristic of a city.

**Rationale:** This pattern uses graph structure to infer entity type. An entity with many geographic sub-parts is a container region, whereas a capital is typically a point-like entity (a city) at the given level of abstraction.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always check first; provides a very high-precision signal when it matches. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Check for this specific modeling artifact; it is a perfect signal when found. |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Use as a high-precision filter to disqualify candidates of the wrong type. |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | A fundamental requirement; use to filter candidates not in the Head region. |
| 5    | 3.4        | [Negative] | [Medium]   | [Semantic]        | Use to disqualify candidates that are themselves container regions.        |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a heuristic when other signals are weak or ambiguous.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 (Name Substring Match)** is ranked first because it is deterministic, easy to check, and reflects a very common and reliable naming convention, giving it extremely high precision.
- **Pattern 3.1 (Anomalous Inverse Location)** is ranked second. It is also a deterministic, high-precision signal. It is ranked just below 2.1 because it appears to be a dataset-specific artifact, making it slightly less generalizable than the naming convention.
- **Pattern 2.2 (Non-City/Town Candidate)** is ranked third as a high-precision negative filter. It's effective for pruning candidates that are ontologically incorrect for the 'capital' role.
- **Pattern 3.2 (Tail is Located In Head)** is ranked fourth. It represents a fundamental geographic constraint and is a crucial filter, but its precision is lower than the top patterns because multiple cities can be located within the same region.
- **Pattern 3.4 (Candidate is a Container Region)** is ranked fifth. It is a good structural heuristic for identifying and disqualifying non-city candidates, complementing the textual check in 2.2.
- **Pattern 3.3 (Candidate is a Known Capital)** is ranked last. While it is a useful positive heuristic, it has the lowest precision because a city can be a capital of a minor entity without being the capital of the major entity in the query. It is best used as a tie-breaker or supporting evidence.