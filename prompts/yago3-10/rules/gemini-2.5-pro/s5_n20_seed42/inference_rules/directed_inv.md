# Relation Analysis: `directed_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is the director of the Head entity, which is typically a creative work such as a film or television show. This is the inverse of the `directed` relation, meaning `(Tail, directed, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Director

**Signal:** [Positive] — This is a fundamental type constraint; the `directed_inv` relation's tail must be a director.

**Confidence:** [High] — An entity not described as a director is extremely unlikely to be a correct answer.

**Verification Type:** [Semantic] — The role of "director" can be described in various ways, requiring interpretation of the description text.

**Verification Query:** Does the Tail's description identify them as a film or television director?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords such as "director", "filmmaker", or describes activities related to directing films or television.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Buzz Kulik`): "Buzz Kulik was an American film and television director known for his work on numerous popular TV shows and movies..." — Hard Negative contrast: For the query on `Look Back in Anger (film)`, the hard negative `Mary Ure`'s description is "Mary Ure was a talented Scottish actress...", which does not identify her as a director.

**Rationale:** This pattern enforces the basic semantic type of the relation's tail. While many hard negatives will also be directors (making this pattern insufficient on its own), it is a crucial first-pass filter to eliminate incorrectly typed candidates.

### Pattern 2.2: Head Description Mentions Tail as Director

**Signal:** [Positive] — This is direct, explicit textual evidence of the relationship.

**Confidence:** [High] — A film's summary naming its director is one of the most reliable signals possible.

**Verification Type:** [Deterministic] — This pattern checks for a literal name match in a specific context.

**Verification Query:** Does the Head's description contain the phrase "directed by" followed by the Tail's name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains a phrase like "directed by [Tail's Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tony Richardson`): The description for `Look Back in Anger (film)` states, "Look Back in Anger (film) is a 1959 British drama film directed by Tony Richardson..." — Hard Negative contrast: The same description does not mention `John Osborne` or `Nigel Kneale` as directors, making them less likely candidates based on this pattern.

**Rationale:** This pattern captures cases where the relationship is explicitly stated in the description of the work itself. When available, this signal is highly precise and overrides most other weaker signals.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Actor in Head

**Signal:** [Negative] — An entity credited as an actor in a film is less likely to also be the director of the same film.

**Confidence:** [Medium] — While actor-directors exist, the roles are distinct more often than not. This makes an existing `actedIn_inv` link a strong negative indicator.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an `actedIn_inv` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The graph contains the edge `(Head, actedIn_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Mary Ure`): For the query on `Look Back in Anger (film)`, the entity dictionary for the Head shows the edge `- actedIn_inv -> Mary Ure`. — Correct answer contrast: The correct answer, `Tony Richardson`, does not have an `actedIn_inv` edge from the Head. This pattern correctly disqualifies the actor and favors the non-actor candidate.

**Rationale:** This pattern leverages the fact that roles in a film production (actor, director, writer) are often distinct. The presence of a specific role like `actedIn_inv` is strong evidence against the candidate having a different primary role like director.

### Pattern 3.2: Creator-Director Ambiguity Resolution

**Signal:** [Positive] — This pattern favors candidates who are creators of the work and are also known to be directors.

**Confidence:** [Medium] — This is a nuanced pattern that helps resolve ambiguity where a writer might also be a director, but it's not as definitive as an explicit textual mention.

**Verification Type:** [Deterministic] — It relies on checking for a combination of two specific structural features.

**Verification Query:** Does an edge `(Head, created_inv, Tail)` exist, AND does the Tail candidate have at least one outgoing `directed` edge to any other entity in the graph?

**Where to Check:** The Head's neighbors for the `created_inv` link, and the Tail's neighbors for an outgoing `directed` link.

**Accept if:** The edge `(Head, created_inv, Tail)` exists, and the Tail's neighbor list contains at least one `directed ->` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Vinayan`): For the query on `Athbhutha Dweepu`, the sample data shows an existing `created_inv` relation. The dictionary entry for `Vinayan` shows he has both `created(1)` and `directed(1)` relations, confirming he is a director. — Hard Negative contrast: For the query on `Look Back in Anger (film)`, the hard negative `John Osborne` also has a `created_inv` link. However, his entity dictionary shows `created(4)` but no `directed` edges, indicating he is a writer but not a director. This pattern correctly fires for `Vinayan` but not for `John Osborne`.

**Rationale:** A person can be both the writer (`creator`) and director of a film. This pattern distinguishes the valid "auteur" case (like `Vinayan`) from the case where the creator is a different person from the director (like `John Osborne` vs. `Tony Richardson`) by checking for independent evidence of directing activity on the candidate's part.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic and Cultural Proximity

**Signal:** [Positive] — This pattern favors candidates who share a national or cultural film industry context with the work.

**Confidence:** [High] — Film industries are strongly localized; a film from a specific country is most often directed by a person from that same country's film industry.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their names, descriptions, and graph properties like `isLocatedIn` or `wasBornIn`, do the Head (film) and Tail (director) originate from the same national film industry (e.g., Bollywood, Hollywood, Malayalam cinema)?

**Where to Apply:** Entity names, descriptions, and any location-based relations (`isLocatedIn`, `wasBornIn`, `isCitizenOf`).

**Accept if:** The Head is associated with a country/culture (e.g., "Indian film," `isLocatedIn -> India`) and the Tail is also associated with that same country/culture (e.g., "Indian filmmaker," `wasBornIn -> Kolkata`).

**Concrete Example:**
- For `[Positive]`: Principle: "Films are typically directed by individuals from the same national or cultural film industry." — Correct answer type: For the query on `Athbhutha Dweepu` (an Indian film), the correct director `Vinayan` is an "Indian film director". This aligns with the principle. — Hard Negative contrast: The hard negatives for this query are also Indian directors, so this pattern helps define the plausible set of candidates rather than picking the single best one. However, it would strongly rule out a hypothetical candidate like a French or Japanese director with no ties to Indian cinema.

**Rationale:** This domain-specific heuristic acts as a powerful filter. The film industry is not globally homogenous; it consists of distinct national and regional ecosystems. This pattern leverages that knowledge to identify the most plausible set of candidates, which is especially useful when textual and fine-grained structural signals are sparse.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Deterministic]   | When the Head's description is available and detailed.                     |
| 2    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | When a candidate has an existing `actedIn_inv` link to the Head.           |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When a candidate has an existing `created_inv` link to the Head.           |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Always, as a fundamental type check on the Tail candidate.                 |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | As a general filter, or when more specific textual/structural signals fail. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 is ranked first** because it represents explicit, unambiguous textual evidence of the relationship. It is the most precise signal available.
- **Pattern 3.1 is ranked second** as it is a highly precise disqualifier. Identifying a candidate as an actor in the work is strong evidence they are not the director.
- **Pattern 3.2 is ranked third** because it provides a sophisticated way to resolve the common ambiguity between a work's writer and its director, making it a powerful positive signal in specific structural contexts.
- **Pattern 2.1 is ranked fourth** because it is a necessary but often insufficient condition. It's a fundamental type check that filters out invalid candidates but doesn't discriminate well among plausible ones (e.g., multiple directors).
- **Pattern 4.1 is ranked last** as it is the most general. While powerful for pruning the search space (e.g., Indian film -> Indian director), it has lower precision for distinguishing between several candidates from the same region. It serves as an excellent fallback and contextual filter.