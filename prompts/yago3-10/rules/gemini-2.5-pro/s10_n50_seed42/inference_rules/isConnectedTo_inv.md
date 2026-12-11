# Relation Analysis: `isConnectedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport or location) has a flight arriving from the Tail entity (an airport). This is the inverse of `isConnectedTo`, so `(Head, isConnectedTo_inv, Tail)` is equivalent to `(Tail, isConnectedTo, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Airport Candidate

**Signal:** [Negative] — This signal fires on candidates that are not airports or air travel facilities, which is inconsistent with a flight connection relation.

**Confidence:** [High] — The `isConnectedTo` relation and its inverse exclusively connect entities within an air travel network. A non-airport entity is fundamentally the wrong type.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its type, not just a literal keyword match.

**Verification Query:** Does the Tail's name and definition clearly indicate it is NOT an airport, airport terminal, or aviation-related facility?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name and description identify it as a geographical region, city (without being an airport), historical place, or other non-aviation entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`South Athens (regional unit)`): "South Athens (regional unit) is a regional administrative division located in the southern part of the Athens metropolitan area in Greece." — Correct answer contrast: `London Heathrow Terminal 1` is described as "a passenger terminal at London Heathrow Airport", which is an aviation facility.

**Rationale:** The `isConnectedTo_inv` relation describes flight routes. By definition, the origin of a flight (the Tail) must be an entity capable of dispatching flights, such as an airport or terminal. This pattern reliably filters out candidates of the wrong semantic type.

### Pattern 2.2: City Head and Terminal Tail

**Signal:** [Positive] — In the specific case where the Head is a city entity, correct Tail entities appear to be specific terminals rather than general airports.

**Confidence:** [Medium] — This pattern is highly specific and has low coverage, but it accurately describes the correct answers in the provided samples where the Head is a city (e.g., `Athens`, `Geneva`).

**Verification Type:** [Deterministic] — This pattern checks for the literal substring "Terminal" in the Tail's name, contingent on the Head not being an airport.

**Verification Query:** Does the Head's name lack the word "Airport" while the Tail's name contains the word "Terminal"?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Head entity's name does not contain "Airport" AND the Tail entity's name contains "Terminal".

**Concrete Example:**
- For `[Positive]`: Correct answer (`London Heathrow Terminal 1`): The Head is `Athens` (a city), and the Tail's name is "London Heathrow Terminal 1". — Hard Negative contrast: For the same Head, the hard negative `Linate Airport`'s name does not contain "Terminal".

**Rationale:** The dataset contains ambiguous cases where the destination is a city entity rather than a specific airport entity. In these cases, the origin (Tail) seems to be modeled at the terminal level. This pattern captures this specific modeling choice, providing a strong signal when applicable.

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal `isConnectedTo` Edge (Symmetry Heuristic)

**Signal:** [Positive] — This pattern is based on the strong tendency for flight routes to be bidirectional (symmetric). If there is a flight from the Head to the Tail, there is likely a flight from the Tail to the Head.

**Confidence:** [Medium] — This is a powerful heuristic that identifies a strong set of candidates. However, some flight routes are one-way, and many provided hard negatives are specifically examples of this asymmetry (`(Head, isConnectedTo, Tail)` exists, but `(Tail, isConnectedTo, Head)` does not). Therefore, it is not a definitive signal.

**Verification Type:** [Deterministic] — This pattern checks for the direct existence of a specific edge in the graph.

**Verification Query:** Does the Head have an `isConnectedTo` edge to the Tail?

**Where to Check:** The Head entity's list of outgoing `isConnectedTo` neighbors.

**Accept if:** The edge `(Head, isConnectedTo, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`José Joaquín de Olmedo International Airport`): The dictionary entry for the Head, `Alfonso Bonilla Aragón International Airport`, shows the edge: `- isConnectedTo -> \`José Joaquín de Olmedo International Airport\``. — Hard Negative contrast: This pattern also fires for the hard negative `El Dorado International Airport`, as the Head's dictionary also shows `- isConnectedTo -> \`El Dorado International Airport\``. This overlap is why the confidence is Medium.

**Rationale:** The query `(Head, isConnectedTo_inv, Tail)` is equivalent to `(Tail, isConnectedTo, Head)`. Assuming symmetry, this is equivalent to `(Head, isConnectedTo, Tail)`. While not perfectly reliable, this is the single most effective structural pattern for generating likely candidates, as most major flight routes are reciprocal.

### Pattern 3.2: Shared Destination Airport

**Signal:** [Positive] — If two airports (Head and Tail) both fly to a common third airport, they are part of a connected travel network, which slightly increases the likelihood of a direct connection between them.

**Confidence:** [Low] — This pattern indicates that the Head and Tail operate in a similar region or network, but it is a weak signal for a direct connection. It fires for many correct answers but also for many hard negatives, making it useful only as a secondary, confirmatory signal.

**Verification Type:** [Deterministic] — This involves a direct comparison of the neighbor lists of the Head and Tail entities.

**Verification Query:** Do the Head and the Tail share at least one common neighbor via the `isConnectedTo` relation?

**Where to Check:** The outgoing `isConnectedTo` neighbor lists for both the Head and the Tail.

**Accept if:** The set of entities `Z` such that `(Head, isConnectedTo, Z)` and the set of entities `W` such that `(Tail, isConnectedTo, W)` have a non-empty intersection.

**Concrete Example:**
- For `[Positive]`: Correct answer (`José Joaquín de Olmedo International Airport`): The Head `Alfonso Bonilla Aragón International Airport` has `- isConnectedTo -> \`Miami International Airport\``. The Tail `José Joaquín de Olmedo International Airport` also has `- isConnectedTo -> \`Miami International Airport\``. — Hard Negative contrast: The hard negative `El Dorado International Airport` also shares common neighbors like `Miami International Airport` with the Head, demonstrating the low discriminative power of this pattern.

**Rationale:** This pattern identifies a "triangle" structure `Head -> Z <- Tail`. While not a strong predictor on its own, its presence can slightly increase confidence in a candidate that has already been proposed by a higher-confidence pattern like the Symmetry Heuristic (3.1).

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The `isConnectedTo_inv` relation is well-defined within the graph's structure. The primary challenge lies in handling the explicit asymmetries in the `isConnectedTo` relation, which are observable graph properties rather than matters of external domain knowledge. The provided textual and structural signals, particularly the symmetry heuristic and type checking, are sufficient for reasoning about this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Semantic          | Always apply first to filter out candidates that are not airports.         |
| 2    | 3.1        | Positive | Medium     | Deterministic     | Apply as the primary structural heuristic to generate and score candidates. |
| 3    | 2.2        | Positive | Medium     | Deterministic     | Apply as a special-case booster when the Head is a city, not an airport.   |
| 4    | 3.2        | Positive | Low        | Deterministic     | Use as a weak, confirmatory signal or tie-breaker for candidates.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 (Non-Airport Candidate)** is ranked first because it is a high-precision negative filter based on fundamental type constraints. Eliminating invalid candidates early is most efficient.
- **Pattern 3.1 (Symmetry Heuristic)** is ranked second as it is the most powerful and broadly applicable positive signal. Although imperfect, it forms the core of the reasoning for this relation by identifying the most likely candidates.
- **Pattern 2.2 (City Head/Terminal Tail)** is ranked third because it is a highly specialized rule that resolves ambiguity in a small but consistent subset of cases. It acts as a precision-enhancing overlay on top of the main heuristic for those specific cases.
- **Pattern 3.2 (Shared Destination)** is ranked last because it has the lowest confidence and discriminative power. It provides a weak contextual signal that is only useful for adjusting scores among candidates that are otherwise similar.