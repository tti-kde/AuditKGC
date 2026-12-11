# Relation Analysis: `hasNeighbor`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country or sovereign territory) and the Tail entity (also a country or sovereign territory) share a common land border.

---

## 2. Textual Patterns

### Pattern 2.1: Incompatible Semantic Type

**Signal:** [Negative] — This pattern identifies candidates that are fundamentally the wrong type of entity to be a geographical neighbor, providing strong evidence against the relationship.

**Confidence:** [High] — If a candidate is not a geographical/political entity, it cannot have a neighbor in the geopolitical sense. This is a reliable disqualifier.

**Verification Type:** [Semantic] — This requires interpreting the definition to understand the entity's fundamental type (e.g., language, gender, concept vs. place).

**Verification Query:** Does the Tail's description identify it as a non-geographical entity type, such as a language, gender, website, or biological category?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The Tail's description defines it as something other than a country, city, state, or other political/geographical territory.

**Concrete Example:**
- Hard Negative (`male`): "Male is a biological sex characterized by the presence of male reproductive organs..." — Correct answer contrast: The correct answer for (`Vatican City`, `hasNeighbor`, ?), `Italy`, is described as "a European country", which is a valid geographical entity.

**Rationale:** The `hasNeighbor` relation is constrained to entities that can physically border each other. This pattern uses semantic typing from definitions to quickly and reliably eliminate candidates that violate this fundamental constraint.

### Pattern 2.2: Explicit Adjacency in Definition

**Signal:** [Positive] — A direct textual statement of adjacency in an entity's definition is extremely strong evidence for the relationship.

**Confidence:** [High] — This is equivalent to a direct assertion of the fact in a trusted source. It is very unlikely to be incorrect.

**Verification Type:** [Semantic] — It requires understanding phrases like "enclaved within" or "surrounded by" as indicators of a neighboring relationship.

**Verification Query:** Does the Head's or Tail's definition contain a phrase explicitly stating a bordering, surrounding, or enclave relationship with the other entity?

**Where to Look:** The full description of both the Head and Tail entities.

**Accept if:** The description contains phrases like "enclaved within [Other Entity]", "surrounded by [Other Entity]", or "borders [Other Entity]".

**Concrete Example:**
- Correct answer (`Italy`): The description for the head entity `Vatican City` states it is "an independent city-state enclaved within Rome, Italy...". — Hard Negative contrast: The description for `Vatican City` does not mention `San Marino`, a hard negative, in any similar context.

**Rationale:** Entity definitions sometimes encode their most salient relationships. For small or enclaved countries, their neighbor is a defining characteristic and is often mentioned explicitly, making this a highly precise signal when present.

### Pattern 2.3: Shared Geographic Region

**Signal:** [Positive] — This pattern enforces the common-sense rule that two countries must be in the same general part of the world to be neighbors.

**Confidence:** [Medium] — This is a necessary but not sufficient condition. Many countries can be on the same continent without sharing a border, so this pattern acts as a filter rather than a definitive proof.

**Verification Type:** [Semantic] — It requires extracting and matching region names like "Southeast Asia" or "Central Europe" from the text.

**Verification Query:** Do the Head's and Tail's descriptions mention the same continent (e.g., "Europe", "Asia", "Africa") or major sub-region?

**Where to Look:** The entity descriptions.

**Accept if:** A continent or sub-region name (e.g., "Southeast Asian country", "country in Central Europe") is present in both the Head's and Tail's descriptions.

**Concrete Example:**
- Correct answer (`Laos`): The head `Cambodia` is described as a "Southeast Asian country". The candidate `Laos` is described as a "landlocked country in Southeast Asia". — Hard Negative contrast: The hard negative `Guinea-Bissau` is described as a "West African country", which is a different region.

**Rationale:** This pattern uses textual cues for geographic location as a proxy for proximity. It's a strong heuristic for filtering out geographically distant candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relationship

**Signal:** [Positive] — The `hasNeighbor` relation is inherently symmetric; if A neighbors B, then B must neighbor A. The presence of the reverse edge is definitive proof.

**Confidence:** [High] — In a consistent knowledge graph, this pattern is deterministic. Its absence is also a strong negative signal.

**Verification Type:** [Deterministic] — This is a direct lookup of a specific edge in the graph.

**Verification Query:** Does the Tail entity have a `hasNeighbor` edge pointing back to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `- hasNeighbor -> {Head}`.

**Concrete Example:**
- Correct answer (`Laos`): For the query (`Cambodia`, `hasNeighbor`, ?), the `Laos` entity dictionary entry contains `- hasNeighbor -> Cambodia`. — Hard Negative contrast: For the hard negative `China`, its (truncated) neighbor list does not contain `Cambodia`, and critically, `Cambodia`'s neighbor list does not contain `China`.

**Rationale:** This pattern leverages the fundamental, symmetric nature of the `hasNeighbor` relation. It is the most reliable structural signal for confirmation.

### Pattern 3.2: Shared `isLocatedIn` Parent

**Signal:** [Positive] — This pattern structurally enforces the rule that neighbors must be on the same landmass or continent.

**Confidence:** [Medium] — Like its textual counterpart (2.3), this is a necessary but not sufficient condition. It's a good filter but does not guarantee a direct border.

**Verification Type:** [Deterministic] — This involves looking up and comparing `isLocatedIn` edges for both entities.

**Verification Query:** Do the Head and Tail entities share at least one common neighbor via the `isLocatedIn` relation?

**Where to Check:** The `isLocatedIn` edges in the neighbor lists for both the Head and Tail entities.

**Accept if:** The set of entities `X` where `Head - isLocatedIn -> X` has a non-empty intersection with the set of entities `Y` where `Tail - isLocatedIn -> Y`.

**Concrete Example:**
- Correct answer (`Laos`): For the query (`Cambodia`, `hasNeighbor`, ?), `Cambodia` has the edge `- isLocatedIn -> Asia` and `Laos` has the edge `- isLocatedIn -> Asia`. They share the parent `Asia`. — Hard Negative contrast: The hard negative `Guinea-Bissau` has the edge `- isLocatedIn -> Africa`. It does not share a continent-level parent with `Cambodia`.

**Rationale:** This pattern formalizes the "same continent" rule by checking for a shared parent in the location hierarchy. It is a robust way to filter out geographically impossible candidates.

### Pattern 3.3: Shared Third-Party Neighbor

**Signal:** [Positive] — If a third country borders both the Head and the Tail, it implies they are geographically adjacent and increases the likelihood they border each other.

**Confidence:** [Medium] — This is a strong indicator of close proximity but not a guarantee of a direct border (e.g., France and Austria both border Switzerland and Italy, but not each other). However, it is more specific than simply being on the same continent.

**Verification Type:** [Deterministic] — This pattern can be verified by iterating through the neighbors of the Head and Tail.

**Verification Query:** Is there a third entity `C` that has `hasNeighbor` edges to both the Head and the Tail?

**Where to Check:** The `hasNeighbor` lists of all entities in the graph. A practical check is to see if any of the Head's neighbors are also neighbors of the Tail.

**Accept if:** There exists an entity `C` such that the graph contains both `(C, hasNeighbor, Head)` and `(C, hasNeighbor, Tail)`.

**Concrete Example:**
- Correct answer (`Slovakia`): For the query (`Poland`, `hasNeighbor`, ?), the entity `Ukraine` has both `- hasNeighbor -> Poland` and `- hasNeighbor -> Slovakia`. — Hard Negative contrast: For the hard negative `Slovenia`, no country in the dataset borders both `Poland` and `Slovenia`.

**Rationale:** This "triangular closure" pattern is a classic signal in graph analysis. It identifies candidates that are part of a tight local cluster, making them much more likely to be directly connected.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Principle of Geopolitical Adjacency

**Signal:** [Positive] — This pattern applies the real-world understanding of what constitutes a "neighbor" in a geopolitical context.

**Confidence:** [High] — The principle itself is universally true for this relation. Its application requires correctly identifying the entity types.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, are both the Head and the Tail entities types of political territories that can have defined land borders with other such territories?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of geography and political science.

**Accept if:** The Tail is understood to be a country, microstate, or other sovereign territory, and not an abstract concept, a biological category, a linguistic entity, or a large geographical feature like a continent.

**Concrete Example:**
- Principle: "The `hasNeighbor` relation connects sovereign or semi-sovereign territories with contiguous land borders." — Correct answer type: `El Salvador` is a sovereign country that can have land borders. — Hard Negative contrast: `North America` is a continent; countries are located *within* it but do not *border* it as a peer entity. `Spanish language` is an abstract cultural entity with no physical borders.

**Rationale:** This pattern captures the fundamental ontological constraints of the relation. It serves as a common-sense backstop to prevent category errors (e.g., a country bordering a language) that purely statistical models might make. It is especially useful for rejecting hard negatives that are semantically related but of the wrong type, like a continent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first. If the symmetric edge exists, the candidate is correct.    |
| 2    | 2.2        | Positive | High       | Semantic          | Apply when 3.1 fails. An explicit definition is the next best evidence.      |
| 3    | 2.1        | Negative | High       | Semantic          | Apply early as a high-precision filter to eliminate semantically invalid candidates. |
| 4    | 3.3        | Positive | Medium     | Deterministic     | Use to rank plausible candidates; sharing a neighbor is a strong proximity signal. |
| 5    | 3.2        | Positive | Medium     | Deterministic     | Use as a necessary condition/filter; candidates must be on the same continent. |
| 6    | 2.3        | Positive | Medium     | Semantic          | A textual fallback for 3.2 if structural `isLocatedIn` links are sparse.     |
| 7    | 4.1        | Positive | High       | Semantic          | Use to resolve ambiguity or reject candidates with category errors (e.g., continents). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-precision check for the relation's defining symmetric property.
- **Pattern 2.2** is ranked second as it represents explicit textual assertion of the fact, which is nearly as reliable as a structural link.
- **Pattern 2.1** is a high-precision negative filter. Placing it third allows for the quick elimination of obviously incorrect entity types.
- **Pattern 3.3** is ranked above general co-location because sharing a common neighbor is a more specific and stronger indicator of proximity than simply being on the same continent.
- **Patterns 3.2 and 2.3** are ranked next as they enforce a necessary (but not sufficient) condition of co-location, acting as essential filters. The structural pattern is prioritized slightly over the textual one.
- **Pattern 4.1** is ranked last because, while its principle is fundamental, it is the most abstract. It's best used as a final sanity check or when more concrete textual and structural signals are unavailable.