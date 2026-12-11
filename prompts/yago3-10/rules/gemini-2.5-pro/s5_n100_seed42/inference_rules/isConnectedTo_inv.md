# Relation Analysis: `isConnectedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport or location) has an incoming flight connection from the Tail entity (an airport).

---

## 2. Textual Patterns

### Pattern 2.1: Airport Name Convention

**Signal:** [Positive] — This pattern enforces a strong type constraint, as entities connected by flights are almost always airports, terminals, or military air bases.

**Confidence:** [High] — The naming convention for airports (containing "Airport", "Terminal", "Aerodrome", etc.) is very consistent and reliable for identifying the correct type of entity.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity's name.

**Verification Query:** Does the Tail's name contain the substring "Airport", "Aerodrome", or "Terminal"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Wabush Airport`): "Wabush Airport" — Hard Negative contrast: A hypothetical candidate like `Frankfurt` (the city) would not fire this pattern, as its name lacks an airport-specific keyword. All provided hard negatives are also airports, so this pattern acts as a type filter rather than a ranker among them.

**Rationale:** The `isConnectedTo` relation and its inverse exclusively connect aviation facilities. Any candidate that is not an airport, terminal, or air base is invalid. This pattern serves as a fundamental type check.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Connection

**Signal:** [Positive] — The presence of a symmetric `isConnectedTo` edge indicates a reciprocal flight route, which is extremely common and a very strong signal for this relation.

**Confidence:** [High] — In the sample data, this pattern holds for the vast majority of correct answers where the head is an airport and is almost never present for hard negatives, indicating high precision.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail, which is a direct graph lookup.

**Verification Query:** Does the Head have an `isConnectedTo` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge `isConnectedTo -> \`\_\_Tail_Name\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hong Kong International Airport`): In the context of query `(Meixian Airport, isConnectedTo_inv, ?)`, the dictionary for `Meixian Airport` shows: `- isConnectedTo -> \`\_\_Hong Kong International Airport\`` — Hard Negative contrast: For the same query, the dictionary for `Meixian Airport` does not contain an edge `isConnectedTo -> \`\_\_Kunming Changshui International Airport\``.

**Rationale:** The `isConnectedTo` relation is largely symmetric in this dataset (if A flies to B, B often flies to A). Therefore, finding the forward relation `(Head, isConnectedTo, Tail)` is a powerful predictor for the inverse relation `(Head, isConnectedTo_inv, Tail)`.

### Pattern 3.2: Connection via Proxied Airport (for City Heads)

**Signal:** [Positive] — This pattern handles cases where the Head is a location (like a city) by finding the actual airport within that location and checking for a connection to it.

**Confidence:** [Medium] — This pattern is essential for covering cases with non-airport heads (like Sample 4), but it can also fire for some hard negatives, as major hubs are connected to many other airports. Its precision is lower than the direct symmetric connection.

**Verification Type:** [Deterministic] — This involves two direct graph lookups: one for the `isLocatedIn_inv` edge from the Head and one for the `isConnectedTo` edge from the Tail.

**Verification Query:** Does the Head have an `isLocatedIn_inv` edge to an entity `A`, and does the Tail have an `isConnectedTo` edge to that same entity `A`?

**Where to Check:** The Head's neighbor list for an `isLocatedIn_inv` edge, and the Tail's neighbor list for an `isConnectedTo` edge.

**Accept if:** An entity `A` exists such that `(Head) -isLocatedIn_inv-> (A)` and `(Tail) -isConnectedTo-> (A)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Linate Airport`): For query `(Frankfurt, isConnectedTo_inv, ?)`, the `Frankfurt` dictionary has `- isLocatedIn_inv -> \`\_\_Frankfurt Airport\``. The `Linate Airport` dictionary has `- isConnectedTo -> \`\_\_Frankfurt Airport\``. — Hard Negative contrast: For the same query, the `Blue Grass Airport` dictionary does not contain an edge `isConnectedTo -> \`\_\_Frankfurt Airport\``.

**Rationale:** When the query head is a city, the `isConnectedTo` relation is implicitly proxied through the main airport(s) located in that city. This pattern correctly models that indirection.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic and Hub Principle

**Signal:** [Positive] — This pattern leverages the real-world logic of airline networks, where flights connect geographically close locations or link smaller airports to major hubs.

**Confidence:** [Low] — This is a useful heuristic for pruning unlikely candidates but is not precise. Many geographically plausible connections may not exist, and major hubs are connected to so many places that this rule has low discriminative power on its own.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of geography and aviation networks, is it plausible for a flight to exist from the Tail to the Head?

**Where to Apply:** The entity names and descriptions of the Head and Tail to understand their location and status (regional vs. international hub).

**Accept if:** The Head and Tail are either in the same country or region, or at least one of the two is a major international hub airport capable of long-haul flights.

**Concrete Example:**
- For `[Positive]`: Principle: "Air routes connect regional airports or link them to major hubs." — Correct answer type: For the query `(St. Anthony Airport, isConnectedTo_inv, ?)`, the correct answer `Wabush Airport` is also a regional airport in Eastern Canada, making the connection geographically logical. — Hard Negative contrast: A hypothetical candidate like `Meixian Airport` (a regional airport in China) would be an extremely unlikely connection for `St. Anthony Airport`, as neither is a major international hub and they are on different continents.

**Rationale:** This pattern provides a common-sense check that is useful when structural graph data is sparse or ambiguous. It helps filter out candidates that are structurally plausible (e.g., share a neighbor with the head) but geographically nonsensical.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Head is an airport; this is the most precise signal.              |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When the Head is a location (e.g., a city) and not an airport.             |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always, as a fundamental type-check to ensure the candidate is an airport. |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback or for pruning when structural signals are weak or absent.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is the most precise and reliable positive signal for the most common case (airport-to-airport). It has near-perfect precision in the samples.
- **Pattern 3.2 is ranked second** because it is essential for handling the special case where the head is a city. While less precise than 3.1, it provides crucial coverage for a distinct query type.
- **Pattern 2.1 is ranked third** as it's a high-confidence, deterministic type filter. While it doesn't rank candidates that are already airports, it's a critical prerequisite for all other patterns and is more reliable than general knowledge.
- **Pattern 4.1 is ranked last** because it is a low-confidence, semantic heuristic. It is useful for providing a signal when structured data is unavailable but is too general to be a primary discriminator compared to the concrete graph patterns.