# Relation Analysis: `hasCapital_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a city or town) is the capital of the Tail entity (a country, region, or district).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains Head Name

**Signal:** [Positive] — This is a strong positive signal because administrative districts are very frequently named after their capital city.

**Confidence:** [High] — This naming convention is extremely common and provides a highly reliable, direct link between the two entities.

**Verification Type:** [Deterministic] — This is a simple, unambiguous string matching operation.

**Verification Query:** Does the Tail entity's name start with or contain the full name of the Head entity?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The Tail's name contains the Head's name, typically followed by a suffix like "District" or "Region".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Piešťany District`): "Piešťany District" — Hard Negative contrast: The name of the hard negative `Trnava Region` does not contain the Head's name, "Piešťany".

**Rationale:** This pattern captures a very common toponymic convention where an administrative area is named for its seat of government. When it matches, it is one of the strongest possible indicators.

### Pattern 2.2: Tail Description Mentions Head

**Signal:** [Positive] — This is a positive signal because the description of an administrative region is likely to mention its most important city, which is often its capital.

**Confidence:** [High] — An explicit mention of the Head city within the Tail's definition is strong evidence of a significant relationship, most commonly that of a capital.

**Verification Type:** [Semantic] — This requires parsing natural language and matching an entity name, which is a semantic task.

**Verification Query:** Does the Tail entity's description text contain the name of the Head entity?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description explicitly mentions the Head entity by name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Piešťany District`): "Piešťany District is a district in the Trnava Region of western Slovakia, known for its famous spa town of Piešťany." — Hard Negative contrast: The description for the hard negative `Trnava District` does not mention "Piešťany".

**Rationale:** The official description of a district or region is a curated summary of its key features. Mentioning a specific town or city indicates that city's importance to the region, making a capital relationship very likely.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Located In Tail

**Signal:** [Positive] — This is a strong positive signal as a city must be geographically located within the administrative area it serves as capital for.

**Confidence:** [High] — This is a fundamental geographical and administrative prerequisite. While not sufficient on its own (a city can be in a district, region, and country), it is a necessary condition.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge of type `isLocatedIn` exist from the Head entity to the Tail entity?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head's neighbors include `isLocatedIn -> \`{Tail_entity}\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Piešťany District`): The Head `Piešťany` has the edge `isLocatedIn -> \`Piešťany District\``. — Hard Negative contrast: For the hard negative `Trnava District`, the Head `Piešťany` has no `isLocatedIn` edge pointing to it. Its dictionary entry shows no such connection.

**Rationale:** A city cannot be the capital of a territory it is not part of. This pattern enforces this logical constraint, effectively filtering out candidates that are geographically separate or at the wrong administrative level.

### Pattern 3.2: Shared Location Parent

**Signal:** [Positive] — This signal suggests the Head and Tail are sibling-level administrative units, which is common for a city and its immediate district.

**Confidence:** [Medium] — This reflects a common hierarchical structure (e.g., a city and its district both being located in the same region) but is not a universal rule and can have exceptions.

**Verification Type:** [Semantic] — This pattern identifies a structural motif (a V-shape) rather than a direct edge, which requires semantic interpretation of the graph structure.

**Verification Query:** Do the Head and Tail entities share a common neighbor via an outgoing `isLocatedIn` relation?

**Where to Check:** The outgoing `isLocatedIn` edges for both the Head and the Tail candidate.

**Accept if:** There exists an entity `X` such that the graph contains both `(Head, isLocatedIn, X)` and `(Tail, isLocatedIn, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Piešťany District`): The Head `Piešťany` has `isLocatedIn -> \`Trnava Region\`` and the Tail `Piešťany District` also has `isLocatedIn -> \`Trnava Region\``. They share the common parent `Trnava Region`. — Hard Negative contrast: For the hard negative `Slovakia`, the Head `Piešťany` has `isLocatedIn -> \`Slovakia\``, but `Slovakia` has `isLocatedIn -> \`Europe\``. They do not share a common `isLocatedIn` neighbor.

**Rationale:** This pattern identifies a close administrative relationship. If a city and a district are both located within the same larger region, it suggests they are closely related components of that region's administrative structure, making a capital relationship plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This signal supports the candidate by confirming it fits the fundamental types involved in a capital relationship.

**Confidence:** [High] — The rule that a city is the capital of an administrative area is definitional and universally true.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and clues in the entity name or description, is the Head entity a populated place (like a city or town) and is the Tail entity an administrative region (like a district, state, or country)?

**Where to Apply:** The entity names and descriptions, interpreted with general world knowledge about geography and political divisions.

**Accept if:** The Head can be classified as a city/town and the Tail can be classified as an administrative region that would logically have a capital.

**Concrete Example:**
- For `[Positive]`: Principle: "Capitals are cities or towns that serve as the seat of government for a larger administrative area." — Correct answer type: The Head `Piešťany` is a "town" and the Tail `Piešťany District` is a "district". This perfectly aligns with the principle. — Hard Negative contrast: A candidate like another person or a company would be invalid because a person cannot have a city as a capital. All hard negatives in the sample are plausible types (regions, districts), so this pattern acts as a filter rather than a unique discriminator in this specific case.

**Rationale:** The `hasCapital` relation has strong ontological constraints on its domain (administrative region) and range (city). This pattern enforces this basic world knowledge, which may not be explicitly encoded in graph edges but is crucial for semantic correctness. It prevents nonsensical pairings like a person having a capital.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Deterministic]   | When the Tail candidate's name is derived from the Head's name.            |
| 2    | 2.2        | [Positive]            | [High]     | [Semantic]        | When the Tail's description explicitly mentions the Head.                  |
| 3    | 3.1        | [Positive]            | [High]     | [Deterministic]   | To enforce the geographic rule that a capital must be inside its territory. |
| 4    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | To find city-district pairs that are siblings in a larger region.          |
| 5    | 4.1        | [Positive]            | [High]     | [Semantic]        | As a fundamental sanity check on the entity types of the Head and Tail.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because the "District named after City" convention is an extremely high-precision, deterministic signal. If it fires, the answer is almost certainly correct.
- **Pattern 2.2 is ranked second** as an explicit mention in a description is also very high-precision evidence, only ranked below the naming convention because it requires semantic parsing.
- **Pattern 3.1 is ranked third** because it enforces a necessary logical condition. It's an excellent filter but is less precise than the textual patterns, as a city can be located in multiple nested administrative areas.
- **Pattern 3.2 is ranked fourth** as it's a powerful structural heuristic for refining the results of P3.1, but it's based on a common-but-not-universal administrative structure, making it slightly less reliable than the direct rules above it.
- **Pattern 4.1 is ranked last** because it serves as a foundational sanity check. While its confidence in principle is high, its discrimination power against the provided hard negatives is low, as they are all of a plausible type. It is most useful for filtering out entirely nonsensical candidates.