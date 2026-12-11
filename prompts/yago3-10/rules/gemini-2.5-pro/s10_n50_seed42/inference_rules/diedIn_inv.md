# Relation Analysis: `diedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a location) is the place where the Tail (a person) died.

---

## 2. Textual Patterns

### Pattern 2.1: Entity Type Match

**Signal:** [Positive] — This pattern validates that the candidate pairing is of the correct semantic types (Person, Location), which is a fundamental requirement for this relation.

**Confidence:** [High] — This is a basic but essential check. If the types are wrong, the relation cannot hold.

**Verification Type:** [Deterministic] — The check is based on keywords in the entity description that indicate its type (e.g., "city," "person," "physicist").

**Verification Query:** Is the Head entity described as a location (e.g., city, town, country) and is the Tail entity described as a person?

**Where to Look:** The first sentence of the entity's description.

**Accept if:** The Head's description contains terms like "city," "town," "prefecture," or is a geographic name, and the Tail's description identifies them as a person (e.g., "is a physicist," "was an actor," "is a musician").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Boris Podolsky` for Head `Cincinnati`): Head description starts "Cincinnati is a city...", and Tail description starts "Boris Podolsky is a physicist...". — Hard Negative contrast: A candidate like `University of Cincinnati` would be invalid because its description identifies it as an institution, not a person. All provided hard negatives are people, so this pattern acts as a baseline filter.

**Rationale:** The relation `diedIn_inv` connects a location to a person. This pattern enforces this fundamental type constraint, filtering out any candidates that are not people.

---

## 3. Structural Patterns

### Pattern 3.1: Died Elsewhere

**Signal:** [Negative] — The pattern provides definitive evidence that the person died in a different location, making the proposed relationship impossible.

**Confidence:** [High] — A person can only have one location of death. If a different one is already recorded in the graph, the candidate is invalid.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge (`diedIn`) pointing to a different entity.

**Verification Query:** Does the Tail candidate have a `diedIn` edge that points to any entity other than the Head?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail has an outgoing `diedIn` edge to a location that is not the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Kamehameha I` for query `Lahaina, Hawaii`): `- diedIn -> \`Kailua, Hawaii County, Hawaii\`` — Correct answer contrast: Correct answers for this query, like `Kalākua Kaheiheimālie`, do not have a `diedIn` edge pointing to a different location in the provided data.

**Rationale:** This pattern leverages the functional property of the `diedIn` relation (a person dies in only one place). Its presence is a definitive disqualifier for the candidate.

### Pattern 3.2: Institutional Connection

**Signal:** [Positive] — This pattern suggests a significant, long-term presence of the person in the location through work or education, making it a more plausible place of death.

**Confidence:** [Medium] — While not definitive proof of death location, working or studying in a city establishes a strong life connection. This signal is present for many correct answers but also for some hard negatives, indicating it's a strong but not perfect heuristic.

**Verification Type:** [Semantic] — This may require matching entity names that have minor variations (e.g., English vs. native language names for a university).

**Verification Query:** Does the Tail candidate have a `worksAt` or `graduatedFrom` edge to an institution, and does the Head entity have an `isLocatedIn_inv` edge from that same institution?

**Where to Check:** The neighbor lists of both the Tail candidate and the Head entity.

**Accept if:** A path `Tail -> [worksAt/graduatedFrom] -> Institution <- [isLocatedIn_inv] <- Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Boris Podolsky` for query `Cincinnati`): `Boris Podolsky` has `- worksAt -> \`University of Cincinnati\`` and `Cincinnati` has `- isLocatedIn_inv -> \`University of Cincinnati\``. — Hard Negative contrast: The hard negative `Edmund White` for the same query has a `wasBornIn -> Cincinnati` link but no such institutional connection is listed in the provided data, making the geographic link weaker.

**Rationale:** People often spend significant portions of their lives, including their later years, in cities where they worked or studied. This structural path is a strong indicator of such a connection, increasing the likelihood that the city was also their place of death.

### Pattern 3.3: Born In Location (Distractor)

**Signal:** [Negative] — This pattern identifies a common distractor. The `wasBornIn` relation provides a strong geographic signal that can cause models to confuse it with `diedIn`. Penalizing this signal helps avoid this specific error.

**Confidence:** [Low] — This is a weak heuristic because a person can be born and die in the same place. However, since `wasBornIn` is a very common source of hard negatives, treating it as a negative signal is a useful strategy to combat confusion.

**Verification Type:** [Deterministic] — This pattern checks for a specific, existing edge between the Head and the Tail candidate.

**Verification Query:** Does the Head entity have a `wasBornIn_inv` edge pointing to the Tail candidate?

**Where to Check:** The Head entity's neighbor list for a `wasBornIn_inv` edge, or the Tail's neighbor list for a `wasBornIn` edge.

**Accept if:** An edge `(Head, wasBornIn_inv, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Simon Fuller` for query `Hastings (England)`): `Simon Fuller`'s entry shows `- wasBornIn -> \`Hastings (England)\``, which corresponds to a `wasBornIn_inv` edge from the Head. — Correct answer contrast: Correct answers like `Jon Finch` and `Aleister Crowley` for the same query do not have this `wasBornIn` link in the provided data. While some correct answers in other samples do have this link (e.g., `Alex Scott`), it is a very frequent feature of hard negatives across multiple samples.

**Rationale:** Models often struggle to distinguish between different types of location-based life events. `wasBornIn` and `diedIn` are easily confused. By adding a negative weight to candidates that are known to be born in the location, we can counteract this common error pattern, especially when no other positive evidence is present.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Plausibility

**Signal:** [Positive] — This pattern provides a weak positive signal when other evidence is sparse, based on the general principle that a person's life events are often geographically clustered.

**Confidence:** [Low] — This is a fallback heuristic. While plausible, people can die in unexpected locations. It serves to prune highly improbable candidates rather than to strongly select correct ones.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Tail's nationality, primary country of work, or cultural context mentioned in their description, is the Head location a plausible place for them to have died?

**Where to Apply:** The entity descriptions and names, to infer the primary country/culture of the person and the country of the location.

**Accept if:** The Tail's country of origin/citizenship/primary activity matches the country of the Head location.

**Concrete Example:**
- For `[Positive]`: Principle: "A person's death location often aligns with their primary country of citizenship or long-term residence." — Correct answer type: `David Gemmell`, described as a "British author", dying in `Hastings (England)` is geographically plausible and consistent. — Hard Negative contrast: It would be highly implausible for a candidate like `Tokugawa Ieyasu` (a 17th-century Japanese shogun) to have died in `Hastings (England)`, making him an easily prunable candidate for that query based on general knowledge.

**Rationale:** In the absence of direct structural or textual links, this pattern provides a basic sanity check. It helps to favor candidates that are at least geographically and culturally plausible over those that are completely disconnected from the location in question. It is most useful for filtering out candidates from entirely different parts of the world.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; provides a definitive exclusion.                       |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | As a fundamental prerequisite; ensures candidate is of the correct type.   |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | As the primary positive structural signal indicating strong life connection. |
| 4    | 3.3        | [Negative] | [Low]      | [Deterministic]   | To penalize a common distractor (`wasBornIn`) when stronger signals are absent. |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback when no other signals are present to check for basic plausibility. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Died Elsewhere)** is ranked first because it is a definitive logical exclusion based on the function of the relation. It has the highest precision.
- **Pattern 2.1 (Entity Type Match)** is ranked second as it is a fundamental, high-confidence prerequisite for the relation to be meaningful.
- **Pattern 3.2 (Institutional Connection)** is ranked third as it is the strongest and most reliable positive structural signal, indicating a significant life presence that is more specific than just birth or residence.
- **Pattern 3.3 (Born In Location - Distractor)** is ranked fourth. It is a low-confidence negative heuristic. It is placed below the main positive signal to avoid incorrectly penalizing cases where a person was born and died in the same place, but it serves as a useful tie-breaker against common confusions.
- **Pattern 4.1 (Geographic Plausibility)** is ranked last. It is the most general and lowest-precision signal, intended only as a fallback when more specific textual or structural evidence is unavailable.