# Relation Analysis: `livesIn`

## 1. Basic Properties

**Core Meaning:** The Head entity, a person, has or had a primary place of residence in the Tail entity, a geographical location.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Geographical Entity Type

**Signal:** [Negative] — This signal identifies candidates that are fundamentally the wrong type for the `livesIn` relation.

**Confidence:** [High] — A person cannot live in an abstract concept like a company or a brand; this is a strong type constraint violation.

**Verification Type:** [Semantic] — Requires interpreting the entity's description to determine its type (e.g., company vs. city).

**Verification Query:** Does the Tail's description identify it as a company, organization, or brand, rather than a geographical place?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The description contains keywords indicating it is not a habitable location, such as "company", "manufacturer", "brand", or "promoter".

**Concrete Example:**
- Hard Negative (`Kellogg's`): "Kellogg's is a multinational food manufacturing company known for producing popular breakfast cereals and snacks..."
- Correct answer contrast: `Battle Creek, Michigan` is described as "a city located in the southwestern region of the state...".

**Rationale:** The `livesIn` relation semantically requires a geographical location as its object. This pattern uses the entity's own description to enforce this type constraint, effectively filtering out candidates that are organizations, products, or other non-locational entities.

---

## 3. Structural Patterns

### Pattern 3.1: Location of Affiliated Organization

**Signal:** [Positive] — People typically live near their primary place of work or affiliation.

**Confidence:** [Medium] — This is a very strong signal for current residence, but its confidence is medium because the knowledge graph may contain past affiliations without temporal distinction, which can lead to outdated locations.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have an outgoing edge (such as `worksAt`, `isAffiliatedTo`, or `created`) to an organization that has an `isLocatedIn` edge to the Tail?

**Where to Check:** 2-hop paths starting from the Head entity via relations indicating affiliation.

**Accept if:** A path of the form `Head -[worksAt/isAffiliatedTo/created]-> Organization -isLocatedIn-> Tail` exists.

**Concrete Example:**
- Correct answer (`Stockholm` for `Gunilla Carlsson`): `Gunilla Carlsson` has `isAffiliatedTo -> Moderate Party`. The `Stockholm` entity has `- isLocatedIn_inv -> Moderate Party`, which implies `Moderate Party -isLocatedIn-> Stockholm`.
- Hard Negative contrast: For the same query, the candidate `Lund` is the Head's birthplace (`wasBornIn -> Lund`), but her professional affiliation points to `Stockholm`, making it the more likely place of residence for a national politician.

**Rationale:** This pattern formalizes the common-sense rule that a person's residence is often co-located with their workplace. It is one of the most reliable indicators of a person's primary location, especially for professionals.

### Pattern 3.2: Location of Past Life Events

**Signal:** [Negative] — Locations associated with past, non-terminal life events are common distractors for current residence.

**Confidence:** [Medium] — While not a universal rule, people frequently move away from their birthplace or university town, making these locations less likely to be the current residence compared to a workplace location.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific relations or paths.

**Verification Query:** Does the Head have a `wasBornIn` edge to the Tail, or a `graduatedFrom` edge to an institution located in the Tail?

**Where to Check:** Direct edges from the Head (`wasBornIn`) and 2-hop paths (`graduatedFrom` -> `isLocatedIn`).

**Accept if:** The edge `(Head, wasBornIn, Tail)` exists, OR a path `Head -graduatedFrom-> Institution -isLocatedIn-> Tail` exists.

**Concrete Example:**
- Hard Negative (`Berkeley, California` for `Brian MacWhinney`): `Brian MacWhinney` has `- graduatedFrom -> University of California, Berkeley`. The `Berkeley, California` entity has `- isLocatedIn_inv -> University of California, Berkeley`.
- Correct answer contrast: The correct answer `Pittsburgh` is supported by a `worksAt` relation (`worksAt -> Carnegie Mellon University`), which is a stronger indicator of current residence than a `graduatedFrom` relation.

**Rationale:** This pattern identifies and down-weights candidates that are common "hard negatives"—places with a strong but outdated connection to the Head entity. It helps the model distinguish between a person's life history and their current state.

### Pattern 3.3: Location of Death

**Signal:** [Positive] — A person's location of death is often their final place of residence.

**Confidence:** [Medium] — This is a strong signal, but a person may die in a hospital or during travel in a location other than their home. It is more reliable than birthplace but less so than a current workplace.

**Verification Type:** [Deterministic] — This pattern checks for a specific path structure in the graph.

**Verification Query:** Does the Head have a `diedIn` edge pointing to a location that is itself located in the Tail?

**Where to Check:** Paths starting with a `diedIn` edge from the Head, followed by an `isLocatedIn` edge.

**Accept if:** A path of the form `Head -diedIn-> Location_A -isLocatedIn-> Tail` exists.

**Concrete Example:**
- Correct answer (`United Kingdom` for `Abram Samoilovitch Besicovitch`): `Abram Samoilovitch Besicovitch` has `- diedIn -> Cambridge`. The `Cambridge` entity has `- isLocatedIn -> United Kingdom`.
- Hard Negative contrast: For the same query, the candidate `Ukraine` has no such path. The Head was born in `Berdyansk` (in Ukraine), but the `diedIn` signal points to the UK, which is the correct answer.

**Rationale:** For historical figures, the location of death is a strong proxy for their final place of residence. This pattern captures that heuristic, providing a valuable signal when information about active employment is unavailable.

### Pattern 3.4: Co-residence of Linked Person

**Signal:** [Positive] — People, particularly in academic or professional fields, often live in the same geographical area as their close collaborators.

**Confidence:** [Medium] — The signal's reliability depends on the type of relationship and the density of `livesIn` facts in the graph. It's a good associative signal but less direct than attributes of the Head entity itself.

**Verification Type:** [Semantic] — Requires checking for a `livesIn` edge on another entity, which may itself have multiple residences, requiring interpretation.

**Verification Query:** Does the Head have a relation to another person who is known to live in the Tail location?

**Where to Check:** Neighbors of the Head, looking for other person-entities who have a `livesIn` edge to the Tail.

**Accept if:** A path of the form `Head -[relation]-> Person_B` and an edge `(Person_B, livesIn, Tail)` both exist.

**Concrete Example:**
- Correct answer (`United Kingdom` for `Abram Samoilovitch Besicovitch`): `Abram Samoilovitch Besicovitch` has `- hasAcademicAdvisor_inv -> Pat Moran (statistician)`. The `England` entity (part of the UK) has `- livesIn_inv -> Pat Moran (statistician)`, implying `Pat Moran (statistician)` lives in England.
- Hard Negative contrast: The candidate `Russia`. While the Head's advisor `Andrey Markov` was Russian, the graph shows he `diedIn -> Saint Petersburg` but does not contain a `livesIn` edge that could be used by this pattern.

**Rationale:** This pattern leverages social or professional network information to infer location. It captures the principle of "you live near the people you work with," which can uncover correct answers when direct signals like `worksAt` are missing for the Head entity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Urban Center and Suburb

**Signal:** [Positive] — This pattern helps find correct answers that are in the immediate vicinity of a location suggested by other strong signals.

**Confidence:** [Low] — This is a speculative heuristic for candidate expansion. It correctly identifies plausible residential patterns but can also suggest incorrect nearby locations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If other strong signals point to a major city `C`, is the Tail a known suburb, municipality, or administrative region immediately adjacent to or containing `C`?

**Where to Apply:** Use this pattern when a primary candidate city is identified (e.g., via Pattern 3.1). Examine other candidates that are described as suburbs or are part of the same county/municipality.

**Accept if:** The Tail is a location that is geographically adjacent to, and part of the same metropolitan area as, a location with a strong positive signal.

**Concrete Example:**
- Principle: "High-profile individuals working in a capital city often live in its suburbs."
- Correct answer type: For `Gunilla Carlsson`, a politician affiliated with a party in `Stockholm`, `Tyresö Municipality` is a plausible residence because it is a "suburban municipality located in Stockholm County".
- Hard Negative contrast: `Lund` is a city in a different region of Sweden and not part of the Stockholm metropolitan area, so it would not be suggested by this pattern.

**Rationale:** This pattern accounts for the real-world behavior of people commuting from suburbs to work in major urban centers. Structural paths often point to the workplace in the city center, while the actual residence may be in a nearby municipality. This pattern allows the system to bridge that gap when direct evidence is missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out candidates of a fundamentally wrong type. |
| 2    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | As the primary indicator of current residence based on workplace.          |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | To prune common distractors like birthplace after checking for work.       |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | As a strong signal for final residence, especially for historical figures. |
| 5    | 3.4        | [Positive] | [Medium]   | [Semantic]        | When direct affiliation signals are missing, use social network context.   |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback to discover adjacent/suburban residential locations.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence filter that removes invalid candidates based on a fundamental type constraint, greatly improving efficiency.
- **Pattern 3.1** is ranked second as it provides the strongest positive signal for a person's current residence by identifying their likely workplace location.
- **Pattern 3.2** is ranked third to act as a corrective filter. It down-weights common distractors (birthplace, university town) which might otherwise be chosen, especially if the `worksAt` signal is missing. Its rank ensures it doesn't incorrectly discard a location that is both a birthplace and a workplace.
- **Pattern 3.3** (`diedIn`) is ranked next as another strong, direct signal related to the Head, useful for determining a final residence.
- **Pattern 3.4** (`co-residence`) is ranked lower because it is an indirect signal that relies on the graph being well-populated with `livesIn` facts for other entities.
- **Pattern 4.1** is ranked last as it is a low-confidence, speculative heuristic used for expanding the search to nearby locations when more direct evidence is sparse or points to a neighboring urban center.