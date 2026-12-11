# Relation Analysis: `hasCapital`

## 1. Basic Properties

**Core Meaning:** The Tail entity is the designated administrative center or capital city/town of the Head entity, which is a geographical or political territory like a country, province, district, or region.

---

## 2. Textual Patterns

### Pattern 2.1: Normalized Name Match

**Signal:** [Positive] — This is a strong positive signal because administrative regions are very frequently named directly after their capital city.

**Confidence:** [High] — When this pattern fires, it is very likely to be correct, as it reflects a common toponymic convention.

**Verification Type:** [Deterministic] — This is a string comparison after applying simple, rule-based normalization.

**Verification Query:** Does the Tail's name match the Head's name after removing common administrative suffixes (e.g., "Province", "District", "County") from the Head's name?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head's name, when stripped of a suffix like " Province", " District", or " County", is identical to the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Çankırı`): The Head `Çankırı Province` normalized is "Çankırı", which matches the Tail `Çankırı`. — Hard Negative contrast: The hard negative `Eskişehir` does not match the normalized Head name "Çankırı".

**Rationale:** This pattern captures the common administrative naming convention where a region is named for its main city. It is a very high-precision signal.

### Pattern 2.2: Explicit Capital Status in Definition

**Signal:** [Positive] — The Tail's definition explicitly stating its function as a capital or seat of government is direct evidence.

**Confidence:** [High] — This is a strong signal, as the entity's description is defining its primary role in a way that matches the relation.

**Verification Type:** [Semantic] — It requires interpreting the definition to find phrases like "capital city" or "seat of government".

**Verification Query:** Does the Tail's description contain phrases like "capital city" or "seat of government"?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description includes the literal strings "capital city" or "seat of government".

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Hague`): "The Hague is a city in the Netherlands and serves as the **seat of the Dutch government**..." — Hard Negative contrast: The hard negative `Rotterdam`'s description ("is a major port city") lacks any mention of it being a capital or seat of government.

**Rationale:** This pattern uses the most direct form of evidence available in the text: a statement of the entity's function. While not always present, when it is, it provides strong support for the candidate.

### Pattern 2.3: Candidate is an Administrative Region

**Signal:** [Negative] — This is a negative signal because a capital is a city or town, not another administrative area like a district, province, or region.

**Confidence:** [High] — This is a strong disqualifier based on entity types. A region cannot be the capital of another region in this context.

**Verification Type:** [Semantic] — It requires parsing the candidate's description to identify its entity type.

**Verification Query:** Does the Tail's description identify it as a 'region', 'province', 'district', or 'county'?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description contains keywords identifying it as an administrative area, such as "district", "province", "region", or "county".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`nl/Çankırı (district)`): "nl/Çankırı (district) is a **district** in Turkey..." — Correct answer contrast: The correct answer `Çankırı`'s description identifies it as a "city" ("Çankırı is a city in Turkey..."), not a district or region.

**Rationale:** This pattern enforces a fundamental type constraint: the `hasCapital` relation connects a region (Head) to a settlement/city (Tail). Candidates that are themselves regions are type-incompatible.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Located In Head

**Signal:** [Positive] — This is a fundamental prerequisite, as a capital city must be geographically located within the territory it serves.

**Confidence:** [High] — The confidence in this rule is very high. If a candidate is not located in the head entity, it cannot be its capital.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, directed edge in the graph.

**Verification Query:** Does an edge `(Tail, isLocatedIn, Head)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an `isLocatedIn_inv` edge pointing to the Tail.

**Accept if:** The Head's neighbors include `isLocatedIn_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seville`): The entity `Andalusia` has the neighbor `- isLocatedIn_inv -> Seville`. — Hard Negative contrast: For the query (`Çankırı Province`, `hasCapital`, ?), the hard negative `Eskişehir` is not a neighbor of `Çankırı Province` via `isLocatedIn_inv`, correctly filtering it out.

**Rationale:** This pattern enforces the most basic geographical constraint for this relation. While it may not be sufficient to discriminate between multiple cities within the same region, it is an essential filter for eliminating all geographically invalid candidates.

### Pattern 3.2: Symmetric `isLocatedIn` Link

**Signal:** [Positive] — This pattern identifies a special, often symmetric, link that datasets sometimes create specifically between a region and its capital.

**Confidence:** [Medium] — When this edge exists, it's a strong indicator. However, its absence is common, so it cannot be the only pattern relied upon.

**Verification Type:** [Deterministic] — This checks for a specific, observable graph edge.

**Verification Query:** Does an edge `(Head, isLocatedIn, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an `isLocatedIn` edge pointing to the Tail.

**Accept if:** The Head's neighbors include `isLocatedIn -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seville`): For the query (`Andalusia`, `hasCapital`, ?), the entity `Andalusia` has the neighbor `- isLocatedIn -> Seville`. — Hard Negative contrast: For the same query, `Andalusia` has an `isLocatedIn_inv` edge to the hard negative `Málaga`, but not a direct `isLocatedIn` edge.

**Rationale:** While geographically counter-intuitive, this symmetric `isLocatedIn` edge appears to be a modeling artifact used to denote a special relationship between a region and its capital. It is more precise than the simple `(Tail, isLocatedIn, Head)` pattern.

### Pattern 3.3: Administrative Hierarchy Inconsistency

**Signal:** [Negative] — This is a negative signal because it identifies candidates that are "too important," i.e., they are the capital of a larger, containing region, not the specific Head region.

**Confidence:** [High] — This is a reliable heuristic for disqualification. A district's capital is not the capital of the entire country.

**Verification Type:** [Deterministic] — This pattern is based on checking for a specific 2-hop path in the graph.

**Verification Query:** Is the Tail the capital of a known super-region that geographically contains the Head?

**Where to Check:** The Tail's `hasCapital_inv` neighbors and the Head's `isLocatedIn` neighbors.

**Accept if:** There exists an entity `R'` such that the graph contains both `(Tail, hasCapital_inv, R')` and `(Head, isLocatedIn, R')`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Prague`): For the query (`Chrudim District`, `hasCapital`, ?), the candidate `Prague` has an edge `- hasCapital_inv -> Czech Republic`. The head `Chrudim District` has an edge `- isLocatedIn -> Czech Republic`. This path exists, so the pattern fires, correctly identifying `Prague` as an invalid capital for the district. — Correct answer contrast: The correct answer `Chrudim` is not the capital of the `Czech Republic`, so this negative pattern does not fire.

**Rationale:** This pattern leverages the hierarchical nature of administrative geography. It correctly assumes that entities at different levels of the hierarchy (e.g., country and district) have distinct capitals.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Positive | High       | Deterministic     | Always apply first; a name match is the strongest positive signal.         |
| 2    | 3.3        | Negative | High       | Deterministic     | Apply early as a high-precision filter to remove over-qualified candidates. |
| 3    | 2.3        | Negative | High       | Semantic          | Apply early as a high-precision filter to remove type-incompatible candidates. |
| 4    | 3.2        | Positive | Medium     | Deterministic     | Apply to find candidates with a special symmetric `isLocatedIn` link.      |
| 5    | 2.2        | Positive | High       | Semantic          | Use when structural or name signals are absent, relying on definitions.    |
| 6    | 3.1        | Positive | High       | Deterministic     | Use as a fundamental filter; all valid candidates must satisfy this.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (2.1):** The `Normalized Name Match` is ranked first due to its extremely high precision. When a region is named after a city, that city is almost always the capital.
- **Rank 2 & 3 (3.3, 2.3):** These high-confidence `Negative` patterns are ranked next. Eliminating impossible candidates (those that are too high in the hierarchy or the wrong entity type) is a highly effective way to narrow the search space.
- **Rank 4 (3.2):** The `Symmetric isLocatedIn` pattern is a highly discriminative, though less common, structural signal. Its precision is higher than the basic `isLocatedIn` link, justifying a higher rank.
- **Rank 5 (2.2):** The `Explicit Capital Status` pattern is a very strong signal but relies on well-formed entity descriptions, which may not always be available. It's a powerful fallback when other patterns don't fire.
- **Rank 6 (3.1):** The `Tail is Located In Head` pattern is the most fundamental requirement and acts as a universal filter. It is ranked last among these high-quality patterns not because it is unimportant, but because it is the least *discriminative*—many hard negatives are specifically chosen because they are also located in the head region. It defines the pool of plausible candidates rather than selecting the winner from it.