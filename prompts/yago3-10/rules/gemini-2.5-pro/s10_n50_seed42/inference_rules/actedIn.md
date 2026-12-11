# Relation Analysis: `actedIn`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically an actor) performed in the Tail (a creative work, typically a film or TV series).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Description Mentions Head

**Signal:** [Positive] — The Tail's own description explicitly listing the Head as a star is direct, high-confidence evidence.

**Confidence:** [High] — This is one of the strongest possible textual signals, akin to reading the film's credits.

**Verification Type:** [Semantic] — This requires matching the Head's name within the Tail's description text, which may require normalization (e.g., ignoring suffixes like "(actor)").

**Verification Query:** Does the Tail's description text contain the Head entity's name in a context like "starring..." or "featuring..."?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Head entity's name appears in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Buccaneer (1958 film)`): "The Buccaneer (1958 film) is a historical adventure film directed by Anthony Quinn, starring **Yul Brynner** and Charlton Heston." — Hard Negative contrast: The description for the hard negative `The Great Escape (film)` does not mention `Yul Brynner`.

**Rationale:** Film descriptions often list the main actors. If the Head is mentioned, it's almost certain they acted in the Tail. This pattern is highly precise, though its coverage may be incomplete as not all descriptions list the full cast.

### Pattern 2.2: Head Description Mentions Tail

**Signal:** [Positive] — An actor's biography mentioning a specific film is strong evidence of their participation in it.

**Confidence:** [High] — This is strong, direct evidence, similar to a filmography entry.

**Verification Type:** [Semantic] — This requires matching the Tail's name within the Head's description, which may require handling variations in film titles (e.g., with or without the year).

**Verification Query:** Does the Head's description text contain the Tail entity's name?

**Where to Look:** The `Description` field of the Head entity.

**Accept if:** The Tail entity's name appears in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Animal House`): The description for Head `John Vernon` is: "John Vernon is a Canadian actor known for his versatile performances in film and television, with notable roles in movies such as "**Animal House**" and "Dirty Harry."" — Hard Negative contrast: The description for `John Vernon` does not mention the hard negative `La terrazza`.

**Rationale:** Actor biographies often highlight their most notable roles or films. The presence of the Tail's name in the Head's description is a very reliable indicator of the `actedIn` relationship.

### Pattern 2.3: Tail Entity is a Film or TV Production

**Signal:** [Positive] — The `actedIn` relation requires the Tail to be a creative work; this pattern verifies the entity type.

**Confidence:** [Medium] — This is a necessary but not sufficient condition. It helps filter out invalid candidates but does not discriminate between correct and incorrect films.

**Verification Type:** [Semantic] — It relies on keywords and naming conventions that strongly imply, but do not guarantee, the entity is a film.

**Verification Query:** Does the Tail's name contain a suffix like "(film)" or a year in parentheses, OR does its description begin with phrases like "is a ... film", "is a ... movie", or "is a ... miniseries"?

**Where to Look:** The name and `Description` field of the Tail entity.

**Accept if:** The Tail's name or description contains strong indicators that it is a film or television production.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kingdom Come (2001 film)`): The name contains `(2001 film)` and the description starts "Kingdom Come (2001 film) is a comedy-drama **film**...". — Hard Negative contrast: This pattern also fires for most hard negatives (e.g., `Woo (film)`), which is why its confidence is Medium. Its main role is to filter out completely invalid types, like the concept `Yanks` ("a term commonly used to refer to Americans").

**Rationale:** This pattern establishes the basic type correctness of the Tail candidate. While many hard negatives are also films, this pattern is essential for pruning candidates that are unambiguously not creative works.

---

## 3. Structural Patterns

### Pattern 3.1: Co-creative Role

**Signal:** [Positive] — A person who has a known creative role in a film (like director or writer) is more likely to also have an acting role (e.g., a cameo).

**Confidence:** [High] — The existence of any formal creative link between the person and the film makes an acting credit much more plausible.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, non-`actedIn` edges between the Head and Tail.

**Verification Query:** Does a direct edge exist from the Head to the Tail with a relation type such as `directed`, `created`, or `wroteMusicFor`?

**Where to Check:** The 1-hop neighbors of the Head entity.

**Accept if:** An edge like `(Head, {directed|created|wroteMusicFor}, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Creature from the Black Lagoon`): The entity dictionary for `Jack Arnold (director)` shows the edge: `- directed -> \`Creature from the Black Lagoon\``. — Hard Negative contrast: The hard negative `This Island Earth` has no direct edges from `Jack Arnold (director)`.

**Rationale:** It is common for directors, writers, and producers to make cameo appearances in their own work. Therefore, an existing creative link is a strong positive signal for a potential (and perhaps unrecorded) acting credit.

### Pattern 3.2: Negative Proximity Trap

**Signal:** [Negative] — This pattern identifies candidates that are related to the Head only through a third person (e.g., a spouse or frequent collaborator), which is a common source of false positives.

**Confidence:** [High] — This pattern identifies a specific, common error mode where the model confuses association with direct participation. If the only link is through another person, it's strong evidence against the candidate.

**Verification Type:** [Deterministic] — This checks for a specific 2-hop path structure in the graph.

**Verification Query:** Is the Tail connected to the Head via a 2-hop path where the intermediate node is a person and the relation from the Head to that person is not a performance credit (e.g., `isMarriedTo`)?

**Where to Check:** The common neighbors between the Head and Tail.

**Accept if:** The Head and Tail share a neighbor `Z`, where the path is `Head -isMarriedTo-> Z <-actedIn_inv- Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Captain Blood (1935 film)`): `Lili Damita` has the edge `- isMarriedTo -> \`Errol Flynn\``. `Captain Blood (1935 film)` has the edge `- actedIn_inv -> \`Errol Flynn\``. The path connects them via `Errol Flynn`, but Lili Damita did not act in this film. — Correct answer contrast: The correct answer `This Is the Night (film)` does not share any neighbors with `Lili Damita`, so this negative pattern does not fire.

**Rationale:** Models can be confused by strong but indirect associations. An actor's spouse or frequent collaborator might have an extensive filmography, and these films can be erroneously associated with the actor. Explicitly identifying and down-weighting this pattern is highly effective.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Homonym Disambiguation

**Signal:** [Negative] — This pattern flags candidates where the entity's description clearly refers to a real-world concept, place, or object rather than the film of the same name.

**Confidence:** [High] — If the description is unambiguously about a non-media entity (e.g., a restaurant, a street, a concept), it is strong evidence that the KG has conflated two different entities and the candidate is incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's description define a real-world concept, object, or place without any indication that it is a film, TV show, or other media work?

**Where to Apply:** The `Description` field of the Tail candidate. This requires reading the description and using world knowledge to determine if it refers to a media production.

**Accept if:** The description defines a non-media entity (e.g., "is a historic street", "is a term used to refer to", "is a popular Italian restaurant").

**Concrete Example:**
- For `[Negative]`: Principle: "An entity whose name is a homonym for a film title but whose definition refers to the original concept is not the film itself." — Hard Negative type: The hard negative `La terrazza` (for query head `John Vernon`) is described as "a popular Italian restaurant". This is not a film. — Correct answer contrast: A genuine film entity like `Animal House` is described as "a classic comedy film".

**Rationale:** Entity names are often ambiguous. This pattern uses the description text as a definitive source to resolve ambiguity, providing a powerful negative signal when the KG has linked an actor to the wrong type of entity due to a shared name.

### Pattern 4.2: Temporal Plausibility

**Signal:** [Negative] — An actor cannot have acted in a film produced significantly before their birth or after their death.

**Confidence:** [High] — This is a fundamental real-world constraint. Violations of this rule are almost certain indicators of an incorrect link.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Was the Tail film produced outside the plausible active career span of the Head actor?

**Where to Apply:** This requires extracting a production year from the Tail's name or description (e.g., from `(1958 film)`) and comparing it against the Head's career era, which can be inferred from birth/death dates or other dated works.

**Accept if:** The film's production year is clearly outside the actor's active lifespan (e.g., more than 5 years after death, or before the actor was a teenager).

**Concrete Example:**
- For `[Negative]`: Principle: "A person's work must occur within their lifetime." — Hard Negative type: A hypothetical hard negative pairing `Lili Damita` (died 1987) with a film from 2020 would be impossible. — Correct answer contrast: The correct answer `This Is the Night (film)` (1932) falls squarely within Lili Damita's known active period (1922-1937).

**Rationale:** This pattern leverages common-sense temporal reasoning that may not be captured by structural or simple textual patterns. It is an extremely effective filter for pruning candidates that are temporally impossible, even if they are textually or structurally similar to correct answers.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply; if the Tail's description mentions the Head, it's very likely correct. |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | Always apply; if the Head's bio mentions the Tail, it's very likely correct. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply; an existing creative role is a very strong positive signal.    |
| 4    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; strongly penalizes candidates related only by indirect association. |
| 5    | 4.1        | [Negative] | [High]     | [Semantic]        | Always apply; vetoes candidates whose descriptions are for non-media entities. |
| 6    | 4.2        | [Negative] | [High]     | [Semantic]        | Apply when temporal data is available; vetoes temporally impossible candidates. |
| 7    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Use as a baseline filter to ensure the candidate is the correct entity type. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (2.1, 2.2, 3.1):** These are the highest precision positive patterns, relying on direct textual mentions or direct structural links that strongly imply the `actedIn` relation. They are the most reliable indicators of a correct answer.
- **Rank 4-6 (3.2, 4.1, 4.2):** These are high-precision negative patterns. They are ranked just below the top positive signals because their primary function is to veto likely-incorrect candidates identified by weaker patterns or embedding similarity. They are crucial for correcting common model errors.
- **Rank 7 (2.3):** This pattern is a basic type check. It is ranked last because, while essential, it has low discriminative power among a set of candidates that are already mostly films. Its main purpose is to filter out fundamentally incorrect entity types at the start of the process.