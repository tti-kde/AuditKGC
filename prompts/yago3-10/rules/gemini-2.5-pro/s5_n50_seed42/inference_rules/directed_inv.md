# Relation Analysis: `directed_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person who directed the Head entity, which is a creative work like a film or TV series. This means the underlying relation `(Tail, directed, Head)` holds.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Director or Filmmaker

**Signal:** [Positive] — This pattern verifies that the candidate's profession is consistent with the relation type.

**Confidence:** [High] — This is a fundamental type constraint for the tail entity; a non-director cannot be the director.

**Verification Type:** [Semantic] — The pattern requires interpreting the definition to find role descriptions like "director," "filmmaker," or verbs like "directed."

**Verification Query:** Does the Tail's definition contain keywords indicating they are a film/TV director, such as "director," "filmmaker," or "directed"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's definition contains keywords like "director", "filmmaker", or mentions that they have "directed" works.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hrishikesh Mukherjee`): "Hrishikesh Mukherjee was a renowned Indian film **director** and screenwriter, known for his heartwarming and relatable storytelling in Hindi cinema." — Hard Negative contrast: For the query on `Look Back in Anger (film)`, the hard negative `Mary Ure`'s definition is "Mary Ure was a talented Scottish **actress**...", which lacks any director keywords.

**Rationale:** The `directed_inv` relation connects a work to its director. Therefore, the Tail entity must be a director or filmmaker. While many hard negatives are also directors, this pattern is a crucial prerequisite and effectively eliminates candidates from other professions like actors or writers who did not direct.

### Pattern 2.2: Head's Definition Mentions Tail as Director

**Signal:** [Positive] — This pattern finds explicit textual evidence of the relationship in the Head's description.

**Confidence:** [High] — A direct mention of "directed by [Tail's name]" is the strongest possible textual evidence.

**Verification Type:** [Deterministic] — This pattern checks for a specific, literal phrase structure.

**Verification Query:** Does the Head's definition contain the phrase "directed by" immediately followed by the Tail's name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's definition contains the string "directed by [Tail's name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tony Richardson`): The definition for `Look Back in Anger (film)` states: "...is a 1959 British drama film **directed by Tony Richardson**, based on the play of the same name by John Osborne." — Hard Negative contrast: The same definition mentions hard negative `John Osborne` as the creator of the play ("based on the play... by John Osborne"), not as the film's director, correctly distinguishing their roles.

**Rationale:** The definition of a creative work often credits its key personnel, including the director. Finding the phrase "directed by [Tail's name]" in the Head's definition is a very strong, high-precision signal that the relationship holds.

---

## 3. Structural Patterns

### Pattern 3.1: Creator-Director Synergy

**Signal:** [Positive] — This pattern identifies candidates who are both credited as a creator and are known to be a director, a common combination.

**Confidence:** [Medium] — This is a strong indicator, but requires a textual check to disambiguate from non-directing creators (e.g., writers).

**Verification Type:** [Semantic] — It combines a structural check for an edge with a semantic check of the candidate's role from their description.

**Verification Query:** Does an edge `(Head, created_inv, Tail)` exist, AND does the Tail's definition identify them as a "director" or "filmmaker"?

**Where to Check:** The Head's neighbor list for the `created_inv` edge, and the Tail's definition for the professional role.

**Accept if:** The Tail is a neighbor of the Head via `created_inv` AND the Tail's description contains "director" or "filmmaker".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Vinayan`): The entity dictionary for `Athbhutha Dweepu` shows the edge `- created_inv -> \`Vinayan\``. The definition for `Vinayan` states he is a "prominent Indian film **director**...". Both conditions are met. — Hard Negative contrast: For the query on `Look Back in Anger (film)`, hard negative `John Osborne` has a `created_inv` edge, but his definition ("playwright, screenwriter, and actor") does not identify him as a director, so the pattern does not fire.

**Rationale:** Directors are often involved in the writing or producing process, leading to a `created_inv` credit. This pattern leverages that co-occurrence but adds a textual check to ensure the candidate is actually a director, successfully distinguishing them from other types of creators like playwrights or authors.

### Pattern 3.2: Disqualifying `actedIn_inv` Relation

**Signal:** [Negative] — The presence of an `actedIn_inv` edge strongly suggests the candidate is an actor in the work, not the director.

**Confidence:** [High] — The roles of actor and director for a specific project are typically distinct. Finding this edge is a strong disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and the Tail.

**Verification Query:** Does an edge `(Head, actedIn_inv, Tail)` exist in the graph?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Tail appears as a neighbor of the Head with the relation `actedIn_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Mary Ure`): The entity dictionary for `Look Back in Anger (film)` shows the edge: `- actedIn_inv -> \`Mary Ure\``. — Correct answer contrast: The correct answer for that query, `Tony Richardson`, does not have an `actedIn_inv` edge from the Head.

**Rationale:** This pattern identifies candidates who are actors in the Head entity. While actor-directors exist, it is far more common for these roles to be separate for a given project. Therefore, an existing `actedIn_inv` link is a high-precision negative signal against the candidate being the director.

### Pattern 3.3: Candidate has Directed Other Works

**Signal:** [Positive] — This pattern provides structural evidence of the candidate's profession as a director.

**Confidence:** [Medium] — This is a strong indicator but can fail for a director's debut film or if the knowledge graph is incomplete. It can also have low discriminative power if all candidates are prolific directors.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific outgoing edge type from the candidate.

**Verification Query:** Does the Tail have at least one outgoing `directed` edge to any other entity?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains one or more `directed` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Del Lord`): His entity dictionary entry shows numerous outgoing `directed` edges, such as `- directed -> \`3 Dumb Clucks\``. — Hard Negative contrast: For the query on `Look Back in Anger (film)`, the hard negative `John Osborne` has no outgoing `directed` edges in his neighbor list; his relations are `created`, `isMarriedTo`, etc. This pattern correctly favors the actual director over the playwright.

**Rationale:** This pattern verifies the candidate's role as a director by checking if they have directed other works in the knowledge graph. It is highly effective at filtering out candidates from related but distinct professions (e.g., writers, actors). Its confidence is medium because it may not fire for a correct candidate if the query concerns their only film in the graph.

---

## 4. General Knowledge Patterns

N/A

The provided textual and structural patterns are sufficient to identify the key signals in the sample data. The hard negatives are often extremely similar to the correct answers (e.g., other directors from the same genre and era), making it difficult to formulate a discriminative general knowledge principle that isn't already captured by the more specific patterns above. Relying on the observable KG signals is more robust.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Deterministic]   | Always check first; this is explicit textual evidence of the relation.     |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply as a strong disqualifier if a candidate is an actor in the work.     |
| 3    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Use to find creator-directors, especially when Pattern 2.2 is absent.      |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a strong confirmation of the candidate's profession as a director.  |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a fundamental check on the candidate's type (must be a director). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (Pattern 2.2)** is ranked first because it represents direct, explicit evidence of the relationship within the Head's own definition, making it the highest-precision signal available.
- **Rank 2 (Pattern 3.2)** is a high-precision negative filter. Disqualifying candidates based on a conflicting role (`actedIn_inv`) is a very reliable way to prune the search space.
- **Rank 3 (Pattern 3.1)** is ranked next as it's a powerful composite pattern that intelligently combines structural and textual evidence to identify a common real-world scenario (creator-director) while avoiding false positives from non-directing creators.
- **Rank 4 (Pattern 3.3)** provides strong structural validation of a candidate's profession. It is ranked below the more specific patterns because it can fail on valid "debut director" cases and may not be discriminative when all candidates are directors.
- **Rank 5 (Pattern 2.1)** is the most general-purpose filter. It establishes a necessary condition for the candidate's type but often lacks the power to discriminate between multiple plausible directors. It serves as a baseline check and is superseded by the more specific structural check in Pattern 3.3.