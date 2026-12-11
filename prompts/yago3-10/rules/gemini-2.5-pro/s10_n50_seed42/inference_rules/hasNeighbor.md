# Relation Analysis: `hasNeighbor`

## 1. Basic Properties

**Core Meaning:** The Head entity, a country or territory, shares a physical land border with the Tail entity, which is also a country or territory.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Geographic Entity Type

**Signal:** [Negative] — This is a strong signal that the candidate is of the wrong ontological type to be a geographical neighbor.

**Confidence:** [High] — The `hasNeighbor` relation is strictly between geographical polities. A person, language, or organization cannot be a neighbor.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition and its primary roles to determine its fundamental type.

**Verification Query:** Is the Tail entity described as a person, language, organization, or event, rather than a country or territory?

**Where to Look:** The Tail entity's definition and its most frequent relations.

**Accept if:** The Tail's definition identifies it as a non-geographical entity (e.g., "is a ... language", "is a ... politician", "is a football club").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Arabic language`): "Arabic language is a Semitic language spoken by over 300 million people worldwide..." — Correct answer contrast: `Ethiopia` is "a country located in the Horn of Africa...". A language cannot be a geographical neighbor.

**Rationale:** This pattern acts as a fundamental type-checking filter. It correctly excludes candidates that are ontologically incompatible with the `hasNeighbor` relation, which is a common source of error for embedding-based models.

### Pattern 2.2: Explicit Neighbor Mention in Definition

**Signal:** [Positive] — The entity's own description provides direct, explicit evidence of the neighboring relationship.

**Confidence:** [High] — This is one of the strongest forms of textual evidence, as it directly states the geographical fact.

**Verification Type:** [Semantic] — It requires parsing the definition to find the candidate's name in a relevant geographical context.

**Verification Query:** Does the Head entity's definition mention the Tail entity's name in a context of adjacency (e.g., "between", "surrounded by", "bordering")?

**Where to Look:** The definition text of the Head entity (and symmetrically, the Tail entity).

**Accept if:** The definition text contains a phrase that names the other entity as being geographically adjacent.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Spain`): The definition for `Andorra` states it is a "country located in the eastern Pyrenees mountains between France and Spain." — Hard Negative contrast: For the query `(Andorra, hasNeighbor, ?)`, a hard negative like `Italy` is not mentioned in Andorra's definition, so the pattern does not fire.

**Rationale:** This pattern captures cases where geographical context is encoded directly into the entity's description. While not always present, it is highly reliable when it appears, especially for smaller, landlocked, or enclaved countries.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relationship

**Signal:** [Positive] — The `hasNeighbor` relation is inherently symmetric; if A neighbors B, then B must neighbor A.

**Confidence:** [High] — The existence of the inverse edge is the strongest possible structural confirmation, assuming a reasonably consistent graph.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail entity have a `hasNeighbor` edge pointing back to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `hasNeighbor -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`China`): The entry for `Afghanistan` shows `- hasNeighbor -> China`. The entry for `China` shows `- hasNeighbor -> Afghanistan`. — Hard Negative contrast: For the query `(Saudi Arabia, hasNeighbor, ?)`, the hard negative `Syria` does not have a `hasNeighbor -> Saudi Arabia` edge in its neighbor list, even though they share other relations.

**Rationale:** This pattern leverages the fundamental symmetric nature of the geographical `hasNeighbor` relation. Its presence is a near-certain indicator of a correct answer.

### Pattern 3.2: Hierarchical Containment

**Signal:** [Negative] — An entity that is located *inside* another entity (like a city within a country) cannot be its neighbor.

**Confidence:** [High] — This pattern identifies a mutually exclusive relationship. Neighbors are peers at the same geographical level, not parent-child entities.

**Verification Type:** [Deterministic] — This involves checking for specific relational edges that indicate containment.

**Verification Query:** Does the Tail entity have an `isLocatedIn` or `hasCapital_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an edge like `isLocatedIn -> {Head}` or `hasCapital_inv -> {Head}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jakarta`): For the query `(Indonesia, hasNeighbor, ?)`, the entity `Jakarta` has the edges `- isLocatedIn -> Indonesia` and `- hasCapital_inv -> Indonesia`. — Correct answer contrast: The correct answer `Malaysia` does not have an `isLocatedIn` or `hasCapital_inv` edge pointing to `Indonesia`.

**Rationale:** This is a crucial rule to distinguish between adjacency (`hasNeighbor`) and containment (`isLocatedIn`, `hasCapital`). It correctly prunes candidates that are sub-regions or cities of the head entity.

### Pattern 3.3: Continent Mismatch

**Signal:** [Negative] — With very few transcontinental exceptions (which are handled by having multiple `isLocatedIn` edges), countries on different continents cannot share a land border.

**Confidence:** [High] — This is a fundamental geographic constraint that provides a rapid and reliable filter.

**Verification Type:** [Deterministic] — This is a check of the `isLocatedIn` edges for both entities.

**Verification Query:** Do the Head and Tail entities have `isLocatedIn` edges that point to disjoint sets of continent entities?

**Where to Check:** The `isLocatedIn` edges for both the Head and Tail entities.

**Accept if:** The set of continents the Head is located in and the set of continents the Tail is located in have no elements in common.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`South Korea`): For the query `(Djibouti, hasNeighbor, ?)`, `Djibouti` has the edge `- isLocatedIn -> Africa`, while `South Korea` has `- isLocatedIn -> Asia`. These continent sets are disjoint. — Correct answer contrast: The correct answer `Ethiopia` also has the edge `- isLocatedIn -> Africa`, so the continent sets are not disjoint.

**Rationale:** This pattern enforces a basic rule of global geography, effectively filtering out a large number of impossible candidates that may be semantically close for other reasons (e.g., trade).

### Pattern 3.4: Path of Length 2

**Signal:** [Negative] — If you can get from the Head to the Tail in two `hasNeighbor` steps via an intermediary country, they are likely "neighbors of a neighbor" and not direct neighbors themselves.

**Confidence:** [Medium] — This is a powerful heuristic for pruning candidates that are geographically close but not adjacent. It can fail in cases of three mutually bordering countries, but it is highly effective against the common "neighbor's neighbor" hard negative type.

**Verification Type:** [Deterministic] — This is a structural path-finding query of length two.

**Verification Query:** Is there an entity X such that there is a `hasNeighbor` edge from the Head to X, and a `hasNeighbor` edge from X to the Tail?

**Where to Check:** The `hasNeighbor` lists of the Head and its direct neighbors.

**Accept if:** An entity `X` exists where `(Head, hasNeighbor, X)` and `(X, hasNeighbor, Tail)` are both present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Paraguay`): For the query `(Uruguay, hasNeighbor, ?)`, the graph contains `Uruguay - hasNeighbor -> Argentina` and `Argentina - hasNeighbor -> Paraguay`. This two-step path is a negative signal. — Correct answer contrast: For the correct answer `Argentina`, there is no intermediate country `X` such that `(Uruguay, hasNeighbor, X)` and `(X, hasNeighbor, Argentina)`.

**Rationale:** This pattern formalizes the common-sense notion that adjacency is a one-step relationship. It is particularly effective at discriminating between correct answers and hard negatives that are structurally very similar in the graph.

### Pattern 3.5: Shared Geographic Neighbor

**Signal:** [Positive] — Countries that share a border are very likely to also share a border with a common third country.

**Confidence:** [Medium] — This indicates strong geographical proximity. However, it can also fire for countries that are close but not directly bordering (e.g., Uruguay and Paraguay both border Argentina and Brazil), so it is less precise than negative or symmetric patterns.

**Verification Type:** [Deterministic] — This is a check for a common outgoing `hasNeighbor` edge from both the Head and Tail.

**Verification Query:** Do the Head and Tail entities both have a `hasNeighbor` edge to the same third entity?

**Where to Check:** The `hasNeighbor` lists of the Head and Tail entities.

**Accept if:** There exists an entity `X` such that `(Head, hasNeighbor, X)` and `(Tail, hasNeighbor, X)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ethiopia`): For the query `(Djibouti, hasNeighbor, ?)`, `Djibouti` has the edge `- hasNeighbor -> Eritrea` and `Ethiopia` also has the edge `- hasNeighbor -> Eritrea`. — Hard Negative contrast: For the hard negative `Central African Republic`, its neighbors are `[Cameroon, DRC, Congo, Sudan]`, none of which are neighbors of `Djibouti`.

**Rationale:** This pattern detects a common structural motif (a triangle) that is frequently found among neighboring countries. It serves as a good positive signal when higher-precision patterns are not available.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The `hasNeighbor` relation is highly factual and concrete. The essential domain knowledge (geography, ontology) is effectively captured by the high-precision textual and structural patterns above (e.g., Pattern 2.1 for entity types, Pattern 3.3 for continents). A separate general knowledge pattern would be redundant or too abstract to be actionable.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first to find high-confidence candidates.                     |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply early to definitively prune candidates that are contained within the head. |
| 3    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply early to filter out all candidates of an incorrect ontological type.  |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply to find strong positive evidence when an entity's definition is rich. |
| 5    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply to prune candidates from different continents.                       |
| 6    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | Use to disqualify "neighbor of a neighbor" candidates, a common error type. |
| 7    | 3.5        | [Positive] | [Medium]   | [Deterministic]   | Use as a general positive signal for proximity when other patterns are inconclusive. |

**Application order:** Apply patterns top-down. The high-confidence patterns (1-5) should be used for initial filtering and confirmation. A positive signal from Pattern 3.1 or 2.2 is strong enough to accept a candidate. A negative signal from 3.2, 2.1, or 3.3 is strong enough to reject one. The medium-confidence patterns (6-7) are best used for scoring and ranking remaining candidates, with the negative signal from 3.4 taking precedence over the positive signal from 3.5 in case of conflict.

**Priority rationale:**

- **Rank 1 (3.1 Symmetric Relationship):** This is the most direct and reliable structural evidence for this relation type. It is ranked first for its extremely high precision.
- **Rank 2 (3.2 Hierarchical Containment):** This is a definitive, high-precision exclusion rule that prevents confusion between adjacency and containment (e.g., country vs. its capital).
- **Rank 3 (2.1 Non-Geographic Entity Type):** This is another fundamental, high-precision filter that removes ontologically invalid candidates (e.g., persons, languages) early in the process.
- **Rank 4 (2.2 Explicit Neighbor Mention):** When available, this textual evidence is as reliable as a direct graph link. It's ranked below the structural patterns because it has lower coverage.
- **Rank 5 (3.3 Continent Mismatch):** A simple, high-precision geographic rule that quickly eliminates a large number of impossible candidates.
- **Rank 6 (3.4 Path of Length 2):** This negative pattern is ranked higher than its positive counterpart (3.5) because it is very effective at identifying and penalizing a specific, common type of hard negative ("neighbor's neighbor").
- **Rank 7 (3.5 Shared Geographic Neighbor):** This positive pattern indicates proximity but is the least precise of the set, as it can fire for non-neighboring entities. It is best used as a final scoring signal for plausible candidates that haven't been filtered out by stronger patterns.