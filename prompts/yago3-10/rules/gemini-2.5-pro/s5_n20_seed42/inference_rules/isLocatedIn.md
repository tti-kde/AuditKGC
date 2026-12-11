# Relation Analysis: `isLocatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity is a smaller geographic, administrative, or functional entity that is physically or jurisdictionally contained within the larger Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name in Head Name/Description

**Signal:** [Positive] — A direct mention of the larger location in the smaller location's name or description is very strong evidence of containment.

**Confidence:** [High] — This pattern relies on explicit textual statements, which are typically accurate for location information.

**Verification Type:** [Deterministic] — The check is for a literal substring match, which is a binary operation.

**Verification Query:** "Does the Head entity's name or description contain the Tail entity's name as a verbatim substring?"

**Where to Look:** The full string of the Head entity's name and its description.

**Accept if:** The Tail entity's name appears as a substring within the Head entity's name or description text.

**Concrete Example:**
- For `[Positive]`: Correct answer (`North Carolina`): For the query `(Elizabethtown, North Carolina, isLocatedIn, ?)`, the Head's name is "`Elizabethtown, North Carolina`", which contains the Tail's name. — Hard Negative contrast: The name of the hard negative `Charlotte` does not appear in the Head's name or description.

**Rationale:** Geographic entities are frequently named or described using a "specific, general" format (e.g., "City, State" or "X is a company in Country Y"). This pattern directly captures this common and reliable convention.

### Pattern 2.2: Sibling Location by Name Suffix

**Signal:** [Negative] — This pattern identifies peer locations (e.g., two cities in the same state) which are not in a containment relationship.

**Confidence:** [Medium] — It relies on a common naming convention (e.g., `City, State`) being used consistently for entities at a similar hierarchical level. It may fail if conventions are inconsistent or if a containing region lacks a type keyword.

**Verification Type:** [Deterministic] — The pattern is based on string parsing and keyword matching.

**Verification Query:** "Do the Head and Tail names both contain the same comma-separated suffix, and the Tail's name does not contain a geographic type keyword indicating it's a larger region?"

**Where to Look:** Head and Tail entity names.

**Accept if:** (1) The Head's name is of the form `[Place A], [Region C]`. (2) The Tail's name is of the form `[Place B], [Region C]`. (3) `[Region C]` is identical in both. (4) The Tail's name does NOT contain keywords such as "County", "Department", "Region", "Desert", "Parish", or "Borough".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Raleigh, North Carolina`): For query `(Elizabethtown, North Carolina, isLocatedIn, ?)`, the Head is `Elizabethtown, North Carolina` and the hard negative is `Raleigh, North Carolina`. Both share the suffix ", North Carolina". The Tail name "Raleigh, North Carolina" does not contain a region-type keyword. — Correct answer contrast: The correct answer `Bladen County, North Carolina` also shares the suffix ", North Carolina", but its name contains the keyword "County", so the pattern does not fire.

**Rationale:** This pattern formalizes the intuition that "City A, State" is not located in "City B, State". It uses the absence of a larger region type keyword (like "County") in the tail's name as a proxy for identifying it as a peer-level entity that cannot contain the head.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Contained Entity

**Signal:** [Positive] — This pattern leverages the hierarchy of location: if a small entity X is located in the Head, and we find that X is also located in the Tail, it suggests the Head is likely a sub-region of the Tail.

**Confidence:** [High] — This is a strong logical inference based on the semantics of `isLocatedIn`. It represents the path `Head <-isLocatedIn- X -isLocatedIn-> Tail`.

**Verification Type:** [Deterministic] — It's a check for specific edges in the graph.

**Verification Query:** "Does there exist any entity X that has an `isLocatedIn` edge to the Head, which also has an `isLocatedIn` edge to the Candidate Tail?"

**Where to Check:** The neighbors of the Head (via `isLocatedIn_inv`) and the neighbors of the Candidate Tail.

**Accept if:** There exists an entity `X` such that the graph contains both `(X, isLocatedIn, Head)` and `(X, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Utah`): For query `(Washington County, Utah, isLocatedIn, ?)`, the Head `Washington County, Utah` has a neighbor `isLocatedIn_inv -> \`Hurricane, Utah\``. This means `(Hurricane, Utah, isLocatedIn, Washington County, Utah)` exists. We then check the entity `Hurricane, Utah` and find it has the neighbor `isLocatedIn -> \`Utah\``. Since `Utah` is the candidate, this pattern fires. — Hard Negative contrast: For the hard negative `Salt Lake City`, the edge `(Hurricane, Utah, isLocatedIn, Salt Lake City)` does not exist in the graph, so the pattern does not fire.

**Rationale:** This pattern captures a co-containment relationship. Finding a specific, smaller entity `X` that is verifiably inside both the Head and the Tail is strong evidence that the Head is a sub-region of the Tail.

### Pattern 3.2: Inverse Relation Exists

**Signal:** [Negative] — If the Tail is located in the Head, the Head cannot be located in the Tail, as this would violate the hierarchical nature of geographic containment.

**Confidence:** [High] — This is a fundamental property of an asymmetric, hierarchical relation. It provides a definitive reason to exclude a candidate.

**Verification Type:** [Deterministic] — It's a direct check for a specific edge in the graph.

**Verification Query:** "Does the Candidate Tail have an `isLocatedIn` edge pointing to the Head?"

**Where to Check:** The outgoing `isLocatedIn` edges from the Candidate Tail entity.

**Accept if:** The graph contains the edge `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hurricane, Utah`): For query `(Washington County, Utah, isLocatedIn, ?)`, the candidate is `Hurricane, Utah`. The sample data for this hard negative notes "Existing relations with Head: [isLocatedIn_inv]", which means `(Washington County, Utah, isLocatedIn_inv, Hurricane, Utah)`, which is equivalent to `(Hurricane, Utah, isLocatedIn, Washington County, Utah)`. The pattern fires, providing strong negative evidence. — Correct answer contrast: For the correct answer `Utah`, the edge `(Utah, isLocatedIn, Washington County, Utah)` does not exist.

**Rationale:** The `isLocatedIn` relation is asymmetric. This pattern correctly identifies and excludes candidates that are "downstream" in the hierarchy from the head entity, which is the opposite of the correct relationship.

### Pattern 3.3: Transitive Location Path

**Signal:** [Positive] — This pattern formalizes the transitive property of location: if A is in B, and B is in C, then A must be in C.

**Confidence:** [High] — Transitivity is a core logical property of containment relations, making this a very reliable inference pattern.

**Verification Type:** [Deterministic] — It's a check for a specific 2-hop path of `isLocatedIn` edges in the graph.

**Verification Query:** "Does the Head have an `isLocatedIn` edge to an intermediate entity X, which in turn has an `isLocatedIn` edge to the Candidate Tail?"

**Where to Check:** The `isLocatedIn` neighbors of the Head, and their subsequent `isLocatedIn` neighbors.

**Accept if:** There exists an entity `X` such that the graph contains `(Head, isLocatedIn, X)` and `(X, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`North Carolina`): For a query `(Charlotte, isLocatedIn, ?)`, a correct answer is `North Carolina`. The entity `Charlotte` has an edge `isLocatedIn -> \`Mecklenburg County, North Carolina\``. The entity `Mecklenburg County, North Carolina` has an edge `isLocatedIn -> \`North Carolina\``. The 2-hop path exists, so the pattern fires. — Hard Negative contrast: For a hard negative like `Colombia`, the path `Charlotte -> Mecklenburg County, North Carolina -> Colombia` does not exist.

**Rationale:** This pattern is the most direct structural implementation of the `isLocatedIn` hierarchy. It allows inference to "climb" the location hierarchy from a specific place to a more general one (e.g., City -> County -> State).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Nationality/Adjective Clue in Description

**Signal:** [Positive] — Adjectives describing nationality (demonyms) in an entity's description are strong clues for the country it is located in, especially for non-geographic entities like companies.

**Confidence:** [Medium] — While generally reliable, a company can be described by its origin nationality but have primary operations elsewhere. It serves as a strong heuristic when more direct signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Does the Head's description contain a demonym (e.g., 'British', 'Colombian', 'American') that corresponds to the Candidate Tail country?"

**Where to Apply:** The Head entity's description text, mapping the demonym to its corresponding country.

**Accept if:** The Head's description contains a demonym, and the Tail is the country associated with that demonym.

**Concrete Example:**
- For `[Positive]`: Principle: "Companies, organizations, or cultural products are often described by the nationality of their origin or primary location." — Correct answer type: For the query `(Rage Software, isLocatedIn, ?)`, the description for `Rage Software` is "Rage Software is a **British** video game developer...". The demonym "British" corresponds to the country `United Kingdom`, which is a correct answer. — Hard Negative contrast: A hard negative like `Europe` is a continent, not a country, and doesn't directly match "British". A hard negative like `London` is a city; while it's in the UK, the signal "British" points most directly to the country level.

**Rationale:** When direct location mentions or structural paths are absent, demonyms in an entity's description provide a powerful semantic clue about its country-level location. This is crucial for completing facts about organizations, which may lack the rich structural connections of geographic entities.

### Pattern 4.2: Peer-Level Geographic Exclusion

**Signal:** [Negative] — This pattern uses domain knowledge to identify candidates that are at the same hierarchical level as the head (e.g., two cities, two neighborhoods), making containment impossible.

**Confidence:** [High] — By definition, two distinct geographic entities of the same type and at the same level of a hierarchy do not contain one another. This is a fundamental geographic principle.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge of geographic entity types, are the Head and Candidate Tail peers at the same level of the administrative or geographic hierarchy?"

**Where to Apply:** Entity names and descriptions, interpreted with general knowledge about geographic hierarchies (e.g., city, county, state, country).

**Accept if:** The Head and Tail can be identified from their names or types as distinct entities at the same hierarchical level (e.g., both are cities, both are neighborhoods in the same city, both are states).

**Concrete Example:**
- For `[Negative]`: Principle: "Geographic containment is hierarchical; entities at the same level of a hierarchy (peers) do not contain each other." — Hard Negative type: For the query `(Golden Square Mile, isLocatedIn, ?)`, the hard negative `Old Montreal` is also a well-known historic district in Montreal. General knowledge identifies them as peer neighborhoods, not one inside the other. — Correct answer contrast: Correct answers like `Montreal` (city), `Quebec` (province), and `Canada` (country) are all at higher, containing levels of the geographic hierarchy than the neighborhood `Golden Square Mile`.

**Rationale:** This pattern applies common-sense geographic reasoning to exclude invalid candidates. It is especially powerful for discriminating between a correct containing region and incorrect "sibling" or "cousin" regions that are textually and structurally similar. It provides a semantic check that complements syntax-based rules like Pattern 2.2.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively prune candidates that are part of the head. |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When the Head's name or description explicitly mentions the Tail's name.     |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | To find containing regions via transitivity (e.g., City -> State -> Country).  |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | To confirm containment by finding a smaller entity located in both Head and Tail. |
| 5    | 4.2        | [Negative] | [High]     | [Semantic]        | To exclude peer-level entities (e.g., City A is not in City B).            |
| 6    | 2.2        | [Negative] | [Medium]   | [Deterministic]   | A syntactic rule to implement peer exclusion based on naming conventions.      |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when other signals are sparse, using demonyms to find the country. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Pattern 3.2** is ranked first because it is a definitive, high-confidence negative pattern based on the fundamental asymmetry of the relation.
-   **Patterns 2.1, 3.3, and 3.1** are ranked next as they are high-confidence positive patterns based on direct textual evidence or core logical properties (transitivity, co-containment). They are the most reliable ways to find correct answers.
-   **Pattern 4.2** is ranked above its syntactic counterpart (2.2) because the general principle of peer exclusion is more robust than a rule based on naming conventions, which can have exceptions.
-   **Pattern 2.2** is a useful, deterministic implementation of the peer-exclusion idea but is ranked lower due to its reliance on specific string formats.
-   **Pattern 4.1** is ranked last as it is the most heuristic pattern, providing a valuable semantic hint (especially for non-geographic entities) but is less direct than location mentions or structural paths.