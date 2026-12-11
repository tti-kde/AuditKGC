# Relation Analysis: `isLocatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a geographical location that contains the Tail entity. This is the inverse of `isLocatedIn`, so `(Head, isLocatedIn_inv, Tail)` is equivalent to `(Tail, isLocatedIn, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Mentions Head

**Signal:** [Positive] — A direct textual statement of the relationship is very strong evidence.

**Confidence:** [High] — This pattern is essentially a natural language expression of the relation, making it highly precise when found.

**Verification Type:** [Semantic] — This requires matching the Head entity's name within the Tail's definition, which can involve variations (e.g., "Cass County" vs. "Cass County, Missouri").

**Verification Query:** Does the Tail's definition text contain a phrase that matches the Head entity's name?

**Where to Look:** The Tail entity's description field.

**Accept if:** The Tail's description includes the name of the Head entity, often in a phrase like "located in [Head]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Harrisonville, Missouri`): "Harrisonville, Missouri is a charming small town located in Cass County, known for its historic downtown area, community events, and friendly atmosphere." — Hard Negative contrast: The definition for `Independence, Missouri` ("...hometown of former President Harry S. Truman...") does not mention `Cass County, Missouri`.

**Rationale:** An entity's definition frequently specifies its location, especially for smaller entities like towns, buildings, or organizations. Finding the Head's name in the Tail's definition is a direct confirmation of the containment relationship.

### Pattern 2.2: Geographic Name Suffix Consistency

**Signal:** [Positive] — This suggests that the Head and Tail belong to the same larger administrative region (e.g., a state or province), which is a precondition for a containment relationship.

**Confidence:** [Low] — This pattern has broad coverage but low precision, as many entities in the same state are not located within each other. It is best used as a weak confirmation or for filtering out clearly unrelated candidates.

**Verification Type:** [Deterministic] — This is a simple string matching check for a common suffix like ", StateName".

**Verification Query:** If the Head's name contains a comma followed by a state or province (e.g., ", Ohio"), does the Tail's name also end with the exact same suffix?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** Both the Head and Tail names share the same suffix, such as ", South Australia" or ", Missouri".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Clare, South Australia`): The name ends in ", South Australia", matching the Head `Gawler, South Australia`. — Hard Negative contrast: The name `Adelaide 36ers` does not share this suffix.

**Rationale:** Geographic entities within the same state or province often use a common naming convention that includes the state name as a suffix for disambiguation. While not a guarantee of a direct hierarchical link, its absence is a sign that the entities might not be closely related geographically.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Located In Candidate (Negative)

**Signal:** [Negative] — This pattern indicates the hierarchical relationship is inverted from what `isLocatedIn_inv` requires.

**Confidence:** [High] — The existence of an `(Head, isLocatedIn, Tail)` edge is a direct contradiction to the `(Tail, isLocatedIn, Head)` relationship that `isLocatedIn_inv` represents.

**Verification Type:** [Deterministic] — This involves checking for the existence of a specific edge type between the Head and the candidate Tail.

**Verification Query:** Does an `isLocatedIn` edge exist from the Head to the candidate Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The graph contains the triple `(Head, isLocatedIn, Candidate_Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Stark County, Ohio`): The dictionary for `Canton, Ohio` shows the edge: `- isLocatedIn -> Stark County, Ohio` — Correct answer contrast: For the correct answer `Northeast Ohio`, no such edge `(Canton, Ohio, isLocatedIn, Northeast Ohio)` exists in the graph data.

**Rationale:** The `isLocatedIn_inv` relation implies the Head is the container and the Tail is the contained. If the graph explicitly states that the Head is located *in* the candidate Tail, then the candidate is the container, not the contained, making it an incorrect answer.

### Pattern 3.2: Peer Location Negative Signal

**Signal:** [Negative] — This suggests the Head and Tail are at the same level in the geographic hierarchy (e.g., two cities in the same county) and thus one is not located inside the other.

**Confidence:** [Medium] — This is a strong heuristic for disambiguating "is in" from "is near". It can fail if the graph's location data is sparse or inconsistent, but it is effective when parent locations are well-defined.

**Verification Type:** [Semantic] — It requires comparing sets of neighbors and calculating an overlap percentage, which implies a threshold.

**Verification Query:** Do the Head and the candidate Tail share a high percentage (e.g., >80%) of their `isLocatedIn` neighbors?

**Where to Check:** The outgoing `isLocatedIn` edges for both the Head and the candidate Tail.

**Accept if:** The set of entities that the Head is located in is nearly identical to the set of entities the candidate Tail is located in.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Colchester, Connecticut`): For the query head `Groton, Connecticut`, both entities share the exact same five `isLocatedIn` parents: `Connecticut`, `New London County`, `New London County, Connecticut`, `Southeastern Connecticut`, and `United States`.
  - `Groton, Connecticut`: `- isLocatedIn -> Southeastern Connecticut`
  - `Colchester, Connecticut`: `- isLocatedIn -> Southeastern Connecticut` (and 4 others in common)
— Correct answer contrast: The correct answer `U.S. Route 1A` has a different set of `isLocatedIn` parents (e.g., `Stonington, Connecticut`, `Maine`, `Pawtucket, Rhode Island`), with low to no overlap with `Groton, Connecticut`'s parents.

**Rationale:** Entities that are peers in a hierarchy, like two towns in the same county, will share the same set of parent locations. The `isLocatedIn_inv` relation requires a hierarchical step-down, not a lateral move to a peer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Hierarchy

**Signal:** [Positive] — This pattern leverages the common-sense understanding that geographic spaces are nested.

**Confidence:** [Medium] — This is a reliable principle of geography, but its application depends on correctly identifying the entity types from names or descriptions, which can be ambiguous. It is most useful when structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and naming conventions, is the candidate Tail a type of entity that is plausibly a sub-division of the Head entity's type?

**Where to Apply:** Entity names and descriptions, to infer their type (e.g., City, County, State, Building, Organization).

**Accept if:** The relationship follows a valid hierarchy, such as:
- Tail (City/Town) in Head (County/State)
- Tail (County) in Head (State)
- Tail (Building/Park/Airport) in Head (City/County)

**Concrete Example:**
- For `[Positive]`: Principle: "Cities are located within counties." — Correct answer type: For the query `(Cass County, Missouri, isLocatedIn_inv, ?)`, the candidate `Harrisonville, Missouri` is a city, which is a valid sub-entity for a county. — Hard Negative contrast: For the query `(Groton, Connecticut, isLocatedIn_inv, ?)`, the candidate `Stonington, Connecticut` is also a town. A town is not located inside a peer town, violating the hierarchical principle.

**Rationale:** The `isLocatedIn` relation fundamentally describes a containment hierarchy. This pattern formalizes that intuition, providing a way to score candidates based on whether their types are compatible with this hierarchy. It is particularly useful for rejecting peer entities (e.g., city-city) that structural patterns might miss if the graph is incomplete.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that invert the hierarchy.          |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a high-precision check for direct textual evidence.               |
| 3    | 3.2        | [Negative] | [Medium]   | [Semantic]        | Apply to prune peer locations that are not hierarchically related.         |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to reason about entity types when textual/structural signals are weak. |
| 5    | 2.2        | [Positive] | [Low]      | [Deterministic]   | Use as a final, low-weight signal to filter or boost candidates.           |

**Application order:** Apply patterns top-down. The high-confidence negative pattern (3.1) should be used first to eliminate clear contradictions. The high-confidence positive pattern (2.1) should be used to identify strong candidates. The other patterns then serve to refine the candidate list, with the structural peer check (3.2) and general hierarchy rule (4.1) being more influential than the weak suffix matching heuristic (2.2).

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a direct logical contradiction with the relation's meaning, making it the most precise filter.
- **Pattern 2.1** is ranked second because finding the Head's name in the Tail's definition is explicit, unambiguous evidence for the relation.
- **Pattern 3.2** is ranked third as it provides a strong structural heuristic for identifying and removing non-hierarchical "peer" entities, which are common hard negatives.
- **Pattern 4.1** is ranked fourth as it captures the essential semantic nature of the relation. It serves as a robust fallback when direct textual or structural evidence is missing, but it is ranked below them as it relies on interpretation of entity types.
- **Pattern 2.2** is ranked last because while it has good coverage, its signal is weak and can be noisy. It's a useful tie-breaker but not a primary decision-maker.