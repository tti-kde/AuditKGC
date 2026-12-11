# Relation Analysis: `owns`

## 1. Basic Properties

**Core Meaning:** The Head entity has legal, financial, administrative, or primary stakeholder control over the Tail entity. This can represent corporate ownership (parent company/subsidiary), municipal/governmental ownership of infrastructure or organizations, or historical ownership of property by a monarch.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Name Component

**Signal:** [Positive] — This pattern is positive because a shared name often indicates a subsidiary, a branded sports team, or a regional branch, all of which are forms of ownership.

**Confidence:** [High] — When a non-generic name component is shared, it is a very strong indicator of a direct relationship, often ownership.

**Verification Type:** [Deterministic] — This is a direct string comparison on entity names.

**Verification Query:** Does the Tail's name contain a significant, non-generic part of the Head's name, often as a prefix?

**Where to Look:** Head and Tail entity names.

**Accept if:** The Tail's name starts with or contains an identifying component of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Red Bull Brasil` for query `(Red Bull GmbH, owns, ?)`): The name "Red Bull" is shared between the Head `Red Bull GmbH` and the Tail `Red Bull Brasil`. — Hard Negative contrast: `Sportverein Austria Salzburg` does not share a name component with `Red Bull GmbH`.

**Rationale:** This pattern effectively identifies branded entities. Companies often name their subsidiaries or sponsored teams using their own brand name, making this a reliable, high-precision signal for corporate ownership.

### Pattern 2.2: Owning a Person

**Signal:** [Negative] — This pattern is negative because the `owns` relation in this knowledge graph represents control over assets or organizations, not people.

**Confidence:** [High] — The dataset consistently uses other relations (like `isAffiliatedTo`, `playsFor`) for relationships involving people as employees or affiliates, making `owns` for a person a reliable exclusion criterion.

**Verification Type:** [Semantic] — Identifying an entity as a "person" requires interpreting its name, description (e.g., for pronouns like "he/she" or titles like "filmmaker"), or graph neighbors (e.g., `hasGender`).

**Verification Query:** Based on its name, description, or neighbors, is the Tail entity a person?

**Where to Look:** Tail entity name, description, and neighbors.

**Accept if:** The Tail entity is identified as a human individual.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Luc Besson` for query `(Paris, owns, ?)`): The description "Luc Besson is a French filmmaker, screenwriter, and producer..." clearly identifies the entity as a person. — Correct answer contrast: The correct answer `Parc des Princes` is a stadium, not a person.

**Rationale:** This pattern serves as a strong semantic filter. The `owns` relation is reserved for property, infrastructure, and organizations. Relationships between organizations and people are captured by other, more specific relations.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Ownership Relation Exists

**Signal:** [Negative] — This pattern is negative because if the graph states that the Tail owns the Head, the reverse cannot also be true, as ownership is an asymmetric relationship.

**Confidence:** [High] — The presence of an explicit `owns_inv` edge is a definitive contradiction to the queried `owns` relation.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Tail and the Head.

**Verification Query:** Does the Tail have an `owns_inv` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The edge `(Tail, owns_inv, Head)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ford Motor Company` for query `(Mazda, owns, ?)`): The `Mazda` entity dictionary shows `- owns_inv -> \`Ford Motor Company\``. This means Ford owns Mazda, so Mazda cannot own Ford. — Correct answer contrast: The correct answer `Sanfrecce Hiroshima` does not have an `owns` relationship with `Mazda` in either direction shown in the data, so this rule does not fire.

**Rationale:** This pattern leverages the explicit asymmetry of the ownership relation. It is one of the most precise negative signals available, as it directly refutes the proposed relationship using existing graph information.

### Pattern 3.2: Tail is Located in Head

**Signal:** [Positive] — This pattern is positive because municipalities, cities, and regions frequently own major infrastructure or venues located within their administrative boundaries.

**Confidence:** [Medium] — This is a strong indicator for municipal ownership, but it can occasionally fire on hard negatives where an entity is simply located in a city without being owned by it (e.g., an international organization's office).

**Verification Type:** [Deterministic] — This is a direct check for an `isLocatedIn` edge between the Tail and the Head.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The edge `(Tail, isLocatedIn, Head)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Parc des Princes` for query `(Paris, owns, ?)`): The `Parc des Princes` entity dictionary shows `- isLocatedIn -> \`Paris\``. — Hard Negative contrast: For the same query, the hard negative `Luc Besson` has a `wasBornIn -> \`Paris\`` edge, which is a different, less relevant relationship.

**Rationale:** This pattern captures the common real-world scenario of a government entity owning key assets within its jurisdiction. It's particularly effective for identifying ownership of airports, stadiums, and other public infrastructure.

### Pattern 3.3: Ownership Chain (2-hop `owns`)

**Signal:** [Positive] — This pattern is positive because it identifies ownership of a subsidiary's subsidiary, which is a valid, albeit indirect, form of ownership.

**Confidence:** [High] — This structural path is very specific and almost always implies a valid ownership hierarchy.

**Verification Type:** [Deterministic] — This pattern check involves finding a specific 2-hop path in the graph.

**Verification Query:** Is there an intermediate entity X such that the Head has an `owns` edge to X, and X has an `owns` edge to the Tail?

**Where to Check:** The 1-hop `owns` neighbors of the Head, and their subsequent 1-hop `owns` neighbors.

**Accept if:** A path `Head --owns--> X --owns--> Tail` can be found in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eidos Interactive` for query `(Square Enix, owns, ?)`): The sample data shows `Square Enix Europe` is also a correct answer, implying an edge `(Square Enix, owns, Square Enix Europe)`. The dictionary for `Square Enix Europe` shows `- owns -> \`Eidos Interactive\``. This completes the 2-hop ownership chain. — Hard Negative contrast: `Warner Music Group` is not owned by any known subsidiary of `Square Enix`.

**Rationale:** This pattern models transitive ownership through corporate hierarchies. It is a powerful, high-precision rule for navigating complex ownership structures in business domains.

### Pattern 3.4: Head and Tail are Co-located

**Signal:** [Positive] — This pattern is positive because a company owning a local asset (like a sports team) is a common scenario, and shared geography is evidence of this local connection.

**Confidence:** [Medium] — Co-location is a good indicator of a potential relationship, but it's not sufficient on its own, as many unrelated entities can exist in the same city. Its confidence is lower than Pattern 3.2.

**Verification Type:** [Semantic] — This check is semantic as it requires finding a common `isLocatedIn` neighbor, which may involve resolving location names (e.g., `Atlanta` vs. `Atlanta, Georgia`).

**Verification Query:** Do the Head and Tail share a common neighbor via the `isLocatedIn` relation?

**Where to Check:** The `isLocatedIn` neighbors of both the Head and the Tail.

**Accept if:** There exists a location entity `L` such that `(Head, isLocatedIn, L)` and `(Tail, isLocatedIn, L)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sanfrecce Hiroshima` for query `(Mazda, owns, ?)`): `Mazda` has an edge `- isLocatedIn -> \`Hiroshima\``. `Sanfrecce Hiroshima` is a football club based in Hiroshima, implying a shared location. — Hard Negative contrast: `Chuo University` is located in `Hachiōji, Tokyo`, so it does not share a location with `Mazda`.

**Rationale:** This pattern generalizes the location signal to cases where the owner is not a geographical entity itself but is strongly associated with a location. It's useful for corporate ownership of local teams or businesses.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Ownership Type-Pairing

**Signal:** [Positive] — This pattern is positive because it favors relationships that are semantically plausible in the real world (e.g., companies owning other companies, cities owning airports).

**Confidence:** [Medium] — This is a good general heuristic for plausibility, but it's not precise because many entities of the "correct" type are still incorrect candidates for other reasons.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an agent-like entity (e.g., organization, government) and is the Tail an asset-like entity (e.g., property, infrastructure, subsidiary), and is the specific pairing common?

**Where to Apply:** Entity names and descriptions to infer their high-level ontological types.

**Accept if:** The Head's type can plausibly own the Tail's type (e.g., Company -> Sports Team, City -> Airport, Monarch -> Castle).

**Concrete Example:**
- For `[Positive]`: Principle: "Agent-like entities own asset-like entities in plausible pairings." — Correct answer type: In `(Mazda, owns, Sanfrecce Hiroshima)`, `Mazda` is a company (agent) and `Sanfrecce Hiroshima` is a sports team (asset/organization). This is a common and plausible ownership pattern. — Hard Negative contrast: In `(Casimir IV Jagiellon, owns, Alexander Jagiellon)`, both are people (agents). This is not a property ownership relation but a familial one, which is modeled differently in the KG.

**Rationale:** This pattern provides a high-level semantic check on the relationship. It helps filter out nonsensical pairings that might not be caught by more literal textual or structural rules, acting as a crucial fallback when other signals are sparse.

### Pattern 4.2: Administrative Hierarchy is Not Ownership

**Signal:** [Negative] — This pattern is negative because the hierarchical relationship between a country and its constituent cities is one of governance and location, not asset ownership as modeled by the `owns` relation.

**Confidence:** [Medium] — This is a reliable rule for distinguishing geographical part-whole relationships from ownership, but it applies only to a specific subset of entities (geographical/administrative).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a large administrative region (like a country or state) and is the Tail a smaller, constituent administrative unit within it (like a city)?

**Where to Apply:** When both Head and Tail are identified as geographical or administrative entities from their names or descriptions.

**Accept if:** The Tail is a sub-region or city that is part of the Head's administrative territory.

**Concrete Example:**
- For `[Negative]`: Principle: "The `owns` relation does not model the relationship between a country and its internal cities." — Hard Negative type: For the query `(Finland, owns, ?)`, the candidate `Turku` is a city within Finland. This relationship is administrative/geographical, not ownership. — Correct answer contrast: The correct answer `European Space Agency` is an external intergovernmental organization in which Finland is a stakeholder, which is a valid form of "ownership" in this context.

**Rationale:** This pattern prevents the system from misinterpreting the `isLocatedIn` relation as `owns`. It correctly separates the concept of owning an asset from the concept of governing a territory, which is a crucial distinction for queries involving geographical entities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; an existing inverse relation is a definitive exclusion. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply; excludes candidates that are people.                         |
| 3    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply when Head/Tail are geo/admin entities to prevent hierarchy confusion.  |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence indirect ownership via corporate chains.     |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence ownership via shared branding.               |
| 6    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply when Head is a location; strong signal for municipal ownership.        |
| 7    | 3.4        | [Positive] | [Medium]   | [Semantic]        | Apply when Head is an org; good signal for owning a local asset.           |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general fallback to check for plausible semantic type-pairing.  |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.2, 4.2) should be used first to prune the candidate set effectively. Following that, the high-confidence positive patterns (3.3, 2.1) can identify very likely candidates. The medium-confidence patterns (3.2, 3.4, 4.1) serve as broader, more general signals to score remaining candidates when the top-ranked patterns do not fire.

**Priority rationale:**

-   **Rank 1-3 (Negative Filters):** The highest priority is given to high-confidence negative patterns that can definitively disqualify candidates. `3.1 (Inverse Relation)` and `2.2 (Owning a Person)` are extremely reliable. `4.2 (Admin Hierarchy)` is also a strong exclusion rule for a specific, common failure case.
-   **Rank 4-5 (High-Precision Positive):** `3.3 (Ownership Chain)` and `2.1 (Shared Name)` are ranked next because they are based on highly specific and reliable evidence (2-hop paths, name prefixes). When they fire, they are very strong indicators of a correct answer.
-   **Rank 6-7 (Broader Positive Signals):** The location-based patterns `3.2 (Tail in Head)` and `3.4 (Co-located)` are ranked lower because, while useful, they have less precision. Co-location is a common property of many entities that are not in an ownership relationship.
-   **Rank 8 (General Fallback):** `4.1 (Plausible Types)` is ranked last. It is the most general pattern and serves as a semantic backstop to assess plausibility when more concrete textual or structural signals are absent.