# Relation Analysis: `isLocatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity is a place, organization, or feature that is geographically or administratively contained within the Tail entity, which is a larger geographical or administrative area.

---

## 2. Textual Patterns

### Pattern 2.1: Comma-Separated Location in Head Name

**Signal:** [Positive] — The naming convention `[Specific Place], [Broader Place]` directly encodes a location relationship.

**Confidence:** [High] — This is a very common and reliable naming pattern for geographic entities, making it a high-precision signal.

**Verification Type:** [Deterministic] — This pattern relies on a simple, unambiguous string match based on the comma delimiter.

**Verification Query:** Does the Head entity name contain a comma, and does the substring after the comma and space exactly match the Tail entity name?

**Where to Look:** The Head entity name.

**Accept if:** The Head name is of the form `A, B` and the Tail name is `B`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`North Carolina`): The Head entity `Elizabethtown, North Carolina` contains ", North Carolina", which matches the Tail entity name. — Hard Negative contrast: For the same Head, the Hard Negative `Gaston County, North Carolina` does not match the substring "North Carolina".

**Rationale:** This pattern captures a standard cartographic and address naming convention where a more specific location is disambiguated by its containing state, province, or country. It is a highly reliable indicator when present.

### Pattern 2.2: Location Mentioned in Head Description

**Signal:** [Positive] — The Head's definition explicitly states its location, which is a direct form of evidence.

**Confidence:** [High] — A direct statement like "located in" or "is a ... in" is strong, unambiguous evidence, assuming the description is accurate.

**Verification Type:** [Semantic] — It requires identifying location-indicating phrases and matching the place name, which is more than a literal substring search.

**Verification Query:** Does the Head's description contain the Tail's name in a phrase that indicates containment (e.g., "located in", "a city in", "part of")?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains a phrase like `... located in [Tail Name] ...` or `... is a [type] in [Tail Name] ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bladen County, North Carolina`): The Head `Elizabethtown, North Carolina` has the description "Elizabethtown, North Carolina is a small town located in Bladen County...". — Hard Negative contrast: The description for `Elizabethtown, North Carolina` does not mention the Hard Negative `Gaston County, North Carolina`.

**Rationale:** Entity descriptions are created to provide definitional context. An explicit mention of the containing location is one of the most fundamental and reliable pieces of information provided.

### Pattern 2.3: Nationality Adjective in Description

**Signal:** [Positive] — A demonym (e.g., "British," "Colombian") in an entity's description is a strong clue about the country it is located in.

**Confidence:** [Medium] — This is a reliable signal for identifying the country, but it doesn't help with more specific locations like cities or states. The mapping from adjective to country name is also semantic.

**Verification Type:** [Semantic] — This pattern requires mapping a demonym (adjective) to its corresponding country (noun), which is a semantic link.

**Verification Query:** Does the Head's description contain a demonym or nationality adjective that corresponds to the Tail entity's country name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains an adjective like "British" and the Tail is "United Kingdom", or "Colombian" and the Tail is "Colombia".

**Concrete Example:**
- For `[Positive]`: Correct answer (`United Kingdom`): The Head `Rage Software` has the description "Rage Software is a British video game developer...". The adjective "British" corresponds to the Tail `United Kingdom`. — Hard Negative contrast: The description does not contain an adjective corresponding to the Hard Negative `London`.

**Rationale:** For non-geographic entities like companies or organizations, their national identity or origin is often a key part of their description and directly implies their location at the country level.

---

## 3. Structural Patterns

### Pattern 3.1: Transitive Containment

**Signal:** [Positive] — If an entity `X` is located in the Head, and `X` is also located in the Tail, it suggests the Head is a sub-region of the Tail.

**Confidence:** [High] — This pattern reflects the transitive nature of the `isLocatedIn` relation and is a strong indicator of a valid hierarchical relationship.

**Verification Type:** [Deterministic] — This pattern is based on checking for a specific 2-hop path in the graph, which is an exact structural check.

**Verification Query:** Does the Head have an outgoing `isLocatedIn_inv` edge to an entity `X` which, in turn, has an outgoing `isLocatedIn` edge to the Tail?

**Where to Check:** The neighbors of the Head's `isLocatedIn_inv` neighbors.

**Accept if:** There exists an entity `X` such that the graph contains both `(Head, isLocatedIn_inv, X)` and `(X, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Utah`): The Head `Washington County, Utah` has the neighbor `- isLocatedIn_inv -> \`Hurricane, Utah\``. The entity `Hurricane, Utah` has the neighbor `- isLocatedIn -> \`Utah\``. This two-hop path supports the relation. — Hard Negative contrast: The Hard Negative is `Western United States`. The entity `Hurricane, Utah` has neighbors `- isLocatedIn -> \`Mojave Desert\``, `- isLocatedIn -> \`United States\``, `- isLocatedIn -> \`Utah\``, `- isLocatedIn -> \`Washington County, Utah\``, but no `isLocatedIn` edge to `Western United States`.

**Rationale:** This pattern formalizes the logic that "a part of my part is a part of me." If something is inside the Head, and that something is also inside the Tail, it provides strong evidence that the Head itself is contained within the Tail.

### Pattern 3.2: Inverse Relation Exists

**Signal:** [Negative] — If the Tail is located in the Head, the Head cannot be located in the Tail, as this would imply they are the same entity or create a location cycle.

**Confidence:** [High] — The existence of the inverse relation is a direct contradiction to the queried relation for distinct geographic entities.

**Verification Type:** [Deterministic] — This is a direct check for an existing edge in the graph.

**Verification Query:** Does an `isLocatedIn_inv` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's direct neighbors.

**Accept if:** The graph contains the edge `(Head, isLocatedIn_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hurricane, Utah`): For the query starting with Head `Washington County, Utah`, its dictionary entry contains the edge `- isLocatedIn_inv -> \`Hurricane, Utah\``, which means `Hurricane, Utah` is located *in* `Washington County, Utah`. — Correct answer contrast: The dictionary entry for `Washington County, Utah` does not contain an `isLocatedIn_inv` edge to the correct answer `Utah`.

**Rationale:** The `isLocatedIn` relation is asymmetric and hierarchical. Finding the inverse relation `(Tail, isLocatedIn, Head)` means the candidate is a smaller entity contained within the head, making it impossible for the head to also be contained within the candidate. This is a powerful disqualifying signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Hierarchy Consistency

**Signal:** [Positive] — The relationship between two geographic entities should be consistent with standard geopolitical hierarchies (e.g., city in a state, state in a country).

**Confidence:** [Medium] — This is a strong guiding principle, but it relies on correctly inferring entity types from names, which can be ambiguous or inconsistent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common keywords in their names (e.g., "City", "County", "State", "Country"), is the Head entity of a type that can be contained within the Tail entity's type?

**Where to Apply:** Entity names and general knowledge about administrative divisions.

**Accept if:** The inferred type of the Head is smaller than or subordinate to the inferred type of the Tail (e.g., Head is a city, Tail is a state; Head is a county, Tail is a country).

**Concrete Example:**
- For `[Positive]`: Principle: "Geopolitical entities form a containment hierarchy." — Correct answer type: For a Head like `Elizabethtown, North Carolina` (a town/city), a Tail like `Bladen County, North Carolina` (a county) is a valid container. — Hard Negative contrast: For a Head like `Washington County, Utah` (a county), a Hard Negative like `Hurricane, Utah` (a city) is not a valid container, as counties are not located inside cities.

**Rationale:** This pattern uses common-sense domain knowledge about how places are organized to prune the search space. It is especially useful for rejecting "sibling" candidates (e.g., a city cannot be located in another city) or "parent" candidates (e.g., a state cannot be located in one of its cities).

### Pattern 4.2: Organization/Feature in Location

**Signal:** [Positive] — The Head can be a non-geographic entity (like a company, airport, or university) that has a physical location, while the Tail must be a geographic area.

**Confidence:** [Medium] — This helps correctly frame queries where the Head is not a place itself. Its confidence is medium because identifying entity types from names is a heuristic.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head's name or type indicate it is an organization, building, or point of interest, while the Tail's name indicates it is a geopolitical or geographic area?

**Where to Apply:** Entity names and descriptions to infer the types of Head and Tail.

**Accept if:** The Head is an entity like a company, airport, or university, and the Tail is an entity like a city, state, or country.

**Concrete Example:**
- For `[Positive]`: Principle: "Organizations and man-made features are located within geographic areas." — Correct answer type: For a Head like `Rage Software` (a company), a Tail like `Liverpool` (a city) is a valid and expected type of container. — Hard Negative contrast: A candidate like `Ubisoft Montreal` (another company) would be an invalid container for `Rage Software`, as one company is not `isLocatedIn` another in this sense.

**Rationale:** This pattern clarifies the valid types for the Head and Tail in the `isLocatedIn` relation. It confirms that organizations, buildings, and other features can be the Head, but the Tail must be a container with geographic extent. This prevents incorrect inferences, such as locating one company inside another.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1 | 3.2 | [Negative] | [High] | [Deterministic] | Always apply first; a definitive exclusion rule. |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | When Head name follows the `A, B` convention. |
| 3 | 2.2 | [Positive] | [High] | [Semantic] | When Head description is available and detailed. |
| 4 | 3.1 | [Positive] | [High] | [Deterministic] | When Head has `isLocatedIn_inv` neighbors to check. |
| 5 | 2.3 | [Positive] | [Medium] | [Semantic] | When Head description contains nationality clues. |
| 6 | 4.1 | [Positive] | [Medium] | [Semantic] | As a general filter, especially to reject sibling/parent locations. |
| 7 | 4.2 | [Positive] | [Medium] | [Semantic] | When the Head is a non-geographic entity (e.g., company, airport). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a deterministic, high-confidence negative signal that provides a direct contradiction to the query. It is the most precise filter.
- **Pattern 2.1** is ranked second because it leverages a highly reliable and deterministic naming convention, offering strong positive evidence directly from the entity's name.
- **Pattern 2.2** is next, as an explicit statement of location in a description is also high-confidence evidence, though slightly less deterministic than a name pattern.
- **Pattern 3.1** provides strong, structural proof of the location hierarchy. It is ranked below textual patterns as it requires specific graph structures to be present.
- **Pattern 2.3** is a reliable textual signal but is less precise than the others as it only identifies the country, not a more specific location.
- **Patterns 4.1 and 4.2** are ranked last as they are general heuristics based on inferred entity types. They are valuable for filtering and providing context when more direct evidence is unavailable, but they are less precise than specific textual or structural evidence.