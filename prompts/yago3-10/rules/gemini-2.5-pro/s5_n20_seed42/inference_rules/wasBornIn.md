# Relation Analysis: `wasBornIn`

## 1. Basic Properties

**Core Meaning:** The Head (a person) was born in the Tail (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Entity Type Compatibility

**Signal:** [Positive] — This pattern validates that the candidate pair (Head, Tail) satisfies the fundamental types required by the relation (Person, Location).

**Confidence:** [High] — The `wasBornIn` relation has very strong type constraints; if the Head is not a person or the Tail is not a location, the relation cannot hold.

**Verification Type:** [Semantic] — It requires interpreting entity descriptions to identify keywords indicating personhood or location type.

**Verification Query:** Is the Head entity described as a person (e.g., "footballer", "author", "scientist") and is the Tail entity described as a geographical location (e.g., "city", "town", "capital")?

**Where to Look:** The entity descriptions for the Head and Tail.

**Accept if:** The Head's description contains a profession or role indicating a person, and the Tail's description contains a word identifying it as a populated place.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dundee` for `Christian Dailly`): Head description: "Christian Dailly is a retired professional footballer..." Tail description: "Dundee is a city located in Scotland..." — Hard Negative contrast: A candidate like `Scotland national football team` would be invalid, as it is an organization, not a place a person can be born.

**Rationale:** This pattern enforces the basic ontological constraints of the `wasBornIn` relation. It is a highly reliable initial filter for candidate validity.

### Pattern 2.2: Nationality/Country Match

**Signal:** [Positive] — This pattern confirms that the person's nationality is consistent with the location of their supposed birthplace.

**Confidence:** [High] — A person's birthplace is almost always located in a country associated with their nationality. Mismatches are a very strong negative signal.

**Verification Type:** [Semantic] — It requires identifying nationality/demonym keywords in the Head's description and country names in the Tail's description.

**Verification Query:** Does the Head's description contain a demonym or nationality (e.g., 'Scottish', 'Hungarian', 'French') that corresponds to the country where the Tail location is described as being located?

**Where to Look:** The entity descriptions for the Head and Tail.

**Accept if:** A nationality keyword in the Head's description (e.g., "Hungarian") matches the country name in the Tail's description (e.g., "in Hungary").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eger` for `Gábor Szilágyi`): Head description: "Gábor Szilágyi is a Hungarian software developer..." Tail description: "Eger is a historic town in Hungary..." — Hard Negative contrast: For the hard negative `Helsinki`, its description states it is the "capital city of Finland", which is inconsistent with the Head's "Hungarian" nationality.

**Rationale:** This is a powerful and highly precise filter. It effectively prunes candidates from incorrect countries, which are common among model-generated hard negatives.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Geographic Context (Citizenship)

**Signal:** [Positive] — This pattern provides structural evidence for the textual nationality match, linking a person to a country and a city to the same country.

**Confidence:** [Medium] — The pattern is reliable for identifying the correct country but does not discriminate between multiple cities within that country, as seen in Sample 2.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have an `isCitizenOf` edge to a country entity (C), and does the Tail have an `isLocatedIn` edge to the same country entity (C)?

**Where to Check:** The neighbor lists of the Head and Tail entities for a 2-hop path: `Head -[isCitizenOf]-> C <-[isLocatedIn]- Tail`.

**Accept if:** A common country entity is reachable from the Head via `isCitizenOf` and from the Tail via `isLocatedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dijon` for `Roger Guillemin`): Head (`Roger Guillemin`): `- isCitizenOf -> France`. Tail (`Dijon`): `- isLocatedIn -> France`. — Hard Negative contrast: The hard negative `Montreal` would not have an `isLocatedIn` edge to `France`, breaking the path.

**Rationale:** This pattern formalizes the nationality check using graph structure. It is a strong signal for filtering out candidates from the wrong country but is not precise enough to select the correct city from a list of candidates within the correct country.

### Pattern 3.2: Shared Professional/Academic Hub

**Signal:** [Positive] — This pattern identifies a location where the person has a known major life affiliation (e.g., work, education), which is a plausible candidate for a birthplace.

**Confidence:** [Low] — This pattern frequently identifies hard negatives (places of work/study) as often as it identifies the correct birthplace. It has high recall for plausible locations but low precision for the specific `wasBornIn` relation.

**Verification Type:** [Deterministic] — It checks for a common neighbor connected by specific relation types.

**Verification Query:** Do the Head and Tail share a common neighbor entity (M), where the edge from the Head to M is `isAffiliatedTo`, `playsFor`, or `graduatedFrom`?

**Where to Check:** The common neighbor list between the Head and Tail, and the Head's outgoing edges.

**Accept if:** A common neighbor (M) exists, and the Head has an edge like `isAffiliatedTo -> M`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kaunas` for `Šarūnas Jasikevičius`): The common neighbor is `BC Žalgiris`. The Head has an edge `- isAffiliatedTo -> BC Žalgiris`. — Hard Negative contrast: This pattern also fires for the hard negative `Barcelona` via the common neighbor `FC Barcelona`, demonstrating the pattern's ambiguity and justifying its low confidence.

**Rationale:** This pattern captures the strong real-world correlation between people and the locations of their affiliated organizations (teams, universities). However, since a person can have many affiliations throughout their life but only one birthplace, this signal is a very noisy predictor for `wasBornIn` and often points to places of residence or work instead.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern uses fundamental world knowledge to enforce the rule that the `wasBornIn` relation connects a person to a populated place.

**Confidence:** [High] — This is a definitional truth about the concept of being born. A violation of this rule makes a candidate impossible, not just unlikely.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and common knowledge, is the Head a person and is the Tail a populated geographical place (like a city or town)?

**Where to Apply:** The entity names, supplemented by general world knowledge about what constitutes a person and a location.

**Accept if:** The Head's name is identifiable as a person's name, and the Tail's name is identifiable as a city, town, or other municipality.

**Concrete Example:**
- For `[Positive]`: Principle: "The domain of the `wasBornIn` relation is the set of all people, and its range is the set of all locations." — Correct answer type: `Jim Butcher` is an author (a person), and `Independence, Missouri` is a city. — Hard Negative contrast: A candidate like "The Dresden Files" would be invalid for the query `(Jim Butcher, wasBornIn, ?)` because it is a literary work, not a location, even though it is strongly associated with the author.

**Rationale:** This pattern leverages core ontological knowledge that is more robust than information that might be missing or incorrect in entity descriptions. It provides a powerful, high-precision filter to eliminate entire categories of semantically related but typologically incorrect candidates that an embedding model might propose.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Positive | High       | Semantic          | Always apply first to filter candidates by nationality/country.            |
| 2    | 4.1        | Positive | High       | Semantic          | Always apply to ensure candidates satisfy fundamental person/location types. |
| 3    | 2.1        | Positive | High       | Semantic          | Apply when descriptions are available to confirm person/location types.    |
| 4    | 3.1        | Positive | Medium     | Deterministic     | Apply to structurally confirm the country context.                         |
| 5    | 3.2        | Positive | Low        | Deterministic     | Apply as a last resort to find plausible candidates when other signals fail. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 (Nationality/Country Match)** is ranked first because it is the most precise filter among the given samples, effectively eliminating incorrect candidates from different countries with high reliability.
- **Pattern 4.1 (Ontological Type Constraint)** and **Pattern 2.1 (Entity Type Compatibility)** are ranked next. They enforce fundamental, high-precision constraints. The GK pattern is slightly more robust as it doesn't depend on potentially incomplete KG descriptions.
- **Pattern 3.1 (Shared Geographic Context)** is ranked lower because, while useful for confirming a country, it is not precise enough to distinguish between multiple valid cities within that country.
- **Pattern 3.2 (Shared Professional/Academic Hub)** is ranked last due to its low precision. It is a very noisy signal that frequently identifies hard negatives (places of work/study) and is best used for candidate generation rather than validation. Its main value is in cases where no other signal is present.