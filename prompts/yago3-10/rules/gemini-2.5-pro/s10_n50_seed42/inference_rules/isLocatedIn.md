# Relation Analysis: `isLocatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity is geographically or conceptually contained within the Tail entity, forming a hierarchical relationship of spatial inclusion.

---

## 2. Textual Patterns

### Pattern 2.1: Head Name is Prefix of Tail Name

**Signal:** [Positive] — This pattern identifies immediate administrative containers, such as a city being located in a district of the same name.

**Confidence:** [High] — This naming convention is very common for administrative divisions and is a highly reliable indicator of a direct hierarchical relationship.

**Verification Type:** [Deterministic] — This is a simple string matching operation on the entity names.

**Verification Query:** Does the Tail's name start with the Head's full name, followed by a space and an opening parenthesis?

**Where to Look:** The full entity names of the Head and the Tail.

**Accept if:** The Tail's name string is `"{Head's name} (*"`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ravensburg (district)`): The name "Ravensburg (district)" starts with "Ravensburg". — Hard Negative contrast: The name of the hard negative `Tübingen` does not start with "Ravensburg".

**Rationale:** This pattern captures the common administrative naming scheme where a district, region, or province is named after its main city or capital. For example, `(Ravensburg, isLocatedIn, Ravensburg (district))` and `(Kon Tum, isLocatedIn, Kon Tum Province)`.

### Pattern 2.2: Location Mentioned in Head's Description

**Signal:** [Positive] — The description of an entity often explicitly states its location, especially for entities that are not themselves geographical places (like films or organizations).

**Confidence:** [Medium] — While often accurate, descriptions can be incomplete, out of date, or mention locations in contexts other than containment (e.g., "named after").

**Verification Type:** [Semantic] — This requires parsing the description to find and match location names, which is an interpretive task.

**Verification Query:** Does the Head's description contain a noun phrase that matches the Tail's name?

**Where to Look:** The `Description` field of the Head entity.

**Accept if:** The Head's description contains the name of the Tail entity in a geographical context.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hong Kong`): The description for `City Hunter (film)` states it is a "Hong Kong action-comedy film". — Hard Negative contrast: The description for `City Hunter (film)` does not mention `China`.

**Rationale:** This pattern is particularly useful for non-geographical entities. For example, a film's description often mentions its country of origin or the language spoken, which corresponds to its "location" in a cultural or production sense.

### Pattern 2.3: Disqualifying Hierarchy Keywords in Names

**Signal:** [Negative] — This pattern prevents inferring that a larger administrative unit is located inside a smaller one.

**Confidence:** [Medium] — This is a strong heuristic, but administrative naming conventions can be inconsistent across countries, and some names may contain keywords misleadingly.

**Verification Type:** [Semantic] — It requires recognizing and comparing the relative rank of administrative keywords (e.g., "County" vs. "City").

**Verification Query:** Does the Head's name contain a keyword for a larger administrative unit (e.g., 'County', 'Province') while the Tail's name contains a keyword for a smaller or peer unit (e.g., 'City', 'District')?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head's name suggests a larger region (e.g., contains "County") and the Tail's name suggests a smaller region it would contain (e.g., "City", "District").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Qazvin`): The head is `Qazvin County`, and the candidate is `Qazvin`, a city. A county contains a city, not the other way around. — Correct answer contrast: For the correct answer `Qazvin Province`, the pattern does not fire, as a county being located in a province is a valid hierarchy.

**Rationale:** The `isLocatedIn` relation follows a strict hierarchy from smaller to larger areas. This pattern uses common English keywords for administrative divisions to detect and reject illogical containment relationships, such as a county being located in a city.

---

## 3. Structural Patterns

### Pattern 3.1: Direct Inverse Edge Exists

**Signal:** [Negative] — The existence of an `isLocatedIn_inv` edge from Head to Tail means the Tail is located in the Head, which is the exact opposite of the queried relation.

**Confidence:** [High] — This is a direct logical contradiction to the query. If `(Tail, isLocatedIn, Head)` is true, then `(Head, isLocatedIn, Tail)` must be false for any non-reflexive location.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between two specific entities in the graph.

**Verification Query:** Does the Head entity have an `isLocatedIn_inv` edge pointing to the Tail candidate?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `- isLocatedIn_inv -> \`{Tail_entity}\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Qazvin`): The entity dictionary for `Qazvin County` contains the edge `- isLocatedIn_inv -> \`Qazvin\``. — Correct answer contrast: For the correct answer `Qazvin Province`, there is no `isLocatedIn_inv` edge from `Qazvin County`.

**Rationale:** This is the most precise negative pattern. It identifies candidates that are sub-locations of the head, which are common and highly confusable hard negatives. Firing this pattern is a definitive reason to reject a candidate.

### Pattern 3.2: Capital City Link

**Signal:** [Positive] — If the Head is the capital of the Tail, it is by definition located within the Tail's territory.

**Confidence:** [High] — The `hasCapital` relation provides a very strong and specific structural clue that implies geographical containment.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does the Tail candidate have a `hasCapital` edge pointing to the Head entity?

**Where to Check:** The neighbor list of the Tail candidate.

**Accept if:** The Tail's neighbor list contains the entry `- hasCapital -> \`{Head_entity}\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kon Tum Province`): The entity dictionary for `Kon Tum Province` shows the edge `- hasCapital -> \`Kon Tum\``. — Hard Negative contrast: The hard negative `Pleiku` does not have a `hasCapital` edge pointing to `Kon Tum`.

**Rationale:** This pattern leverages a complementary relation, `hasCapital`, to infer `isLocatedIn`. This is extremely reliable as a capital city is always located within the administrative region it serves.

### Pattern 3.3: Transitive `isLocatedIn` Path

**Signal:** [Positive] — The `isLocatedIn` relation is transitive. If A is in B and B is in C, then A is in C. This pattern finds multi-hop containment.

**Confidence:** [High] — This pattern directly models the hierarchical nature of geographical locations. Its reliability is as high as the correctness of the individual `isLocatedIn` links in the graph.

**Verification Type:** [Semantic] — This requires traversing a path in the graph, which is more complex than checking a single edge.

**Verification Query:** Is there an intermediate entity X such that an edge `(Head, isLocatedIn, X)` and an edge `(X, isLocatedIn, Tail)` both exist in the graph?

**Where to Check:** The 2-hop neighborhood of the Head entity, following `isLocatedIn` edges.

**Accept if:** A path of the form `Head -isLocatedIn-> ... -> Tail` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tübingen (region)`): The graph contains `(Ravensburg, isLocatedIn, Ravensburg (district))` (from the `isLocatedIn_inv` edge on `Ravensburg`) and the `Ravensburg (district)` dictionary shows `- isLocatedIn -> \`Tübingen (region)\``. This forms a 2-hop path. — Hard Negative contrast: For the hard negative `Stuttgart (region)`, no such path from `Ravensburg` exists in the provided data.

**Rationale:** This pattern allows for inference beyond direct, 1-hop neighbors. It correctly places an entity within larger containing regions (e.g., a city within its state or country, not just its immediate county) by chaining existing location facts.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Hierarchy Violation

**Signal:** [Negative] — This pattern uses common-sense knowledge about geography to eliminate candidates that are peers or sub-locations of the head.

**Confidence:** [High] — The principle that a place cannot be located inside another place of the same or smaller type (e.g., a city inside another city) is a fundamental rule of geography.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common geographical knowledge and entity naming conventions (e.g., 'City', 'County', 'State'), is the Tail entity a peer or a subordinate administrative level to the Head entity?

**Where to Apply:** Entity names and their implicit types (city, county, state, country, continent).

**Accept if:** The Head and Tail are of the same geographical type (e.g., both are cities) or the Tail is a smaller type than the Head (e.g., Head is a county, Tail is a city).

**Concrete Example:**
- For `[Negative]`: Principle: "A city is not located inside another city; they are peer locations." — Hard Negative type: In the query `(Spring Hill, Tennessee, isLocatedIn, ?)`, the candidate `Nashville, Tennessee` is also a city. They are siblings within the state of Tennessee, so one cannot contain the other. — Correct answer contrast: The correct answer `Williamson County, Tennessee` is a county, which is a valid container for a city.

**Rationale:** This pattern provides a powerful pruning mechanism based on the fundamental, hierarchical structure of geographical locations. It is especially useful when structural signals are sparse and helps discard many irrelevant candidates that are geographically nearby but not in a containment relationship.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively reject inverse relationships.           |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | When Head is a city/capital; checks if it's the capital of the Tail.       |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When Head and Tail share a name, differing only by a type qualifier.       |
| 4    | 3.3        | [Positive] | [High]     | [Semantic]        | To find containers that are more than one hop away in the location hierarchy. |
| 5    | 4.1        | [Negative] | [High]     | [Semantic]        | To prune candidates that violate the basic rules of geographic hierarchy.    |
| 6    | 2.3        | [Negative] | [Medium]   | [Semantic]        | A text-based heuristic for Pattern 4.1, using keywords like 'County'.      |
| 7    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When the Head's description might contain explicit location information.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.1):** This is the most precise negative pattern, as it identifies a direct logical contradiction.
- **Rank 2 (P3.2) & Rank 3 (P2.1):** These are the highest-precision positive patterns, relying on deterministic structural (`hasCapital`) or naming (`X` in `X (district)`) conventions that strongly imply containment.
- **Rank 4 (P3.3):** Transitivity is fundamental to this relation and is a very reliable way to extend known facts.
- **Rank 5 (P4.1):** This general knowledge rule is highly effective at pruning a large class of invalid candidates (siblings) and is more fundamental than the text keyword heuristic.
- **Rank 6 (P2.3):** This is a textual heuristic for the principle in 4.1. It is ranked lower because it's less robust than the general principle.
- **Rank 7 (P2.2):** Relying on parsing natural language descriptions is powerful for coverage but has the lowest precision, so it is used as a final check when other signals are absent.