# Relation Analysis: `isConnectedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (an airport) has a direct flight connection to the Head entity (an airport or a city containing an airport).

---

## 2. Textual Patterns

N/A — The entity names (e.g., "Airport", "International Airport") and descriptions ("...is a major international airport...") are useful for basic type identification but are not discriminative, as both correct answers and hard negatives are consistently of the same airport/aviation type. There are no reliable keywords or morphological patterns in the names or definitions to distinguish a correct connection.

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal Connection

**Signal:** [Positive] — This pattern checks for a symmetric `isConnectedTo` relationship, which is very common for flight routes.

**Confidence:** [High] — The existence of a flight from the Head to the Tail is a very strong indicator that there is also a flight from the Tail to the Head. This holds true for the vast majority of correct answers across the samples.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have an `isConnectedTo` edge pointing to the Tail?

**Where to Check:** The Head entity's outgoing `isConnectedTo` edges.

**Accept if:** The graph contains the triple `(Head, isConnectedTo, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Wabush Airport` for query on `St. Anthony Airport`): The sample data for this answer shows `Existing relations with Head: [isConnectedTo]`, which indicates the triple `(St. Anthony Airport, isConnectedTo, Wabush Airport)` exists in the graph. — Hard Negative contrast: For the same query, the hard negative `Gander International Airport` does not have an existing `isConnectedTo` relation from the head, so the pattern does not fire.

**Rationale:** The `isConnectedTo` relation is largely symmetric. If an airport flies to another, the reverse route often exists. This pattern captures this high-probability symmetry and is the most direct structural evidence available, short of observing the query edge itself.

### Pattern 3.2: Two-Hop Flight Path

**Signal:** [Positive] — This pattern identifies a plausible flight path from the Tail to the Head through an intermediate hub airport, covering non-reciprocal or one-way connections.

**Confidence:** [Medium] — This pattern is less direct than a reciprocal connection but still relies on a concrete, observable flight path in the graph. It successfully identifies correct answers where the simpler reciprocal pattern fails, but as a 2-hop path, it has a slightly higher chance of firing on spurious connections.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-edge path in the graph.

**Verification Query:** Does the Tail have an `isConnectedTo` edge to an intermediate airport `X` which, in turn, has an `isConnectedTo` edge to the Head?

**Where to Check:** The `isConnectedTo` neighbors of both the Tail and the intermediate entities `X`.

**Accept if:** There exists an entity `X` such that the graph contains both `(Tail, isConnectedTo, X)` and `(X, isConnectedTo, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Charles de Gaulle Airport` for query on `Cayenne – Félix Eboué Airport`): Let `X` be `Pointe-à-Pitre International Airport`. The dictionary for `Pointe-à-Pitre` shows `isConnectedTo_inv -> Charles de Gaulle Airport`, which confirms the edge `(Charles de Gaulle Airport, isConnectedTo, Pointe-à-Pitre International Airport)`. The dictionary for `Pointe-à-Pitre` also shows `isConnectedTo -> Cayenne – Félix Eboué Airport`, confirming the edge `(Pointe-à-Pitre International Airport, isConnectedTo, Cayenne – Félix Eboué Airport)`. The two-hop path exists. — Hard Negative contrast: For the hard negative `Miami International Airport`, we would search for a path like `(Miami, isConnectedTo, X)` and `(X, isConnectedTo, Cayenne)`. While Miami connects to many airports (`X`), none of those listed in the dictionary (e.g., `Piarco`, `Martinique`) show a subsequent `isConnectedTo` link to `Cayenne`.

**Rationale:** This pattern models multi-leg journeys. If you can fly from the Tail to a hub `X`, and from that hub `X` to the Head, it implies a strong connection between the Tail and Head, making it a plausible candidate for a direct flight that might be missing from the graph. This is particularly useful for finding non-reciprocal connections.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Non-Proximity

**Signal:** [Negative] — This pattern provides evidence against a candidate by reasoning that direct flights between very close major urban areas are often economically unviable due to alternative transport like high-speed rail.

**Confidence:** [Medium] — This is a strong heuristic in densely populated regions with good ground transport, but it is not a universal rule and can have exceptions. Its application requires geographic knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographic knowledge, are the Head and Tail airports located in cities that are very close to each other (e.g., <250km) and connected by efficient ground transportation?

**Where to Apply:** The geographic locations implied by the Head and Tail entity names.

**Accept if:** The Head and Tail airports serve major metropolitan areas in very close proximity.

**Concrete Example:**
- For `[Negative]`: Principle: "Short-haul flights between major, well-connected urban centers are less common." — Hard Negative type: `Shanghai Pudong International Airport` is a hard negative for `Changzhou Benniu Airport`. Changzhou and Shanghai are geographically close cities in China's Yangtze River Delta, with extensive high-speed rail service, making a direct flight connection less likely or redundant. — Correct answer contrast: A correct answer like `Changchun Longjia International Airport` is geographically distant from Changzhou, making air travel the only practical mode of transport.

**Rationale:** This pattern captures real-world transportation network logic that is not explicitly encoded in the graph's flight connections. It helps prune candidates that might be structurally plausible (e.g., share connections to hubs) but are unlikely in practice due to geographic and economic factors.

### Pattern 4.2: City-as-Airport-Proxy

**Signal:** [Positive] — This pattern provides a framework for interpreting queries where the Head is a city rather than a specific airport.

**Confidence:** [Medium] — While correctly identifying the need to use a proxy is crucial, this pattern itself doesn't confirm a connection. It only reframes the query, and the subsequent structural checks might still fail, as seen in the ambiguity of Sample 4.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head entity a city (e.g., its name lacks "Airport" and its description is of a city), while the Tail is an airport or aviation facility?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The query involves a city connecting to an airport, suggesting the city entity is acting as a proxy for its main airport(s).

**Concrete Example:**
- For `[Positive]`: Principle: "For air travel relations, a city entity represents the airport(s) located within it." — Correct answer type: For the query `(Frankfurt, isConnectedTo_inv, ?)` a correct answer like `Linate Airport` is valid because it connects to `Frankfurt Airport`, the primary airport for the city of Frankfurt. The query is implicitly about `Frankfurt Airport`. — Hard Negative contrast: A hard negative like `Blue Grass Airport` is unlikely because it's a smaller regional airport less likely to have a direct connection to a major European hub like Frankfurt, but the proxy principle itself still applies when evaluating it. The failure is in the flight details, not the proxy logic.

**Rationale:** This pattern addresses a type mismatch between entities (city vs. airport) by applying domain knowledge about how transportation networks are conceptualized. It allows structural patterns to be applied correctly by first resolving the city to its corresponding airport, as demonstrated in Sample 4.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always, as the primary check for a symmetric connection.                   |
| 2    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | When 3.1 fails; useful for finding non-reciprocal or one-way connections. |
| 3    | 4.1        | [Negative]            | [Medium]   | [Semantic]        | As a filter to disqualify candidates that are geographically too close.      |
| 4    | 4.2        | [Positive]            | [Medium]   | [Semantic]        | As a pre-processing step when the Head entity is a city, not an airport.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it checks for the most direct, high-precision evidence: a reciprocal edge. If a flight exists from A to B, a flight from B to A is extremely likely.
- **Pattern 3.2 is ranked second** as it is the next most reliable piece of structural evidence. It proves a concrete 2-hop path, which is a strong indicator of a connection, and is essential for cases where the relationship isn't symmetric.
- **Pattern 4.1 is ranked third** because it acts as a valuable negative filter. While based on general knowledge and thus less certain than direct graph paths, it can effectively prune geographically nonsensical candidates that might otherwise look plausible.
- **Pattern 4.2 is ranked last** because it is a meta-pattern that reframes the query rather than providing direct evidence. It is a necessary step for handling city entities (like in Sample 4), but its own precision is low as it simply enables other patterns to be applied to the city's proxy airport.