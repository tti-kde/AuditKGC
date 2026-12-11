# Relation Analysis: `hasNeighbor`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country or territory) shares a direct land border with the Tail entity (another country or territory).

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Country or Territory

**Signal:** [Positive] — This pattern confirms the candidate is of the correct ontological type (a geopolitical entity) for this relation.

**Confidence:** [High] — The `hasNeighbor` relation exclusively applies to geographical entities like countries or territories, so this is a strong prerequisite.

**Verification Type:** [Semantic] — This requires interpreting the definition to identify terms like "country," "state," or "republic," which are not always present in a fixed format.

**Verification Query:** Does the Tail's description contain keywords indicating it is a country or a geopolitical territory (e.g., "country", "state", "republic", "kingdom", "collectivity")?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Laos`): "Laos is a landlocked **country** in Southeast Asia..." — Hard Negative contrast: The description for `male` ("Male is a biological sex...") lacks any geopolitical keywords.

**Rationale:** This pattern acts as a fundamental type-check. The `hasNeighbor` relation is defined between two geopolitical entities. Candidates that are not countries, territories, or city-states are invalid.

### Pattern 2.2: Candidate is an Abstract or Incorrect Entity Type

**Signal:** [Negative] — This pattern identifies candidates that are ontologically incompatible with a geographical relation.

**Confidence:** [High] — If a candidate is a concept, language, or continent, it cannot be a direct neighbor of a country.

**Verification Type:** [Semantic] — Identifying these concepts requires understanding the meaning of words like "continent," "language," or "website" in the description.

**Verification Query:** Does the Tail's description identify it as a non-geopolitical entity type, such as a continent, language, gender, or website?

**Where to Look:** The Tail entity's description.

**Accept if:** The description contains disqualifying keywords like "continent", "language", "gender", "sex", or its name starts with "http://".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`North America`): "North America is a **continent** located in the Northern Hemisphere..." — Correct answer contrast: The description for `Laos` ("Laos is a landlocked country...") does not contain any of these disqualifying type keywords.

**Rationale:** This pattern provides a strong negative signal by filtering out candidates that are clearly of the wrong type. For example, a country can be *located in* a continent, but it cannot *have a neighbor* that is a continent.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Neighbor Relationship

**Signal:** [Positive] — The `hasNeighbor` relation is inherently symmetric; if A neighbors B, then B neighbors A.

**Confidence:** [High] — The presence of the inverse edge is deterministic proof of the relationship within the knowledge graph's own data.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, explicit edge in the graph.

**Verification Query:** Does the Tail entity have a `hasNeighbor` edge pointing back to the Head entity?

**Where to Check:** The Tail entity's list of neighbors.

**Accept if:** The Tail's neighbor list contains the entry `hasNeighbor -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Belarus`): `- hasNeighbor -> \`\_\_Poland\`` — Hard Negative contrast: The neighbor list for the hard negative `Hungary` (for query `(Poland, hasNeighbor, ?)` ) does not contain an edge `hasNeighbor -> \`\_\_Poland\``.

**Rationale:** This is the most precise and reliable pattern available within the graph structure. Its presence is a very strong confirmation of the relationship, assuming the graph is largely consistent.

### Pattern 3.2: Shared Continent

**Signal:** [Positive] — Neighboring countries are, by definition, located on the same continent or large landmass.

**Confidence:** [Medium] — While this is a necessary condition, it is not sufficient, as many countries on the same continent are not neighbors. It serves as a strong filter.

**Verification Type:** [Deterministic] — This involves a direct check for a shared neighbor via the `isLocatedIn` relation.

**Verification Query:** Do the Head and Tail entities both have an `isLocatedIn` edge pointing to the same continent entity (e.g., `Europe`, `Africa`, `Asia`)?

**Where to Check:** The `isLocatedIn` edges for both the Head and Tail entities.

**Accept if:** There is at least one common entity `X` such that the Head has `isLocatedIn -> X` and the Tail has `isLocatedIn -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kenya`): `- isLocatedIn -> \`\_\_Africa\`` — The head entity `Tanzania` also has `- isLocatedIn -> \`\_\_Africa\``. Hard Negative contrast: The hard negative `Malaysia` has `- isLocatedIn -> \`\_\_Asia\``, which does not match `Tanzania`'s continent.

**Rationale:** This pattern enforces a fundamental geographical constraint. It is highly effective at filtering out candidates from different parts of the world, which are common among lower-ranked hard negatives.

### Pattern 3.3: Two-Hop Neighbor (Neighbor of a Neighbor)

**Signal:** [Negative] — This pattern identifies candidates that are two hops away from the head via the `hasNeighbor` relation, which are common and challenging hard negatives.

**Confidence:** [High] — Entities that are "neighbors of a neighbor" are geographically close but not direct neighbors, making them prime candidates for incorrect predictions.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure in the graph.

**Verification Query:** Does the Tail entity have a `hasNeighbor` relationship with any entity `X` which is itself a known neighbor of the Head entity?

**Where to Check:** The `hasNeighbor` lists of the Tail entity and the Head entity.

**Accept if:** The Tail has an edge `hasNeighbor -> X`, and the Head also has an edge `hasNeighbor -> X`, where `X` is not the Head or Tail. (Note: This is simplified for evaluation; a more robust check would be against the set of all known neighbors of the Head).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`San Marino`): `- hasNeighbor -> \`\_\_Italy\`` — The head entity `Vatican City` also has a known correct neighbor `Italy`. The pattern fires because `San Marino` is a neighbor of `Italy`, which is a neighbor of `Vatican City`. Correct answer contrast: The correct answer `Italy` does not have a neighbor that is also a neighbor of `Vatican City` (as `Vatican City` only has one neighbor).

**Rationale:** This pattern is crucial for distinguishing direct neighbors from countries in the immediate vicinity. For `(A, hasNeighbor, B)`, this pattern disqualifies a candidate `C` where the path is `A --hasNeighbor--> B --hasNeighbor--> C`. This is a very common failure mode for embedding-based models.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Land Border Adjacency

**Signal:** [Positive] — This pattern represents the ground-truth definition of the `hasNeighbor` relation.

**Confidence:** [High] — This is the core principle of the relation, though it requires external knowledge (like a world map) to verify.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** According to general geographic knowledge, do the Head and Tail entities share a physical land border?

**Where to Apply:** The names of the Head and Tail entities, evaluated against external geographical information (e.g., a mental or digital map).

**Accept if:** The two geopolitical entities are known to be physically adjacent and share a land border.

**Concrete Example:**
- For `[Positive]`: Principle: "The `hasNeighbor` relation connects two countries that share a physical land border." — Correct answer type: "For the query `(Cambodia, hasNeighbor, ?)`, `Laos` is a correct answer because a world map shows they share a border." — Hard Negative contrast: "`China` is a hard negative because, while in the same region, it does not share a direct border with Cambodia; Vietnam and Laos lie in between."

**Rationale:** This pattern provides the ultimate ground truth for the relation. It is especially useful when the knowledge graph is incomplete or when structural signals are ambiguous. It captures the real-world semantics that the graph is trying to model.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a symmetric edge is the strongest confirmation.        |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply to filter out common "neighbor of a neighbor" hard negatives.        |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to eliminate candidates of a fundamentally incorrect type.      |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a strong filter; candidates must be on the same continent.          |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Use to confirm the candidate is of the correct geopolitical entity type.     |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a final check or when KG signals are sparse/conflicting.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-precision signal based on the graph's own structure. Its presence is the most reliable evidence for the relation.
- **Pattern 3.3** is ranked second because it is a high-precision negative pattern that specifically addresses the most challenging type of hard negatives (2-hop neighbors), providing excellent discrimination.
- **Pattern 2.2** is ranked third as it's a highly effective negative filter for eliminating obviously incorrect candidates based on their fundamental type, cleaning up the candidate pool early.
- **Pattern 3.2** is ranked fourth. It's a necessary but not sufficient condition, making it a good medium-confidence filter but less precise than the patterns above it.
- **Pattern 2.1** is ranked fifth as the positive counterpart to 2.2. It confirms the candidate is of the right type but is less discriminative than the negative patterns or the symmetric edge check.
- **Pattern 4.1** is ranked last because, while it represents the ground truth, it relies on external knowledge. It is best used as a fallback or final confirmation when observable KG signals are insufficient.