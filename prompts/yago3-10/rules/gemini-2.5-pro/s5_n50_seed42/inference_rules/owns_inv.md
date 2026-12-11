# Relation Analysis: `owns_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity owns or is the parent organization of the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Name Prefix Match

**Signal:** [Positive] — This pattern identifies a common naming convention for subsidiaries, where the parent company's name is used as a prefix.

**Confidence:** [High] — This is a very strong and reliable signal for corporate ownership, though it has limited coverage.

**Verification Type:** [Deterministic] — This is a direct string comparison.

**Verification Query:** Is the Tail's entity name a prefix of the Head's entity name?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head's name string starts with the Tail's full name string, followed by a space or other separator.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ubisoft`): The Tail's name "Ubisoft" is a prefix of the Head's name "Ubisoft Red Storm". — Hard Negative contrast: The name "Epic Games" is not a prefix of "Ubisoft Red Storm".

**Rationale:** Companies often name their subsidiaries, divisions, or local branches by appending a specifier to the parent company's name. This pattern is a highly precise indicator of a direct parent-subsidiary relationship.

### Pattern 2.2: Semantic Type Match from Descriptions

**Signal:** [Positive] — This pattern confirms that the Tail is a type of entity that logically owns or governs the type of entity the Head is.

**Confidence:** [High] — This is a very strong semantic signal that relies on the quality of entity descriptions. It captures the fundamental nature of the ownership relationship.

**Verification Type:** [Semantic] — This requires interpreting the roles of the Head and Tail from their descriptions.

**Verification Query:** Does the Tail's description identify it as a type of organization (e.g., corporation, league, government agency, city) that typically owns entities of the type described for the Head (e.g., subsidiary, team, infrastructure, venue)?

**Where to Look:** The entity descriptions for the Head and Tail.

**Accept if:** The Tail's description defines it as a plausible owner/operator, and the Head's description defines it as a plausible asset/subsidiary.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alaska Department of Transportation & Public Facilities`): Its description states it is a "government agency responsible for overseeing the transportation infrastructure". The Head, `Ted Stevens Anchorage International Airport`, is a type of transportation infrastructure. — Hard Negative contrast: The hard negative `PenAir` is described as a "regional airline", which *uses* airport infrastructure but does not typically own major state airports.

**Rationale:** An ownership relation is fundamentally a relationship between specific types of entities (an owner and a property). This pattern verifies that the candidate pair fits a valid type-level ownership template (e.g., league owns team, corporation owns subsidiary, city owns venue).

### Pattern 2.3: Shared Brand Keyword

**Signal:** [Positive] — This pattern suggests a shared brand identity between the Head and Tail, which is common in corporate families.

**Confidence:** [Medium] — While often correct, it's less precise than a prefix match because a shared keyword can sometimes indicate a partnership, a location, or a common topic rather than ownership.

**Verification Type:** [Semantic] — Identifying a "brand" keyword requires interpretation and is not a purely mechanical process.

**Verification Query:** Do the Head's name and the Tail's name share a non-generic, core identifying token (e.g., a brand name like 'Fox')?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** A significant, non-generic word or phrase from the Tail's name also appears in the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`21st Century Fox`): The Head `Fox Television Stations` and the Tail `21st Century Fox` both share the core brand keyword "Fox". — Hard Negative contrast: `The Madison Square Garden Company` is a hard negative for the query on `Fox Television Stations` and does not share the "Fox" keyword.

**Rationale:** Entities within the same corporate structure often share a common brand name, even if they are not in a direct parent-subsidiary naming convention. This is a good signal for identifying members of the same corporate family, one of which is likely the owner.

### Pattern 2.4: Brand Mismatch Exclusion

**Signal:** [Negative] — This pattern identifies a candidate as a likely competitor rather than an owner, which is a strong disqualifying signal.

**Confidence:** [Medium] — This is a useful heuristic for pruning irrelevant candidates in the same industry, but correctly identifying "brand" and "competitor" status is semantic and can be ambiguous.

**Verification Type:** [Semantic] — This requires identifying and comparing brand identifiers within entity names and understanding their market relationship.

**Verification Query:** Does the Head's name contain a brand identifier (e.g., 'Ubisoft') that is different from a brand identifier in the Tail's name (e.g., 'Epic Games'), while both entities are of a similar semantic type (e.g., 'video game company')?

**Accept if:** The Head's name indicates Brand A, the Tail's name indicates Brand B (where A is not B), and their descriptions suggest they are in the same industry.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Epic Games`): For the query on `Ubisoft Red Storm`, the Head contains the brand "Ubisoft". The candidate Tail `Epic Games` is also a video game company but has a different brand identifier. This mismatch suggests it is a competitor, not the owner. — Correct answer contrast: The correct answer `Ubisoft` matches the brand identifier in the Head's name.

**Rationale:** In a competitive market, it is highly unlikely for a company to be owned by its direct competitor. When the Head and a candidate Tail appear to be from the same industry but have different core brand names, it's strong evidence against an ownership relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Owns Similar Entities

**Signal:** [Positive] — This pattern indicates that the candidate Tail functions as an "owner" of entities that are of the same type as the Head, which is very strong evidence.

**Confidence:** [High] — This is a powerful structural pattern. An entity that already owns several items of a certain type is a very strong candidate for owning another item of that same type.

**Verification Type:** [Semantic] — Determining if other owned entities are "similar" to the Head requires semantic comparison of their names or types.

**Verification Query:** Does the Tail have outgoing `owns` edges to other entities that are semantically similar to the Head?

**Where to Check:** The Tail's outgoing `owns` edges and the names/descriptions of the entities those edges point to.

**Accept if:** The Tail has one or more `owns` edges to entities that share a type or key descriptive terms with the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`National Basketball Association`): The Tail `National Basketball Association` has outgoing `owns` edges to other basketball teams, such as `- owns -> \`Fayetteville Patriots\`` and `- owns -> \`Huntsville Flight\``. The Head, `Roanoke Dazzle`, is also a basketball team. — Hard Negative contrast: The hard negative `Lega Basket Serie A` has no outgoing `owns` edges in the provided data, making it an unlikely owner in this context.

**Rationale:** This pattern establishes the candidate's role in the graph as a "parent" or "holding" entity. If a company owns multiple game studios, it's a prime candidate to be the owner of another game studio. This is one of the most reliable indicators of an ownership relationship.

### Pattern 3.2: Head is Located In Tail

**Signal:** [Positive] — This pattern identifies cases where a municipality or jurisdiction owns public infrastructure located within its boundaries.

**Confidence:** [High] — When it applies, this is a very precise signal. It is specific to public ownership of venues, airports, and other civic assets.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have an `isLocatedIn` edge pointing to the Tail?

**Where to Check:** The Head's outgoing edges.

**Accept if:** An edge `(Head, isLocatedIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Phoenix, Arizona`): The Head `US Airways Center` has an existing edge `- isLocatedIn -> \`Phoenix, Arizona\`` in its neighbor list, which points directly to the correct Tail. — Hard Negative contrast: The hard negative `Phoenix College` is also located in Phoenix, but there is no direct `isLocatedIn` edge from `US Airways Center` to `Phoenix College`.

**Rationale:** It is common for cities, states, or other administrative regions to own major public venues, airports, and infrastructure located within their geographical boundaries. The presence of an `isLocatedIn` edge from the asset (Head) to the city (Tail) is a strong indicator of this specific type of ownership.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Parent Organization

**Signal:** [Positive] — This pattern uses general world knowledge about organizational structures as a fallback when specific textual or structural signals are weak.

**Confidence:** [Low] — This is a broad heuristic and less precise than patterns based on direct KG evidence. It serves as a general sanity check.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of corporate, government, or organizational structures, is the Tail a type of entity that would typically own or operate an entity like the Head?

**Where to Apply:** The entity types, as inferred from their names and general knowledge (e.g., "NBA" is a league, "Roanoke Dazzle" is a team).

**Accept if:** The Tail represents a higher-level entity in a typical hierarchy relative to the Head (e.g., League > Team, Corporation > Division, Government Agency > Public Facility).

**Concrete Example:**
- For `[Positive]`: Principle: "Leagues or associations often own or operate their constituent teams, especially in developmental leagues." — Correct answer type: `National Basketball Association` is a major professional league, making it a plausible owner for a smaller team like `Roanoke Dazzle`. — Hard Negative contrast: `Virginia Squires` is another basketball team. In general, one team does not own another team, making it an implausible owner.

**Rationale:** This pattern captures the fundamental logic of ownership hierarchies that may not be explicitly encoded in entity descriptions. It helps to filter out candidates that are peers or subordinates of the Head, even if they are thematically related, by enforcing a "parent-owns-child" structural constraint based on world knowledge.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | For assets (venues, airports) owned by a city/region.                      |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | For corporate subsidiaries following a "Parent Name + Suffix" convention.    |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | When a candidate already has `owns` edges to entities similar to the Head. |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | When descriptions clearly define a valid owner/property type relationship. |
| 5    | 2.4        | [Negative] | [Medium]   | [Semantic]        | To exclude candidates that are likely competitors, not owners.             |
| 6    | 2.3        | [Positive] | [Medium]   | [Semantic]        | When Head and Tail share a brand name but don't fit the prefix rule.       |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback when other signals are weak or absent.                       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 (Head is Located In Tail)** is ranked first because it is a deterministic structural check with extremely high precision for the specific cases it covers (e.g., public infrastructure).
- **Pattern 2.1 (Name Prefix Match)** is ranked second. It is also deterministic and highly precise, making it a top-tier signal for corporate ownership.
- **Pattern 3.1 (Tail Owns Similar Entities)** is third. It is a very powerful structural pattern that establishes the candidate's role as an "owner" in the graph. Its high confidence and strong evidence make it a primary discriminator.
- **Pattern 2.2 (Semantic Type Match)** is ranked fourth. It is a highly reliable semantic check that validates the fundamental logic of the ownership relation, covering nearly all cases.
- **Pattern 2.4 (Brand Mismatch Exclusion)** is a negative filter placed in the middle. It's effective for pruning strong but incorrect distractors (competitors) that might otherwise score well on positive signals.
- **Pattern 2.3 (Shared Brand Keyword)** is ranked below the more precise patterns. It provides a good positive signal but is more prone to noise than prefix matching or type analysis.
- **Pattern 4.1 (Plausible Parent Organization)** is ranked last. It is the most general and least precise pattern, intended as a fallback to apply general world knowledge when more specific evidence from the graph is unavailable.