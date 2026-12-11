# Relation Analysis: `livesIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (typically a person) resides in the Head entity (a geographical location). This is the inverse of the `livesIn` relation, meaning it finds entities `X` for which the triple `(X, livesIn, Head)` is true.

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Person

**Signal:** [Positive] — The `livesIn` relation almost exclusively applies to people, so candidates that are persons are strongly preferred over other entity types like organizations or buildings.

**Confidence:** [High] — This is a fundamental type constraint for the relation. Non-person entities are almost certainly incorrect.

**Verification Type:** [Semantic] — This requires interpreting the entity's description to determine if it represents a person.

**Verification Query:** Does the Tail's description identify it as a person (e.g., by mentioning a profession like "actor", "politician", "physicist"), or does the Tail have a `hasGender` property?

**Where to Look:** The Tail's description and its direct outgoing edges.

**Accept if:** The Tail's description contains a human-associated profession or role, or if the Tail has a `hasGender` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Adolf Ogi`): "Adolf Ogi is a Swiss politician and former President of Switzerland..." and has the edge `hasGender -> male`. — Hard Negative contrast: `Merlin Entertainments` (Hard Negative for `Manchester` query): "Merlin Entertainments is a British-based company...". It is not a person and lacks a `hasGender` edge.

**Rationale:** This pattern acts as a crucial type filter. The `livesIn` relation connects a resident (person) to a location. Entities like companies, organizations, or landmarks are `locatedIn` a place, but they do not `liveIn` it. This pattern correctly identifies valid candidate types.

---

## 3. Structural Patterns

### Pattern 3.1: Lives in a Sub-Location of the Head

**Signal:** [Positive] — This pattern leverages the hierarchical nature of geography.

**Confidence:** [High] — If a person lives in a city, they also live in the state and country containing that city. This is a logically sound inference.

**Verification Type:** [Deterministic] — This is a direct check of a 2-hop path in the graph.

**Verification Query:** Does the Tail have a `livesIn` edge to a location `Z` which in turn has an `isLocatedIn` edge to the Head?

**Where to Check:** The Tail's outgoing `livesIn` edges and the neighbors of those locations.

**Accept if:** A path `Tail --livesIn--> Z` and `Z --isLocatedIn--> Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`David Campos` for query `(California, ...)`): `- livesIn -> \`San Francisco\``. The `California` entity has the edge `- isLocatedIn_inv -> \`San Francisco\``, which confirms the path `(San Francisco, isLocatedIn, California)`. — Hard Negative contrast: The hard negatives for the `California` query (e.g., `Larry Page`) also satisfy this condition, as they live in cities within California. This indicates the pattern is high-recall and correct, but that some hard negatives are noisy (i.e., are actually correct answers not in the ground truth). The pattern remains valid because it correctly identifies a true hierarchical relationship.

**Rationale:** This pattern formalizes the common-sense rule of geographic containment. It is a very reliable way to infer residency in a larger area (e.g., state) from a known residency in a smaller area (e.g., city).

### Pattern 3.2: Explicitly Lives in a Different Location

**Signal:** [Negative] — This pattern identifies candidates known to live elsewhere, which is strong evidence against them living in the Head location.

**Confidence:** [High] — An explicit `livesIn` edge to a different, non-overlapping location is a strong disqualifier, assuming a person has one primary residence.

**Verification Type:** [Deterministic] — This is a direct check of the Tail's outgoing `livesIn` edges.

**Verification Query:** Does the Tail have an outgoing `livesIn` edge to a location `Z`, where `Z` is not the Head and is not a sub-location of the Head?

**Where to Check:** The Tail's outgoing `livesIn` edges.

**Accept if:** The Tail has an edge `livesIn -> Z`, where `Z` is a location entity, `Z` is not the Head, and there is no `(Z, isLocatedIn, Head)` path.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Lois Capps` for query `(Montecito, California, ...)`): `- livesIn -> \`Santa Barbara, California\``. `Santa Barbara, California` is a distinct location from `Montecito, California`. — Correct answer contrast: `Rob Lowe` (correct answer for the same query) has no `livesIn` edges in the provided data, so this negative condition does not fire.

**Rationale:** This pattern is highly precise for disqualification. If the knowledge graph contains a specific residence for a person, it is strong evidence against them living in a different, non-hierarchically related location. This is particularly effective for distinguishing between residents of nearby but distinct towns.

### Pattern 3.3: Candidate is a Leader of the Head Location

**Signal:** [Positive] — Political leaders of a specific jurisdiction are very likely to reside within it.

**Confidence:** [High] — Roles like mayor, governor, or local representative usually have residency requirements and a strong practical connection to the location.

**Verification Type:** [Deterministic] — This checks for a direct `isLeaderOf` edge between the candidate and the Head.

**Verification Query:** Does the Tail have an `isLeaderOf` edge pointing to the Head location?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** The Tail has an edge `isLeaderOf -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Stephen Harper` for query `(Calgary, ...)`): `- isLeaderOf -> \`Calgary\``. — Hard Negative contrast: `Frank Oberle, Jr.` (Hard Negative for the same query) has `- isLeaderOf -> \`Peace River, Alberta\``, which is not Calgary.

**Rationale:** This pattern leverages a different semantic relationship (`isLeaderOf`) that strongly implies the `livesIn` relationship. It is a powerful and reliable heuristic for politicians.

### Pattern 3.4: Graduated from an Institution in the Head Location

**Signal:** [Positive] — People sometimes remain in the city or area where they attended a university.

**Confidence:** [Medium] — This connection is plausible but not guaranteed, as many people move after graduation. It serves as a good signal when stronger evidence is absent.

**Verification Type:** [Deterministic] — This is a check for a 2-hop path in the graph.

**Verification Query:** Does the Tail have a `graduatedFrom` edge to an institution `Z` which has an `isLocatedIn` edge to the Head?

**Where to Check:** The Tail's `graduatedFrom` neighbors and their `isLocatedIn` neighbors.

**Accept if:** A path `Tail --graduatedFrom--> Z` and `Z --isLocatedIn--> Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ruth Dreifuss` for query `(Geneva, ...)`): `- graduatedFrom -> \`University of Geneva\``. The `Geneva` entity has the edge `- isLocatedIn_inv -> \`University of Geneva\``, confirming that the university is located in Geneva. — Hard Negative contrast: `Francis Schaeffer` (Hard Negative for the same query) has no `graduatedFrom` edge in the provided data.

**Rationale:** Attending a major institution like a university creates a significant tie to a location, making it more likely that the person lived there at some point and may continue to do so.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Affluent Area Resident Profile

**Signal:** [Positive] — This pattern uses world knowledge about sociology and wealth to connect high-profile individuals to known affluent areas.

**Confidence:** [Low] — This is a heuristic correlation and not a deterministic rule. It is best used as a fallback when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head described as a known affluent or exclusive area, and is the Tail described as a high-profile celebrity, artist, or business mogul?

**Where to Apply:** The descriptions of the Head and Tail entities.

**Accept if:** The Head's description contains keywords like "affluent," "luxurious," or "upscale," and the Tail's description indicates they are a major celebrity, actor, musician, or business leader.

**Concrete Example:**
- For `[Positive]`: Principle: "High-net-worth individuals, particularly celebrities, often reside in well-known exclusive communities." — Correct answer type: For the query `(Montecito, California, ...)` (whose description notes it is an "affluent and picturesque community"), candidates like `Oprah Winfrey` ("media mogul, talk show host, actress") fit the profile of a typical resident. — Hard Negative contrast: Candidates for this location like `Lois Capps` ("former American politician") are public figures, but their primary association is with a political career, not the celebrity/mogul lifestyle strongly associated with Montecito.

**Rationale:** This pattern provides a plausible, non-graph-based signal for cases where the knowledge graph is sparse. For certain well-known locations, the *type* of person who lives there is a feature in itself. This is useful for queries like Sample 6, where correct answers have no direct structural links.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first; an explicit `livesIn` edge elsewhere is a strong veto. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | If a candidate lives in a sub-part of the Head, it's a very strong signal. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | As a fundamental type check; non-person candidates are invalid.            |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | When the candidate is a political leader of the Head location.             |
| 5    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | When stronger signals are absent, use educational history as a tie.        |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback heuristic when the graph is sparse and no other signals fire. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2** is ranked first because having explicit knowledge of a different residence is the strongest possible negative evidence and should override any positive heuristic.
- **Pattern 3.1** is ranked second as it's based on an explicit `livesIn` edge and logical geographic hierarchy, making it extremely reliable positive evidence.
- **Pattern 2.1** is ranked third. It's a fundamental type check that filters out invalid candidates. It's ranked below the explicit `livesIn` patterns because the latter are more discriminative among valid person candidates.
- **Pattern 3.3** is ranked fourth. Being a leader of a location is a very strong indicator of residence, but it is a proxy relationship that can be overruled by direct `livesIn` evidence (as seen in Sample 6).
- **Pattern 3.4** is ranked fifth because attending a university in a location is a weaker indicator of current residence than a political role.
- **Pattern 4.1** is ranked last as it is a soft, correlational heuristic based on general knowledge, intended only as a fallback when more concrete textual or structural evidence is unavailable.