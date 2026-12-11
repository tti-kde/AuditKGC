# Relation Analysis: `_member_of_domain_region_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a term or concept that is specific to the region, country, or culture represented by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Regional Adjective in Head's Definition

**Signal:** [Positive] — The Head's definition explicitly contains a demonym or regional adjective that points to the Tail entity.

**Confidence:** [High] — This is a direct, explicit link between the term's usage and a specific region.

**Verification Type:** [Semantic] — It requires mapping an adjective like "British" to a country entity like the "United Kingdom".

**Verification Query:** Does the Head's definition contain a demonym or regional adjective (e.g., "British", "American", "Russian") that corresponds to the Tail entity?

**Where to Look:** The definition text of the Head entity.

**Accept if:** The Head's definition contains a regional adjective that semantically matches the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__banger_NN_1`): "(**British** informal) pork sausage" — Hard Negative contrast: The adjective "British" does not match the hard negative `__ireland_NN_2`.

**Rationale:** Definitions in this knowledge graph often include usage labels (e.g., "British", "American") to specify the context for a term. This is a highly reliable indicator of the term's regional domain.

### Pattern 2.2: Temporal Context Match

**Signal:** [Positive] — A historical or political context in the Head's definition aligns specifically with the era described in the Tail's definition.

**Confidence:** [High] — This signal is very precise, allowing discrimination between different historical versions of the same geographical area (e.g., USSR vs. modern Russia).

**Verification Type:** [Semantic] — It requires interpreting and comparing historical periods described in the text of two definitions.

**Verification Query:** Does a temporal or political context mentioned in the Head's definition (e.g., "communism", "empire") specifically match the historical period described in the Tail's definition?

**Where to Look:** The definition texts of both the Head and the Tail entities.

**Accept if:** The context mentioned in the Head's definition (e.g., a political system, a historical era) is a defining characteristic of the Tail entity's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__tovarisch_NN_1`): "a comrade (especially in Russian **communism**)" — Hard Negative contrast: The "communism" context specifically matches `__ussr_NN_1` ("a former communist country") and mismatches the modern `__russian_federation_NN_1` ("since 1991 an independent state") and the earlier `__russia_NN_3` ("a former empire... 14th century").

**Rationale:** Some terms are tied to specific historical or political eras of a region. Matching this context allows for fine-grained selection between otherwise similar regional candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a `_member_of_domain_region` Hub

**Signal:** [Positive] — The Tail entity acts as a hub for regional terms, indicating it is a canonical region entity in the graph's ontology.

**Confidence:** [High] — This is a strong structural indicator that the candidate is the correct *type* of entity to be a domain region, as opposed to a sub-part, super-region, or unrelated concept.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific edge type, which is a binary condition.

**Verification Query:** Does the Tail have at least one outgoing `_member_of_domain_region` edge?

**Where to Check:** The neighbor list of the Tail candidate.

**Accept if:** The Tail entity has one or more outgoing edges of the type `_member_of_domain_region`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__united_kingdom_of_great_britain_and_northern_ireland_NN_1`): `- _member_of_domain_region -> \`\_\_carry-over_NN_2\`` — Hard Negative contrast: The dictionary entry for the hard negative `__great_britain_NN_2` shows no outgoing `_member_of_domain_region` edges, indicating it is not a canonical domain region in this graph.

**Rationale:** For this relation, the Tail must be a "domain region." In this KG, such entities are structurally defined by having many outgoing `_member_of_domain_region` edges to the terms they encompass. Candidates lacking this feature are typically parts of a region (e.g., a city, an island) or larger continents, which are not the intended target for this relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Terminology Origin

**Signal:** [Positive] — The Head term is known from general knowledge to originate from or be primarily associated with the culture or history of the Tail region, even if not explicitly stated in its definition.

**Confidence:** [Medium] — This pattern is crucial for cases where KG definitions are sparse, but it relies on external knowledge that may be less consistent or harder to verify automatically than KG-internal signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head term a concept, object, or expression known to originate from or be primarily associated with the Tail's region?

**Where to Apply:** The Head entity's name and definition, especially when explicit textual signals (like "British") are absent.

**Accept if:** The Head term is a known regionalism, historical artifact, or culturally-specific concept tied to the Tail region according to external domain knowledge.

**Concrete Example:**
- For `[Positive]`: Principle: "Specialized or archaic technical terms often have a specific, unstated regional origin." — Correct answer type: The term `__slip_coach_NN_1` refers to a railway practice almost exclusively associated with the history of railways in the United Kingdom. — Hard Negative contrast: This practice and its corresponding term were not used in other major English-speaking countries like `__canada_NN_1` or `__usa_NN_1`.

**Rationale:** Some entity definitions are minimal and omit common-sense regional context. This pattern uses general world knowledge to fill in these gaps, providing a necessary fallback to solve queries where direct textual or structural evidence is missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Positive | High       | Semantic          | When the Head's definition contains temporal or political context clues.   |
| 2    | 2.1        | Positive | High       | Semantic          | When the Head's definition contains a regional adjective or demonym.       |
| 3    | 3.1        | Positive | High       | Deterministic     | On all candidates, to filter out entities that are not canonical regions.  |
| 4    | 4.1        | Positive | Medium     | Semantic          | As a fallback when explicit textual and structural signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because its temporal signal is the most precise, capable of distinguishing between historical entities like the USSR and modern Russia, a task other patterns cannot handle as effectively.
- **Pattern 2.1** is ranked second. It is also highly precise, directly linking a term to a region via an adjective. It is slightly less specific than the temporal pattern but more common.
- **Pattern 3.1** is ranked third. It is a powerful and reliable structural filter that validates whether a candidate is the correct *type* of entity (a canonical region). While it has high precision for filtering, it is less precise for *selection* between multiple valid regions than the textual patterns above it.
- **Pattern 4.1** is ranked last as it relies on external knowledge. It is essential for coverage on cases with sparse definitions but is inherently less reliable and consistent than patterns based on explicit data within the knowledge graph.