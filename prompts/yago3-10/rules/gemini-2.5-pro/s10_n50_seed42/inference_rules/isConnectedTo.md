# Relation Analysis: `isConnectedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity (an airport) has scheduled flights to the Tail entity (another airport or a nearby city).

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is an Airport

**Signal:** [Positive] — This is a strong type constraint, as the relation almost always connects two airports.

**Confidence:** [High] — The vast majority of connections are between entities identifiable as airports, with only specific exceptions.

**Verification Type:** [Deterministic] — This is a check for specific keywords in the entity's name.

**Verification Query:** Does the Tail's name contain the word "Airport", "Airstrip", "Airbase", or "CFB"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Burgas Airport`): "Burgas **Airport**" — Hard Negative contrast: In Sample 7, the correct answers are cities like `Austin, Texas`, which do not contain these keywords and would not fire this pattern, demonstrating how this pattern helps distinguish between the two modes of this relation.

**Rationale:** This pattern identifies the most common and primary meaning of the relation: a flight connection between two airports. It serves as a fundamental type check. While there are exceptions (see Pattern 2.2), this holds true for most queries.

### Pattern 2.2: Candidate is a City for General Aviation Head

**Signal:** [Positive] — This pattern correctly identifies the special case where a smaller, non-commercial airport is connected to regional cities rather than other airports.

**Confidence:** [High] — This is a very specific and accurate pattern for a known exception class, as demonstrated by Sample 7.

**Verification Type:** [Semantic] — It requires interpreting the Head's description to classify it as "general aviation" and confirming the Tail is a city.

**Verification Query:** Does the Head's description contain phrases like "general aviation" or "corporate aircraft", AND does the Tail's name and description indicate it is a city and not an airport?

**Where to Look:** The Head's description, and the Tail's name and description.

**Accept if:** The Head is described as serving general/corporate aviation, and the Tail is confirmed to be a city.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Austin, Texas`): Head `Addison Airport` description contains "serving general aviation and corporate aircraft." The Tail `Austin, Texas` is a city. — Hard Negative contrast: The candidate `George Bush Intercontinental Airport` is an airport, not a city, so it fails the second condition of the query.

**Rationale:** This pattern handles the distinct use case shown in Sample 7, where a general aviation airport's connections are to cities within its region. It complements Pattern 2.1 by providing a rule for the main exception.

---

## 3. Structural Patterns

### Pattern 3.1: Co-located Airports

**Signal:** [Negative] — It is highly improbable for scheduled flights to exist between two different airports located in the same city.

**Confidence:** [High] — This is a strong and reliable exclusion rule based on the practicalities of air travel.

**Verification Type:** [Deterministic] — This pattern checks for a shared, specific `isLocatedIn` edge to a city entity.

**Verification Query:** Do the Head and the Tail share a common neighbor via the `isLocatedIn` relation, where that neighbor is a city?

**Where to Check:** The `isLocatedIn` edges for both the Head and the Tail.

**Accept if:** An entity `C` exists such that `(Head, isLocatedIn, C)` and `(Tail, isLocatedIn, C)` are both in the graph, and `C` is a city.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Belize City Municipal Airport`): Head `Philip S. W. Goldson International Airport` has neighbor `- isLocatedIn -> \`Belize City\``. The hard negative `Belize City Municipal Airport` has neighbor `- isLocatedIn -> \`Belize City\``. The pattern fires, providing a strong negative signal. — Correct answer contrast: A correct answer like `Caye Caulker Airport` is located on Caye Caulker, not Belize City, so the pattern does not fire.

**Rationale:** This pattern captures a real-world constraint: airports in the same city are not connected by flights. It is a highly precise negative signal useful for pruning otherwise plausible candidates, as seen in Sample 6.

### Pattern 3.2: Shared Regional Hub and Geography

**Signal:** [Positive] — Airports within the same regional cluster (e.g., same state or small country) that both connect to a common regional hub are very likely to be connected to each other.

**Confidence:** [High] — This pattern effectively models regional flight networks, which are often structured as a dense cluster of smaller airports around a larger hub.

**Verification Type:** [Semantic] — It requires checking for a shared location and a shared hub, which involves combining information from multiple edges.

**Verification Query:** Do the Head and Tail share a common, specific geographic location (e.g., a state or province via `isLocatedIn`), AND do they both have an `isConnectedTo` or `isConnectedTo_inv` edge to a common airport that is also in that same location?

**Where to Check:** `isLocatedIn`, `isConnectedTo`, and `isConnectedTo_inv` neighbors of the Head and Tail.

**Accept if:** A common location `L` and a common hub `H` exist, and `H` is also located in `L`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bedourie Airport` for head `Toowoomba Airport`): `Bedourie Airport` has `- isLocatedIn -> \`Queensland\``. `Toowoomba Airport`'s description places it in "Queensland". Both have `isConnectedTo_inv` edges to `Brisbane Airport`, which is also in Queensland. — Hard Negative contrast: `Melbourne Airport` is not in Queensland, so it fails the shared geography condition, even though it shares the `Brisbane Airport` hub.

**Rationale:** This pattern is more precise than a simple common neighbor check because it adds a geographical constraint. It correctly identifies the tightly-knit regional network in Sample 2 (Queensland airports) and discriminates against airports outside that region.

### Pattern 3.3: Common Hub Airport (Triangle Closure)

**Signal:** [Positive] — If two airports are both connected to a third airport (a hub), they are more likely to be connected to each other.

**Confidence:** [Medium] — This pattern has high recall and is a good general indicator of affinity, but it is not very precise, as many hard negatives also share common hubs with the head entity.

**Verification Type:** [Semantic] — It involves finding a common entity in the neighbor lists of the Head and Tail.

**Verification Query:** Do the Head and the Tail share at least one common neighbor via the `isConnectedTo` or `isConnectedTo_inv` relation?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The intersection of the Head's neighbors and the Tail's neighbors is not empty.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Burgas Airport` for head `Poznań–Ławica Airport`): They share multiple common neighbors, including `Copenhagen Airport`. `Poznań–Ławica Airport` has `- isConnectedTo_inv -> \`Copenhagen Airport\`` and `Burgas Airport` has `- isConnectedTo_inv -> \`Copenhagen Airport\``. — Hard Negative contrast: This pattern also fires for many hard negatives (e.g., `Faro Airport` for the same query), which is why its confidence is Medium. It suggests a connection is plausible but not certain.

**Rationale:** This pattern models the common "triangle closure" property in networks. While not always precise enough to be the sole deciding factor, its presence is a significant positive signal, especially when more specific patterns do not apply.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Proximity for Regional Travel

**Signal:** [Positive] — For smaller, non-international airports that connect to cities, the destinations are almost always within the same or an adjacent geographic region (e.g., state).

**Confidence:** [Medium] — This is a strong heuristic for the specific case of general aviation or regional airports where structural data is sparse, as seen in Sample 7.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is a non-international/general aviation airport and the Tail is a city, are the Head and Tail located in the same or adjacent administrative regions (e.g., US states)?

**Where to Apply:** Use entity descriptions and `isLocatedIn` relations to determine the locations (e.g., state, country) of the Head and Tail. This pattern is a fallback for cases like Sample 7.

**Accept if:** The Head and Tail are in close geographic proximity (e.g., same state, neighboring state).

**Concrete Example:**
- For `[Positive]`: Principle: "General aviation airports facilitate regional travel to nearby urban centers." — Correct answer type: For `Addison Airport` (in Addison, Texas), correct answers like `Austin, Texas` and `Houston` are in the same state, while `Shreveport, Louisiana` and `Oklahoma City` are in adjacent states. — Hard Negative contrast: Hard negatives like `New York City` and `Los Angeles` are geographically distant and not plausible destinations for regional travel from Dallas.

**Rationale:** This pattern applies real-world knowledge about the function of different airport types. It explains why, for a general aviation airport, nearby cities are correct candidates while distant ones are not, providing a crucial signal when structural graph information is absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; a strong, precise rule for disqualifying co-located airports.    |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | When the Head is a general aviation airport; identifies city destinations. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | For all other cases; ensures the Tail is an airport.                       |
| 4    | 3.2        | [Positive] | [High]     | [Semantic]        | When Head and Tail are airports; checks for shared regional network structure. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback for general aviation heads; uses geography to rank city candidates. |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | General fallback; suggests affinity if candidates share any hub.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic negative rule. If two airports are in the same city, they are almost never connected.
- **Pattern 2.2** is ranked second because it correctly identifies the specific context and answer type for the exceptional "general aviation" case (Sample 7), which would be misclassified by other patterns.
- **Pattern 2.1** is ranked third as the primary type-check for the dominant airport-to-airport connection type. It's fundamental but less specific than the exception-handler in 2.2.
- **Pattern 3.2** is ranked fourth because it's a powerful structural signal that leverages both connectivity and geography, making it more precise than a simple common neighbor check.
- **Pattern 4.1** is ranked fifth as a necessary fallback for the general aviation case, providing the geographic reasoning that structural patterns cannot when graph data is sparse.
- **Pattern 3.3** is ranked last because it is the most general and least precise structural signal. It has high recall but often fires for hard negatives, making it best used as a final, low-weight signal of plausibility.