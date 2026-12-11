# Relation Analysis: `isLocatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a smaller geographical entity, organization, event, or landmark that is physically located within the geographical boundaries of the Head entity. This corresponds to the triple `(Tail, isLocatedIn, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains Head Name

**Signal:** [Positive] — This is a strong signal for containment, as organizations, landmarks, and sub-regions are frequently named after the larger location they are part of.

**Confidence:** [High] — This naming convention is very common and reliable, making it a high-precision indicator.

**Verification Type:** [Semantic] — This allows for minor variations in spelling, language, or abbreviation (e.g., `Bruges` vs. `Brugge`, `Giessen` vs. `Gießen`).

**Verification Query:** Does the Tail entity's name contain the Head entity's name as a prefix or a distinct word?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Tail's name contains the Head's name (or a common variant).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Montclair State University`): The name "Montclair State University" contains "Montclair", which is the core part of the Head entity name `Montclair, New Jersey`. — Hard Negative contrast: For the same query, the hard negative `Livingston, New Jersey` does not contain the word "Montclair".

**Rationale:** This pattern identifies entities that are explicitly named after their location, which is one of the most common and direct forms of the `isLocatedIn` relationship. Examples include universities, sports teams, and airports.

### Pattern 2.2: Tail is an Organization or Institution

**Signal:** [Positive] — This is a positive signal because organizations and institutions must have a physical location, and the Head (a place) is a plausible location for the Tail (an organization).

**Confidence:** [Medium] — While many correct answers are organizations, not all are. This pattern is good for identifying a large class of correct answers but doesn't cover geographical sub-regions or events.

**Verification Type:** [Semantic] — Identifying an entity as an organization requires interpreting its name (e.g., suffixes like F.C., K.V., University) or its description.

**Verification Query:** Does the Tail entity's name or description indicate it is an organization, company, team, or educational institution?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name includes suffixes like "F.C.", "A.F.C.", "K.V.", "University", "College", "Ltd.", or its description contains keywords like "club", "team", "university", "company", "organization", or "charity".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sunderland A.F.C.`): The name contains "A.F.C." and the description identifies it as a "professional football club". The Head is the city of `Sunderland`. — Hard Negative contrast: For the query `(Bruges, isLocatedIn_inv, ?)`, the hard negative `Ostend` is described as a "coastal city", not an organization.

**Rationale:** This pattern captures the common-sense rule that organizations are located *in* places. It helps distinguish plausible "containment" candidates from other geographical entities which might be peers or parents of the Head.

### Pattern 2.3: Sibling Location Name Format

**Signal:** [Positive] — This signal suggests the Tail is a geographical peer to the Head (e.g., another town in the same state), which is a valid relationship type in some sample cases.

**Confidence:** [Low] — This pattern is low confidence because it can also identify many hard negatives. It should only be used as a weak signal when stronger patterns (like name containment) are not present.

**Verification Type:** [Deterministic] — This is a simple check of string formatting and equality.

**Verification Query:** Do both the Head and Tail entity names follow a `[Place], [Larger Place]` format, and is the `[Larger Place]` part identical for both?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** Both Head and Tail names match a `(smaller_place, larger_place)` format (e.g., "City, State"), and the `larger_place` component is identical.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cessnock, New South Wales`): For the query `(Maitland, New South Wales, isLocatedIn_inv, ?)`, both the Head and Tail end with the identical string ", New South Wales". — Hard Negative contrast: In the query for `(Montclair, New Jersey, ...)`, hard negatives like `Livingston, New Jersey` also match this pattern, demonstrating its low precision and why it should be ranked low.

**Rationale:** This pattern identifies entities that are geographical peers. In this dataset, when no clear "contained" entity is available, peer entities from the same region are sometimes considered correct answers. This pattern provides a weak hint for such cases.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Capital of Tail

**Signal:** [Positive] — This indicates a specific, important administrative relationship where the Head serves as the center for the Tail region.

**Confidence:** [High] — When a city is the capital of a region, this specific function makes the `(City, isLocatedIn_inv, Region)` triple valid in this dataset, even though it seems to invert the geographical hierarchy.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head entity have an incoming `hasCapital` edge from the Tail candidate?

**Where to Check:** The Head entity's neighbor list for an inverse capital relation.

**Accept if:** The Head's neighbor list contains an edge of the form `hasCapital_inv -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`East Midlands`): For the query `(Nottingham, isLocatedIn_inv, ?)`, the Entity Dictionary entry for `Nottingham` shows the edge `hasCapital_inv -> East Midlands`. — Hard Negative contrast: For the same query, the hard negative `Nottinghamshire` is a parent region, but `Nottingham` is not its designated capital in the graph, so no `hasCapital_inv` edge exists.

**Rationale:** This pattern captures a special case where a parent region can be a correct answer. The `hasCapital` relationship provides the specific justification needed to override the usual hierarchical direction of `isLocatedIn`.

### Pattern 3.2: Shared Immediate Geographic Parent

**Signal:** [Positive] — This is a good indicator for identifying peer locations (e.g., towns within the same county) which can be correct answers.

**Confidence:** [Medium] — This pattern successfully identifies "sibling" location answers, but it can also fire on hard negatives if not used in conjunction with other patterns. Its utility depends on the context of the query.

**Verification Type:** [Semantic] — It requires checking for a specific type of common neighbor (`isLocatedIn` parent) across two entities.

**Verification Query:** Do the Head and the Tail candidate share at least one common parent location via an outgoing `isLocatedIn` edge?

**Where to Check:** The neighbor lists for both the Head and the Tail candidate.

**Accept if:** There exists an entity `P` such that the Head's neighbors include `isLocatedIn -> P` and the Tail's neighbors also include `isLocatedIn -> P`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cessnock, New South Wales`): For query `(Maitland, New South Wales, isLocatedIn_inv, ?)`, the `Maitland, New South Wales` entity has an edge `isLocatedIn -> Hunter Region`, and the `Cessnock, New South Wales` entity also has an edge `isLocatedIn -> Hunter Region`. — Hard Negative contrast: For the query `(Nottingham, isLocatedIn_inv, ?)`, the hard negative `Miss Switzerland` is located in `Bern` and shares no location parents with `Nottingham`.

**Rationale:** This pattern structurally confirms that two entities are co-located within the same larger region. This is the primary signal for identifying valid "sibling" relationships, such as one town to another in the same administrative area.

### Pattern 3.3: Disqualifying Competing Relationship

**Signal:** [Negative] — The existence of a different, specific relationship suggests `isLocatedIn_inv` is not the correct or primary relationship between the entities.

**Confidence:** [Medium] — This is a useful heuristic for pruning candidates that are related to the Head in other ways, but it's not universally applicable.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, named edges in the graph.

**Verification Query:** Does a non-location-based relationship, such as `happenedIn_inv` or `hasCapital_inv`, already exist between the Head and the Tail candidate?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbors include an edge like `happenedIn_inv -> \`\_\_Tail\`` or `hasCapital_inv -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Battle of Roosebeke`): For the query `(Bruges, isLocatedIn_inv, ?)`, the Entity Dictionary for `Bruges` shows the edge `happenedIn_inv -> Battle of Roosebeke`. — Correct answer contrast: For the same query, the correct answer `Cercle Brugge K.S.V.` has no such competing relationship with `Bruges`.

**Rationale:** The graph already encodes a more specific relationship between the Head and Tail (e.g., "event happened in place"). This implies that the general `isLocatedIn_inv` is redundant or less accurate, making the candidate a likely hard negative.

### Pattern 3.4: Tail is a Non-Capital Parent Location

**Signal:** [Negative] — This is a strong negative signal that prevents simple hierarchical inversion. A place cannot be located inside one of its own constituent parts.

**Confidence:** [High] — This rule is fundamental to the logic of location, but it includes a crucial exception for capitals (handled by Pattern 3.1).

**Verification Type:** [Deterministic] — It's a check for the presence of one edge and the absence of another.

**Verification Query:** Does the Head have an outgoing `isLocatedIn` edge to the Tail, AND does it NOT have an incoming `hasCapital` edge from the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbors include `isLocatedIn -> \`\_\_Tail\`` AND do NOT include `hasCapital_inv -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Nottinghamshire`): For the query `(Nottingham, isLocatedIn_inv, ?)`, the `Nottingham` entity has an edge `isLocatedIn -> Nottinghamshire` but does not have an edge `hasCapital_inv -> Nottinghamshire`. — Correct answer contrast: The correct answer `East Midlands` is also a parent, but it is excluded from this negative pattern because the edge `hasCapital_inv -> East Midlands` exists.

**Rationale:** This pattern correctly identifies and disqualifies parent locations as answers, which is generally correct (e.g., a county cannot be located in one of its cities). It specifically carves out an exception for the `hasCapital` case, making it a very precise filter for hard negatives.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Scope Mismatch

**Signal:** [Negative] — This pattern uses common sense to prune candidates that are geographically nonsensical, even if they seem plausible based on other weak signals.

**Confidence:** [Medium] — This is a reliable check when explicit geographic identifiers are present in names, but it cannot be applied to all candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail candidate intrinsically associated with a geographic location (e.g., a country or state) that is different from the Head's location?

**Where to Apply:** The Tail entity's name and description, evaluated against the known location of the Head.

**Accept if:** The Tail's name or definition explicitly ties it to a different, incompatible geography. For example, an entity with "Switzerland" in its name is a poor candidate for a location in the "United Kingdom".

**Concrete Example:**
- For `[Negative]`: Principle: "Entities with national identifiers in their name are located in that nation." — Hard Negative type: `Miss Switzerland` is a hard negative for a query with head `Nottingham` (UK). The name "Switzerland" implies a location in Switzerland, which is incompatible with being located in Nottingham. — Correct answer contrast: A genuine answer like `Crytek UK` has "UK" in its name, which is consistent with its location in `Nottingham`.

**Rationale:** This pattern provides a crucial sanity check that is not always present in the graph structure. It prevents the model from making absurd inferences by enforcing basic real-world geographic constraints that are obvious from entity names.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | High       | Deterministic     | Always apply first to remove invalid parent-location candidates.           |
| 2    | 2.1        | [Positive] | High       | Semantic          | Apply to find high-precision "containment" answers (e.g., orgs named after a city). |
| 3    | 3.1        | [Positive] | High       | Deterministic     | Apply to find the specific "capital city of a region" answer type.         |
| 4    | 3.3        | [Negative] | Medium     | Deterministic     | Use to prune candidates that have a different primary relationship.        |
| 5    | 4.1        | [Negative] | Medium     | Semantic          | Use as a common-sense check to eliminate geographically impossible answers. |
| 6    | 2.2        | [Positive] | Medium     | Semantic          | Use to identify plausible "organization in a city" candidates.             |
| 7    | 3.2        | [Positive] | Medium     | Semantic          | Use to find "sibling" locations that share a common parent region.         |
| 8    | 2.3        | [Positive] | Low        | Deterministic     | Use as a last-resort weak signal for finding sibling locations by name.    |

**Application order:** Apply patterns top-down. High-rank, high-confidence patterns (especially negative ones) should be used to make firm decisions. Lower-ranked patterns provide evidence when higher-ranked ones do not fire or are ambiguous.

**Priority rationale:**

- **Rank 1 (Pattern 3.4):** This is the most important negative filter. It correctly prunes the most confusing hard negatives (parent locations) while correctly allowing the `hasCapital` exception, making it extremely precise.
- **Rank 2 (Pattern 2.1):** This is the most reliable positive pattern for "containment" cases. An entity named after a place is almost certainly located there.
- **Rank 3 (Pattern 3.1):** This is the high-precision counterpart to 3.4. It specifically identifies the "parent region as answer" case, which is a critical but narrow exception.
- **Rank 4-5 (Patterns 3.3, 4.1):** These are strong negative filters that rely on graph context and general knowledge, respectively, to prune semantically close but incorrect candidates.
- **Rank 6-8 (Patterns 2.2, 3.2, 2.3):** These are positive patterns of decreasing precision. They are used to find evidence for containment (2.2) or sibling co-location (3.2, 2.3) when the high-precision patterns at the top do not apply. They are ranked lower because they have a higher chance of firing on hard negatives and require more context.