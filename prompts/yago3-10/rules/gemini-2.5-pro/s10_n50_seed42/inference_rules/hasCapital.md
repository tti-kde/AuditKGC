# Relation Analysis: `hasCapital`

## 1. Basic Properties

**Core Meaning:** The Head entity, an administrative or geopolitical region (like a country, state, or province), has the Tail entity, a city, as its seat of government.

---

## 2. Textual Patterns

### Pattern 2.1: Name Match

**Signal:** [Positive] — The capital city often shares its name with the region it governs.

**Confidence:** [High] — This is a very common naming convention for administrative divisions below the national level (e.g., provinces, counties, districts).

**Verification Type:** [Deterministic] — This is a direct string comparison.

**Verification Query:** Is the Head's name a substring of the Tail's name, or is the Tail's name a substring of the Head's name (ignoring common suffixes like 'Province', 'County', 'District', '(city)', etc.)?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** One entity's name is a substring of the other's.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Giza`): The name "Giza" is a substring of the Head's name `Giza Governorate`. — Hard Negative contrast: For the same query, the hard negative `Cairo`'s name is not a substring of `Giza Governorate`.

**Rationale:** This pattern captures a strong and frequent naming convention where an administrative region is named after its main city. It is highly precise when it occurs.

### Pattern 2.2: "Capital" Keyword in Tail Description

**Signal:** [Positive] — The description of a capital city frequently mentions its status as a capital.

**Confidence:** [High] — This is a defining characteristic of a capital city and is often included in its definition.

**Verification Type:** [Semantic] — It requires interpreting phrases like "capital city of" or "serves as the provincial capital".

**Verification Query:** Does the Tail's description contain phrases like "capital city", "capital of", "provincial capital", or "serves as the capital"?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The description explicitly identifies the Tail as a capital.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Berlin`): "Berlin is the capital city of Germany, known for its rich history..." — Hard Negative contrast: For the query (`Prussia`, `hasCapital`, ?), the hard negative `Leipzig`'s description does not mention it being the capital of Prussia or Germany.

**Rationale:** This pattern directly verifies the core meaning of the relation using explicit textual evidence. It is particularly effective for national capitals or when other signals are absent.

### Pattern 2.3: Tail is a Non-City Entity

**Signal:** [Negative] — A capital is fundamentally a city or town; a larger administrative region like a province or country cannot be a capital.

**Confidence:** [High] — This is an ontological constraint. An entity cannot be both a container (region) and a contained element (capital city) in this context.

**Verification Type:** [Semantic] — This requires identifying entity types from keywords in the name or description.

**Verification Query:** Does the Tail's name or description contain keywords indicating it is a large administrative region, such as "province", "region", "county", "state", "country", or "voivodeship"?

**Where to Look:** The name and `Description` field of the Tail entity.

**Accept if:** The Tail is described as a region, province, state, etc., rather than a city or town.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Magallanes y la Antártica Chilena Region`): The name and description ("...is a region...") clearly identify it as a region, not a city. — Correct answer contrast: For the same query (`Magallanes Province`, `hasCapital`, ?), the correct answer `Punta Arenas` is described as a "city".

**Rationale:** This pattern provides a strong negative signal by enforcing the fundamental type constraint that a capital must be a city-like entity, effectively filtering out incorrect candidates that are themselves administrative regions.

---

## 3. Structural Patterns

### Pattern 3.1: Bidirectional `isLocatedIn`

**Signal:** [Positive] — In this dataset, a capital city and its immediate administrative region (like a county or district) sometimes have mutual `isLocatedIn` relationships, indicating a very tight administrative bond.

**Confidence:** [High] — This is a rare but extremely precise structural motif that strongly indicates the capital relationship for sub-national entities.

**Verification Type:** [Deterministic] — This involves checking for the existence of two specific edges.

**Verification Query:** Does the Head have an `isLocatedIn` edge to the Tail, AND does the Tail have an `isLocatedIn` edge to the Head?

**Where to Check:** The neighbor lists of both the Head and the Tail for `isLocatedIn` edges.

**Accept if:** `(Head, isLocatedIn, Tail)` and `(Tail, isLocatedIn, Head)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hallein`): The dictionary for `Hallein District` shows `- isLocatedIn -> \`\_\_Hallein\``, and the dictionary for `Hallein` shows `- isLocatedIn -> \`\_\_Hallein District\``. — Hard Negative contrast: For the query (`County Cork`, `hasCapital`, ?), the hard negative `Cobh` has an edge `isLocatedIn -> County Cork`, but `County Cork` does not have an edge `isLocatedIn -> Cobh`.

**Rationale:** This reciprocal structural pattern appears to be a specific encoding for a city that is the seat of its namesake county or district, making it a highly reliable positive signal when present.

### Pattern 3.2: Tail `isLocatedIn` Head

**Signal:** [Positive] — A capital city must be geographically located within the administrative region it governs.

**Confidence:** [Medium] — This is a necessary condition for most capital relationships, but it is not sufficient, as a region can contain many cities that are not its capital.

**Verification Type:** [Deterministic] — This is a check for a single, specific edge.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The edge `(Tail, isLocatedIn, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Giza`): The dictionary entry for `Giza` shows the edge `- isLocatedIn -> \`\_\_Giza Governorate\``. — Hard Negative contrast: For the query (`Prussia`, `hasCapital`, ?), the hard negative `Paris` does not have an `isLocatedIn -> Prussia` edge.

**Rationale:** This pattern enforces the fundamental geographic containment principle. While it has low precision on its own (it will match all cities in a region), it is an excellent filter and a strong confirmatory signal when combined with other patterns.

### Pattern 3.3: Tail has Outgoing `hasCapital` Edge

**Signal:** [Negative] — If a candidate entity (the Tail) itself has a capital, it must be an administrative region and therefore cannot be a capital city.

**Confidence:** [High] — This is a direct structural check for the ontological constraint that an entity cannot be both a region-with-a-capital and a capital city.

**Verification Type:** [Deterministic] — This involves checking for a specific edge type on the Tail candidate.

**Verification Query:** Does the Tail have an outgoing `hasCapital` edge to any other entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** An edge of the form `(Tail, hasCapital, X)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Magallanes y la Antártica Chilena Region`): Its dictionary entry shows `- hasCapital -> \`\_\_Punta Arenas\``. — Correct answer contrast: For the same query (`Magallanes Province`, `hasCapital`, ?), the correct answer `Punta Arenas` has no outgoing `hasCapital` edges.

**Rationale:** This pattern is a highly precise structural disqualifier. The presence of a `hasCapital` edge originating from a candidate proves it is an administrative region, making it ineligible to be a capital city.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Capital is a Prominent City

**Signal:** [Positive] — The capital of a region is typically one of its most populous, economically important, or historically significant cities.

**Confidence:** [Medium] — While generally true, there are exceptions (e.g., planned capitals or historical shifts). It serves as a strong heuristic for tie-breaking.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographic and political knowledge, is the Tail a primary city within the Head's territory, while other candidates are comparatively smaller towns, suburbs, or less significant cities?

**Where to Apply:** Use general knowledge about the relative importance of cities within a country or region. This can be proxied by graph centrality (node degree) where a more prominent city often has more connections.

**Accept if:** The Tail is known to be the primary administrative or population center for the Head's region.

**Concrete Example:**
- For `[Positive]`: Principle: "The capital of a county is its main administrative city." — Correct answer type: For the query (`County Cork`, `hasCapital`, ?), `Cork (city)` is the largest city and administrative center of County Cork. — Hard Negative contrast: `Cobh` and `Kinsale` are well-known but are smaller port towns within County Cork, not its administrative seat.

**Rationale:** This pattern uses domain knowledge to resolve ambiguity when multiple cities are located within the same region (i.e., when Pattern 3.2 fires for multiple candidates). It helps select the most plausible candidate based on real-world administrative hierarchies that may not be fully encoded in the graph structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are themselves regions.   |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply to disqualify candidates described as regions, not cities.           |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to find highly probable capitals for sub-national regions.           |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when a region is named after its capital city.                       |
| 5    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply to find candidates explicitly described as capitals.                 |
| 6    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a necessary condition; the capital must be located in the region.   |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker when multiple candidates are located in the same region. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.3, 2.3):** These are high-confidence negative filters based on an ontological constraint (a region cannot be a capital city). Applying them first efficiently prunes the candidate space. The structural pattern (3.3) is ranked just above the textual one (2.3) as it relies on a more explicit graph fact (`hasCapital` edge) versus textual interpretation.
- **Rank 3 (3.1):** The bidirectional `isLocatedIn` pattern is extremely precise. When it fires, the candidate is almost certainly correct for sub-national regions. Its rarity is offset by its precision.
- **Rank 4 & 5 (2.1, 2.2):** Name matching and explicit "capital" keywords are both very strong positive signals. They are ranked highly as they directly address the query's semantics with high reliability.
- **Rank 6 (3.2):** The `isLocatedIn` pattern is a fundamental requirement (containment) but has low precision by itself. It's best used as a prerequisite or confirmation for higher-ranked patterns.
- **Rank 7 (4.1):** The general knowledge pattern about city prominence is the most subjective. It is ranked last to act as a final tie-breaker when more concrete textual and structural signals are insufficient to distinguish between multiple plausible candidates (e.g., several cities all located within the same province).