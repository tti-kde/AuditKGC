# Relation Analysis: `hasNeighbor`

## 1. Basic Properties

**Core Meaning:** The Head entity, a country or geographical territory, shares a physical land border with the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Geographical Candidate

**Signal:** [Negative] — This signal disqualifies candidates that are not geographical entities and therefore cannot have a geographical neighbor.

**Confidence:** [High] — The `hasNeighbor` relation is strictly geographical; any non-geographical entity is an invalid candidate by definition.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine if it represents a physical location.

**Verification Query:** Is the Tail entity a non-geographical concept such as a language, gender, or URL?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name is a URL, or its description defines it as a concept (e.g., "gender identity", "language", "website") rather than a physical place (e.g., "country", "state", "region").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`male`): "Male is a biological sex characterized by the presence of male reproductive organs..." — Correct answer contrast: The description for the correct answer `Italy` states it "is a European country", which is a valid geographical entity.

**Rationale:** This pattern acts as a fundamental type-checking filter. The `hasNeighbor` relation can only exist between two geographical locations. This pattern reliably prunes a wide range of nonsensical candidates that an embedding model might propose based on spurious textual similarities.

### Pattern 2.2: Explicit Containment Text

**Signal:** [Positive] — The entity description explicitly states the neighboring relationship.

**Confidence:** [High] — This pattern identifies direct, unambiguous statements of geographical encirclement, which is the strongest form of the `hasNeighbor` relation.

**Verification Type:** [Deterministic] — It checks for the literal presence of specific keywords and the Tail entity's name.

**Verification Query:** Does the Head's description state that it is "enclaved within" or "surrounded by" the Tail entity?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains the phrase "enclaved within [Tail Name]" or "surrounded by [Tail Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Italy`): The description for the head entity `Vatican City` is: "Vatican City is an independent city-state enclaved within Rome, Italy..." — Hard Negative contrast: The description for `Vatican City` does not mention the hard negative `San Marino`, so the condition does not fire.

**Rationale:** This pattern captures cases where the definition of one entity is given in terms of another, specifically for enclaves or microstates. While its coverage is low, its precision is extremely high, making it a definitive signal when present.

### Pattern 2.3: Shared Geographical Region

**Signal:** [Positive] — Neighboring countries are almost always located on the same continent or in the same major geographical region.

**Confidence:** [Medium] — This is a strong heuristic for identifying plausible candidates, but it lacks the precision to distinguish between actual neighbors and other nearby countries within the same region.

**Verification Type:** [Semantic] — It requires identifying and matching continent or region names from the description text.

**Verification Query:** Do the Head and Tail entities' descriptions mention the same continent or major geographical region?

**Where to Look:** The description text of both the Head and Tail entities.

**Accept if:** A continent name (e.g., "Europe", "Asia", "Africa") or a major regional name (e.g., "Southeast Asia", "Central America", "East Africa") appears in the descriptions of both the Head and the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Laos`): The head `Cambodia` is described as a "Southeast Asian country". The tail `Laos` is described as a "landlocked country in Southeast Asia". — Hard Negative contrast: The hard negative `Guinea-Bissau` is described as a "West African country", which is a different region.

**Rationale:** This pattern uses coarse-grained location information as a filter. It's effective at ruling out candidates from different continents but is not sufficient on its own to confirm a direct neighbor relationship among countries in the same region.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric `hasNeighbor` Edge

**Signal:** [Positive] — The `hasNeighbor` relation is inherently symmetric; if A neighbors B, then B must neighbor A.

**Confidence:** [High] — The presence of the inverse edge is the strongest possible structural confirmation, assuming the knowledge graph is reasonably consistent.

**Verification Type:** [Deterministic] — This is a direct lookup for a specific edge in the graph.

**Verification Query:** Does the Tail entity have a `hasNeighbor` edge pointing back to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the edge `hasNeighbor -> [Head Name]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Laos`): For the query (`Cambodia`, `hasNeighbor`, ?), the `Laos` entity dictionary entry contains the edge: `- hasNeighbor -> Cambodia` — Hard Negative contrast: For the same query, the hard negative `China`'s dictionary entry does not contain the edge `- hasNeighbor -> Cambodia`.

**Rationale:** This pattern leverages the fundamental symmetric property of the relation. Its presence is a near-certain indicator of a correct answer. Its absence in a hard negative is a strong sign that the candidate is incorrect.

### Pattern 3.2: Shared Bilateral Conflict or Event

**Signal:** [Positive] — Countries that have fought a war named after both of them are almost certainly neighbors.

**Confidence:** [High] — A historical event named in the format "[Country A]–[Country B] War" is an extremely strong signal of direct geographical interaction and, usually, a shared border.

**Verification Type:** [Semantic] — It requires recognizing that a shared neighbor is a historical event and that its name implies the involvement of both the Head and Tail.

**Verification Query:** Do the Head and Tail share a common neighbor that is a historical war or event whose name includes both of their names (or demonyms)?

**Where to Check:** The common neighbors between the Head and Tail.

**Accept if:** There is a common neighbor `X` (e.g., via `happenedIn_inv`) whose name is a bilateral event, such as "[Head Name]–[Tail Name] War".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Vietnam`): For the query (`Cambodia`, `hasNeighbor`, ?), both `Cambodia` and `Vietnam` have the neighbor `- happenedIn_inv -> Cambodian–Vietnamese War`. — Hard Negative contrast: The hard negative `Malaysia` does not share the `Cambodian–Vietnamese War` neighbor with `Cambodia`.

**Rationale:** This pattern identifies highly specific, high-information shared connections. While not applicable to all pairs, when it fires, it provides very strong evidence of a direct, historically significant relationship between two countries, which strongly correlates with being neighbors.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Real-World Geographical Adjacency

**Signal:** [Positive] — This pattern directly applies the core definition of the relation, which is based on real-world geography.

**Confidence:** [High] — This is the ground truth for the relation. It serves as the ultimate arbiter when graph-based signals are ambiguous, sparse, or contradictory.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographical knowledge, does the Head entity share a physical land border with the Tail entity?

**Where to Apply:** The names of the Head and Tail entities, evaluated against external geographical knowledge (e.g., a world map).

**Accept if:** The two entities are known to be physically adjacent countries or territories.

**Concrete Example:**
- For `[Positive]`: Principle: "The `hasNeighbor` relation corresponds to sharing a land border on a map." — Correct answer type: For the query (`Guatemala`, `hasNeighbor`, ?), `Honduras` is a correct answer because it is geographically adjacent to Guatemala. — Hard Negative contrast: `Nicaragua` is a hard negative because, while it is in the same region, it does not share a direct border with Guatemala; they are separated by Honduras and El Salvador.

**Rationale:** This pattern is essential for resolving cases where purely structural signals, like neighborhood overlap, are misleading. In Sample 5, `Nicaragua` has a high Jaccard similarity with `Guatemala` but is not a neighbor. General knowledge of geography correctly identifies this, providing a crucial corrective signal that cannot be derived from the provided graph structure alone.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out invalid candidate types (non-geographical). |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Primary check; the presence of a symmetric edge is the strongest KG signal.  |
| 3    | 2.2        | [Positive] | [High]     | [Deterministic]   | High-precision check for enclaves based on description text.               |
| 4    | 3.2        | [Positive] | [High]     | [Semantic]        | High-precision check for a shared bilateral event like a war.              |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | The ground-truth check; use to verify or resolve ambiguity from KG signals. |
| 6    | 2.3        | [Positive] | [Medium]   | [Semantic]        | A general heuristic; use for scoring if higher-ranked patterns don't fire. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** This is a fundamental negative filter that removes categorically incorrect candidates. Applying it first is most efficient.
- **Rank 2 (Pattern 3.1):** The symmetric edge is the most reliable and direct structural evidence for this relation within the KG.
- **Rank 3 & 4 (Patterns 2.2, 3.2):** These are very high-precision, though low-recall, patterns. When they fire, they are almost certainly correct. They are ranked just below the symmetric edge due to their lower coverage.
- **Rank 5 (Pattern 4.1):** This general knowledge pattern represents the ground truth. It is ranked below the most reliable internal KG signals but serves as the essential fallback and final arbiter, especially for cases where the graph structure is misleading.
- **Rank 6 (Pattern 2.3):** This pattern is a useful heuristic for identifying plausible candidates but has the lowest precision among the set, as many non-neighboring countries can exist in the same region. It is best used for confirmation or as a weak signal when no other evidence is available.