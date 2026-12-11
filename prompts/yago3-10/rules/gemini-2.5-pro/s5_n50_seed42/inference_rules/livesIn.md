# Relation Analysis: `livesIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) has a primary or significant residence in the Tail entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Geographical Location

**Signal:** [Positive] — This is a fundamental type constraint; a person can only live in a geographical location.

**Confidence:** [High] — This pattern is a reliable filter for valid candidate types, as the `livesIn` relation requires a location as its object.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to identify its entity type, as there isn't a single deterministic keyword.

**Verification Query:** Does the Tail's description identify it as a city, county, state, province, country, or other form of geographical region?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords such as "city", "county", "state", "province", "country", "municipality", or "region".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pittsburgh`): "Pittsburgh is a **city** in Pennsylvania known for its industrial history..." — Hard Negative contrast: The description for `Kellogg's` identifies it as a "multinational food manufacturing **company**," not a location.

**Rationale:** This pattern enforces the basic semantic constraint of the `livesIn` relation. It effectively filters out candidates of incorrect types, such as companies or abstract concepts, which may be structurally close to the Head but are not valid residences.

### Pattern 2.2: Composite Location Name

**Signal:** [Positive] — This name format typically indicates a specific city or town, which is a common and precise level of granularity for the `livesIn` relation.

**Confidence:** [Medium] — While this pattern often points to correct city-level answers, it's not a guarantee of correctness, as a person may not live in every city suggested. However, it successfully distinguishes specific cities from broader regions like states or countries.

**Verification Type:** [Deterministic] — This is a simple check for a specific character pattern in the entity's name.

**Verification Query:** Does the Tail's name contain a comma followed by a space (e.g., "City, State")?

**Where to Look:** The Tail entity's name.

**Accept if:** The name string contains the substring ", ".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle Creek, Michigan`): "Battle Creek, Michigan" — Hard Negative contrast: The names of hard negatives like `California` or `Michigan` do not follow this `City, State` format.

**Rationale:** In many English-speaking contexts, this naming convention `(City, State/Province)` is a strong indicator of a specific municipality. This pattern helps prioritize city-level candidates over more general state or country candidates, which can be a useful heuristic when more specific information is required.

---

## 3. Structural Patterns

### Pattern 3.1: Workplace Location

**Signal:** [Positive] — People typically live in the same city or region where their primary workplace is located.

**Confidence:** [High] — The link between a person's job and their residence is very strong, making this a highly reliable indicator.

**Verification Type:** [Semantic] — This pattern requires traversing a two-hop path in the graph, which is a semantic structural query.

**Verification Query:** Does the Head have a `worksAt` edge to an organization, and does that organization have an `isLocatedIn` edge to the Tail?

**Where to Check:** The Head's outgoing `worksAt` edges and the subsequent `isLocatedIn` edges from the workplace entity.

**Accept if:** A path `(Head) -[worksAt]-> (Organization) -[isLocatedIn]-> (Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pittsburgh`): `Brian MacWhinney` has an edge `worksAt -> Carnegie Mellon University`. The `Pittsburgh` entity has an inverse edge `isLocatedIn_inv -> Carnegie Mellon University`, confirming the path. — Hard Negative contrast: For the hard negative `Philadelphia`, there is no organization that `Brian MacWhinney` works at that is located in `Philadelphia`.

**Rationale:** This pattern leverages the strong real-world correlation between a person's place of employment and their place of residence. It is a very precise signal when the `worksAt` information is available and current.

### Pattern 3.2: Birthplace as a Negative Indicator

**Signal:** [Negative] — While some people live where they were born, it is very common to move. The `wasBornIn` location is frequently a distractor, especially for adults with established careers elsewhere.

**Confidence:** [Medium] — This is not a perfect rule, as some people do live in their hometown (e.g., Will Keith Kellogg). However, in the sample data, the birthplace is more often a hard negative than a correct answer, making this a useful negative signal to down-weight a candidate.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Head and the Tail.

**Verification Query:** Does the Head have a `wasBornIn` edge pointing to the Tail?

**Where to Check:** The Head's outgoing `wasBornIn` edges.

**Accept if:** The edge `(Head, wasBornIn, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Lund`): `Gunilla Carlsson` has the edge `wasBornIn -> Lund`. — Correct answer contrast: The correct answers for `Gunilla Carlsson` are `Stockholm` and `Tyresö Municipality`, neither of which is her birthplace.

**Rationale:** Models are often tempted to predict the birthplace as the residence due to the strong connection. This negative pattern helps the system learn to be skeptical of this specific link, especially when other signals (like a current workplace) point elsewhere.

### Pattern 3.3: Political Affiliation Location

**Signal:** [Positive] — Politicians typically reside in the constituency they represent or in the capital city where the government is seated.

**Confidence:** [High] — For entities identified as politicians, this is a very strong and specific predictor of their likely residence.

**Verification Type:** [Semantic] — This pattern involves checking for a specific role (`isPoliticianOf`) and then relating it to geographical locations like capitals.

**Verification Query:** Does the Head have an `isPoliticianOf` edge to a region, and is the Tail either that region, a major city within it, or its capital?

**Where to Check:** The Head's `isPoliticianOf` edge, and the target region's `hasCapital` or `isLocatedIn` relationships.

**Accept if:** A path like `(Head) -[isPoliticianOf]-> (Region)` exists, and either `(Tail == Region)` or `(Region) -[hasCapital]-> (Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Stockholm`): `Gunilla Carlsson` has an edge `isPoliticianOf -> Sweden`. The `Sweden` entity has an edge `hasCapital -> Stockholm`. — Hard Negative contrast: The hard negative `Lund`, while in Sweden, is not the capital where her political work is centered.

**Rationale:** This pattern encodes specific domain knowledge about the political profession. A politician's life and work are intrinsically tied to specific governmental locations, making this a more precise signal than general relations like `wasBornIn`.

### Pattern 3.4: Citizenship for Country-Level Residence

**Signal:** [Positive] — A person living in a country is often a citizen of that country. This is a useful signal when the candidate is a country.

**Confidence:** [Low] — This correlation is weak. A person can have citizenship but live elsewhere (ex-pats), or live in a country without being a citizen (immigrants). It is also often too general when a more specific city/state answer is required.

**Verification Type:** [Deterministic] — This is a direct check for an edge between the Head and Tail.

**Verification Query:** Does the Head have an `isCitizenOf` edge pointing to the Tail?

**Where to Check:** The Head's outgoing `isCitizenOf` edges.

**Accept if:** The edge `(Head, isCitizenOf, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United Kingdom`): `Abram Samoilovitch Besicovitch` has the edge `isCitizenOf -> United Kingdom`. — Hard Negative contrast: For the same head, this pattern also fires on the hard negative `Russia` (`isCitizenOf -> Russia`), demonstrating the pattern's low precision and inability to discriminate between multiple citizenships.

**Rationale:** This pattern is included as a low-confidence signal that can provide evidence when no other patterns fire. It is most useful for confirming country-level residence but should be treated with caution due to its many exceptions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Mismatch

**Signal:** [Negative] — A person cannot reside in an entity that is not a geographical location, such as a corporation or a product.

**Confidence:** [High] — This is a fundamental ontological constraint. Violating it is a certain error.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity's description, is the Tail an entity type that a person cannot physically live in (e.g., a company, brand, event, or abstract concept)?

**Where to Apply:** The Tail entity's name and description, interpreted with common-sense knowledge about entity types.

**Accept if:** The Tail is clearly not a geographical location.

**Concrete Example:**
- For `[Negative]`: Principle: "People live in places, not companies." — Hard Negative type: `Kellogg's` is a hard negative for `Will Keith Kellogg`. Its description as a "multinational food manufacturing company" and general knowledge confirm it is not a place of residence. — Correct answer contrast: Correct answers like `Battle Creek, Michigan` are cities, which are valid residences.

**Rationale:** This pattern uses common-sense reasoning to prune semantically impossible candidates. Even if a company is structurally close to its founder in the graph, it is not a valid residence. This pattern provides a crucial sanity check that structural patterns alone might miss.

### Pattern 4.2: Primacy of Current/Primary Affiliation

**Signal:** [Positive] — A person's current or primary professional activity is a stronger indicator of their residence than past events like birth.

**Confidence:** [Medium] — This is a powerful heuristic for resolving conflicts between different signals (e.g., `wasBornIn` vs. `worksAt`), but it requires interpreting which affiliation is "primary" or "current," which can be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head's description emphasize a current role or primary life's work that is geographically anchored, and does the Tail correspond to that anchor location?

**Where to Apply:** The Head's description and key relationships (`worksAt`, `isPoliticianOf`), used to weigh conflicting location signals.

**Accept if:** The Tail location is strongly implied by the Head's main life activity, while competing candidate locations are linked only to historical events (e.g., birth) or secondary affiliations.

**Concrete Example:**
- For `[Positive]`: Principle: "A politician's professional life is centered on the seat of government, which is a stronger indicator of residence than their birthplace." — Correct answer type: For `Gunilla Carlsson`, a Swedish politician, `Stockholm` (the capital) is a correct answer. Her description as a "Member of Parliament and Minister" points to Stockholm. — Hard Negative contrast: `Lund`, her birthplace, is a hard negative. The political career signal overrides the birth signal.

**Rationale:** This pattern provides a method for intelligent tie-breaking. When the graph provides multiple, conflicting location signals, this principle helps prioritize the location associated with the person's most defining and current activities, which is more likely to be their actual residence.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative] | High       | Semantic          | Always apply first to filter out semantically impossible candidates.       |
| 2    | 3.1        | [Positive] | High       | Semantic          | When `worksAt` information is present, this is a top-tier positive signal. |
| 3    | 3.3        | [Positive] | High       | Semantic          | For politicians, this is a highly precise signal.                          |
| 4    | 3.2        | [Negative] | Medium     | Deterministic     | Apply to down-weight candidates that are only linked by a `wasBornIn` edge. |
| 5    | 2.1        | [Positive] | High       | Semantic          | A basic sanity check to ensure the candidate is a valid location type.     |
| 6    | 4.2        | [Positive] | Medium     | Semantic          | Use to resolve conflicts between other signals (e.g., birthplace vs. work). |
| 7    | 2.2        | [Positive] | Medium     | Deterministic     | Use as a heuristic to favor specific city-level candidates.                |
| 8    | 3.4        | [Positive] | Low        | Deterministic     | A low-confidence fallback, mainly for country-level candidates.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it is a highly precise negative filter that removes fundamentally incorrect candidate types.
- **Patterns 3.1 and 3.3** are ranked next as they represent very strong, high-precision positive signals based on a person's primary activities (work, politics).
- **Pattern 3.2** is a valuable negative heuristic that correctly identifies and penalizes a common source of error (confusing birthplace with residence).
- **Pattern 2.1** is a basic but essential type check, ranked below the more discriminative structural patterns.
- **Pattern 4.2** is ranked lower as it is a semantic tie-breaker, applied when more deterministic signals are conflicting or ambiguous.
- **Patterns 2.2 and 3.4** are ranked last because they are low-precision heuristics that provide weak evidence compared to the others. They are useful as fallbacks when stronger signals are unavailable.