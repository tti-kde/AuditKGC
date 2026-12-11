# Relation Analysis: `isConnectedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport) has scheduled flights to the Tail entity (an airport).

---

## 2. Textual Patterns

### Pattern 2.1: Airport Entity Type

**Signal:** [Positive] — This is a fundamental type constraint; the relation only holds between airport entities.

**Confidence:** [High] — All provided samples, both correct and negative, are airports. This pattern serves as a crucial filter for any candidate that is not an airport.

**Verification Type:** [Semantic] — This requires interpreting the name or description, as not all airport entities may have "Airport" in their name (e.g., `Orly`).

**Verification Query:** Does the Tail's name or description identify it as an airport?

**Where to Look:** The entity name and its description text.

**Accept if:** The entity name contains the word "Airport", or its description contains phrases like "airport", "airfield", or "transportation hub" in the context of aviation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Madrid–Barajas Airport`): "Madrid–Barajas Airport is the main international airport serving Madrid, Spain." — Hard Negative contrast: A hypothetical candidate like `Madrid` (the city) would not have a description identifying it as an airport and would be filtered out.

**Rationale:** The `isConnectedTo` relation in this context specifically models flight connections between airports. Any entity that is not an airport cannot be a valid tail for this relation. This pattern acts as a foundational type check.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Connection Exists

**Signal:** [Positive] — If a flight exists from the Tail to the Head, it is highly probable that a return flight exists from the Head to the Tail.

**Confidence:** [High] — This pattern correctly identifies all 5 correct answers. While it also fires for 2 hard negatives, its precision is extremely high, making it the most important predictive signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have an `isConnectedTo_inv` edge from the Tail?

**Where to Check:** The Head entity's neighbor list for incoming `isConnectedTo` edges (represented as `isConnectedTo_inv`).

**Accept if:** The Head's neighbor list contains the entry `isConnectedTo_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Madrid–Barajas Airport`): The `Federico García Lorca Airport` entity dictionary entry contains `- isConnectedTo_inv -> \`Madrid–Barajas Airport\``. — Hard Negative contrast: For the hard negative `Almería Airport`, the `Federico García Lorca Airport` entity dictionary does not contain the entry `- isConnectedTo_inv -> \`Almería Airport\``.

**Rationale:** Air travel routes are very often bidirectional. The existence of the inverse relation `(Tail, isConnectedTo, Head)` is a very strong indicator that the queried relation `(Head, isConnectedTo, Tail)` also exists.

### Pattern 3.2: Co-location in Same Country

**Signal:** [Positive] — Airports within the same country are more likely to have direct connections (domestic flights) than with airports in other countries.

**Confidence:** [Medium] — This pattern supports 4 out of 5 correct answers. However, it fails for international connections (e.g., `London City Airport`) and also fires for several hard negatives that are also in Spain.

**Verification Type:** [Semantic] — This requires finding a shared "country" entity by traversing `isLocatedIn` edges, which may be multi-hop or require name matching.

**Verification Query:** Do the Head and the Tail share a common neighbor via the `isLocatedIn` relation that represents a country?

**Where to Check:** The `isLocatedIn` neighbors of both the Head and the Tail.

**Accept if:** There exists an entity `C` (e.g., `Spain`) such that the graph contains `(Head, isLocatedIn, C)` and `(Tail, isLocatedIn, C)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Madrid–Barajas Airport`): `Federico García Lorca Airport` is in Spain. The `Madrid–Barajas Airport` dictionary entry shows `- isLocatedIn -> \`Spain\``. They share a country. — Hard Negative contrast: For the hard negative `Incheon International Airport`, its dictionary entry shows it is in South Korea, so it does not share a country with the Head.

**Rationale:** Domestic air travel networks are typically denser than international ones. Sharing a country provides a strong, though not perfect, signal that a connection is plausible.

### Pattern 3.3: Shared Network (Common Neighbors)

**Signal:** [Positive] — Airports that are both connected to a common set of other airports are part of a similar travel network, increasing the likelihood they are connected to each other.

**Confidence:** [Medium] — A very low number of common neighbors is a strong negative signal (e.g., for `Incheon International Airport`). However, a high number of common neighbors is not a guarantee of a connection, as shown by the hard negative `Almería Airport` which has a high Jaccard score.

**Verification Type:** [Semantic] — The raw count or Jaccard score requires interpretation; a very low score is more informative (as a negative signal) than a high score.

**Verification Query:** Do the Head and the Tail share one or more common neighbors?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The set of neighbors for the Head and the set of neighbors for the Tail have a non-empty intersection.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Melilla Airport`): Has a Jaccard overlap of 0.200 with the Head, sharing neighbors like `Barcelona–El Prat Airport` and `Madrid–Barajas Airport`. `Federico García Lorca Airport` has `- isConnectedTo_inv -> \`Barcelona–El Prat Airport\`` and `Melilla Airport` has `- isConnectedTo -> \`Barcelona–El Prat Airport\``. — Hard Negative contrast: `Incheon International Airport` has a Jaccard overlap of only 0.006, sharing only one neighbor (`Madrid–Barajas Airport`) out of many, indicating they operate in different networks.

**Rationale:** This pattern is a proxy for network proximity. A low overlap suggests the airports serve different regions or airline networks, making a direct connection less likely.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Plausibility (Continental)

**Signal:** [Positive] — Flight connections are far more common between airports on the same continent than between airports on different continents, especially for non-major hubs.

**Confidence:** [Medium] — This is a strong heuristic for pruning geographically implausible candidates. It holds for most standard routes but may fail for unique long-haul flights or routes involving territories on different continents belonging to the same country.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Are the Head and Tail airports located on the same continent?

**Where to Apply:** Use the location information in entity names and descriptions (e.g., "Spain", "South Korea") to infer their respective continents (Europe, Asia).

**Accept if:** Based on general geographic knowledge, the cities/countries of the Head and Tail airports are on the same continent.

**Concrete Example:**
- For `[Positive]`: Principle: "Intra-continental flights are more common than inter-continental flights." — Correct answer type: `Federico García Lorca Airport` (Europe) and `London City Airport` (Europe) are both in Europe, making a connection plausible. — Hard Negative contrast: `Incheon International Airport` (Asia) is on a different continent from the Head. A direct flight from a smaller Spanish airport to South Korea is statistically less likely than to another European capital.

**Rationale:** This pattern uses high-level geographic knowledge to assess the base likelihood of a connection. It is particularly effective at filtering out candidates that are structurally plausible (e.g., share a hub connection to a global hub like Madrid) but geographically distant and thus unlikely to have a direct point-to-point flight from a smaller airport.

### Pattern 4.2: Competing Ground Transport

**Signal:** [Negative] — A direct flight is less likely to exist between two smaller, non-hub airports that are very close geographically, as faster or cheaper ground transport options (rail, road) are often preferred.

**Confidence:** [Low] — This is a nuanced heuristic that is difficult to apply universally, as many short-haul flights exist. However, it can help explain specific hard negatives where structural and other geographic signals would otherwise predict a connection.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Are the Head and Tail airports located in cities that are close enough for ground transport to be a competitive alternative?

**Where to Apply:** Use location information from entity descriptions to identify the cities served. Apply general knowledge about geography and transportation networks to assess if the distance is short enough (e.g., < 200km) to make a flight unlikely.

**Accept if:** The Head and Tail airports serve cities that are in very close geographic proximity by land.

**Concrete Example:**
- For `[Negative]`: Principle: "For short distances between non-hubs, ground transport often replaces air travel." — Hard Negative type: `Almería Airport` is a hard negative for `Federico García Lorca Airport`. Both are relatively small airports in Andalusia, Spain, approximately 165km apart. This short distance makes driving or train travel a strong alternative, potentially making a flight route economically unviable. — Correct answer contrast: Correct answers like `Madrid–Barajas Airport` or `Palma de Mallorca Airport` (separated by sea) are far enough away that flying is the most practical option.

**Rationale:** This pattern captures an economic reality of transportation networks that is not present in the graph structure itself. It provides a potential explanation for "missing" edges between structurally and geographically similar airports, like the `Almería` hard negative.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; this is the strongest positive signal.                 |
| 2    | 2.1        | [Positive]            | [High]     | [Semantic]        | As a fundamental filter; candidates that are not airports should be rejected. |
| 3    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | To prune geographically implausible (inter-continental) candidates.        |
| 4    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | To favor candidates within the same country (domestic flights).            |
| 5    | 3.3        | [Positive]            | [Medium]   | [Semantic]        | To assess network similarity; a very low score is a strong negative signal. |
| 6    | 4.2        | [Negative]            | [Low]      | [Semantic]        | As a final check to disqualify candidates that are "too close" by land.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic check for a structural feature (the inverse relation) that has extremely high precision for this quasi-symmetric relation.
- **Pattern 2.1** is ranked second as it's a fundamental type constraint. A candidate must be an airport.
- **Pattern 4.1** is next, providing a broad, common-sense geographic filter that is effective at eliminating many poor candidates early.
- **Pattern 3.2** is a more specific version of geographic filtering, useful for identifying likely domestic connections, but ranked lower because it incorrectly penalizes international flights.
- **Pattern 3.3** is ranked fifth because the common neighbor signal is noisy; while useful for identifying candidates in completely different networks, it is not reliable as a primary positive signal.
- **Pattern 4.2** is ranked last because it is the most speculative and context-dependent pattern, intended only to explain specific, tricky hard negatives that other patterns fail to resolve.