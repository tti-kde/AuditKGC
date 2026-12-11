# Relation Analysis: `owns_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is the owner, parent company, or governing body of the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Prefix Match

**Signal:** [Positive] — This is a common naming convention where a subsidiary or asset includes the parent organization's name as a prefix.

**Confidence:** [High] — When this pattern occurs, it is a very strong indicator of a direct ownership relationship, with few false positives.

**Verification Type:** [Deterministic] — This is a simple, objective string prefix check on the entity names.

**Verification Query:** Is the Tail's entity name a prefix of the Head's entity name?

**Where to Look:** The full entity names of the Head and the Tail.

**Accept if:** The string for the Tail's name is an exact prefix of the string for the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ubisoft`): The name "Ubisoft" is a prefix of the Head entity's name "Ubisoft Red Storm". — Hard Negative contrast: The name `Epic Games` is not a prefix of "Ubisoft Red Storm".

**Rationale:** Companies often name their divisions or subsidiaries by appending a descriptor to the parent company's name (e.g., Microsoft Research, Google X). This pattern directly captures that common and reliable naming convention.

### Pattern 2.2: Shared Name Keyword

**Signal:** [Positive] — Related entities within a corporate or organizational family often share a core branding keyword in their names.

**Confidence:** [Medium] — This is a good heuristic for identifying a potential parent company, but it can also fire on sibling entities, making it less precise than a prefix match.

**Verification Type:** [Semantic] — It requires identifying a shared, significant keyword, not just any overlapping substring.

**Verification Query:** Do the Head and Tail entity names share a significant, non-generic keyword (e.g., a proper noun like "Fox")?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** A proper noun or key branding term is present in both the Head's name and the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`21st Century Fox`): Shares the keyword "Fox" with the Head entity `Fox Television Stations`. — Hard Negative contrast: `The Madison Square Garden Company` does not share a significant keyword with `Fox Television Stations`.

**Rationale:** This pattern identifies candidates that belong to the same corporate family. While it doesn't always distinguish the parent from siblings, it is effective at filtering out entirely unrelated entities.

### Pattern 2.3: Exclusion by Entity Type

**Signal:** [Negative] — The `owns` relation has strong type constraints; certain entity types like individual people or abstract political parties do not typically own assets like airports or corporations in a knowledge graph context.

**Confidence:** [High] — This is a reliable filter for pruning candidates that are semantically incompatible with the role of an owner.

**Verification Type:** [Semantic] — It requires interpreting the entity's name or definition to determine its fundamental type.

**Verification Query:** Does the Tail's name or definition indicate it is an individual person or a political party?

**Where to Look:** The Tail's name (e.g., for suffixes like "(politician)") and its description.

**Accept if:** The Tail is described as a person (e.g., "governor", "politician") or a political party.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Tony Knowles (politician)`): The description "is a former Democratic governor of Alaska" clearly identifies the entity as a person. — Correct answer contrast: The correct answer, `Alaska Department of Transportation & Public Facilities`, is described as a "government agency", which is a plausible owner type for an airport.

**Rationale:** This pattern enforces basic ontological consistency. An airport is owned by a governing body or a corporation, not by an individual politician who happens to be associated with the region. This reliably eliminates a common class of incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Parent of Peer Entities

**Signal:** [Positive] — If a candidate Tail owns other entities that are peers or siblings of the Head, it is very likely the parent entity of the Head as well.

**Confidence:** [High] — This is the strongest and most reliable pattern observed. It reflects the fundamental structure of an ownership hierarchy: a parent owns a collection of similar children.

**Verification Type:** [Semantic] — It requires assessing whether the other owned entities are "peers" of the Head, which is a semantic judgment (e.g., they are all airports, or all game studios).

**Verification Query:** Does the Tail have an outgoing `owns` edge to at least one other entity that is of the same type as the Head?

**Where to Check:** The Tail's list of outgoing neighbors for the `owns` relation.

**Accept if:** The Tail has an edge `(Tail, owns, PeerEntity)`, where `PeerEntity` is in the same category as the Head (e.g., another airport, another TV studio, another sports team).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Alaska Department of Transportation & Public Facilities`): `- owns -> Fairbanks International Airport` — Hard Negative contrast: The dictionary entry for `PenAir` shows no outgoing `owns` edges, so it does not demonstrate ownership of any peer entities.

**Rationale:** This pattern is highly effective because it seeks evidence of the candidate's function as a parent entity. A company that owns multiple airports is a very plausible owner for another airport. This pattern successfully identified the correct owner type in all sample cases.

### Pattern 3.2: Exclusion of Sibling/Subsidiary

**Signal:** [Negative] — An entity that is itself owned by another entity is likely a subsidiary or sibling, not the ultimate parent entity sought in the query.

**Confidence:** [High] — This is a very precise negative filter. If a candidate is known to be in a subordinate position in one ownership chain, it's unlikely to be the parent in another.

**Verification Type:** [Deterministic] — This is a direct check for the presence of an `owns_inv` edge on the candidate Tail.

**Verification Query:** Does the Tail have an outgoing `owns_inv` edge, indicating it is owned by another entity?

**Where to Check:** The Tail's list of outgoing neighbors for the `owns_inv` relation.

**Accept if:** The Tail's neighbor list contains at least one `owns_inv` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Fox Broadcasting Company`): `- owns_inv -> 21st Century Fox` — Correct answer contrast: The dictionary entry for the correct answer, `21st Century Fox`, has no outgoing `owns_inv` edges, indicating it is a top-level owner in this context.

**Rationale:** This pattern effectively prunes sibling entities. In the `Fox Television Stations` query, many candidates are "Fox" companies, but only the true parent (`21st Century Fox`) is not itself owned by another "Fox" entity in the provided graph context.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Ownership Type

**Signal:** [Positive] — The relationship between the Head and Tail must be a plausible ownership scenario based on real-world knowledge of how organizations and assets are structured.

**Confidence:** [Medium] — This is a powerful semantic check but relies on general world knowledge, which can be complex to model. It serves as a crucial fallback when other signals are weak.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of corporate, public, and organizational structures, is the Tail a plausible type of entity to own the Head?

**Where to Apply:** The entity names and descriptions of the Head and Tail, interpreted with domain knowledge about common ownership structures.

**Accept if:** The relationship aligns with a known ownership archetype (e.g., government agency owns public infrastructure, holding company owns a subsidiary, sports league governs a team).

**Concrete Example:**
- For `[Positive]`: Principle: "Government agencies often own and manage major public infrastructure within their jurisdiction." — Correct answer type: `Alaska Department of Transportation & Public Facilities` (a state agency) is a plausible owner for `Ted Stevens Anchorage International Airport` (public infrastructure). — Hard Negative contrast: `PenAir` (an airline) is a user or tenant of an airport, not its owner. This is a less plausible ownership relationship.

**Rationale:** This pattern captures the fundamental semantics of the `owns` relation. It helps differentiate between true ownership and other relationships like location, usage, or partnership, which often create ambiguity through shared neighbors or keywords.

### Pattern 4.2: Scale and Scope Hierarchy

**Signal:** [Positive] — An owner entity is typically larger in organizational scale or broader in scope than the entity it owns.

**Confidence:** [Medium] — This is a strong heuristic for establishing hierarchy, but "scope" can be subjective. It's most useful for comparing a clear parent (e.g., a global corporation) to a clear subsidiary (e.g., a single studio).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity broader in scope, scale, or hierarchical level than the Head entity?

**Where to Apply:** The entity names and descriptions, to infer the relative scale of the organizations.

**Accept if:** The Tail represents a larger organizational unit (e.g., parent company, league, city) while the Head represents a smaller component (e.g., subsidiary, team, venue).

**Concrete Example:**
- For `[Positive]`: Principle: "A parent organization's scope encompasses its various individual components or subsidiaries." — Correct answer type: `Ubisoft`, a multinational video game company, is hierarchically superior and broader in scope than `Ubisoft Red Storm`, a single development studio. — Hard Negative contrast: `Epic Games`, while also a game company, is a peer/competitor, not a parent organization, and thus is not hierarchically above `Ubisoft Red Storm`.

**Rationale:** This pattern leverages the inherent asymmetry of the ownership relation. The owner is the whole, and the owned is the part. This helps distinguish the correct parent from sibling or peer entities that may be similar in type but are at the same or a lower level in the hierarchy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Semantic]        | Always; this is the most reliable structural indicator of a parent entity. |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a candidate's name is a prefix of the head's; highly precise signal.  |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | To prune candidates that are confirmed to be subsidiaries of other entities. |
| 4    | 2.3        | [Negative] | [High]     | [Semantic]        | To prune candidates whose entity type is incompatible with being an owner. |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | To identify candidates within the same corporate family.                   |
| 6    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a semantic check to confirm the owner is of a larger scale than the owned. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general fallback to assess if the ownership relationship is plausible.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it was the most powerful and universally applicable positive signal across all sample cases, directly identifying the function of a parent entity.
- **Pattern 2.1** is ranked second for its extremely high precision. Though its coverage is lower, a prefix match is almost never wrong.
- **Patterns 3.2 and 2.3** are high-precision negative filters that are crucial for pruning the candidate list of structurally or semantically invalid options. They are ranked highly because reliably removing bad options is as important as finding good ones.
- **Pattern 2.2** is a useful but less precise positive signal, good for initial filtering but requiring other patterns for final validation.
- **Patterns 4.2 and 4.1** are ranked last as they represent general semantic reasoning. They are essential for handling ambiguity and sparse data but are less precise and more subjective than the structural and deterministic textual patterns. They provide a final "common sense" check.