# Relation Analysis: `hasCapital_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a city) is the capital of the Tail (a geopolitical entity like a country, province, or region).

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Capital Definition

**Signal:** [Positive] — The Head's description explicitly states the relationship, which is the strongest possible textual evidence.

**Confidence:** [High] — This pattern directly confirms the relationship using definitional text.

**Verification Type:** [Semantic] — It requires matching the Tail entity name within the definition's text, which may involve resolving aliases or variations.

**Verification Query:** Does the Head's description contain a phrase like "capital of [Tail Name]" or "[Tail Name]'s capital"?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description explicitly identifies it as the capital of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Barbados`): The description for the Head `Bridgetown` is: "Bridgetown is the capital and largest city of Barbados, known for its vibrant culture, historic sites, and beautiful beaches." — Hard Negative contrast: The description does not state that Bridgetown is the capital of `Saint Michael, Barbados` or `Caribbean`.

**Rationale:** This pattern leverages human-curated definitions that often explicitly state the capital-country relationship. When present, this signal is highly reliable.

### Pattern 2.2: Derived Administrative Name

**Signal:** [Positive] — This naming convention is a strong indicator of an administrative center (capital) and its corresponding region.

**Confidence:** [High] — The pattern of `[City Name] District/Region` is a common and unambiguous way to name administrative divisions based on their capital.

**Verification Type:** [Deterministic] — This is a direct string matching pattern based on entity names.

**Verification Query:** Does the Tail's name consist of the Head's full name followed by a space and a geopolitical type word (e.g., "District", "Region", "Province")?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Tail's name is a concatenation of the Head's name and a suffix like "District", "Region", or "Province".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Michalovce District`): The Head is `Michalovce` and the Tail is `Michalovce District`. — Hard Negative contrast: For the same query, the hard negative `Košice Region` does not start with the Head's name `Michalovce`.

**Rationale:** This pattern identifies a common linguistic and administrative convention where a district or region is named after its main city or capital.

### Pattern 2.3: Candidate Is Not a Region/Country

**Signal:** [Negative] — This pattern disqualifies candidates that are of an incorrect semantic type to have a capital.

**Confidence:** [High] — An entity described as a city, street, or company cannot logically have another city as its capital.

**Verification Type:** [Semantic] — This requires interpreting the description to determine the entity's type.

**Verification Query:** Does the Tail's description identify it as a city, town, or a non-geopolitical entity type (e.g., corporation, street, person)?

**Where to Look:** The Tail entity's description.

**Accept if:** The Tail's description contains keywords indicating it is a city or another type of entity that does not have a capital (e.g., "is a city", "is a town", "is a corporation").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cuzco`): The description for `Cuzco` begins, "Cuzco is a city...". A city cannot have another city as its capital. — Correct answer contrast: The correct answer `Cusco Region` is described as "a region", and `Inca Empire` was a "civilization", both of which are valid entity types to have a capital.

**Rationale:** The `hasCapital_inv` relation requires the Tail to be a geopolitical entity that can have a capital. This pattern provides a highly reliable filter to exclude candidates of the wrong type.

---

## 3. Structural Patterns

### Pattern 3.1: Conflicting Capital

**Signal:** [Negative] — An entity can typically only have one capital; if a different one is already known, the candidate is likely incorrect.

**Confidence:** [High] — The existence of a different, established capital for the Tail entity is a very strong disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does the Tail entity have an outgoing `hasCapital` edge pointing to a different city?

**Where to Check:** The Tail entity's list of outgoing neighbors.

**Accept if:** The Tail has an edge `hasCapital -> Z`, where entity `Z` is not the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Košice Region`): In the query `(Michalovce, hasCapital_inv, ?)`, the candidate `Košice Region` has the edge `- hasCapital -> \`Košice\``. Since `Košice` is not the head `Michalovce`, this is a conflicting capital. — Correct answer contrast: The correct answer `Michalovce District` has no `hasCapital` edge listed in the provided data, and thus no conflict.

**Rationale:** This pattern leverages the common sense rule that most geopolitical entities have a single capital. If the knowledge graph already asserts a different capital, it is strong evidence against the current query.

### Pattern 3.2: Location Containment

**Signal:** [Positive] — A city must be located within the geographical boundaries of the entity it serves as capital for.

**Confidence:** [Low] — While often a necessary condition, it is not sufficient. A city is typically located within multiple nested entities (e.g., province, country, continent), many of which will be incorrect answers.

**Verification Type:** [Deterministic] — This is a direct check for an edge between the Head and Tail.

**Verification Query:** Does the Head have an outgoing `isLocatedIn` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head has an edge `isLocatedIn -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Barbados`): The Head `Bridgetown` has the edge `- isLocatedIn -> \`Barbados\``. — Hard Negative contrast: For the query `(Cusco, hasCapital_inv, ?)`, the hard negative `United Provinces of the Río de la Plata` is not a neighbor of `Cusco` via `isLocatedIn`.

**Rationale:** This pattern establishes the basic geographical prerequisite for a capital relationship. It has high recall for generating potential candidates but low precision for discriminating among them, as it often fires on many hard negatives as well.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Sovereign Entity Preference

**Signal:** [Positive] — The relation "is capital of" is most prototypically associated with sovereign entities like countries or historical empires.

**Confidence:** [Medium] — This is a strong heuristic for resolving ambiguity in nested hierarchies but is not a strict rule, as sub-national entities (provinces, states) also have capitals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of political geography, is the Tail a sovereign entity (e.g., a country, empire) rather than a sub-national division (e.g., a province, region, parish)?

**Where to Apply:** Evaluate the entity type of the Tail based on its name and description, applying general world knowledge. This is most useful for pruning candidates found by the broad `isLocatedIn` pattern (3.2).

**Accept if:** The Tail is a sovereign nation, a historical empire, or a top-level confederation, especially when other candidates are sub-divisions of it.

**Concrete Example:**
- For `[Positive]`: Principle: "The `hasCapital` relation is most salient at the level of a sovereign nation." — Correct answer type: For the query `(Bridgetown, hasCapital_inv, ?)`, the candidate `Barbados` is a sovereign country. — Hard Negative contrast: The candidate `Saint Michael, Barbados` is a parish, which is a sub-national administrative division of Barbados. The candidate `Caribbean` is a supra-national region, not a sovereign political entity with a single capital.

**Rationale:** When a city is located in multiple nested jurisdictions (e.g., `Bridgetown` is in `Saint Michael` parish, which is in `Barbados`), the `hasCapital` relation is most commonly used to denote the link to the highest sovereign authority in that chain. This pattern helps select the correct level in the hierarchy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | High       | Semantic          | Always apply first; a direct textual match is the strongest evidence.      |
| 2    | 3.1        | [Negative] | High       | Deterministic     | Apply early to prune candidates with a known, different capital.           |
| 3    | 2.3        | [Negative] | High       | Semantic          | Apply early to prune candidates that are of a fundamentally wrong type.    |
| 4    | 2.2        | [Positive] | High       | Deterministic     | Apply for cases where regions are named after their capital city.          |
| 5    | 4.1        | [Positive] | Medium     | Semantic          | Use to resolve ambiguity between multiple `isLocatedIn` candidates.        |
| 6    | 3.2        | [Positive] | Low        | Deterministic     | Use as a baseline requirement or weak confirmation; has low precision.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.1):** An explicit definition is the most precise signal available.
- **Rank 2 & 3 (3.1, 2.3):** These high-confidence negative patterns are extremely effective at pruning the search space with minimal error. Disqualifying a candidate that has a conflicting capital or is the wrong entity type is a safe and powerful step.
- **Rank 4 (2.2):** The name derivation pattern is deterministic and reflects a very common administrative reality, making it highly reliable when it applies.
- **Rank 5 (4.1):** The general knowledge heuristic about sovereignty is crucial for resolving ambiguity in the common case of nested `isLocatedIn` hierarchies, making it more valuable than the simple `isLocatedIn` check itself.
- **Rank 6 (3.2):** The basic `isLocatedIn` check is foundational but noisy. It's essential for generating candidates but is the least decisive pattern for validation, hence its last position.