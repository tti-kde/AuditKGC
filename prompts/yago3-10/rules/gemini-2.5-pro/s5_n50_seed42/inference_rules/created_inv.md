# Relation Analysis: `created_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is the creator of the Head entity. This typically means the Tail is a person or group (e.g., writer, director, founder) and the Head is a creative work or organization (e.g., film, game, company).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Person (by Profession)

**Signal:** [Positive] — The `created` relation connects a creator to a creation, and in this dataset, creators are overwhelmingly people with specific professions.

**Confidence:** [High] — This is a fundamental type constraint for this relation. A candidate that is not a person is highly unlikely to be a creator.

**Verification Type:** [Semantic] — This requires interpreting the definition text to identify human professions, which is not a simple keyword match.

**Verification Query:** Does the Tail's definition describe them as a person with a profession (e.g., "actor", "director", "developer", "writer", "founder")?

**Where to Look:** The first sentence of the Tail's definition.

**Accept if:** The definition contains keywords describing a human profession or role.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Adrian Carmack`): "Adrian Carmack is a co-founder of id Software, a video game developer known for his work on iconic games such as Doom and Quake." — Hard Negative contrast: The definition for `Ion Storm` ("Ion Storm was a video game development company...") describes an organization, not a person.

**Rationale:** This pattern establishes that the candidate entity is of the correct semantic type (a person). It is a powerful filter to exclude incorrect candidates that are organizations, locations, or abstract concepts, which are common among hard negatives.

### Pattern 2.2: Creator Mentioned in Creation's Definition

**Signal:** [Positive] — A direct mention of the creator in the work's definition is strong, explicit evidence.

**Confidence:** [High] — This is one of the most reliable signals, as it constitutes direct textual attribution.

**Verification Type:** [Deterministic] — This pattern relies on a direct string match of the Tail's name within the Head's definition.

**Verification Query:** Does the Head's definition contain the Tail's entity name?

**Where to Look:** The full text of the Head's definition.

**Accept if:** The Tail's name appears verbatim in the Head's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Woody Allen`): The definition for `Deconstructing Harry` is "Deconstructing Harry is a 1997 comedy-drama film written and directed by Woody Allen..." — Hard Negative contrast: The name `Lowell Ganz` does not appear in the definition of `Deconstructing Harry`.

**Rationale:** The definitions of creative works (like films or games) or companies often explicitly name their primary creators, such as directors, writers, or founders. When present, this signal is highly precise.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is also the Director

**Signal:** [Positive] — For creative works like films, the director is a primary creative force, and the `directed` relation is a strong proxy for `created`.

**Confidence:** [High] — In the provided samples, being the director is a very strong indicator of also being a creator, though the roles are not perfectly identical.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, directed_inv, Tail)` exist in the graph?

**Where to Check:** The Head's list of neighbors.

**Accept if:** The Head has a `directed_inv` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Robert Altman`): The neighbors for `Health (film)` include `- directed_inv -> \`\_\_Robert Altman\``. — Hard Negative contrast: The hard negative `Calder Willingham` does not have a `directed_inv` edge from `Health (film)`.

**Rationale:** The roles of director and creator are frequently intertwined in filmmaking. A `directed_inv` edge provides strong structural evidence that the candidate had a primary creative role in the Head entity, making them a very likely candidate for `created_inv`.

### Pattern 3.2: Candidate is a Person (hasGender property)

**Signal:** [Positive] — This provides strong structural evidence that the candidate is of the correct entity type (a person).

**Confidence:** [High] — The presence of a `hasGender` edge is a reliable and deterministic way to identify human entities, which is a near-universal requirement for creators in this dataset.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type on the candidate entity.

**Verification Query:** Does the Tail have a `hasGender` edge?

**Where to Check:** The Tail's list of neighbors.

**Accept if:** The Tail has an outgoing edge of type `hasGender`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`John Romero`): The neighbors for `John Romero` include `- hasGender -> \`\_\_male\``. — Hard Negative contrast: The hard negative `Ion Storm` has no `hasGender` edge; its neighbors are `created_inv`, `hasWebsite`, and `isLocatedIn`.

**Rationale:** This structural pattern serves as a highly effective filter. Since creators are people, any candidate lacking a `hasGender` property (such as a company, location, or creative work) can be confidently down-weighted or excluded. It is particularly effective against hard negatives that are organizations or locations.

### Pattern 3.3: Candidate is a Location of the Head

**Signal:** [Negative] — An entity's location is a distinct and mutually exclusive role from its creator.

**Confidence:** [High] — This is a strong disqualifying pattern. If a candidate is the location of the head, it cannot be its creator.

**Verification Type:** [Deterministic] — This pattern checks for a specific, disqualifying edge between the Head and the Tail.

**Verification Query:** Does an edge `(Head, isLocatedIn, Tail)` exist in the graph?

**Where to Check:** The Head's list of neighbors.

**Accept if:** The Head has an `isLocatedIn` edge pointing to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richardson`): The sample for `Id Software` shows an existing `isLocatedIn` relation to `Richardson`. The dictionary entry for `Richardson` confirms this with `- isLocatedIn_inv -> \`\_\_Id Software\``. — Correct answer contrast: None of the correct answers for `Id Software` (e.g., `Adrian Carmack`) have an `isLocatedIn` relationship with it.

**Rationale:** This pattern identifies candidates that have a geographical relationship with the head, not a creative one. It is very effective at eliminating location-based hard negatives, which can be structurally close to the head entity in the graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator Role vs. Other Roles

**Signal:** [Positive] — This pattern favors candidates whose professional roles are most aligned with primary creation (e.g., writing, founding) over roles like performing.

**Confidence:** [Medium] — This is a useful heuristic for disambiguation, but roles can overlap (e.g., a director can also be a writer), so it's not a strict rule.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of creative industries, does the Tail's described profession (e.g., "screenwriter", "founder", "designer") align more with a primary creation role than with a performance or other ancillary role?

**Where to Apply:** The Tail's definition, to interpret the significance of their professional title in the context of the `created` relation.

**Accept if:** The Tail's profession is described as a foundational creative role like "writer," "producer," "founder," or "designer," rather than solely as a performer (e.g., "actor") or a more generic title.

**Concrete Example:**
- For `[Positive]`: Principle: "The `created` relation often points to the originators of the core concept, such as writers or founders." — Correct answer type: For `Id Software`, the correct answers are founders and lead designers (`John Romero`, `Adrian Carmack`). — Hard Negative contrast: For `Health (film)`, hard negatives like `Carol Burnett` and `Glenda Jackson` are primarily known as actresses. While they are associated with the film, their role is performance, not typically "creation" in the sense of writing or producing.

**Rationale:** This pattern uses domain knowledge about job roles in creative fields to refine the "is a person" signal. When multiple people are associated with a work, this helps prioritize those in roles most synonymous with "creation" (writing, producing, founding) over those in performance or other roles. It is most useful when more deterministic signals are absent or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Deterministic]   | Always apply first; direct textual evidence is the most precise signal.    |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply as a high-confidence filter to disqualify location-based candidates. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply as a fundamental type check; candidates failing this are not people. |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a strong positive signal for film/media-related entities.         |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a broader, semantic version of the "is a person" type check.      |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use for disambiguation among multiple valid person candidates.             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because it represents explicit, direct textual evidence from the entity's own definition, making it the most precise and reliable signal.
- **Pattern 3.3** is ranked second as a high-precision negative filter. Disqualifying candidates based on a clear, mutually exclusive relationship (`isLocatedIn`) is a very effective way to prune the search space.
- **Pattern 3.2** is ranked third because it is a deterministic, structural filter for the fundamental entity type (person). It is a necessary condition for almost all correct answers and precisely removes a large class of incorrect candidates.
- **Pattern 3.1** follows, as it identifies a strong, positive correlation (`directed_inv`) that is highly indicative of creation but is slightly less fundamental than the basic type check.
- **Pattern 2.1** is the semantic counterpart to 3.2, offering broader coverage when the `hasGender` edge is missing but with slightly lower precision than a direct structural check.
- **Pattern 4.1** is ranked last because it requires the most interpretation and domain knowledge. It is best used as a tie-breaker when more concrete signals have identified several plausible (i.e., human) candidates.