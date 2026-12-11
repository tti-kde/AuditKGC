# Relation Analysis: `isCitizenOf`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) holds citizenship in the Tail entity (a country).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is Not a Sub-National Entity

**Signal:** [Negative] — This pattern identifies candidates that are administrative divisions (states, provinces, cities) rather than sovereign countries, which are the correct object for the `isCitizenOf` relation.

**Confidence:** [High] — A candidate explicitly described as a "state" or other sub-national unit is almost never a valid answer for citizenship, which is a national-level concept.

**Verification Type:** [Semantic] — It requires interpreting descriptive terms like "state," "province," or "republic" to determine the entity's geopolitical status.

**Verification Query:** Does the Tail's description contain keywords like "state", "province", "county", or "city" to describe its own entity type?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The Tail's description contains a keyword identifying it as a sub-national administrative division (e.g., "state", "province").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Minnesota`): "Minnesota is a **state** located in the Midwestern region of the United States..." — Correct answer contrast: The description for the correct answer (`United States`) identifies it as a "federal republic," which is a type of sovereign nation, not a sub-national entity.

**Rationale:** The `isCitizenOf` relation connects a person to a sovereign nation. Entities that are sub-national divisions, such as states, provinces, or cities, do not grant national citizenship and are therefore incorrect tail entities for this relation. This pattern effectively filters out a common type of incorrect candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Birthplace Location Chain

**Signal:** [Positive] — A person's birthplace is a very strong indicator of their citizenship. This pattern traces the location hierarchy from the birthplace up to the country level.

**Confidence:** [High] — While not universally true (e.g., birthright citizenship is not automatic everywhere), it is a highly reliable heuristic. The path from a birthplace city/state to its containing country is a very precise structural signal.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable path in the knowledge graph.

**Verification Query:** Does the Head have a `wasBornIn` edge to an entity `L`, and does `L` (or a related location entity like its state/province) have a transitive path of one or more `isLocatedIn` edges that terminates at the Tail?

**Where to Check:** The Head's outgoing `wasBornIn` edge, and the `isLocatedIn` chain of the resulting location entity.

**Accept if:** A path of the form `Head -[wasBornIn]-> Location -[isLocatedIn*]-> Tail` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): The Head `Cheryl Tiegs` has the edge `- wasBornIn -> \`Breckenridge, Minnesota\``. The entity `Minnesota` has the edge `- isLocatedIn -> \`United States\``. This forms a path from the Head's birthplace to the correct country. — Hard Negative contrast: For a hard negative like `France`, no such `isLocatedIn` path exists from the Head's birthplace (`Breckenridge, Minnesota`).

**Rationale:** This pattern formalizes the common-sense rule "a person is often a citizen of the country where they were born." By following the `wasBornIn` and `isLocatedIn` relations, we can structurally connect a person to their country of citizenship via their birthplace, which is a highly precise and reliable signal.

### Pattern 3.2: Residence Location Chain

**Signal:** [Positive] — A person's current residence is a good, though not definitive, indicator of their citizenship.

**Confidence:** [Medium] — This signal is less reliable than birthplace, as people can be expatriates or permanent residents in countries where they are not citizens. However, it is still a valuable positive signal when birthplace information is unavailable.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable path in the knowledge graph.

**Verification Query:** Does the Head have a `livesIn` edge to an entity `L`, and does `L` have a transitive path of one or more `isLocatedIn` edges that terminates at the Tail?

**Where to Check:** The Head's outgoing `livesIn` edge, and the `isLocatedIn` chain of the resulting location entity.

**Accept if:** A path of the form `Head -[livesIn]-> Location -[isLocatedIn*]-> Tail` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`United States`): The Head `Cheryl Tiegs` has the edge `- livesIn -> \`Los Angeles\``. A transitive `isLocatedIn` path from `Los Angeles` to `United States` (e.g., via California) is expected to exist in the full graph, pointing to the correct answer. — Hard Negative contrast: For a hard negative like `Italy`, no such `isLocatedIn` path exists from the Head's residence (`Los Angeles`).

**Rationale:** Similar to the birthplace pattern, this pattern connects a person to a country via a location, in this case, their residence. While not as strong as birthplace, it provides a strong clue that often correlates with citizenship, making it a useful secondary structural signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Typing: Person is Citizen of Country

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint of the relation.

**Confidence:** [High] — The definition of citizenship requires the head to be a person (or legal entity) and the tail to be a sovereign nation. This is a definitional requirement.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a person and is the Tail entity a sovereign country?

**Where to Apply:** The entity types of the Head and Tail. This can be inferred from their names, descriptions, or other relations.

**Accept if:** The Head is identifiable as a person and the Tail is identifiable as a sovereign country.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship is a legal status that affiliates a person with a sovereign nation." — Correct answer type: `United States` is a sovereign nation capable of granting citizenship. — Hard Negative contrast: `Minnesota` is a state, which is a sub-national entity. While it has residents, it does not grant national citizenship itself.

**Rationale:** This pattern captures the core ontological constraint of the `isCitizenOf` relation. It serves as a powerful filter to eliminate candidates that are not countries (e.g., continents, states, cities, organizations). It is especially useful when more specific textual or structural signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the most precise structural evidence.          |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-confidence filter to remove invalid candidate types (states, etc.). |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply when birthplace information (Pattern 3.1) is absent or inconclusive. |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply as a general fallback to ensure the candidate is a valid country.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Birthplace Location Chain)** is ranked first because it provides the most direct and reliable structural evidence for citizenship. A person's birthplace is a primary determinant of citizenship in many legal systems.
- **Pattern 2.1 (Tail is Not a Sub-National Entity)** is ranked second. As a high-confidence negative filter, it is extremely effective at pruning a common class of hard negatives (states, cities) with high precision.
- **Pattern 3.2 (Residence Location Chain)** is ranked third as it provides good structural evidence, but is inherently less reliable than birthplace since a person can reside in a country without being a citizen. It's a strong secondary signal.
- **Pattern 4.1 (Ontological Typing)** is ranked last. It enforces the fundamental rule that the tail must be a country. While highly reliable, it is less specific than the structural path patterns and serves as a crucial fallback and sanity check when other signals are unavailable.