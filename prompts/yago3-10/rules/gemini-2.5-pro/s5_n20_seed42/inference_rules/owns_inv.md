# Relation Analysis: `owns_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is owned by the Tail entity; the Tail is the owner and the Head is the asset or subsidiary.

---

## 2. Textual Patterns

### Pattern 2.1: Prefix Naming Convention

**Signal:** [Positive] — A shared prefix often indicates a parent company-subsidiary relationship, which is a form of ownership.

**Confidence:** [High] — This is a very common and reliable naming convention for corporate ownership structures.

**Verification Type:** [Deterministic] — This is a direct string comparison that does not require semantic interpretation.

**Verification Query:** "Is the candidate Tail's name a non-trivial prefix of the Head's name?"

**Where to Look:** The full entity names of the Head and the candidate Tail.

**Accept if:** The Head's name starts with the candidate Tail's full name, typically followed by a space or other separator.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ubisoft`): The name "Ubisoft" is a prefix of the Head's name `Ubisoft Red Storm`. — Hard Negative contrast: For the query (`Ubisoft Red Storm`, `owns_inv`, ?), the hard negative `Epic Games` does not share a prefix with the Head.

**Rationale:** Companies often name their subsidiaries by prepending the parent company's name to a more specific identifier (e.g., a location or function). This pattern is highly precise for identifying corporate parent-subsidiary relationships.

### Pattern 2.2: Owner/Asset Keyword Match

**Signal:** [Positive] — The presence of keywords indicating an "owner" type in the Tail and an "asset" type in the Head is a strong semantic signal for this hierarchical relation.

**Confidence:** [Medium] — This pattern relies on semantic interpretation of keywords which can be ambiguous, but it correctly identifies the nature of the relationship in many non-corporate cases.

**Verification Type:** [Semantic] — Requires understanding the meaning of words like "Department", "League", "Airport", and "Team".

**Verification Query:** "Does the candidate Tail's name or description contain keywords for an owning organization (e.g., 'corporation', 'company', 'department', 'league', 'association'), and does the Head's name or description contain keywords for a typical asset (e.g., 'team', 'airport', 'station', 'center')?"

**Where to Look:** Entity names and descriptions.

**Accept if:** The candidate Tail's name/description suggests it is a managing/owning organization, and the Head's name/description suggests it is a manageable/ownable asset or entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`National Basketball Association`): The Tail's name contains "Association", a type of owning organization, and the Head `Roanoke Dazzle` is described as a "professional basketball team", a type of ownable asset for a league. — Hard Negative contrast: For the query (`Roanoke Dazzle`, `owns_inv`, ?), the hard negative `Virginia Squires` is also a "team", not an owning "association" or "league".

**Rationale:** The `owns` relationship connects entities of different hierarchical levels (e.g., organization owns asset, league owns team). This pattern captures this fundamental semantic type constraint, making it effective where simple name matching fails.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Ownership Pattern

**Signal:** [Positive] — An entity that owns things similar to the Head is a very plausible owner for the Head itself.

**Confidence:** [High] — This pattern is based on strong inductive evidence from the graph and was observed to be highly discriminative across all sample cases, covering corporate, government, and sports domains.

**Verification Type:** [Semantic] — It requires determining if the Head is "similar" to the Tail's other owned entities, which can be based on name patterns or semantic type.

**Verification Query:** "Does the candidate Tail have outgoing `owns` edges to other entities that are semantically similar to the Head?"

**Where to Check:** The candidate Tail's outgoing `owns` edges as listed in the Entity Dictionary.

**Accept if:** The candidate Tail has at least one outgoing `owns` edge to an entity that is of the same type as the Head (e.g., both are airports, both are sports teams, both are corporate subsidiaries).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alaska Department of Transportation & Public Facilities`): `- owns -> Bethel Airport`, `- owns -> Fairbanks International Airport`, `- owns -> Nome Airport`. These are all airports, and the Head `Ted Stevens Anchorage International Airport` is also an airport. — Hard Negative contrast: For the same query, the hard negative `PenAir` has no outgoing `owns` edges in the provided dictionary.

**Rationale:** Owners tend to own collections of similar assets. Observing that a candidate already owns entities of the same class as the Head is strong evidence that it might also own the Head. This "sibling" evidence is a powerful structural signal.

### Pattern 3.2: Head is Located In Tail

**Signal:** [Positive] — For certain entity types like venues and infrastructure, being physically located within a municipality is often correlated with being owned by that municipality.

**Confidence:** [Medium] — This pattern is precise but has narrow applicability. It works well for city/venue ownership but not for corporate or other types of ownership.

**Verification Type:** [Deterministic] — This is a check for a specific, observable edge type in the graph.

**Verification Query:** "Does an `isLocatedIn` edge exist from the Head to the candidate Tail?"

**Where to Check:** The Head's outgoing edges as listed in its Entity Dictionary entry.

**Accept if:** The graph contains the triple `(Head, isLocatedIn, candidate Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Phoenix, Arizona`): The dictionary for `US Airways Center` shows the edge `- isLocatedIn -> Phoenix, Arizona`. — Hard Negative contrast: For the same query, the hard negative `Phoenix College` is also in Phoenix, but there is no direct edge `(US Airways Center, isLocatedIn, Phoenix College)`.

**Rationale:** Public infrastructure and major venues are often owned by the city or administrative region they are located in. This provides a direct structural shortcut for this specific ownership scenario.

### Pattern 3.3: Sibling Rivalry

**Signal:** [Negative] — This pattern identifies and disqualifies candidates that are peers or siblings of the Head, rather than hierarchical parents.

**Confidence:** [High] — An entity rarely owns another entity of the exact same specific type and hierarchical level (e.g., one team owning another team). This is a reliable exclusionary rule.

**Verification Type:** [Semantic] — Requires comparing the entity "type" of the Head and candidate Tail based on their names and descriptions.

**Verification Query:** "Are the Head and the candidate Tail of the same specific entity type (e.g., both are sports teams, both are arenas, both are development studios)?"

**Where to Check:** Entity names and descriptions.

**Accept if:** The Head and candidate Tail can be classified as the same kind of entity at the same hierarchical level.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Scottrade Center`): For the query (`US Airways Center`, `owns_inv`, ?), the Head `US Airways Center` is an arena. The hard negative `Scottrade Center` is also an arena. One arena is unlikely to own another. — Correct answer contrast: The correct answer `Phoenix, Arizona` is a city, a different and hierarchically superior entity type to an arena.

**Rationale:** The `owns` relation is inherently hierarchical. This pattern excludes candidates that are at the same level as the Head, making it a powerful filter for correctly identifying the parent entity in the hierarchy.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Ownership Principle

**Signal:** [Positive] — This pattern leverages the common-sense understanding that ownership is a hierarchical relationship between an organization and an asset.

**Confidence:** [Medium] — While generally true, the exact nature of the hierarchy (e.g., corporation->subsidiary, league->team, government->infrastructure) varies by domain and requires interpretation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge of the domain (e.g., business, sports, government), is the candidate Tail a plausible hierarchical parent entity for the Head?"

**Where to Apply:** Entity names and descriptions, to infer their real-world types and relationship.

**Accept if:** The Tail represents an organization or entity that typically holds or manages entities of the Head's type.

**Concrete Example:**
- For `[Positive]`: Principle: "Professional sports leagues are governing bodies that can own or franchise individual teams." — Correct answer type: For a Head that is a professional basketball team (`Roanoke Dazzle`), a candidate that is a professional basketball league (`National Basketball Association`) is a plausible owner. — Hard Negative contrast: Another professional basketball team (`Virginia Squires`) is a peer, not a hierarchical parent, and thus an unlikely owner based on this principle.

**Rationale:** This pattern formalizes the high-level reasoning that `owns` implies a parent-child or owner-asset structure. It is useful as a fallback when direct structural or textual links in the KG are missing or ambiguous, forcing reliance on understanding the real-world roles of the entities.

### Pattern 4.2: Geographic/Jurisdictional Ownership

**Signal:** [Positive] — This pattern applies the principle that government or administrative entities often own public assets located within their geographic boundaries.

**Confidence:** [Medium] — This is a strong heuristic for public infrastructure but does not apply to private corporate ownership, limiting its general applicability.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Head a type of public infrastructure or venue, and is the Tail the governing administrative body for the Head's location?"

**Where to Apply:** Entity names and descriptions, to infer location and entity type.

**Accept if:** The Head is an entity like an airport, stadium, or public facility, and the Tail is a city, state, or government department corresponding to the Head's location.

**Concrete Example:**
- For `[Positive]`: Principle: "State-level government departments of transportation are responsible for and often own major transportation infrastructure like airports within that state." — Correct answer type: For a Head that is an airport in Alaska (`Ted Stevens Anchorage International Airport`), the `Alaska Department of Transportation & Public Facilities` is a plausible owner. — Hard Negative contrast: A private airline operating in Alaska (`PenAir`) is a user of the infrastructure, not its owner.

**Rationale:** This pattern captures a specific, common type of ownership tied to geography and public administration. It provides a reasoning framework for cases like municipal ownership of venues, especially if a direct `isLocatedIn` edge is not present in the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Semantic]        | Always check first; strong evidence if candidate owns entities similar to Head. |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | For corporate entities; highly precise when Tail's name is a prefix of Head's. |
| 3    | 3.3        | [Negative] | [High]     | [Semantic]        | As a strong filter to disqualify candidates that are peers of the Head.      |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | For venues/infrastructure; check if Head has a direct `isLocatedIn` edge to Tail. |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When stronger patterns don't apply; check for owner/asset keywords.        |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback: apply general principle of hierarchical ownership.               |
| 7    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Fallback: apply principle of government ownership of local infrastructure.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most powerful and broadly applicable pattern, providing strong inductive evidence that was discriminative in all provided sample cases across different domains.
- **Pattern 2.1** is ranked second due to its extremely high precision. Although its coverage is limited to corporate naming conventions, it is nearly definitive when it fires.
- **Pattern 3.3** is ranked third as a highly effective negative filter. By eliminating "sibling" entities, it significantly narrows the search space to hierarchically appropriate candidates.
- **Pattern 3.2** is a precise, deterministic structural check for a specific but common ownership scenario (municipal ownership). It is ranked below the more general patterns.
- **Pattern 2.2** is a broader semantic pattern that serves as a good fallback when the more precise structural and naming patterns do not apply.
- **Patterns 4.1 and 4.2** are ranked last as they represent general world knowledge principles. They are essential for reasoning when KG-native signals are sparse but should be used as a final confirmation or tie-breaker rather than a primary signal.