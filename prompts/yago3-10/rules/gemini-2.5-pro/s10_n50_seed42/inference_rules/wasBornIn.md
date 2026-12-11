# Relation Analysis: `wasBornIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) was born in the Tail entity (a geographic location, typically a city or town).

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Type Match

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that a person must be born in a location.

**Confidence:** [High] — This is a necessary condition for the relation to be valid. While most candidates will pass, it's crucial for filtering out nonsensical options.

**Verification Type:** [Semantic] — Determining if an entity is a "person" or a "populated place" requires interpreting the definition text.

**Verification Query:** Is the Head entity described as a person and is the Tail entity described as a populated place (e.g., city, town, township)?

**Where to Look:** The first sentence of the Head and Tail entity definitions.

**Accept if:** The Head's definition identifies them as a person (e.g., "actor", "footballer", "comedian") and the Tail's definition identifies it as a populated geographic location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Salvador, Bahia`): "Bebeto is a retired Brazilian professional footballer..." (Head is a person) and "Salvador, Bahia is a vibrant coastal city..." (Tail is a location). — Hard Negative contrast: A candidate that is not a location (e.g., an event or organization) would be rejected. All provided hard negatives are locations, so this pattern serves as a baseline filter.

**Rationale:** This pattern establishes the basic type constraints of the relation. The Head must be a person and the Tail must be a location where a person can be born.

### Pattern 2.2: Explicit Nationality Match

**Signal:** [Positive] — This pattern leverages explicit nationality information, which is a very strong indicator of a person's country of birth.

**Confidence:** [High] — When an entity's definition explicitly states their nationality (e.g., "British actor", "Brazilian footballer"), it is highly probable they were born in that country.

**Verification Type:** [Semantic] — This requires matching a nationality adjective (e.g., "British") to a country associated with the location (e.g., "England").

**Verification Query:** Does the country associated with the Tail entity match a nationality mentioned in the Head entity's definition?

**Where to Look:** The Head entity's definition for nationality keywords (e.g., "British", "Brazilian") and the Tail entity's name or definition for its country.

**Accept if:** A nationality keyword in the Head's definition corresponds to the country of the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Brighton (England)`): The Head `Arthur Treacher`'s definition states he is a "British actor". The Tail `Brighton (England)` is in England, which is part of Britain. — Hard Negative contrast: The hard negatives for this query, such as `Chicago` and `Los Angeles`, are in the United States, which does not match the "British" nationality.

**Rationale:** While people can be born abroad, a stated nationality in a biography most often corresponds to the country of birth. This provides a highly precise signal when available.

---

## 3. Structural Patterns

### Pattern 3.1: `diedIn` Relation Exclusion

**Signal:** [Negative] — This pattern identifies a common source of error where the place of death is confused with the place of birth.

**Confidence:** [High] — While it is possible for a person to die in their birthplace, it is uncommon. In a knowledge graph context, if `diedIn` is present, it's often a distinct fact from `wasBornIn`, and models frequently confuse them. Its presence is a strong negative indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does a `diedIn` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** The edge `(Head, diedIn, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Manchester`): For the query `(Norman Rossington, wasBornIn, ?)`, the entity `Norman Rossington` has an existing edge: `- diedIn -> \`Manchester\``. — Correct answer contrast: The correct answer `Liverpool` does not have a `diedIn` edge from `Norman Rossington`.

**Rationale:** The relations `wasBornIn` and `diedIn` represent distinct life events. A model that predicts a `diedIn` location as a `wasBornIn` candidate is likely making a semantic error. Explicitly penalizing this case is a high-precision rule.

### Pattern 3.2: Location Specificity

**Signal:** [Negative] — This pattern penalizes candidates that are overly broad geographic containers (like a province or state) when a more specific location (like a city) is the correct answer.

**Confidence:** [High] — People are born in specific locations (cities, towns), not in administrative regions. If a candidate is a region that contains another more specific candidate, the region is almost always the wrong answer.

**Verification Type:** [Deterministic] — This pattern checks for a specific structural relationship between two candidate entities.

**Verification Query:** Does the Tail candidate have an `isLocatedIn_inv` edge pointing to another candidate for the same query, or to the correct answer?

**Where to Check:** The Tail candidate's incoming `isLocatedIn` edges (or outgoing `isLocatedIn_inv` edges).

**Accept if:** The candidate is a location that contains a more specific location that is also a plausible or correct answer.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Karagandy Province`): In Sample 5, the correct answer for `Dmitriy Kramarenko` is `Karaganda`. The hard negative `Karagandy Province` has the edge `isLocatedIn_inv -> \`Karaganda\``. — Correct answer contrast: The correct answer `Karaganda` is the specific city and does not contain another candidate location.

**Rationale:** This pattern enforces the ontological principle that `wasBornIn` should point to the most specific location possible. It is highly effective at resolving ambiguity between entities in a location hierarchy (e.g., city vs. province vs. country).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic and Cultural Consistency

**Signal:** [Positive] — This pattern acts as a powerful heuristic when explicit nationality is not mentioned, using career history and name as a proxy for likely country of origin.

**Confidence:** [Medium] — While people can have international careers, a person's name and the location of the teams or organizations they are affiliated with often strongly suggest their country of origin. This is less certain than an explicit textual statement but provides a good signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the candidate location in a country that is culturally and linguistically consistent with the Head entity's name and the majority of their career affiliations?

**Where to Apply:** The Head's name and its `isAffiliatedTo` or `playsFor` neighbors. Compare the national context of these clues with the national context of the Tail candidate.

**Accept if:** The country of the Tail candidate aligns with the country implied by the Head's name and affiliations.

**Concrete Example:**
- For `[Positive]`: Principle: "A footballer with a Portuguese name who has primarily played for Brazilian clubs is very likely to have been born in Brazil." — Correct answer type: For `Eduardo Roberto dos Santos`, the correct answer `Limeira` is in Brazil. This is consistent with his name and affiliations like `Esporte Clube Vitória`. — Hard Negative contrast: Hard negatives for this query like `Blagoevgrad` and `Plovdiv` are in Bulgaria, which is culturally and linguistically inconsistent with the evidence.

**Rationale:** This pattern provides a robust fallback when high-precision textual signals like explicit nationality are absent. It uses a holistic view of the Head entity's context to infer a likely country of birth, which is effective at filtering geographically distant and culturally inconsistent hard negatives.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; immediately penalizes a candidate if the Head died there.    |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; penalizes a candidate if it's a container for a better one.  |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | When Head's definition contains an explicit nationality.                   |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a primary signal when explicit nationality (2.2) is not available.      |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | As a fundamental sanity check for all candidates.                          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (`diedIn` Exclusion)** is ranked first because it is a deterministic, high-precision negative rule that identifies a common and specific model error.
- **Pattern 3.2 (Location Specificity)** is ranked second. It is also a deterministic, high-precision negative rule that resolves a key ontological ambiguity between locations and their containers.
- **Pattern 2.2 (Nationality Match)** is third. It is the strongest positive signal, based on explicit textual evidence. It is ranked below the negative rules because definitively ruling out a candidate is a higher-precision action than promoting one.
- **Pattern 4.1 (Geographic/Cultural Consistency)** is ranked fourth. It is a powerful semantic heuristic that serves as the main positive signal when explicit nationality is missing, using affiliations as a proxy. Its confidence is lower than explicit text, so it is ranked lower.
- **Pattern 2.1 (Semantic Type Match)** is last. It is a fundamental constraint and has high confidence in what it checks, but it has low discriminative power as most plausible candidates will already satisfy it. It serves as a final validation check.