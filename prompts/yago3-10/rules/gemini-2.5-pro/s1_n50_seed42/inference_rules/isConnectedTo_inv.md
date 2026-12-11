# Relation Analysis: `isConnectedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport) is a destination for a flight originating from the Tail entity (an airport).

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Direct Symmetric Connection

**Signal:** [Positive] — This pattern identifies a direct, symmetric `isConnectedTo` relationship, which is very common for flight routes.

**Confidence:** [High] — The existence of a direct `isConnectedTo` edge from the Head to the candidate is a very strong indicator of a symmetric connection, making the inverse relation highly probable.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph, which is a binary condition.

**Verification Query:** Does the Head entity have an outgoing `isConnectedTo` edge to the candidate Tail entity?

**Where to Check:** The Head entity's list of outgoing `isConnectedTo` neighbors.

**Accept if:** The candidate Tail entity appears in the Head's list of `isConnectedTo` neighbors.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Helsinki Airport`): In the `Vaasa Airport` dictionary entry: "- isConnectedTo -> `Helsinki Airport`" — Hard Negative contrast: None of the Hard Negatives appear in `Vaasa Airport`'s `isConnectedTo` list. For instance, `Bergen Airport, Flesland` is not a direct neighbor.

**Rationale:** The `isConnectedTo` relation between airports is largely symmetric. If there is a flight from airport A to B, there is almost always a flight from B to A. Therefore, if `(Head, isConnectedTo, Tail)` exists, it is highly likely that `(Tail, isConnectedTo, Head)` also exists, which is the definition of `(Head, isConnectedTo_inv, Tail)`.

### Pattern 3.2: Shared Outgoing Hub Connection

**Signal:** [Positive] — This pattern suggests that the Head and Tail are both "spokes" connected to the same "hub" airport, a common topology in air travel networks.

**Confidence:** [Medium] — This 2-hop path is a common structural motif that connects regional airports to international destinations via a major hub. While it captures several correct answers and filters many hard negatives, it is not perfectly precise as some hard negatives can also exhibit this structure.

**Verification Type:** [Deterministic] — This pattern checks for the existence of two specific `isConnectedTo` edges, which is a verifiable structural condition.

**Verification Query:** Does the Head entity have an `isConnectedTo` edge to an intermediate entity `Z` that the candidate Tail also has an `isConnectedTo` edge to?

**Where to Check:** The outgoing `isConnectedTo` neighbors of both the Head entity and the candidate Tail entity.

**Accept if:** The Head and candidate Tail share at least one common neighbor via outgoing `isConnectedTo` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Copenhagen Airport`): `Vaasa Airport` has an edge: "- isConnectedTo -> `Helsinki Airport`". `Copenhagen Airport` also has an edge: "- isConnectedTo -> `Helsinki Airport`". The shared hub is `Helsinki Airport`. — Hard Negative contrast: `Amsterdam Airport Schiphol` does not have an outgoing `isConnectedTo` edge to `Helsinki Airport` in its provided neighbor list, so the pattern does not fire.

**Rationale:** Regional airports (like the Head, `Vaasa Airport`) often connect to the wider world through major hubs (like `Helsinki Airport`). Other airports that are plausible destinations or origins will also be connected to these same hubs. This pattern effectively models the hub-and-spoke system of air travel to infer indirect connections.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tourist/Vacation Route

**Signal:** [Positive] — This pattern leverages the common real-world phenomenon of charter or seasonal flights from colder regions to popular vacation destinations in warmer climates.

**Confidence:** [Low] — This pattern is useful for explaining connections that don't follow standard hub-and-spoke paths, but it is inherently heuristic and less precise than structural patterns. The definition of "tourist destination" can be broad and may also apply to some hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head entity located in a region with a colder climate, and is the candidate Tail entity a well-known tourist destination in a significantly warmer climate?

**Where to Apply:** Entity names and descriptions, using general geographical and cultural knowledge.

**Accept if:** The Head airport serves a population likely to travel for leisure to the warmer region served by the Tail airport.

**Concrete Example:**
- For `[Positive]`: Principle: "Airports in Nordic countries often have direct or charter connections to Mediterranean and other southern European resort areas." — Correct answer type: `Chania International Airport` (Greece), `Antalya Airport` (Turkey), and `Gran Canaria Airport` (Spain) are all popular vacation destinations for people from Finland (where `Vaasa Airport` is located). This explains why a flight route might exist even if it's not part of a major airline's standard hub network. — Hard Negative contrast: While some hard negatives like `Palma de Mallorca` are also tourist spots, this pattern helps generate and justify candidates like `Chania` or `Zadar` that might otherwise be missed by purely structural analysis, especially when the graph is incomplete. It provides a plausible reason for the connection's existence.

**Rationale:** Not all flight connections are between major year-round hubs. Seasonal and charter flights are a significant part of air travel, especially from smaller regional airports. This pattern captures this type of connection, which is often missing from structural data that prioritizes major, consistent routes. It serves as a valuable fallback when structural signals are absent, such as for the correct answer `Stavanger Airport, Sola`, which lacks common structural links in the provided data.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A direct symmetric link is the strongest possible signal. |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply when 3.1 does not fire. Good for finding hub-and-spoke connections. |
| 3    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a fallback when structural patterns (3.1, 3.2) yield no signal. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it relies on a direct, observable edge in the graph. Its logic (symmetry of flight routes) is highly reliable, making it the most precise pattern.
- **Pattern 3.2 is ranked second** as it is also based on observable graph structure, but its 2-hop path is inherently less direct and slightly less precise than a direct link. It is a powerful and common structural pattern for this domain but can occasionally match incorrect candidates.
- **Pattern 4.1 is ranked last** because it relies on general knowledge, which is less precise and more heuristic than concrete structural evidence. It is intended as a fallback to explain plausible connections (like seasonal charter flights) that may be missing from the graph's structural data.