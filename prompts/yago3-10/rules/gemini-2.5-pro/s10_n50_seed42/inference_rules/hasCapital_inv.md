# Relation Analysis: `hasCapital_inv`

## 1. Basic Properties

**Core Meaning:** The Head is the capital city of the Tail administrative region (e.g., country, province, district).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name is a Typed Version of Head Name

**Signal:** [Positive] — This pattern reflects a common naming convention where an administrative region is named after its main city, with a suffix indicating its type.

**Confidence:** [High] — When this pattern occurs, it is a very strong indicator of the correct relationship, as it's an explicit naming convention.

**Verification Type:** [Deterministic] — This is a direct string matching rule; if the pattern isn't present, it doesn't fire.

**Verification Query:** Does the Tail's name start with the Head's full name, followed by a space and a type specifier (e.g., "District", "County", or a word in parentheses)?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Tail's name is formatted as `"{Head_Name} {Type}"` or `"{Head_Name} ({Type})"`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Schwäbisch Hall (district)`): "Schwäbisch Hall (district)" starts with the Head name "Schwäbisch Hall" and adds a type specifier "(district)". — Hard Negative contrast: For the same query, the hard negative `Stuttgart (region)` does not start with "Schwäbisch Hall".

**Rationale:** This pattern captures a common and unambiguous way of naming administrative districts after their capital city. It is highly precise when it applies.

### Pattern 2.2: Shared Name Root

**Signal:** [Positive] — This pattern identifies cases where the city and region share a linguistic root, which is a common, though less direct, naming convention.

**Confidence:** [Medium] — This is a good heuristic, but requires semantic understanding to distinguish a true shared root from a coincidental similarity.

**Verification Type:** [Semantic] — Identifying a "root" word requires linguistic interpretation beyond simple substring matching.

**Verification Query:** Do the Head and Tail names share a significant, non-trivial common prefix or root word?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head and Tail names have a clear etymological or morphological connection (e.g., `Guayaquil` and `Guayas`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Guayas Province`): The name "Guayas" shares a clear linguistic root with the Head name "Guayaquil". — Hard Negative contrast: For the same query, the hard negative `Ecuador` does not share a name root with "Guayaquil".

**Rationale:** This pattern generalizes beyond exact string matches to capture relationships like New York City/New York State, where the names are clearly related but not identical. It is effective when the `(district)` or `(canton)` suffix is not used.

### Pattern 2.3: Tail is Not a Geographic Region

**Signal:** [Negative] — The `hasCapital_inv` relation requires the Tail to be a geopolitical entity that can have a capital. This pattern disqualifies candidates that are of the wrong semantic type.

**Confidence:** [High] — An entity's type provides a strong constraint. A company, person, or military unit cannot have a city as its capital in this context.

**Verification Type:** [Semantic] — Determining an entity's type requires interpreting its name and description.

**Verification Query:** Does the Tail's name or definition indicate it is something other than a geopolitical administrative region (e.g., a city, a company, a military unit, an event, a building)?

**Where to Look:** The Tail's name and description.

**Accept if:** The Tail is identified as a non-region entity type.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Imperial Japanese Army`): The description "Imperial Japanese Army was the main branch of the armed forces..." clearly identifies it as a military unit, which cannot have a capital. — Correct answer contrast: For the same query `(Changsha, ...)` the correct answer `Hunan` is described as a "province", which is a valid type of region to have a capital.

**Rationale:** This is a powerful filter to eliminate many irrelevant candidates. The `hasCapital` relationship has strong type constraints on its domain and range, and this pattern enforces the domain constraint on the `Tail` (which is the head of the base `hasCapital` relation).

---

## 3. Structural Patterns

### Pattern 3.1: Head is Located In Tail

**Signal:** [Positive] — A capital city is geographically located within the boundaries of the region it serves as capital.

**Confidence:** [High] — This is a near-universal property of the capital relationship. Its absence is rare and usually indicates a historical or complex case.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, isLocatedIn, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has an `isLocatedIn` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hunan`): The `Changsha` entity has the edge `- isLocatedIn -> \`Hunan\``. — Hard Negative contrast: For the same query, the hard negative `Empire of Japan` is not a neighbor of `Changsha` via an `isLocatedIn` edge.

**Rationale:** This structural pattern is a direct consequence of the geographic and political definition of a capital. While it can sometimes match multiple candidates in a hierarchy (e.g., city -> province -> country), its presence is a strong positive signal.

### Pattern 3.2: Tail is Located In Head

**Signal:** [Negative] — If the candidate entity is located *inside* the Head city, it is a sub-part of the city (like a district or airport) and cannot be the region for which the city is the capital.

**Confidence:** [High] — This is a logically certain disqualifier. The relationship is hierarchical in one direction only.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Tail, isLocatedIn, Head)` exist in the graph?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** The Tail has an `isLocatedIn` edge pointing to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Central Jakarta`): The `Central Jakarta` entity has the edge `- isLocatedIn -> \`Jakarta\``. This means it is a part of Jakarta. — Correct answer contrast: For the same query `(Jakarta, ...)` the correct answer `Indonesia` does not have an edge `- isLocatedIn -> \`Jakarta\``.

**Rationale:** This pattern prevents inverting the geographic hierarchy. It correctly identifies and excludes sub-districts, buildings, or other entities located within the capital city from being considered the containing region.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Immediate Administrative Parent

**Signal:** [Positive] — A city is the capital of its most immediate administrative region, not of higher-level regions in the same hierarchy.

**Confidence:** [Medium] — This principle is generally true but can be complex for federal systems or historical entities. It is key for disambiguating between multiple valid `isLocatedIn` candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geopolitical knowledge, is the Tail the most immediate administrative region that contains the Head city (e.g., a province/state rather than the entire country)?

**Where to Apply:** The names and types of the Head and Tail entities, to be interpreted against a general understanding of administrative geography.

**Accept if:** The Tail represents the first-level administrative division (province, state, district) containing the Head, and other candidates represent higher levels (e.g., the country).

**Concrete Example:**
- For `[Positive]`: Principle: "A city is the capital of its direct administrative container." — Correct answer type: For the query `(Changsha, hasCapital_inv, ?)`, `Hunan` is the province containing Changsha. — Hard Negative contrast: `China` also contains Changsha, but it is a higher-level entity (country). The `hasCapital` relationship is typically with the most immediate level, making `Hunan` the correct answer over `China`.

**Rationale:** This pattern provides the necessary context to resolve ambiguity when a city is located in a nested hierarchy of regions (e.g., District -> Region -> Country). Structural patterns like `isLocatedIn` will fire for all levels, but this domain principle correctly prioritizes the most immediate level as the most likely answer.

### Pattern 4.2: Historical Association

**Signal:** [Positive] — For historical entities, the capital relationship is defined by historical fact, which may not be reflected by modern `isLocatedIn` links.

**Confidence:** [Low] — This is a fallback pattern for cases lacking clear textual or structural signals and relies on external historical knowledge, which can be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a historical geopolitical entity, and is it known from history that the Head city was a significant administrative center or capital within that entity's lifespan?

**Where to Apply:** The entity descriptions and names, to identify them as historical and to trigger reasoning based on historical, rather than modern, geography.

**Accept if:** The Tail is a historical entity (e.g., "Dutch East Indies", "Archduchy of Austria") and the Head city (e.g., "Jakarta", "Vienna") is known to have been its capital.

**Concrete Example:**
- For `[Positive]`: Principle: "The capital of a historical entity is determined by historical records." — Correct answer type: `Dutch East Indies` was a Dutch colony. Historical knowledge confirms its capital was Batavia, which is modern-day `Jakarta`. — Hard Negative contrast: A contemporary entity like `Media Nusantara Citra` (a company) has no such historical relationship with Jakarta and would be correctly excluded.

**Rationale:** This pattern is essential for handling temporal aspects of knowledge graphs. Administrative boundaries and capitals change over time. This pattern allows the system to correctly identify `(Jakarta, hasCapital_inv, Dutch East Indies)` even if a modern `(Jakarta, isLocatedIn, Dutch East Indies)` edge does not exist.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are sub-parts of the Head city.              |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | To disqualify candidates that are not geopolitical regions.                  |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a candidate's name is a "typed" version of the Head's name.           |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | As the primary structural signal; check if the Head is located in the Tail. |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When Head and Tail names share a linguistic root but not an exact match.   |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To disambiguate multiple `isLocatedIn` candidates by finding the most immediate region. |
| 7    | 4.2        | [Positive] | [Low]      | [Semantic]        | As a fallback for historical entities where modern structural links are missing. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (Negative Filters):** Patterns 3.2 and 2.3 are ranked first because they are high-confidence, high-precision negative filters that can quickly eliminate definitively incorrect candidates based on logical or type constraints.
- **Rank 3 (High-Precision Positive):** Pattern 2.1 is a highly precise textual pattern. When it fires, the answer is almost certainly correct. It's ranked above the more general structural pattern due to its specificity.
- **Rank 4 (Core Structural Signal):** Pattern 3.1 is the most fundamental positive signal. It has high coverage but can be ambiguous (matching multiple hierarchy levels), so it's ranked below the more decisive patterns.
- **Rank 5 (Semantic Textual):** Pattern 2.2 is a useful semantic generalization of Pattern 2.1 but is less precise, so it is ranked lower.
- **Rank 6-7 (General Knowledge):** Patterns 4.1 and 4.2 are ranked last. Pattern 4.1 is crucial for refining the output of Pattern 3.1 but requires external reasoning. Pattern 4.2 is a final fallback for historical cases where other signals are likely to be absent. They are less reliable than directly observable KG signals.