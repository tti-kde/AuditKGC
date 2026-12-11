# Relation Analysis: `isLocatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is geographically or organizationally located within the Head entity. This means the base relation `(Tail, isLocatedIn, Head)` is true. The Head is typically a larger geographical area (city, county, state) and the Tail is a smaller area, a specific point of interest, or an organization within it.

---

## 2. Textual Patterns

### Pattern 2.1: Geographic Suffix Match

**Signal:** [Positive] — This pattern indicates that the Head and Tail exist within the same larger administrative region (like a state or country), which is a necessary condition for containment.

**Confidence:** [Medium] — This is a strong heuristic for geographic entities, as it confirms they belong to the same top-level jurisdiction. However, it's not sufficient on its own, as many entities within a state are not located inside each other.

**Verification Type:** [Deterministic] — This is a simple string matching rule based on entity names.

**Verification Query:** Does the Tail's name end with the same geographic qualifier (e.g., ", State" or ", Country") as the Head's name?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Head's name contains a comma, and the substring following the comma in the Head's name is identical to the substring following a comma in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Harrisonville, Missouri`): "The name ends in ', Missouri', which matches the suffix of the Head entity `Cass County, Missouri`." — Hard Negative contrast: For the query on `Cass County, Missouri`, the hard negative `Kansas City Blades` does not have a name ending in ", Missouri" and fails this check.

**Rationale:** In geographical datasets, it is a common naming convention to append the state or country to disambiguate locations. If a Tail is located in a Head, they must both belong to the same larger container, which is often reflected in their names.

---

## 3. Structural Patterns

### Pattern 3.1: Parent Location Exclusion

**Signal:** [Negative] — This pattern identifies candidates that are parent locations of the Head, making it impossible for them to be located *inside* the Head.

**Confidence:** [High] — If the Head is located in the Tail, the Tail cannot be located in the Head (barring cyclical definitions, which are rare for location). This is a very reliable disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an `isLocatedIn` edge exist from the Head to the Tail candidate?

**Where to Check:** The outgoing neighbors of the Head entity.

**Accept if:** The graph contains the edge `(Head, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`New London County, Connecticut`): In the query for `(Groton, Connecticut, isLocatedIn_inv, ?)`, the entity dictionary for `Groton, Connecticut` shows the edge: `- isLocatedIn -> \`New London County, Connecticut\`` — Correct answer contrast: For the correct answer `U.S. Route 1A`, no such `(Groton, Connecticut, isLocatedIn, U.S. Route 1A)` edge exists.

**Rationale:** The query `(Head, isLocatedIn_inv, Tail)` seeks a `Tail` such that `(Tail, isLocatedIn, Head)` is true. If we observe `(Head, isLocatedIn, Tail)`, the relationship is reversed, making the candidate a parent or container of the Head, not something contained within it. This is a strong indicator of a common type of hard negative.

### Pattern 3.2: Shared Parent Location

**Signal:** [Positive] — This indicates that the Head and Tail are co-located within the same broader region, which is a prerequisite for many containment relationships (e.g., a city and a county must both be in the same state).

**Confidence:** [Low] — While often a necessary condition, it is not sufficient. Many entities can share a parent location without one being inside the other (e.g., two cities in the same state). It serves as a weak confirmation or a basic filter.

**Verification Type:** [Deterministic] — This pattern checks for a specific shared neighbor between the Head and Tail.

**Verification Query:** Do the Head and Tail entities both have an outgoing `isLocatedIn` edge to a common third entity?

**Where to Check:** The `isLocatedIn` neighbors of both the Head and the Tail.

**Accept if:** There exists an entity `P` such that the graph contains both `(Head, isLocatedIn, P)` and `(Tail, isLocatedIn, P)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Harrisonville, Missouri`): For the query on `Cass County, Missouri`, the dictionary shows `Cass County, Missouri`: `- isLocatedIn -> \`Missouri\`` and `Harrisonville, Missouri`: `- isLocatedIn -> \`Missouri\``. They share `Missouri` as a parent location. — Hard Negative contrast: The hard negative `Kansas City International Airport` does not have a direct `isLocatedIn -> \`Missouri\`` edge in its dictionary entry, so it does not share this specific parent with `Cass County, Missouri`.

**Rationale:** For a Tail to be located in a Head, they must logically exist within the same larger geographical context. This pattern verifies this basic contextual consistency. Its low confidence comes from the fact that it also identifies sibling locations, not just contained ones.

### Pattern 3.3: Region-Contains-City Anomaly

**Signal:** [Positive] — This pattern identifies a specific, counter-intuitive modeling choice where a large region is said to be `isLocatedIn` a city it contains.

**Confidence:** [Medium] — This is a highly specific pattern for a data modeling anomaly. When it applies, it can correctly identify answers that other patterns would miss, but it is not a general-purpose rule.

**Verification Type:** [Semantic] — It requires identifying entities as "regions" and "cities" and finding "peer" locations, which involves interpretation.

**Verification Query:** Is the Tail a region that has outgoing `isLocatedIn` edges to other cities that are peers of the Head city?

**Where to Check:** The outgoing `isLocatedIn` neighbors of the Tail candidate.

**Accept if:** The Tail is a region-like entity and has `isLocatedIn` edges pointing to entities that are known peers of the Head (e.g., other cities in the same county).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Northeast Ohio`): For the query on `(Canton, Ohio, isLocatedIn_inv, ?)`, the `Northeast Ohio` dictionary shows `- isLocatedIn -> \`Massillon, Ohio\``. `Massillon, Ohio` is a peer city to `Canton, Ohio` (both are in Stark County), which supports the idea that `Northeast Ohio` is a region containing both. — Hard Negative contrast: The hard negative `Stark County, Ohio` is a county, and its graph structure does not show it having outgoing `isLocatedIn` edges to cities; instead, it has incoming edges from them via `isLocatedIn_inv`.

**Rationale:** Some knowledge graphs use `isLocatedIn` inconsistently. In this specific anomaly, `(Region, isLocatedIn, City)` is used to mean the region contains the city. This pattern detects this structure by checking if the candidate "region" also "contains" (has `isLocatedIn` edges to) other known peer cities of the Head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Type Compatibility

**Signal:** [Positive] — This pattern leverages common-sense understanding of geography to validate a potential containment relationship.

**Confidence:** [High] — Hierarchical location rules are very consistent. A city can be in a county, but a county cannot be in another county. This provides a strong semantic check that complements structural patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of geography and organizations, is the Tail entity's inferred type something that can plausibly be located within the Head entity's inferred type?

**Where to Apply:** Entity names and descriptions, to infer types like "City", "County", "State", "Organization", "Building", etc.

**Accept if:** The inferred type of the Tail is hierarchically subordinate to the inferred type of the Head (e.g., Tail=City, Head=County; Tail=University, Head=City; Tail=Road, Head=Town).

**Concrete Example:**
- For `[Positive]`: Principle: "A city or town is a smaller administrative unit that can be located within a county." — Correct answer type: For the query `(Lincoln County, South Dakota, isLocatedIn_inv, ?)`, the correct answer `Canton, South Dakota` is a town, which is a compatible type to be located in a county. — Hard Negative contrast: The hard negative `Minnehaha County, South Dakota` is another county. Geographically, one county is not located inside another, so the types are incompatible.

**Rationale:** The physical and administrative world follows a location hierarchy. This pattern enforces that hierarchy, providing a powerful filter that structural data alone might not capture. It is especially effective at eliminating candidates of the same or a higher hierarchical type as the head (e.g., peer counties or parent states).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to disqualify parent locations.                         |
| 2    | 4.1        | Positive | High       | Semantic          | Apply as a primary filter based on entity type compatibility.              |
| 3    | 2.1        | Positive | Medium     | Deterministic     | Use as a strong heuristic when Head/Tail are named with geographic suffixes. |
| 4    | 3.3        | Positive | Medium     | Semantic          | Apply to check for the specific "region-in-city" modeling anomaly.         |
| 5    | 3.2        | Positive | Low        | Deterministic     | Use as a weak confirmation signal or a fallback filter.                    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic, negative filter. Eliminating candidates that are verifiably parent locations is the single most effective step.
- **Pattern 4.1** is ranked second because it enforces fundamental, real-world logic about location hierarchies. It is a highly confident semantic check that correctly prunes many invalid candidates (e.g., peer counties).
- **Pattern 2.1** is ranked third. It is a deterministic and often useful heuristic that captures a common naming convention, making it more precise than simply checking for any shared parent.
- **Pattern 3.3** is ranked fourth because it is a special-case rule designed to handle a specific data modeling anomaly. It is crucial for coverage on affected samples but is not broadly applicable.
- **Pattern 3.2** is ranked last because it is the least discriminative. While it captures a necessary condition (sharing a broader context), many hard negatives also satisfy it, making it a low-confidence signal best used for confirmation.