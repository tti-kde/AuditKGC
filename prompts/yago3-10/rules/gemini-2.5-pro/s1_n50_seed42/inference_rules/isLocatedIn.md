# Relation Analysis: `isLocatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity is a geographical, administrative, or physical entity that is spatially contained within the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Direct Location Mention in Head's Description

**Signal:** [Positive] — The description of an entity often explicitly states its location, making this a primary source of evidence.

**Confidence:** [High] — An explicit mention like "located in [Place]" is a very strong and reliable signal.

**Verification Type:** [Semantic] — This requires matching the name of the Tail entity within the Head's description text, which may not be an exact string match.

**Verification Query:** Does the Head's description text contain the name of the Tail entity, often preceded by phrases like "located in" or "in"?

**Where to Look:** The full description text of the Head entity.

**Accept if:** The name of the Tail entity appears as a word or phrase in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dublin`): `Glasnevin` description: "Glasnevin is a historic cemetery located in **Dublin**, Ireland, known for being the final resting place of many notable figures..." — Hard Negative contrast: The name "Leinster" does not appear in the description of `Glasnevin`.

**Rationale:** Entity descriptions are created to provide context, and for geographical entities, the containing location is a fundamental piece of that context. This pattern directly extracts this explicit information.

### Pattern 2.2: Mismatched Country Context

**Signal:** [Negative] — This pattern identifies candidates that contradict a country-level location specified for the Head.

**Confidence:** [High] — An entity is generally located in only one country. If the Head is explicitly placed in one country, other countries and their direct subdivisions can be confidently excluded.

**Verification Type:** [Semantic] — This requires identifying country names in the Head's description and comparing them to the country associated with the Tail entity.

**Verification Query:** Does the Head's description mention a country (e.g., 'Ireland') that is different from the country the Tail entity represents or is part of (e.g., 'United Kingdom')?

**Where to Look:** The Head's description for a country name, and the Tail's name and description to determine its country.

**Accept if:** The Head's description contains a country name, and the Tail is either a different country or is described as being part of a different country.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`United Kingdom`): The `Glasnevin` description states it is in "...Dublin, **Ireland**...". The candidate `United Kingdom` is a different country. The description for `Northern Ireland` (another hard negative) also specifies it is part of the `United Kingdom`, creating a conflict. — Correct answer contrast: The correct answer `Ireland` matches the description. The correct answer `Dublin` is located within Ireland, so there is no conflict.

**Rationale:** This pattern applies basic geographical exclusion. If an entity is known to be in Country A, it cannot also be in Country B. This is a highly precise rule for pruning incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Transitive Location via Textual Anchor

**Signal:** [Positive] — This pattern reconstructs the location hierarchy by chaining textual evidence with graph structure.

**Confidence:** [Medium] — This is a powerful method for finding containing locations that are not directly mentioned in the Head's description. However, its precision can be moderate, as it may identify intermediate hierarchical levels (like provinces) that might be considered incorrect answers in some datasets.

**Verification Type:** [Deterministic] — The pattern relies on finding a specific anchor entity in the text and then verifying a specific edge in the graph.

**Verification Query:** Does the Head's description mention an anchor entity 'X', and does the graph contain an edge `(Tail, isLocatedIn_inv, X)`?

**Where to Check:** The Head's description for a plausible anchor location name 'X'. Then, the Tail candidate's neighbor list for an `isLocatedIn_inv` edge pointing to 'X'.

**Accept if:** An entity name 'X' is found in the Head's description, and the graph contains the edge `(Tail, isLocatedIn_inv, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`County Dublin`): The `Glasnevin` description mentions "Dublin". We use `Dublin` as the anchor 'X'. The entity `County Dublin` has the edge: `- isLocatedIn_inv -> \`Dublin\``. — Hard Negative contrast: The entity `Northern Ireland` does not have an edge `- isLocatedIn_inv -> \`Dublin\`` in its neighbor list.

**Rationale:** This pattern operationalizes the transitive property of `isLocatedIn`. If `Head` is in `X` (from text) and `X` is in `Tail` (from the graph edge `(X, isLocatedIn, Tail)`), then `Head` is in `Tail`. This is crucial for "cold-start" entities like `Glasnevin` that have no initial graph edges but have descriptive text.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Location Type Compatibility

**Signal:** [Negative] — This pattern disqualifies candidates that are ontologically unsuitable for the tail position of an `isLocatedIn` relation.

**Confidence:** [High] — The `isLocatedIn` relation has a strong semantic requirement that its tail argument must be a location. Identifying a non-location candidate is a very reliable reason for disqualification.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail entity a person, event, organization, or abstract concept rather than a geographical location or administrative region?

**Where to Apply:** The Tail entity's name and description to determine its fundamental type.

**Accept if:** The Tail's description or name clearly indicates it is not a location that can contain other entities (e.g., it is a person, mythological figure, organization, or event).

**Concrete Example:**
- For `[Negative]`: Principle: "The tail of an `isLocatedIn` relation must be a geographical or administrative region." — Hard Negative type: The hard negative `Fingal` is described as a "legendary hero in Irish mythology". A mythological hero is not a geographical location that can contain a cemetery. — Correct answer contrast: Correct answers like `Dublin` (a city) and `Ireland` (a country) are valid geographical/administrative regions.

**Rationale:** This pattern applies basic ontological constraints. It is useful for pruning candidates that are categorically incorrect, especially when graph data might be noisy or contain metaphorical links (e.g., an organization being "located in" an idea).

### Pattern 4.2: Geographic Non-Contradiction

**Signal:** [Negative] — This pattern uses world knowledge to prune candidates that are geographically inconsistent with location information in the Head's description.

**Confidence:** [Medium] — The rule is highly precise when it applies. Confidence is rated Medium because it depends on correctly parsing a location from the Head's description and having the external knowledge to check for contradictions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head's description mention a specific location 'X' (e.g., 'Dublin'), and does general geographic knowledge indicate that 'X' is not located within the Tail entity (e.g., 'Munster')?

**Where to Apply:** The Head's description to find an anchor location, then use general world knowledge to check if that anchor can be contained within the Tail candidate.

**Accept if:** The Head's description contains a known location 'X', and the Tail candidate is a location that is known *not* to contain 'X' (e.g., they are two different cities, or 'X' is a city in a province different from the Tail).

**Concrete Example:**
- For `[Negative]`: Principle: "A location cannot be in two separate, non-overlapping regions at the same hierarchical level." — Hard Negative type: The `Glasnevin` description states it is in "Dublin". The candidate `Munster` is a province in Ireland that does not contain Dublin. Therefore, `Glasnevin` cannot be in `Munster`. — Correct answer contrast: The candidate `Leinster` (a hard negative in this sample, but geographically correct) is the province that *does* contain Dublin, so it would not be filtered by this rule. The correct answer `County Dublin` contains the city of Dublin, so there is no contradiction.

**Rationale:** This pattern leverages external world knowledge to enforce geographic consistency. It is more powerful than simple string matching and can prune candidates that are of the correct type (e.g., province) but are the wrong specific instance.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative] | [High]     | [Semantic]        | Always apply first: to eliminate candidates that are not locations.        |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early: to eliminate candidates from conflicting countries.           |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply after high-confidence negative filters to find directly stated answers. |
| 4    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply to prune geographically inconsistent candidates.                       |
| 5    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply last: to discover transitively-implied locations via graph traversal. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it checks for the most fundamental requirement of the relation's tail: being a location. It is a highly precise, ontological filter.
- **Pattern 2.2** is ranked second. It is another high-precision negative filter based on a near-certain geographical fact (an entity isn't in two countries at once).
- **Pattern 2.1** is ranked third as it is the strongest and most direct form of positive evidence. If an entity's own description says where it is, that is a primary signal.
- **Pattern 4.2** is ranked fourth. It is a powerful negative filter but requires more complex semantic/world knowledge reasoning than the higher-ranked patterns, making it a good secondary check.
- **Pattern 3.1** is ranked last. While crucial for discovering answers not explicitly mentioned in the text, it is a form of inference (transitivity) that is more prone to over-generation than direct evidence. It should be used to expand the candidate set after the more precise patterns have been applied.