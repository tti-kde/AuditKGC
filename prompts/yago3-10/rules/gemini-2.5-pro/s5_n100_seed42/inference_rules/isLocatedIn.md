# Relation Analysis: `isLocatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity is geographically or spatially contained within the Tail entity, often as part of an administrative or geographical hierarchy.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name in Head Name

**Signal:** [Positive] — This pattern reflects a common naming convention where a specific location's name includes its containing region (e.g., "City, State").

**Confidence:** [High] — This is a very reliable and explicit naming convention for geographic entities.

**Verification Type:** [Deterministic] — This is a direct substring match and does not require semantic interpretation.

**Verification Query:** Does the Head entity's name contain the Tail entity's name as a substring, typically following a comma?

**Where to Look:** The full string of the Head and Tail entity names.

**Accept if:** The Tail's name is a substring of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`North Carolina`): The Head name "`Elizabethtown, North Carolina`" contains the Tail name "`North Carolina`". — Hard Negative contrast: The Head name "`Elizabethtown, North Carolina`" does not contain the Hard Negative name "`Raleigh, North Carolina`".

**Rationale:** This pattern captures the standard `[Place], [Container]` naming scheme. When the Head's name is formatted this way, the `[Container]` part is almost always a correct `isLocatedIn` tail.

### Pattern 2.2: Location Mentioned in Definition

**Signal:** [Positive] — Entity descriptions often explicitly state their location to provide context.

**Confidence:** [Medium] — Descriptions are generally reliable but can sometimes mention nearby locations or historical regions that are not the current container.

**Verification Type:** [Semantic] — It requires understanding phrases like "located in", "city in", "region of", not just a keyword match.

**Verification Query:** Does the Head entity's definition contain a phrase indicating location (e.g., "located in", "is a ... in") followed by a name that matches the Tail entity?

**Where to Look:** The description text of the Head entity.

**Accept if:** The Head's description contains a locative prepositional phrase that includes the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Montreal`): The Head `Golden Square Mile`'s description states it is a "neighborhood in downtown Montreal, Canada". — Hard Negative contrast: The description does not mention the Hard Negative "`Quebec City`".

**Rationale:** An entity's definition is a primary source of factual information. Explicitly stating that the Head is "in" the Tail is strong evidence for the relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Negative] — If the Tail is located in the Head, the Head cannot be located in the Tail, as this would imply a circular containment for distinct entities.

**Confidence:** [High] — This is a logically definitive exclusion. The `isLocatedIn` relation is asymmetric.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Head and the candidate Tail.

**Verification Query:** Does the Head entity have an `isLocatedIn_inv` edge pointing to the candidate Tail?

**Where to Check:** The Head entity's neighbor list for an `isLocatedIn_inv` edge.

**Accept if:** An edge `(Head, isLocatedIn_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hurricane, Utah`): For the query `(Washington County, Utah, isLocatedIn, ?)`, the sample data notes an existing `isLocatedIn_inv` relation from the Head to the candidate `Hurricane, Utah`. This means `Hurricane, Utah` is located in `Washington County, Utah`, so the reverse cannot be true. — Correct answer contrast: For the correct answer `Utah`, there is no `isLocatedIn_inv` edge from `Washington County, Utah` to `Utah`.

**Rationale:** This pattern prevents inferring a relationship in the wrong direction. It correctly identifies smaller entities contained within the Head as invalid candidates for being containers of the Head.

### Pattern 3.2: Chain of Locations

**Signal:** [Positive] — The `isLocatedIn` relation is transitive. If A is in B, and B is in C, then A is in C. This pattern finds the larger container `C` by chaining through a known smaller container `B`.

**Confidence:** [High] — This leverages the transitive nature of geographic containment, which is a very reliable property.

**Verification Type:** [Deterministic] — It involves matching a name from the Head entity with a specific neighbor of the candidate Tail.

**Verification Query:** Does the candidate Tail have an `isLocatedIn_inv` edge from an entity `X`, where `X`'s name is also present as a substring in the Head's name?

**Where to Check:** The candidate Tail's neighbor list and the Head's name.

**Accept if:** The candidate Tail has a neighbor `X` via `isLocatedIn_inv`, and the name of `X` is a substring of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): For the query `(Elizabethtown, North Carolina, isLocatedIn, ?)`, the Head's name contains "`North Carolina`". The candidate `United States` has an edge `isLocatedIn_inv -> North Carolina`. The shared entity `North Carolina` completes the transitive chain. — Hard Negative contrast: The candidate `Oceania` does not have an `isLocatedIn_inv` edge from `North Carolina`.

**Rationale:** This pattern formalizes transitive inference. It first identifies a direct container from the Head's name (like `North Carolina` from `Elizabethtown, North Carolina`) and then finds that container's own parent (`United States`) in the graph, correctly inferring the multi-hop location.

### Pattern 3.3: Sibling Location

**Signal:** [Negative] — If two distinct entities are located in the same third entity, they are siblings in the location hierarchy and one is not located inside the other.

**Confidence:** [Medium] — This is a strong logical heuristic, but its application depends on correctly identifying the shared parent, which may rely on other patterns or textual cues.

**Verification Type:** [Semantic] — It requires finding a shared parent location, which involves interpreting both graph structure and textual information.

**Verification Query:** Does the candidate Tail have an `isLocatedIn` edge to an entity `L`, where `L` is also a plausible container for the Head (e.g., mentioned in the Head's name or definition) and `L` is not the same as the candidate Tail?

**Where to Check:** The candidate Tail's `isLocatedIn` neighbors and the Head's name/description.

**Accept if:** The candidate Tail has an edge `isLocatedIn -> L`, and the Head's name or description also indicates it is located in `L`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Old Montreal`): For the query `(Golden Square Mile, isLocatedIn, ?)`, the candidate `Old Montreal` has an edge `isLocatedIn -> Montreal`. The Head `Golden Square Mile`'s description says it is in `Montreal`. Since both are in `Montreal` and are not the same, they are siblings, and one is not in the other. — Correct answer contrast: The correct answer `Montreal` is the shared parent itself; the condition `L is not the same as the candidate Tail` is not met, so the pattern does not fire.

**Rationale:** This pattern correctly prunes peer locations. For example, it prevents suggesting that one city is located inside another city just because they are in the same state.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Administrative Containment Hierarchy

**Signal:** [Positive] — Geographic locations are organized into standard administrative hierarchies (e.g., city within a county, county within a state, state within a country).

**Confidence:** [Medium] — This is a powerful concept, but it relies on correctly identifying the entity type from its name, which can be inconsistent or fail for non-administrative regions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common keywords in their names (e.g., "City", "County", "State", "Department", "Country"), does the Head entity represent a smaller type of administrative unit that is typically contained within the Tail's entity type?

**Where to Apply:** Entity names of the Head and Tail. Look for keywords indicating administrative level.

**Accept if:** The Head and Tail entity names contain keywords that fit a standard containment hierarchy (e.g., Head contains "County", Tail is a state; Head is a city, Tail contains "County").

**Concrete Example:**
- For `[Positive]`: Principle: "Counties are administrative divisions of states." — Correct answer type: In `(Washington County, Utah, isLocatedIn, Utah)`, the Head contains "County" and the Tail is a state, which matches the administrative hierarchy. — Hard Negative contrast: In `(Washington County, Utah, isLocatedIn, Mojave Desert)`, a "County" is an administrative unit, while a "Desert" is a natural feature. This is not a standard administrative containment, but a geographical overlap, making it a less likely fit for the primary meaning of `isLocatedIn`.

**Rationale:** This pattern helps resolve ambiguity when multiple larger regions overlap with the Head. The `isLocatedIn` relation often prioritizes the administrative hierarchy over simple geographic overlap. This pattern helps select the correct administrative container (`Utah`) over an overlapping geographical feature (`Mojave Desert`).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to definitively prune candidates that are located *in* the Head.                       |
| 2    | 2.1        | Positive | High       | Deterministic     | When the Head's name follows the `[Place], [Container]` format.                                           |
| 3    | 3.2        | Positive | High       | Deterministic     | To find larger, transitive containers by chaining from a location identified in the Head's name.          |
| 4    | 2.2        | Positive | Medium     | Semantic          | When the Head's description is available and might contain explicit location information.                 |
| 5    | 3.3        | Negative | Medium     | Semantic          | To prune sibling/peer locations that share a common parent with the Head.                                 |
| 6    | 4.1        | Positive | Medium     | Semantic          | As a fallback to resolve ambiguity between administrative containers and overlapping geographic features. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is a logical contradiction and provides the most precise negative signal. It should always be checked first to eliminate invalid candidates.
- **Rank 2 (Pattern 2.1):** A deterministic substring match based on a standard naming convention is extremely reliable and precise.
- **Rank 3 (Pattern 3.2):** This pattern builds on the logic of Pattern 2.1 by using the graph to correctly infer transitive relationships. It is highly precise because it combines a strong textual signal with a graph path.
- **Rank 4 (Pattern 2.2):** Relying on natural language descriptions is slightly less precise than deterministic name matching but is still a very strong signal when available.
- **Rank 5 (Pattern 3.3):** This negative pattern is very useful for pruning near-misses but is ranked lower because its application often depends on identifying a shared parent, which may require another pattern to fire first.
- **Rank 6 (Pattern 4.1):** This general knowledge pattern is crucial for resolving ambiguity but is ranked last because it relies on heuristic keyword matching of entity types, which is less precise than direct textual or structural evidence. It's a powerful tie-breaker when other signals are conflicting or absent.