# Relation Analysis: `wroteMusicFor`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically a composer or lyricist) created music and/or lyrics for the Tail entity (a creative work, such as a film or musical).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Creative Work

**Signal:** [Positive] — This is a fundamental type constraint; the object of `wroteMusicFor` must be a creative work that includes music.

**Confidence:** [High] — This pattern effectively filters candidates by their core entity type, which is a strong prerequisite for this relation.

**Verification Type:** [Semantic] — It requires interpreting the description to identify keywords related to creative works, not just a literal string match.

**Verification Query:** Does the Tail's description contain keywords identifying it as a creative work, such as 'film', 'musical', 'operetta', or 'movie'?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains one or more of the keywords: "film", "musical", "operetta", "movie".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Road to Morocco`): "Road to Morocco is a 1942 American comedy **film** starring Bing Crosby, Bob Hope, and Dorothy Lamour, known for its humorous and adventurous storyline set in Morocco." — Hard Negative contrast: The description for `Principality of Antioch` is "crusader state", which is not a creative work.

**Rationale:** This pattern establishes that the candidate Tail is of the correct ontological type to be the object of the `wroteMusicFor` relation. While it also matches some plausible-but-incorrect negatives (e.g., other films), it successfully eliminates categorically wrong candidates like places or organizations.

### Pattern 2.2: Tail is a Geopolitical Entity

**Signal:** [Negative] — This pattern identifies entities that are fundamentally incompatible with the relation, as one does not write music *for* a state or empire in this direct sense.

**Confidence:** [High] — If a candidate is identified as a geopolitical entity, it can be excluded with high certainty.

**Verification Type:** [Semantic] — It requires recognizing terms for political or geographical entities within the description text.

**Verification Query:** Does the Tail's description contain keywords identifying it as a geopolitical entity, such as 'state', 'empire', 'province', or 'principality'?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains one or more of the keywords: "state", "empire", "province", "principality", "country".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Principality of Antioch`): "Principality of Antioch was a crusader **state** established in the 12th century in the Levant region..." — Correct answer contrast: The description for `Road to Morocco` is "American comedy film", which contains no geopolitical keywords.

**Rationale:** This pattern acts as a strong negative filter, reliably identifying and disqualifying candidates that are of a completely incorrect semantic type (geopolitical entities) for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Composer Collaborator

**Signal:** [Positive] — The presence of a known collaborator of the Head also working on the Tail creative work is strong evidence of a valid connection.

**Confidence:** [High] — This pattern reflects real-world collaboration patterns (e.g., a lyricist and composer working together on multiple projects). When it fires, the signal is very reliable.

**Verification Type:** [Semantic] — It requires parsing the Head's description to find collaborator names and then matching them in the Tail's structural neighbors.

**Verification Query:** Does the Tail have a `wroteMusicFor_inv` edge to an entity that is mentioned as a collaborator in the Head's description?

**Where to Check:** The Head's description text and the Tail's list of neighbors.

**Accept if:** An entity name found in the Head's description is the target of a `wroteMusicFor_inv` edge from the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Road to Morocco`): `- wroteMusicFor_inv -> \`Jimmy Van Heusen\`` — The Head entity `Johnny Burke (lyricist)` has a description that states: "known for his collaborations with composer **Jimmy Van Heusen**." — Hard Negative contrast: The hard negative `Monsieur Beaucaire (1946 film)` has no `wroteMusicFor_inv` edges in the provided data, so it cannot match this pattern.

**Rationale:** This pattern leverages co-occurrence evidence. Lyricists and composers often form long-term partnerships. Finding a known partner of the Head (lyricist) listed as a composer for the Tail (film) is a highly precise indicator that the Head also worked on that film.

### Pattern 3.2: Incompatible Neighbor Relations

**Signal:** [Negative] — The types of relationships an entity has are strong indicators of its ontological type. Relations like `hasCapital` or `participatedIn` are exclusive to geopolitical or historical entities, not creative works.

**Confidence:** [High] — The presence of such relations is a definitive marker of an incorrect entity type for this relation.

**Verification Type:** [Deterministic] — This is a direct check of the relation types present in the candidate's neighbor list.

**Verification Query:** Does the Tail have any neighboring edges with relation types such as `participatedIn`, `hasCapital`, or `happenedIn_inv`?

**Where to Check:** The relation types in the Tail's list of neighbors.

**Accept if:** The Tail has at least one edge with a relation from the set: `participatedIn`, `hasCapital`, `happenedIn_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Principality of Antioch`): `- hasCapital -> \`Antioch\`` — Correct answer contrast: The neighbors of `Road to Morocco` are connected via relations like `actedIn_inv`, `created_inv`, `directed_inv`, and `wroteMusicFor_inv`, none of which are on the incompatible list.

**Rationale:** This structural pattern provides a way to disqualify candidates based on their type, complementing the textual patterns. If an entity is structurally connected to battles, capitals, or historical periods, it cannot be a film or musical.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator-Creation Type Match

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraints of the relation, ensuring the Head is a creator and the Tail is a creation.

**Confidence:** [Medium] — This is a broad, necessary condition but not sufficient on its own, as a composer could have worked on only a subset of all possible films. It's less precise than specific evidence like a shared collaborator.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a type of entity that creates music (e.g., a person) and is the Tail a type of entity that is a creative work (e.g., a film, musical, or show)?

**Where to Apply:** The general understanding of the entity types, often inferred from their names and descriptions.

**Accept if:** The Head is identifiable as a person/creator and the Tail is identifiable as an artistic work.

**Concrete Example:**
- For `[Positive]`: Principle: "The `wroteMusicFor` relation connects a human music creator to an artistic work." — Correct answer type: `Johnny Burke (lyricist)` is a person and a creator, and `The Vagabond King (1956 film)` is an artistic work (a film). — Hard Negative contrast: `Seleucid Empire` is a historical state, not an artistic work that a specific person composes for in this direct relational sense.

**Rationale:** This pattern serves as a foundational sanity check based on the ontology of the relation. It is most useful when specific textual or structural signals are sparse or ambiguous, helping to filter out categorically incorrect candidates based on a general understanding of what the entities are.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply first to eliminate candidates that are clearly geopolitical entities. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply early to eliminate candidates with structurally incompatible relations. |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | Apply to remaining candidates to find strong positive evidence of collaboration. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Use to confirm the candidate is the correct type (creative work).          |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback sanity check if other signals are absent or conflicting.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 & 2 (2.2, 3.2):** These are high-precision negative filters that quickly eliminate categorically incorrect candidates (e.g., places, empires). Applying them first drastically prunes the search space. They are ranked at the top because disqualifying a candidate with certainty is highly valuable.
- **Rank 3 (3.1):** This is the most precise positive pattern. Finding a known collaborator is very strong evidence, much stronger than just confirming the candidate is a film. It is ranked highest among positive patterns due to its high predictive power.
- **Rank 4 (2.1):** This pattern confirms the candidate is of the correct type (a creative work). It's a necessary condition and has high confidence for that purpose, but it's less discriminative than Pattern 3.1 because many films exist that the head did not work on. It serves as excellent validation.
- **Rank 5 (4.1):** The general knowledge pattern is the broadest and least precise. It's ranked last to serve as a fallback or a final sanity check when more concrete textual and structural evidence is unavailable.