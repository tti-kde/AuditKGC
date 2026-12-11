# Relation Analysis: `isConnectedTo`

## 1. Basic Properties

**Core Meaning:** The Head airport has a direct, scheduled flight connection to the Tail airport.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Country in Definition

**Signal:** [Positive] — This indicates a domestic flight route, which is a very common type of connection.

**Confidence:** [High] — While international flights exist, a shared country of operation is a very strong indicator of a direct connection, especially for non-hub airports.

**Verification Type:** [Semantic] — This requires identifying and matching country names, which are not always formatted identically.

**Verification Query:** Does the Tail's definition mention a country that is also mentioned in the Head's definition?

**Where to Look:** The full text of the Head and Tail entity definitions.

**Accept if:** A country name (e.g., "Mexico", "Brazil", "China", "Kazakhstan") is present in both the Head's and the Tail's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cancún International Airport` for head `Abraham González International Airport`): Head definition: "...located in Ciudad Juárez, Chihuahua, Mexico." Tail definition: "...located in Cancún, Mexico...". Both contain "Mexico". — Hard Negative contrast: The definition for `George Bush Intercontinental Airport` mentions "...located in Houston, Texas...", which does not contain "Mexico".

**Rationale:** The majority of flight routes for most airports are domestic. If two airports are described as being in the same country, the probability of a direct flight between them is significantly higher than between airports in different countries.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Connection Exists

**Signal:** [Positive] — The `isConnectedTo` relation is symmetric; if a flight exists from B to A, a flight almost always exists from A to B.

**Confidence:** [High] — The presence of the inverse edge is the strongest possible structural evidence for this symmetric relation.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Head entity have an incoming `isConnectedTo` edge from the Tail entity in its neighbor list?

**Where to Check:** The Head entity's neighbor list for an edge of type `isConnectedTo_inv` pointing from the Tail.

**Accept if:** The Head's neighbor list contains the entry `isConnectedTo_inv -> \`{Tail_entity_name}\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`General Roberto Fierro Villalobos International Airport` for head `Abraham González International Airport`): The dictionary entry for `Abraham González International Airport` contains the line: "- isConnectedTo_inv -> `General Roberto Fierro Villalobos International Airport`" — Hard Negative contrast: The dictionary entry for `Abraham González International Airport` does not contain an `isConnectedTo_inv` edge from `George Bush Intercontinental Airport`.

**Rationale:** This pattern leverages the inherent symmetry of the `isConnectedTo` relation. The existence of the inverse connection `(Tail, isConnectedTo, Head)` is direct, high-precision evidence that the forward connection `(Head, isConnectedTo, Tail)` should also exist.

### Pattern 3.2: Shared Hub Airport

**Signal:** [Positive] — If two airports both connect to a common third airport (a hub), they are part of the same sub-network, which increases the likelihood of a direct connection between them.

**Confidence:** [Medium] — This pattern has high recall, as connected airports often share hubs. However, its precision is lower because many unconnected airports can also share a connection to a major international hub.

**Verification Type:** [Deterministic] — This pattern involves a straightforward check of shared neighbors in the graph.

**Verification Query:** Do the Head and the Tail share at least one common neighbor via the `isConnectedTo` or `isConnectedTo_inv` relation?

**Where to Check:** The neighbor lists of both the Head and Tail entities.

**Accept if:** There exists an entity `M` such that the Head's neighbor list contains an `isConnectedTo` or `isConnectedTo_inv` edge to `M`, AND the Tail's neighbor list also contains an `isConnectedTo` or `isConnectedTo_inv` edge to `M`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cancún International Airport` for head `Abraham González International Airport`): The entry for `Abraham González International Airport` has `- isConnectedTo_inv -> \`Benito Juárez International Airport\``. The entry for `Cancún International Airport` also has `- isConnectedTo_inv -> \`Benito Juárez International Airport\``. They share the common hub `Benito Juárez International Airport`. — Hard Negative contrast: In Sample 3, `Huai'an Lianshui Airport` and the hard negative `Luxembourg Findel Airport` have no common neighbors.

**Rationale:** This pattern models 2-hop paths (`Head -> Hub -> Tail`). It's a fundamental principle of network theory that nodes with many shared neighbors are more likely to be connected themselves. In aviation, this represents two secondary airports being served by the same hub.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Unlikely Small-to-Large International Connection

**Signal:** [Negative] — This pattern provides evidence against a candidate by identifying a connection that violates the typical hub-and-spoke network structure.

**Confidence:** [Medium] — This is a strong heuristic for pruning unlikely international flights from small airports, but "small" and "large" are relative terms and there can be exceptions for tourist destinations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires judging the relative importance of airports, which can be proxied by their number of connections.

**Verification Query:** Is the Head a small regional airport and the Tail is a large international hub in a different country?

**Where to Apply:** Use the number of neighbors for an entity (from "Graph Property: Unique neighbors") as a proxy for its size/importance. Compare the countries of operation from the entity definitions.

**Accept if:** The Head has a low number of neighbors (e.g., < 15), the Tail has a high number of neighbors (e.g., > 50), AND their definitions do not indicate they are in the same country.

**Concrete Example:**
- For `[Negative]`: Principle: "Small regional airports typically connect to domestic hubs, not directly to major international hubs in other countries." — Hard Negative type: For the query `(Nyaung U Airport, isConnectedTo, ?)`, the candidate `Suvarnabhumi Airport` is a hard negative. `Nyaung U Airport` is small (3 neighbors) and in Myanmar. `Suvarnabhumi Airport` is a large hub (99 neighbors) in Thailand. This connection is unlikely as the probable route is via a larger domestic hub like Yangon. — Correct answer contrast: The correct answer `Yangon International Airport` is in the same country (Myanmar), so the pattern does not fire.

**Rationale:** This pattern encodes the hub-and-spoke model of airline networks. Small airports generate less traffic and are not typically served by direct long-haul international flights; instead, they feed traffic into larger domestic hubs which then handle international connections. This rule helps to filter out candidates that represent overly ambitious or economically unviable routes.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest positive signal.                 |
| 2    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply as a high-priority filter to prune unlikely international candidates. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to identify highly probable domestic flight connections.              |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a general signal when higher-ranked patterns are inconclusive.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Symmetric Connection Exists)** is ranked first because it leverages the inherent symmetry of the relation, providing near-certain confirmation when present.
- **Pattern 4.1 (Unlikely Small-to-Large International Connection)** is ranked second. As a precise negative filter, it is highly effective at pruning the search space by eliminating candidates that violate the common hub-and-spoke network structure.
- **Pattern 2.1 (Shared Country in Definition)** is ranked third. It is a high-precision positive signal for identifying domestic flights, which form the majority of connections. It is more precise than simply sharing a hub.
- **Pattern 3.2 (Shared Hub Airport)** is ranked last. While it has broad coverage, it is the least precise signal. Many unconnected airports may share a link to a major hub, so this pattern is best used for candidate generation or as a weaker confirmation signal.