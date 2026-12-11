# Relation Analysis: `happenedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location where the Tail, an event, took place.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains Head Name

**Signal:** [Positive] — An event being explicitly named after a location is a very strong indicator that the event occurred there.

**Confidence:** [High] — This is a direct toponymical reference. While not always present, when it is, it's highly reliable.

**Verification Type:** [Deterministic] — This is a straightforward substring match between the Head's name and the Tail's name.

**Verification Query:** Does the Tail's entity name contain the Head's entity name as a substring?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The name of the Head entity is found within the name of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Mantinea (362 BC)`): "Battle of **Mantineia** (362 BC)" contains the Head name `Mantineia`. — Hard Negative contrast: The name "Battle of Cape Matapan" does not contain "Mantineia".

**Rationale:** Events, particularly historical battles, are frequently named after the specific location where they occurred. This pattern captures this common naming convention, providing a high-precision signal when present.

---

## 3. Structural Patterns

### Pattern 3.1: Head Participated In Tail

**Signal:** [Positive] — If a political entity (which is also a location) officially participated in an event, there's a strong correlation that the event is geographically relevant, even if not strictly within its borders.

**Confidence:** [Medium] — This is a strong indicator but not definitive proof of the `happenedIn` relation. A country can participate in a war far from its own territory. However, in the context of historical conflicts, participation often implies the conflict happened on or near home soil.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Does an edge of type `participatedIn` exist from the Head to the Tail?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** An edge `(Head, participatedIn, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Mantinea (362 BC)`): The Head `Mantineia` has the edge `participatedIn -> \`\_\_Battle of Mantinea (362 BC)\``. — Hard Negative contrast: For the query (`Mantineia`, `happenedIn_inv`, ?), the hard negative `Battle of Cape Matapan` has no incoming `participatedIn` edge from `Mantineia`.

**Rationale:** This pattern identifies cases where the location is also a political actor that was involved in the event. This is common for entities like `Duchy of Savoy` or `French Indochina`. While not a direct `happenedIn` proof, it establishes a strong thematic and historical link that significantly increases the likelihood of the `happenedIn` relation being true.

### Pattern 3.2: Compositional Sub-Location Match

**Signal:** [Positive] — If an event happened in a specific place `Z`, and `Z` is located within the Head location, then the event also happened in the Head location.

**Confidence:** [High] — This follows a transitive, hierarchical logic of location containment (`part of`). It is a very reliable inference path.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path involving `happenedIn` and `isLocatedIn` relations.

**Verification Query:** Does the Tail have a `happenedIn` edge to an entity `Z` which has an incoming `isLocatedIn` edge from the Head (i.e., `(Z, isLocatedIn, Head)`)?

**Where to Check:** The `happenedIn` neighbors of the Tail and the `isLocatedIn` neighbors of those entities.

**Accept if:** A path `(Tail, happenedIn, Z)` and `(Z, isLocatedIn, Head)` exists for some intermediate entity `Z`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Wagram`): `Battle of Wagram` has an edge `happenedIn -> \`\_\_Deutsch-Wagram\``. The Head `Lower Austria` has an edge `isLocatedIn_inv -> \`\_\_Deutsch-Wagram\``, which corresponds to the required `(Deutsch-Wagram, isLocatedIn, Lower Austria)` triple. — Hard Negative contrast: For the query on `Lower Austria`, the hard negative `Battle of Noreia` has `happenedIn -> Austria`, but `(Austria, isLocatedIn, Lower Austria)` is false (the hierarchy is reversed).

**Rationale:** This pattern formalizes geographic common sense. An event that occurs in a city (`Deutsch-Wagram`) also occurs in the state (`Lower Austria`) that contains the city. This is a powerful and precise structural rule for inferring location hierarchies.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Specificity Match

**Signal:** [Positive] — An event is more likely to have "happened in" a specific location if the event's own defined scope is geographically congruent with that location, as opposed to a much broader or different area.

**Confidence:** [Medium] — This requires semantic interpretation of geography but is effective at discriminating between candidates that all occurred in the same country but in different regions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of geography and history, is the primary geographic theater of the Tail event specifically associated with the Head location's region?

**Where to Apply:** The names and descriptions of the Head and Tail, interpreted with external geographic and historical knowledge.

**Accept if:** The known geographic scope of the Tail event specifically includes or is centered on the region of the Head location.

**Concrete Example:**
- For `[Positive]`: Principle: "Events are tied to specific geographies." — Correct answer type: For the query on `Nagaland`, the correct answer `Insurgency in Northeast India` is, by its very name and historical context, centered on the region where `Nagaland` is located. — Hard Negative contrast: A hard negative like `Naxalite–Maoist insurgency` is a conflict in India, but its primary theater is the "Red Corridor" in Central and Eastern India, which does not include Nagaland.

**Rationale:** This pattern provides a crucial signal when simple structural links (like sharing a country-level location) are not discriminative. It mimics an expert's ability to differentiate between events based on more fine-grained regional knowledge, which is often necessary for this relation.

### Pattern 4.2: Event and Location Type Plausibility

**Signal:** [Negative] — An event cannot happen in a location that violates its fundamental physical requirements.

**Confidence:** [High] — This is a strong exclusionary rule based on first principles. If an event type is impossible at a location type, the candidate can be confidently rejected.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the type of event described by the Tail physically plausible to occur in the type of location represented by the Head?

**Where to Apply:** The entity names and descriptions, to understand the type of event (e.g., naval battle, land campaign) and the type of location (e.g., landlocked region, coastal city).

**Accept if:** The event type is physically incompatible with the location type.

**Concrete Example:**
- For `[Negative]`: Principle: "Event types have physical prerequisites." — Hard Negative type: A naval battle, such as `Battle of Cape Matapan` (which occurred in the Mediterranean Sea), cannot happen in a landlocked region like `Lower Austria`. — Correct answer contrast: Land battles like `Battle of Wagram` are entirely plausible in `Lower Austria`.

**Rationale:** This pattern acts as a powerful and reliable filter to eliminate candidates that are nonsensical from a real-world perspective. It prevents the system from making basic category errors, which is especially useful when other signals might be ambiguous or misleading.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 4.2        | [Negative]            | [High]     | [Semantic]        | Always, as a first-pass filter to eliminate impossible candidates. |
| 2    | 2.1        | [Positive]            | [High]     | [Deterministic]   | When the Tail's name might contain the Head's name (e.g., Battle of X). |
| 3    | 3.2        | [Positive]            | [High]     | [Deterministic]   | When inferring location through geographic hierarchy (sub-location). |
| 4    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | When the Head is a political entity that could have participated in the event. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a fallback when deterministic signals are absent or not discriminative. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.2** is ranked first because it is a high-confidence negative filter that can prune the search space by eliminating physically impossible candidates, preventing basic errors.
- **Pattern 2.1** is ranked second. When an event is named after a location, the link is almost certain. This is a very high-precision, though low-coverage, signal.
- **Pattern 3.2** is ranked third as it represents a logically sound hierarchical inference (`part-of`). It is as precise as 2.1 but relies on graph structure rather than name conventions.
- **Pattern 3.1** is ranked fourth. The correlation between a polity participating in an event and the event happening in its territory is strong but not absolute, making it slightly less precise than the patterns above it.
- **Pattern 4.1** is ranked last. It requires nuanced semantic and geographic reasoning, making it less certain and harder to automate than the others. It serves as a crucial tie-breaker when more concrete signals fail to distinguish between plausible candidates.