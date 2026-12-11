# Relation Analysis: `isLocatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is geographically located within the Head entity. This is the inverse of `isLocatedIn`, so if `(Tail, isLocatedIn, Head)` is a true fact, then `(Head, isLocatedIn_inv, Tail)` is the corresponding query. The Head is a container (e.g., city, county, region), and the Tail is a contained entity (e.g., a smaller locality, an organization, a building, a sports team).

---

## 2. Textual Patterns

### Pattern 2.1: Shared Geographic Suffix

**Signal:** [Positive] — This pattern suggests that the Head and Tail entities belong to the same larger administrative region (like a state or country), which is a necessary condition for most containment relationships.

**Confidence:** [Medium] — While it effectively filters candidates from other regions, it does not distinguish between correct answers and hard negatives that are also located in the same region (e.g., sibling cities).

**Verification Type:** [Deterministic] — This is a simple, objective string comparison.

**Verification Query:** Does the Head entity's name contain a comma, and if so, does the Tail entity's name end with the exact same string that follows the comma in the Head's name?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Head's name is of the form "A, B" and the Tail's name ends with ", B".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Harrisonville, Missouri`): "The Head `Cass County, Missouri` and the Tail `Harrisonville, Missouri` both share the suffix `, Missouri`." — Hard Negative contrast: For the same query, a hard negative like `Sprint Center` does not share this suffix, making it less likely.

**Rationale:** Geographic entities are frequently named with a `[Specific Place], [Larger Region]` convention. If a Tail entity is located within a Head entity, they will almost always share the same larger region qualifier if one is present.

### Pattern 2.2: Head Name as Prefix

**Signal:** [Positive] — This pattern identifies organizations, landmarks, or facilities that are named after the city or area they are located in.

**Confidence:** [High] — This naming convention is very common and reliable. An entity named "Kansas City [Something]" is very likely to be located in Kansas City.

**Verification Type:** [Deterministic] — This is a straightforward prefix string match.

**Verification Query:** Does the Tail entity's name start with the Head entity's full name, followed by a space?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Tail's name starts with the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kansas City Blades`): "The Tail `Kansas City Blades` starts with the name of the Head entity `Kansas City`." — Hard Negative contrast: For the query `(Kansas City, isLocatedIn_inv, ?)`, a hard negative like `Graceland University` (located in Independence, MO) does not start with "Kansas City". (Evidence from dictionary entry for `Kansas City`).

**Rationale:** It is a very common convention for teams, airports, universities, and other institutions to incorporate the name of their home city into their own name. This provides a strong, high-precision signal.

### Pattern 2.3: Explicit Container Mention

**Signal:** [Negative] — If the Head's own description explicitly states it is located in the Tail, then the Tail is the container, not the contained, making it an incorrect answer for this relation.

**Confidence:** [High] — This is a direct contradiction of the `isLocatedIn_inv` (contains) relationship. An entity cannot both contain and be contained by another in this context.

**Verification Type:** [Semantic] — It requires matching the Tail's name within a specific linguistic pattern ("located in [Tail name]") in the Head's definition.

**Verification Query:** Does the Head's description text contain the phrase "located in" immediately followed by the Tail's entity name?

**Where to Look:** The description of the Head entity.

**Accept if:** The Head's description includes the pattern "located in `[Tail_Name]`".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Stark County, Ohio`): "The description for Head `Canton, Ohio` states it is 'a city located in Stark County'." — Correct answer contrast: The description for `Canton, Ohio` does not mention that it is located in the correct answer, `Northeast Ohio`.

**Rationale:** This pattern uses the definition text to identify the Head's own container. The query asks what is *in* the Head, so the Head's container is by definition an incorrect answer.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying `isLocatedIn` Edge

**Signal:** [Negative] — An existing `(Head, isLocatedIn, Tail)` edge explicitly states that the Head is located in the Tail. This is the exact opposite of the `isLocatedIn_inv` relation being queried.

**Confidence:** [High] — This is a direct structural contradiction. If the graph states `Head` is in `Tail`, then `Tail` cannot be in `Head`.

**Verification Type:** [Deterministic] — This pattern relies on checking for the existence of a specific edge in the graph.

**Verification Query:** Does a direct edge `(Head, isLocatedIn, Tail)` exist in the graph?

**Where to Check:** The outgoing neighbors of the Head entity.

**Accept if:** The Head's neighbor list contains an edge `isLocatedIn -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Stark County, Ohio`): The entity dictionary for the Head `Canton, Ohio` shows the edge: `- isLocatedIn -> \`Stark County, Ohio\`` — Correct answer contrast: The dictionary for `Canton, Ohio` does not have an edge `isLocatedIn -> Northeast Ohio`.

**Rationale:** This pattern identifies candidates that are known containers of the Head. The query `(Head, isLocatedIn_inv, ?)` asks for entities contained *by* the Head. Therefore, any entity that contains the Head is a logically invalid answer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Peer Exclusion

**Signal:** [Negative] — This pattern uses domain knowledge about geographic hierarchies to exclude candidates that are peers of the Head, rather than potential contents.

**Confidence:** [High] — Geographic containment follows a strict hierarchy. Entities at the same level (e.g., two distinct cities, two distinct counties) do not contain each other.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and cues from the entity names or descriptions, are the Head and Tail entities peers at the same level of the geographic hierarchy (e.g., both are cities, both are counties)?

**Where to Apply:** Entity names and descriptions to infer entity type (e.g., "city", "county", "town", "region").

**Accept if:** The Head and Tail are both identifiable as the same type of geographic unit (e.g., city/city, county/county, state/state).

**Concrete Example:**
- For `[Negative]`: Principle: "One city is not located inside another, distinct city within the same region." — Hard Negative type: In Sample 1, the Head `Canton, Ohio` is a city, and the Hard Negative `East Canton, Ohio` is a village (a peer locality). They cannot contain each other. — Correct answer contrast: The correct answer `Northeast Ohio` is a region, which is a higher-level container for a city like Canton, making the (data-specific) relationship plausible.

**Rationale:** Structural patterns like shared containers can be ambiguous. This general knowledge pattern provides the necessary context to distinguish between a valid hierarchical relationship (town in a county) and an invalid peer relationship (town in a town), which is crucial for pruning geographically implausible candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that are known containers of the Head. |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates textually identified as containers of the Head.      |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply to prune geographically implausible peer-level candidates.           |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence candidates named after the Head location.    |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a broad filter to identify candidates in the same general region.   |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.3, 4.1) should be used first to eliminate incorrect candidates with high certainty. Pattern 2.2 is a high-precision positive signal for a specific class of answers (organizations, landmarks). Finally, Pattern 2.1 serves as a lower-precision, high-recall filter to ensure candidates are at least in the correct geographic vicinity.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is the most definitive pattern. A direct structural contradiction (`Head -> isLocatedIn -> Tail`) is the strongest possible evidence against the inverse relation being true.
- **Rank 2 (Pattern 2.3):** This is the textual equivalent of Pattern 3.1, using the entity's own definition as evidence. It is highly reliable but ranked just below direct structural evidence.
- **Rank 3 (Pattern 4.1):** This pattern applies essential domain knowledge that is not always explicit in the graph structure. It correctly resolves ambiguities where two entities share a container but are peers, making it a powerful and precise negative filter.
- **Rank 4 (Pattern 2.2):** This positive pattern is ranked high because of its precision. While its coverage is limited to a specific naming convention, it is extremely reliable when it fires.
- **Rank 5 (Pattern 2.1):** This positive pattern is ranked last because it has the lowest precision. It is excellent for identifying a pool of plausible candidates but is poor at distinguishing the correct answer from other plausible-but-wrong entities in the same area. It serves as a useful baseline or initial filter.