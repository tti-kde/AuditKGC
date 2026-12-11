# Relation Analysis: `isConnectedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport) has a direct flight route to the Tail entity (another airport).

---

## 2. Textual Patterns

### Pattern 2.1: Airport Entity Type

**Signal:** [Positive] — This is a fundamental type constraint; the relation is only valid between airport entities.

**Confidence:** [High] — The relation `isConnectedTo` is specific to the aviation domain and exclusively connects airports.

**Verification Type:** [Deterministic] — This is a simple keyword check against the entity's name.

**Verification Query:** Does the Tail's name contain the word "Airport"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name string includes the substring "Airport".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cancún International Airport`): "Cancún International Airport" — Hard Negative contrast: A hypothetical non-airport entity like `Mexico City` would not contain the word "Airport" and would be correctly filtered out. All provided candidates satisfy this, making it a necessary but not sufficient condition.

**Rationale:** This pattern acts as a basic type-checking filter. While all candidates in the samples are airports, a robust system must verify that a candidate belongs to the correct semantic type before considering it.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Connection

**Signal:** [Positive] — This indicates the flight route is bidirectional, which is very common.

**Confidence:** [High] — If an airport B flies to airport A, it is highly probable that airport A also flies to airport B. This is a very strong signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `isConnectedTo_inv` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `isConnectedTo_inv -> \`{Head_entity_name}\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`General Roberto Fierro Villalobos International Airport`): `- isConnectedTo_inv -> \`Abraham González International Airport\`` — Hard Negative contrast: For the query `(Aktobe Airport, isConnectedTo, ?)`, the hard negative `Atyrau Airport` does not have an `isConnectedTo_inv` edge to `Aktobe Airport` in its neighbor list.

**Rationale:** The existence of the inverse relation (`isConnectedTo_inv`) is strong evidence of a symmetric relationship. While not universally true for all connections in the dataset, its presence is a highly precise positive indicator.

### Pattern 3.2: Shared Departure Hub

**Signal:** [Positive] — This suggests that the Head and Tail airports are part of a common regional or airline network, served by the same connecting airport.

**Confidence:** [Medium] — Sharing a common hub is a good indicator of being in the same network, but many airports (both correct and incorrect) can share a connection to a major hub, so it is not perfectly precise.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure in the graph.

**Verification Query:** Is there any airport `M` that has an outgoing `isConnectedTo` flight to both the Head and the Tail?

**Where to Check:** The `isConnectedTo_inv` neighbor lists of both the Head and the Tail.

**Accept if:** The set of incoming neighbors for the Head (entities `M` where `Head` has `isConnectedTo_inv -> M`) has a non-empty intersection with the set of incoming neighbors for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cancún International Airport`): The head `Abraham González International Airport` has an incoming connection from `Benito Juárez International Airport` (`isConnectedTo_inv -> \`Benito Juárez International Airport\``). The candidate `Cancún International Airport` also has an incoming connection from `Benito Juárez International Airport` (`isConnectedTo_inv -> \`Benito Juárez International Airport\``). Thus, they share a departure hub. — Hard Negative contrast: For the query `(Huai'an Lianshui Airport, isConnectedTo, ?)`, the hard negative `Luxembourg Findel Airport` has no incoming neighbors in common with the head, as their respective networks are in China and Europe.

**Rationale:** This pattern formalizes the "friend of a friend" concept. If an airport `M` flies to both `Head` and `Tail`, it's likely that `Head` and `Tail` are part of the same well-connected national or regional network, making a direct connection between them more plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Coherence (Same Country)

**Signal:** [Positive] — This captures the high density of domestic flight networks.

**Confidence:** [High] — Airports within the same country, especially a large one, are very likely to be connected to form a national transportation grid. This is a strong real-world principle.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their names and definitions, are the Head and Tail airports located in the same country?

**Where to Apply:** The definition text of both the Head and Tail entities. Look for explicit mentions of country names (e.g., "Mexico", "Brazil", "China", "Kazakhstan").

**Accept if:** The definition of the Head and the definition of the Tail both contain a mention of the same country name.

**Concrete Example:**
- For `[Positive]`: Principle: "Airports within the same country are highly likely to have direct flight connections to form a domestic network." — Correct answer type: The connection `(Abraham González International Airport, isConnectedTo, Cancún International Airport)` is between two airports whose definitions both state they are in "Mexico". — Hard Negative contrast: A connection between `Abraham González International Airport` ("Mexico") and `George Bush Intercontinental Airport` ("United States") crosses a national border. While possible, it is not governed by the same dense domestic network logic, making it a different class of connection.

**Rationale:** This pattern is extremely effective at identifying domestic flights, which constitute a large number of the correct answers. It provides a strong signal that is orthogonal to pure graph structure and helps filter out many irrelevant international hard negatives.

### Pattern 4.2: Hub Connectivity Principle

**Signal:** [Positive] — This pattern reflects the hub-and-spoke model of airline networks, where long-distance and international flights often involve at least one major hub.

**Confidence:** [Medium] — This is a good general heuristic for the plausibility of a connection, especially for international flights, but being a hub doesn't guarantee a connection to any specific airport.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is at least one of the Head or Tail a major hub airport, making a long-distance or international connection plausible?

**Where to Apply:** The "Graph Property" field for the Head and Tail entities, using the total number of neighbors as a proxy for hub status. A high number of neighbors (e.g., > 50) indicates a hub.

**Accept if:** The Head has a high number of neighbors OR the Tail has a high number of neighbors.

**Concrete Example:**
- For `[Positive]`: Principle: "Long-distance and international flights typically operate between major hub airports, or between a major hub and a smaller regional airport." — Correct answer type: The connection `(Aktobe Airport [Kazakhstan, 6 neighbors], isConnectedTo, Domodedovo International Airport [Russia, 114 neighbors])` is a plausible international flight because it connects a small "spoke" airport to a major international "hub". — Hard Negative contrast: A direct flight between two small, geographically distant regional airports like `(Nyaung U Airport [Myanmar, 3 neighbors], isConnectedTo, Erechim Airport [Brazil, 5 neighbors])` is extremely unlikely in a real-world network; travel would almost certainly occur via one or more major hubs.

**Rationale:** This pattern provides a fallback for connections that the "Same Country" pattern (4.1) would miss, such as international flights. If a connection is international, it's much more likely to be valid if it involves a major hub that serves as a gateway for international travel.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always, as a top-tier signal. |
| 2    | 4.1        | [Positive]            | [High]     | [Semantic]        | Always, especially to identify domestic routes. |
| 3    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | When 3.1 and 4.1 are inconclusive or absent. |
| 4    | 4.2        | [Positive]            | [Medium]   | [Semantic]        | As a fallback, especially for international flights. |
| 5    | 2.1        | [Positive]            | [High]     | [Deterministic]   | As a fundamental type-check filter for all candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the existence of a symmetric `isConnectedTo_inv` edge is the most direct and precise structural evidence for a connection, indicating a high-likelihood bidirectional route.
- **Pattern 4.1** is ranked second because it leverages a powerful real-world principle (dense domestic networks) that is highly precise for a large subset of connections. It is excellent at separating plausible domestic candidates from less-plausible international ones.
- **Pattern 3.2** is ranked third. It identifies a concrete 2-hop path, which is a strong structural signal of network proximity. It is less precise than symmetry (3.1) but more specific than general hub status (4.2).
- **Pattern 4.2** is ranked fourth as a valuable fallback. It captures the hub-and-spoke logic necessary to explain international or long-haul flights that are missed by the same-country heuristic, but it is more general and less precise than the patterns above it.
- **Pattern 2.1** is ranked last because it serves as a foundational type-check rather than a discriminative signal among the provided candidates (which are all airports). While essential for a robust system, it offers no ranking power in this specific sample context.