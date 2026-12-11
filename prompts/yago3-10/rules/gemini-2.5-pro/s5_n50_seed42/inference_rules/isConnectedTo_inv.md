# Relation Analysis: `isConnectedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (an airport) has a flight route *to* the Head entity (an airport or a location containing an airport). This is the inverse of `isConnectedTo`, so `(Head, isConnectedTo_inv, Tail)` is equivalent to `(Tail, isConnectedTo, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Invalid Tail Type

**Signal:** [Negative] — This relation connects airports, so a candidate that is not an airport is invalid.

**Confidence:** [High] — The `isConnectedTo` relation and its inverse exclusively model connections between airports or airport-like entities (terminals, airbases).

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its type, as there is no explicit type tag.

**Verification Query:** Is the Tail entity a city, person, or any other type that is not an airport, aerodrome, or airport terminal?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name does not contain "Airport", "Aerodrome", "Terminal", or similar keywords, and its description identifies it as a non-airport entity type (e.g., a city, a company).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Frankfurt`): "Description: Frankfurt is a major financial hub in Germany, home to the European Central Bank and numerous multinational corporations." — Correct answer contrast: The entity `Dallas/Fort Worth International Airport` is described as a "major international airport" and its name contains "Airport".

**Rationale:** This is a fundamental type constraint. The `isConnectedTo` relation describes flight routes, which exist between aviation facilities. Any other entity type is logically excluded. This pattern serves as a high-precision filter to remove invalid candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Apparent Symmetry

**Signal:** [Positive] — The existence of a flight from the Head to the Tail is a strong indicator of a return flight from the Tail to the Head.

**Confidence:** [Medium] — While many flight routes are bidirectional, this is not universally true, as some routes may be seasonal, circular, or asymmetrically represented in the data. Sample 5 shows a case where this heuristic fails (`Martinique Aimé Césaire International Airport`).

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge in the graph.

**Verification Query:** Does an `isConnectedTo` edge exist from the Head entity to the Tail entity?

**Where to Check:** The Head entity's neighbor list for an outgoing `isConnectedTo` edge.

**Accept if:** The Head's neighbor list contains an entry `- isConnectedTo -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hong Kong International Airport`): In the context of query `(Meixian Airport, isConnectedTo_inv, ?)`, the `Meixian Airport` dictionary shows: "- isConnectedTo -> `Hong Kong International Airport`" — Hard Negative contrast: For the hard negative `Kunming Changshui International Airport`, the `Meixian Airport` dictionary has no corresponding `- isConnectedTo -> `Kunming Changshui International Airport`` edge.

**Rationale:** The `isConnectedTo` relation in this knowledge graph is largely, but not perfectly, symmetric. Observing the `(Head, isConnectedTo, Tail)` edge is a very strong heuristic for the inverse `(Tail, isConnectedTo, Head)` relationship. This pattern has high coverage and is correct in the vast majority of cases (e.g., Samples 2 and 3). Its confidence is Medium only because of observed asymmetric exceptions.

### Pattern 3.2: Connection via City Proxy

**Signal:** [Positive] — If the Head is a city, it acts as a proxy for the main airport located within it. The connection logic then applies to that airport.

**Confidence:** [Medium] — This is a necessary pattern to handle queries where the head is a location, but its precision is limited by the ambiguity of the underlying connection, as seen in the difficult Sample 4.

**Verification Type:** [Semantic] — This pattern requires identifying the Head's type and finding a specific related entity before checking the connection.

**Verification Query:** Is the Head a non-airport entity (e.g., a city) that has an `isLocatedIn_inv` edge to an airport `X`, and does the Tail entity have an `isConnectedTo` edge to `X`?

**Where to Check:** The Head's neighbors for an `isLocatedIn_inv` edge to find the proxy airport `X`, then the Tail's neighbors for an `isConnectedTo` edge to `X`.

**Accept if:** An airport `X` exists where `(X, isLocatedIn, Head)` is true, and the edge `(Tail, isConnectedTo, X)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Linate Airport`): For query `(Frankfurt, isConnectedTo_inv, ?)`, the `Frankfurt` entity has neighbor `- isLocatedIn_inv -> Frankfurt Airport`. The candidate `Linate Airport` has neighbor `- isConnectedTo -> Frankfurt Airport`. — Hard Negative contrast: A candidate like `Blue Grass Airport` has no listed connection to `Frankfurt Airport` in its dictionary, so the pattern would not fire.

**Rationale:** Some queries use a geographic location (a city) as the Head instead of a specific airport. In these cases, the query's intent is to find connections to the airport serving that city. This pattern formalizes the two-step process: first, find the airport associated with the city (`Frankfurt` -> `Frankfurt Airport`), and second, check for a connection to that airport. This is the only way to interpret Sample 4.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided textual and structural signals, particularly the strong (though imperfect) symmetry of the `isConnectedTo` relation, are the primary drivers for this task. General knowledge principles like geographic proximity or hub-spoke models do not provide consistent discriminative power, as the hard negatives are often chosen to be plausible along these axes. The core of the problem lies in the specific connectivity of the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always, as a primary filter to eliminate fundamentally incorrect candidates. |
| 2    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | When the Head entity is an airport. This is the most common and powerful rule. |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | When the Head entity is a non-airport location (e.g., a city).             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-precision negative filter based on a fundamental type constraint of the relation. Eliminating candidates that are not airports is the most reliable first step.
- **Pattern 3.1 is ranked second** as it is the primary mechanism for solving the query in the most common case (where the head is an airport). It leverages the strong "apparent symmetry" in the data, which provides high recall and good precision.
- **Pattern 3.2 is ranked third** because it is a special-case handler for an edge case seen in the data (a city as the head). It adapts the logic of Pattern 3.1 for this scenario. It is ranked lower because it is less frequently applicable and its performance on the single available sample (Sample 4) is mixed, indicating lower overall confidence than the main pattern.