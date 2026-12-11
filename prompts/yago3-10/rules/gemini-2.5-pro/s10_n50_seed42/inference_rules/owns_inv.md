# Relation Analysis: `owns_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is owned by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Owner-type Language in Tail Definition

**Signal:** [Positive] — An entity whose definition includes words related to owning, operating, or managing other entities is a strong candidate for being an owner.

**Confidence:** [High] — This is a direct textual signal of the candidate's primary function, which aligns perfectly with the `owns` relationship.

**Verification Type:** [Semantic] — This pattern requires interpreting words like "publisher", "conglomerate", or "portfolio" in the context of ownership, which is a semantic task.

**Verification Query:** Does the Tail's definition contain keywords suggesting it is a holding entity, such as "owns", "operates", "portfolio of", "publisher", or "conglomerate"?

**Where to Look:** The Tail's entity definition text.

**Accept if:** The definition contains explicit ownership-related terminology.

**Concrete Example:**
- For `[Positive]`: Correct answer (`A+E Networks`): "A+E Networks is a global media company that owns and operates a portfolio of television channels, including A&E, History, Lifetime, and Viceland." — Hard Negative contrast: The definition for `Ann Keen` ("British politician who served as the Member of Parliament...") contains no such ownership language.

**Rationale:** Entities that are defined by their function of owning or managing other assets are prime candidates for the `owns_inv` relation. This pattern captures the explicit statement of this function.

### Pattern 2.2: Semantic Domain Match

**Signal:** [Positive] — An owner and its asset typically operate in the same or a closely related business domain.

**Confidence:** [Medium] — While a domain match is necessary, it's not sufficient, as it can also identify competitors or peers (see Hard Negatives for Sample 3). It's a good signal but requires other patterns for disambiguation.

**Verification Type:** [Semantic] — Determining if "video game developer" and "video game company" are in the same domain requires semantic understanding.

**Verification Query:** Does the Tail's definition indicate it operates in the same industry or field of activity as the Head?

**Where to Look:** The definitions of both the Head and the Tail.

**Accept if:** Keywords related to the industry or activity in the Head's definition are also present in the Tail's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Activision Blizzard`): The Head `Vicarious Visions` is a "video game development studio". The Tail `Activision Blizzard` is a "leading video game company". Both share the "video game" domain. — Hard Negative contrast: For query `(Denver Nuggets, owns_inv, ?)`, the hard negative `Democratic Party (United States)` is in the domain of politics, which does not match the Head's basketball domain.

**Rationale:** Ownership relationships are most common between entities within the same value chain or industry. A media company owns a TV channel; a game publisher owns a development studio. This pattern enforces that logical constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Location vs. Owner

**Signal:** [Negative] — An entity is rarely owned by the geographical location it resides in. This pattern helps filter out common but incorrect candidates that are spatially related but not hierarchically.

**Confidence:** [High] — This is a reliable heuristic for disqualifying a frequent type of hard negative. While a city can own an asset within it (e.g., an airport), the `isLocatedIn` relation itself is a poor proxy for ownership and often indicates a wrong answer.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between the Head and the candidate Tail.

**Verification Query:** Does the Head have an `isLocatedIn` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** An edge `isLocatedIn -> Tail` exists for the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Manchester (New Hampshire)`): For the query on `Manchester–Boston Regional Airport`, the candidate `Manchester (New Hampshire)` is a hard negative. The Head's dictionary entry shows: `- isLocatedIn -> \`\_\_Manchester (New Hampshire)\`` — Correct answer contrast: The correct answer `Manchester` does not have an `isLocatedIn` relationship from the Head.

**Rationale:** The `isLocatedIn` relation describes containment, while `owns` describes control or possession. These are fundamentally different relationships. Hard negatives are often generated from nearby entities in the graph, and this pattern correctly identifies that a location is not an owner.

### Pattern 3.2: Creator is Owner

**Signal:** [Positive] — The entity that created an asset is often its initial owner. This is a strong indicator, especially for projects, buildings, and companies.

**Confidence:** [Medium] — While a strong signal, it can be ambiguous. As seen in the `CityCenter` example, multiple entities can be involved in creation (architects, developers, financiers), but typically only one is the primary owner. It often requires other patterns to disambiguate.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific, observable edge in the graph.

**Verification Query:** Does the Head have a `created_inv` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbors include the edge `created_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Government of Spain`): The Head `RTVE` has the neighbor: `- created_inv -> \`\_\_Government of Spain\`` — Hard Negative contrast: For the same query, the hard negative `Pozuelo de Alarcón` is linked by `isLocatedIn`, not `created_inv`.

**Rationale:** In many domains (e.g., construction, corporate spin-offs, public works), the creator and owner are the same entity. The `created_inv` edge provides a powerful structural shortcut to identify a likely owner.

### Pattern 3.3: Shared Affiliates

**Signal:** [Positive] — When two organizations share a large number of affiliated individuals (e.g., players, employees), it suggests a strong structural link, such as a parent-subsidiary or team-affiliate relationship.

**Confidence:** [Low] — This signal can be noisy. Individuals can be affiliated with multiple, unrelated organizations. However, in specific domains like sports, a high overlap between a major league team and a minor league team is a strong indicator of an ownership/affiliate structure.

**Verification Type:** [Semantic] — Evaluating the significance of shared neighbors requires context; a few shared key personnel can be more meaningful than many transient affiliates.

**Verification Query:** Do the Head and the Tail share a significant number of common neighbors via `isAffiliatedTo_inv` or `playsFor_inv` edges?

**Where to Check:** The neighbor lists of the Head and the Tail.

**Accept if:** The Head and Tail have multiple common neighbors connected by relations like `isAffiliatedTo_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`San Antonio Spurs`): The Head `Austin Toros` has the neighbor `- isAffiliatedTo_inv -> \`\_\_Danny Green (basketball)\``. The candidate `San Antonio Spurs` also has the neighbor `- isAffiliatedTo_inv -> \`\_\_Danny Green (basketball)\``. They share 5 such neighbors. — Hard Negative contrast: The hard negative `Republican Party (United States)` shares no neighbors with `Austin Toros`.

**Rationale:** This pattern detects operational relationships. In sports, players are frequently moved between a parent club and its affiliate/development team. This high degree of personnel overlap, observable through shared neighbors, is strong evidence of the underlying ownership structure.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Entity Type

**Signal:** [Positive] — Ownership is an inherently hierarchical relationship. The owner (Tail) is typically a larger or more powerful type of entity than the asset (Head).

**Confidence:** [High] — This principle is fundamental to corporate and organizational structures. It is highly effective at distinguishing between a true owner and a peer/competitor that might otherwise seem like a good match.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of business and organizations, is the Tail's entity type (e.g., publisher, holding company, league) hierarchically superior to the Head's entity type (e.g., developer, studio, team)?

**Where to Apply:** Entity names and definitions, interpreted with domain knowledge about corporate structures.

**Accept if:** The Tail represents a parent-level entity and the Head represents a child-level or asset-level entity (e.g., Company > Studio, Publisher > Developer, NBA Team > D-League Team).

**Concrete Example:**
- For `[Positive]`: Principle: "In the video game industry, 'publishers' or 'companies' own development 'studios'." — Correct answer type: For the query on `Vicarious Visions` (a "development studio"), the correct answer `Activision Blizzard` is a "video game company," a parent type. — Hard Negative contrast: Hard negatives like `Naughty Dog` are also "development studios," making them peers, not hierarchical superiors.

**Rationale:** This pattern provides crucial disambiguation when textual or structural signals are ambiguous. For example, when multiple entities helped create an asset (Pattern 3.2), this rule helps identify the business owner (e.g., `MGM Resorts`) from the service providers (e.g., `Gensler`, an architecture firm).

### Pattern 4.2: Public or State Ownership

**Signal:** [Positive] — Certain types of assets, particularly infrastructure and national entities, are commonly owned by government bodies.

**Confidence:** [Medium] — While many such assets are state-owned, privatization is also common. This pattern is a strong heuristic but not universally true.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a type of entity often subject to public ownership (e.g., public broadcaster, national infrastructure, airport, state-owned enterprise), and is the Tail the corresponding government entity (city, country, etc.)?

**Where to Apply:** Entity names and definitions, interpreted with knowledge of civics and economics.

**Accept if:** The Head is a public asset/entity and the Tail is the relevant government body.

**Concrete Example:**
- For `[Positive]`: Principle: "National public broadcasters are typically owned or funded by the national government." — Correct answer type: For `RTVE` (a "Spanish public broadcasting corporation"), the `Government of Spain` is the logical owner. — Hard Negative contrast: `Pozuelo de Alarcón` is the city where RTVE is located, but a national broadcaster is owned by the national government, not a municipality.

**Rationale:** This pattern captures a major class of ownership that doesn't follow typical corporate structures. It provides a specific rule for cases where the owner is a state or public entity, which might not be obvious from purely textual or other structural patterns.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are merely the location of the Head.                     |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply early as a strong positive structural signal. If it fires, the candidate is highly plausible.       |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply to enforce the fundamental parent-child nature of ownership; crucial for disambiguating peers.      |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Look for explicit "owner" language in the candidate's definition.                                         |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Apply when the Head is a potential public asset to check for a corresponding government owner.             |
| 6    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use as a general check to ensure the Head and candidate operate in the same business domain.              |
| 7    | 3.3        | [Positive] | [Low]      | [Semantic]        | Use as a confirmatory signal, especially in domains like sports where affiliate sharing is meaningful.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1 - Negative Location):** This is a high-precision, deterministic negative filter. It's ranked first because it efficiently removes a large class of common, incorrect candidates with minimal computation.
- **Rank 2 (Pattern 3.2 - Creator is Owner):** This deterministic structural pattern points to a very strong causal link to ownership. While it can be ambiguous, its presence is a powerful positive signal that deserves high priority.
- **Rank 3 (Pattern 4.1 - Hierarchical Entity Type):** This general knowledge pattern is ranked highly because it encodes the core logic of ownership. It is the most effective tool for disambiguating between true owners and peers/competitors, a common challenge that weaker signals cannot resolve.
- **Rank 4 (Pattern 2.1 - Owner-type Language):** This pattern is a direct textual confirmation of a candidate's role as an owner. It's highly reliable when present.
- **Rank 5 (Pattern 4.2 - Public Ownership):** This is a specialized but precise pattern for a common ownership scenario not covered by corporate logic. It's ranked below the more general patterns.
- **Rank 6 (Pattern 2.2 - Semantic Domain Match):** This is a necessary but not sufficient condition. It's a good general filter but less precise than the patterns above it, so it's used as a broader check.
- **Rank 7 (Pattern 3.3 - Shared Affiliates):** This pattern is the most domain-specific and potentially noisy. It is ranked last as it is best used as a final piece of supporting evidence rather than a primary driver of the decision.