# Relation Analysis: `isConnectedTo`

## 1. Basic Properties

**Core Meaning:** The Head airport has a scheduled, direct flight route to the Tail airport.

---

## 2. Textual Patterns

### Pattern 2.1: Same Country Location

**Signal:** [Positive] — The vast majority of flight connections are domestic, making airports within the same country far more likely candidates.

**Confidence:** [High] — While international flights exist, the density of domestic networks makes this a very reliable positive signal. Sample 5 (Kazakhstan/Russia) shows it is not absolute, but it holds for most cases.

**Verification Type:** [Semantic] — This requires extracting and comparing country names from the definition text, which is an act of interpretation.

**Verification Query:** Does the Tail's definition mention the same country as the Head's definition?

**Where to Look:** The natural language description field for both the Head and Tail entities.

**Accept if:** The country name identified in the Head's definition is identical to the country name identified in the Tail's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cancún International Airport`): The definition for the head, `Abraham González International Airport`, states it is in "**Mexico**". The definition for the correct answer, `Cancún International Airport`, also states it is in "**Mexico**". — Hard Negative contrast: The definition for `George Bush Intercontinental Airport` places it in "**Texas**" (USA), which does not match the head's country of "Mexico".

**Rationale:** This pattern captures the strong locality principle of transportation networks. Domestic routes form the backbone of most national air traffic systems, making this a highly predictive feature for identifying likely connections.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Inverse Edge (Symmetric Connection)

**Signal:** [Positive] — This indicates the connection is already known in the opposite direction, and flight routes are almost always bidirectional.

**Confidence:** [High] — The existence of the `(Tail, isConnectedTo, Head)` edge is the strongest possible structural evidence for the `(Head, isConnectedTo, Tail)` relation, short of observing the query edge itself.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge in the graph.

**Verification Query:** Does an `isConnectedTo_inv` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head's neighbor list contains the entry `isConnectedTo_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`General Roberto Fierro Villalobos International Airport`): The dictionary entry for the head, `Abraham González International Airport`, contains the edge: "- isConnectedTo_inv -> `General Roberto Fierro Villalobos International Airport`" — Hard Negative contrast: For the hard negative `George Bush Intercontinental Airport`, the dictionary entry for `Abraham González International Airport` does not contain an `isConnectedTo_inv` edge pointing to it.

**Rationale:** The `isConnectedTo` relation is fundamentally symmetric. If a flight exists from airport B to airport A, a return flight almost certainly exists. This pattern leverages the explicit recording of this symmetry in the graph via the `_inv` relation.

### Pattern 3.2: Common Neighbors

**Signal:** [Positive] — Airports that share connections to the same set of other airports (especially hubs) are often part of the same regional network and are more likely to be directly connected to each other.

**Confidence:** [Medium] — A high number of shared neighbors is a strong indicator, but a low number does not rule out a connection, especially between a major hub and a small regional airport.

**Verification Type:** [Semantic] — This pattern's strength is proportional to the number or ratio (e.g., Jaccard index) of shared neighbors, requiring a threshold for interpretation.

**Verification Query:** Do the Head and the Tail share one or more common neighbors through any connection type?

**Where to Check:** The neighbor lists of both the Head and the Tail entity.

**Accept if:** The set of neighbors for the Head and the set of neighbors for the Tail have a non-empty intersection.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Almaty International Airport`): For the query `(Aktobe Airport, isConnectedTo, ?)`, `Aktobe Airport` has an inverse connection to `Astana International Airport` (`- isConnectedTo_inv -> \`Astana International Airport\``). The candidate `Almaty International Airport` also has an inverse connection to `Astana International Airport` (`- isConnectedTo_inv -> \`Astana International Airport\``). Thus, they share `Astana International Airport` as a common neighbor. — Hard Negative contrast: For the hard negative `Kuala Lumpur International Airport`, it does not share any listed neighbors with `Aktobe Airport` except for `Almaty International Airport` itself, which is not a useful signal for this pattern.

**Rationale:** This pattern is based on the principle of triadic closure, common in social and transportation networks. Two airports being served by a common third airport (a hub) significantly increases the probability of a direct connection between them.

### Pattern 3.3: Two-Hop Path (Chain)

**Signal:** [Positive] — The existence of a 2-hop path (`Head -> Z -> Tail`) suggests that the Head and Tail are part of the same network cluster, making a direct connection (a "shortcut" path) more plausible.

**Confidence:** [Medium] — This is a good indicator of network proximity but is less reliable than direct symmetry or a high degree of neighbor overlap.

**Verification Type:** [Semantic] — Finding such a path requires traversing the graph and interpreting the path's existence as evidence.

**Verification Query:** Is there an entity Z such that an `isConnectedTo` edge exists from the Head to Z, and an `isConnectedTo` edge also exists from Z to the Tail?

**Where to Check:** The `isConnectedTo` neighbors of the Head, and subsequently their `isConnectedTo` neighbors.

**Accept if:** A path of length 2 can be found from the Head to the Tail, where both links are of type `isConnectedTo`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Salgado Filho International Airport`): For query `(Santos Dumont Airport, isConnectedTo, ?)`, the graph shows `Santos Dumont Airport` is connected to `Afonso Pena International Airport` (via `isConnectedTo_inv`, implying symmetry). The dictionary for `Afonso Pena International Airport` shows a direct connection: `- isConnectedTo -> \`Salgado Filho International Airport\``. This forms a 2-hop path. — Hard Negative contrast: For the hard negative `Ministro Pistarini International Airport` (Argentina), no such 2-hop path exists from `Santos Dumont Airport` via its neighbors, which are all in Brazil.

**Rationale:** This pattern identifies candidates that are "two steps away" in the flight network. In dense route maps, such proximity often co-occurs with direct routes, especially between important locations.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Proximity

**Signal:** [Positive] — Air travel is strongly constrained by geography; connections are most frequent between airports in the same or neighboring countries.

**Confidence:** [Medium] — This is a powerful heuristic that expands on the "Same Country" pattern, but it's not absolute, as political and economic factors can create long-distance connections while skipping over neighbors.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity located in the same country as the Head entity, or in a geographically adjacent country?

**Where to Apply:** The city and country information present in the entity names and definitions.

**Accept if:** The Tail airport is located in the same country as the Head airport, or in a country that shares a border with the Head's country.

**Concrete Example:**
- For `[Positive]`: Principle: "International travel is most common between neighboring countries." — Correct answer type: For the query `(Aktobe Airport, isConnectedTo, ?)`, the head is in Kazakhstan. A correct answer is `Orenburg Tsentralny Airport`, which is in Russia. Russia and Kazakhstan are neighboring countries, making this a plausible international connection. — Hard Negative contrast: The hard negative `Kuala Lumpur International Airport` is in Malaysia. Malaysia is not a neighbor of Kazakhstan, making a direct flight from a secondary Kazakh airport highly improbable compared to a flight to a neighboring Russian city.

**Rationale:** This pattern provides a crucial fallback for when the strict "Same Country" rule (Pattern 2.1) fails. It correctly models the next most likely set of connections: short-haul international flights to neighboring states, which are common for trade and regional travel.

### Pattern 4.2: Hub and Spoke Model

**Signal:** [Positive] — Flight networks are often organized with smaller airports feeding into major hubs. A connection between a regional airport and a major hub is more probable than a connection between two small regional airports.

**Confidence:** [Medium] — This is a general organizing principle, not a strict rule. Point-to-point connections between smaller airports do exist, but the hub-spoke topology is dominant.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head/Tail pair represent a likely spoke-to-hub connection (i.e., one is a regional airport and the other is a major national/international hub in the same region)?

**Where to Apply:** The entity definitions (looking for keywords like "major international airport," "hub," "regional airport") and graph properties (a high degree often indicates a hub).

**Accept if:** One entity is identifiable as a major hub and the other is a smaller airport within its geographic region (e.g., same country).

**Concrete Example:**
- For `[Positive]`: Principle: "Smaller airports primarily connect to large regional hubs rather than to each other." — Correct answer type: For `(Nyaung U Airport, isConnectedTo, ?)`, the head is a small domestic airport in Myanmar. A correct answer is `Yangon International Airport`, described as the "primary international airport in Myanmar." This is a classic spoke-to-hub connection. — Hard Negative contrast: A connection between two small, non-hub airports in different countries, like `Nyaung U Airport` (Myanmar) and a small regional airport in Laos, is highly unlikely as traffic would be routed through major hubs like Yangon or Bangkok.

**Rationale:** This pattern captures a core economic and logistical principle of airline network design. It helps explain connections between airports of vastly different sizes and degrees, providing a reasoning framework where simple proximity or structural similarity might be misleading.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always; this is the most precise signal. |
| 2    | 2.1        | [Positive]            | [High]     | [Semantic]        | When entities are in the same country. |
| 3    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | When candidates share many neighbors with the head. |
| 4    | 3.3        | [Positive]            | [Medium]   | [Semantic]        | When a 2-hop chain exists in the graph. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | For cross-border cases where Pattern 2.1 does not apply. |
| 6    | 4.2        | [Positive]            | [Medium]   | [Semantic]        | As a fallback to explain connections between airports of different sizes. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it checks for an explicit, deterministic, and highly reliable structural signal (symmetry), making it the most precise predictor.
- **Pattern 2.1** is ranked second because it leverages high-quality textual data (definitions) to confirm a very strong real-world prior (dominance of domestic flights). It is highly precise but ranked below 3.1 because it has known exceptions.
- **Pattern 3.2** and **3.3** are ranked next as they represent strong, but less precise, structural evidence of network proximity. Common neighbors (3.2) is ranked slightly higher than a 2-hop chain (3.3) as it often indicates a denser local cluster.
- **Pattern 4.1** is ranked lower because it is a generalization of 2.1 and serves as a fallback for international connections. It is less precise than the domestic-only rule but essential for coverage.
- **Pattern 4.2** is ranked last as it relies on the most abstract reasoning (hub-spoke topology). It is a valuable tool for explaining connections that other patterns miss but is less direct and has lower precision than the others.