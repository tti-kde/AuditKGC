# Relation Analysis: `directed_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is the director of the Head entity, which is a creative work (e.g., a film, TV series, or serial). This is the inverse of the `directed` relation, meaning `(Tail, directed, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Director by Profession

**Signal:** [Positive] — This is a strong positive signal because the relation requires the Tail to be a director.

**Confidence:** [High] — The description explicitly states the candidate's profession, which directly aligns with the semantics of the `directed_inv` relation.

**Verification Type:** [Semantic] — This requires interpreting the description text for keywords related to directing, not just a literal match.

**Verification Query:** Does the Tail's description contain keywords such as "director", "filmmaker", or "directing"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains words indicating the profession of a film director.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jean-Pierre Jeunet`): "Jean-Pierre Jeunet is a French film director known for his visually stunning and whimsical style..." — Hard Negative contrast: The description for `John Osborne` identifies him as a "British playwright, screenwriter, and actor," which is a different role.

**Rationale:** This pattern validates the fundamental type constraint of the relation: the Tail must be a director. While some hard negatives might also be directors, this pattern is essential for filtering out candidates with entirely different professions like actors, novelists, or composers.

### Pattern 2.2: Disambiguating Suffix (Other Role)

**Signal:** [Negative] — The suffix explicitly identifies the candidate with a role other than director, making them an unlikely candidate.

**Confidence:** [High] — A name suffix like `(actress)` or `(novelist)` is a deliberate disambiguation and a very strong signal that the person's primary known role is not directing.

**Verification Type:** [Deterministic] — This is a simple, literal check for a suffix in the entity's name string.

**Verification Query:** Does the Tail's name end with a suffix indicating a non-directing role, such as "(actress)", "(novelist)", or "(actor)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The entity name contains a suffix for a role that is not "director".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Barbara Turner (actress)`): "Barbara Turner (actress)" — Correct answer contrast: The correct answer for the same query, `Michael Ritchie (film director)`, has a suffix indicating he is a director, and many other correct answers like `Tony Richardson` have no suffix at all.

**Rationale:** This pattern leverages explicit name-based disambiguation. When an entity is specifically labeled with a role like `(actress)`, it is highly improbable that they are the director of the film in question, especially when other candidates are known directors.

### Pattern 2.3: Disambiguating Suffix (Director)

**Signal:** [Positive] — The suffix explicitly identifies the candidate as a director, which perfectly matches the relation type.

**Confidence:** [Medium] — This is a very precise signal when present, but its coverage is low as most director entities do not have this suffix.

**Verification Type:** [Deterministic] — This is a simple, literal check for a suffix in the entity's name string.

**Verification Query:** Does the Tail's name end with the suffix "(director)" or "(film director)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The entity name contains the suffix "(director)" or "(film director)".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Michael Ritchie (film director)`): "Michael Ritchie (film director)" — Hard Negative contrast: For the same query, the hard negative `Dennis Dugan` does not have this suffix in his name.

**Rationale:** Similar to the negative suffix pattern, this pattern uses explicit name-based typing. The presence of `(director)` is a strong confirmation of the candidate's role, making them a very plausible answer.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate has Directed Other Works

**Signal:** [Positive] — This structurally confirms that the candidate is a director, making them a plausible answer.

**Confidence:** [High] — An entity with outgoing `directed` edges is structurally confirmed to be a director. This is one of the most reliable indicators of a candidate's suitability.

**Verification Type:** [Deterministic] — This is a direct check for the existence of at least one outgoing edge of type `directed` from the Tail candidate.

**Verification Query:** Does the Tail have any outgoing `directed` edges to other entities?

**Where to Check:** The Tail entity's outgoing edges in the graph.

**Accept if:** The Tail's neighbor list contains one or more `directed ->` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tony Richardson`): `- directed -> A Taste of Honey (film)` — Hard Negative contrast: The hard negative `John Osborne` has `- created -> Look Back in Anger (film)` and `- created -> Luther (1973 film)` but no outgoing `directed` edges, indicating he is a writer, not a director.

**Rationale:** This pattern uses the graph structure to verify a candidate's role. If a person has directed other films, they are a director by definition. This is a powerful way to filter out candidates who are involved in filmmaking in other capacities (e.g., writers, actors) but are not directors.

### Pattern 3.2: Candidate has a Conflicting Role for the Head Entity

**Signal:** [Negative] — If a candidate is already credited on the same work in a different major role (like writer or actor), they are less likely to also be the director.

**Confidence:** [Medium] — While it's possible for a person to have multiple roles (e.g., actor-director), it is less common. In this dataset, this pattern is a reliable heuristic for disqualifying many hard negatives.

**Verification Type:** [Deterministic] — This involves checking for the existence of a specific edge between the Head and the Tail.

**Verification Query:** Does an edge `(Head, created_inv, Tail)` or `(Head, actedIn_inv, Tail)` already exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Tail is a neighbor of the Head via a relation like `created_inv` or `actedIn_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Walter Matthau`): In Sample 6, `Walter Matthau` is a hard negative for `(The Bad News Bears, directed_inv, ?)`. The sample notes show existing relations `[created_inv, actedIn_inv]`. — Correct answer contrast: The correct answer, `Michael Ritchie (film director)`, has no pre-existing relationship with `The Bad News Bears` in the graph.

**Rationale:** This pattern identifies candidates who are already connected to the film via a different, specified role. For example, `created_inv` often links to the writer of the source material, and `actedIn_inv` links to an actor. The presence of these relationships makes it less probable that the candidate is also the director.

### Pattern 3.3: Candidate Shares a Neighbor with Head

**Signal:** [Negative] — A shared neighbor often indicates an indirect, non-directing relationship (e.g., the candidate is married to an actor in the film), which is a noisy signal compared to the direct role of a director.

**Confidence:** [Medium] — This pattern effectively identifies and down-weights candidates connected through incidental, non-professional, or alternative professional paths. It correctly flags several hard negatives in the samples.

**Verification Type:** [Deterministic] — This is a structural check for a non-empty intersection of the 1-hop neighbor sets of the Head and Tail.

**Verification Query:** Do the Head and the Tail share any common 1-hop neighbors?

**Where to Check:** The neighbor lists of the Head and the Tail.

**Accept if:** The set of neighbors for the Head and the set of neighbors for the Tail have at least one entity in common.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Alexandra Hedison`): `A Very Long Engagement` has neighbor `- actedIn_inv -> \`Jodie Foster\``. `Alexandra Hedison` has neighbor `- isMarriedTo -> \`Jodie Foster\``. They share the neighbor `Jodie Foster`. — Correct answer contrast: The correct answer, `Jean-Pierre Jeunet`, does not share any neighbors with `A Very Long Engagement`.

**Rationale:** This pattern captures indirect relationships. In the samples, these shared-neighbor links often connect to a candidate who is not the director but is associated with the film in a roundabout way. The absence of such a link for the correct director suggests that the director's primary connection to the film is the `directed` relationship itself, not a secondary path.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Stylistic, Genre, or National Cinema Consistency

**Signal:** [Positive] — This is a positive signal because directors often have a recognizable style or specialize in certain genres or national cinemas.

**Confidence:** [Medium] — This requires external domain knowledge about film history and directors' careers, which can be subjective. However, it is a powerful tie-breaker when multiple candidates are structurally plausible directors.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general film knowledge, are the films the Tail is known for directing stylistically, thematically, or chronologically consistent with the Head film?

**Where to Apply:** The Head entity's genre/style/era (from its description) and the Tail's filmography (from its description and `directed` edges).

**Accept if:** The candidate director's known body of work aligns with the Head film in terms of genre (e.g., horror, comedy), style (e.g., French New Wave, blockbuster), or national origin (e.g., Bollywood, Hollywood Golden Age).

**Concrete Example:**
- For `[Positive]`: Principle: "Directors often work within a specific national cinema and develop a characteristic style." — Correct answer type: For the query `(A Very Long Engagement, directed_inv, ?)`, the Head is a "French romantic war film". The correct answer `Jean-Pierre Jeunet` is a "French film director known for his visually stunning and whimsical style," which is a strong match. — Hard Negative contrast: A hard negative, `David Lynch`, is known for American surrealist films, a very different style and context, making him a less likely candidate.

**Rationale:** This pattern is crucial for disambiguating between multiple candidates who are all professional directors. When structural and simple textual patterns are insufficient (e.g., all candidates have many `directed` edges), this domain-specific reasoning about artistic consistency provides the necessary signal to identify the most probable director.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always; fundamental check for director role. |
| 2    | 2.2        | [Negative]            | [High]     | [Deterministic]   | Always; high-precision filter for non-directors. |
| 3    | 3.2        | [Negative]            | [Medium]   | [Deterministic]   | Always; filters candidates with other defined roles. |
| 4    | 2.1        | [Positive]            | [High]     | [Semantic]        | Always; textual confirmation of director role. |
| 5    | 2.3        | [Positive]            | [Medium]   | [Deterministic]   | When name suffixes are present. |
| 6    | 3.3        | [Negative]            | [Medium]   | [Deterministic]   | Always; filters candidates with indirect connections. |
| 7    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a tie-breaker when other patterns are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** This is the most fundamental structural test. A candidate must be a director to direct a film. The presence of `directed` edges is the strongest, most direct structural evidence for this.
- **Rank 2 (2.2):** A high-precision negative filter. An explicit name suffix like `(actress)` is a near-certain disqualification. Pruning the search space early with high-confidence negatives is efficient.
- **Rank 3 (3.2):** Another strong negative filter based on graph structure. It correctly identifies and removes candidates who are credited in other specific roles (writer, actor), which is a common source of hard negatives.
- **Rank 4 (2.1):** The textual equivalent of 3.1. It confirms the candidate's profession from their bio. It's ranked slightly below the structural patterns as it relies on NLP.
- **Rank 5 (2.3):** A good positive signal from a name suffix, but ranked lower due to its low coverage. It's less of a core filter and more of a bonus confirmation.
- **Rank 6 (3.3):** This negative pattern is more heuristic. It identifies indirect relationships that are often noisy. It's ranked lower because the logic is less direct than "this person is an actor, not the director."
- **Rank 7 (4.1):** This General Knowledge pattern is ranked last because it is the most complex and subjective. It should only be used as a powerful tie-breaker when multiple plausible directors remain after applying all other patterns.