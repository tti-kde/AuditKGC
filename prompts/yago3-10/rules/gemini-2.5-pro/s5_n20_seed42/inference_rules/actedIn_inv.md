# Relation Analysis: `actedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a film, television show, or other creative work, and the Tail is a person who performed as an actor in that work.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Performer

**Signal:** [Positive] — This is a fundamental type constraint, as only performers can act in a film.

**Confidence:** [High] — The relation `actedIn_inv` semantically requires the Tail to be a person who acts. If the entity's description does not identify them as a performer, they are almost certainly an incorrect candidate.

**Verification Type:** [Semantic] — This requires interpreting the entity's description to identify their profession, which is not a simple keyword match.

**Verification Query:** Does the Tail's description identify them as an actor, actress, or other type of performer?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains keywords such as "actor", "actress", "comedian", "performer", "dancer", or "singer".

**Concrete Example:**
- For `[Positive]`: Correct answer (`George Chakiris`): "George Chakiris is an American **actor, singer, and dancer**, best known for his role as Bernardo in the film adaptation of "West Side Story," for which he won an Academy Award for Best Supporting Actor." — Hard Negative contrast: The hard negative `Franc Roddam`'s description ("Franc Roddam is a British film and television director, producer, and screenwriter...") contains no performer keywords, making him an unlikely actor.

**Rationale:** The `actedIn` relation connects a performer to a work. Therefore, the Tail of `actedIn_inv` must be a performer. This pattern serves as a strong, necessary type check for candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Non-Acting Creator

**Signal:** [Negative] — This pattern identifies individuals associated with the film in a non-acting capacity for whom the knowledge graph has no record of any acting roles, making them very unlikely to be actors in this specific film.

**Confidence:** [High] — The complete absence of any `actedIn` edges for a person in the KG is a strong indicator they are not an actor, even if they are associated with the film as a writer or director.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific edge types and the complete absence of another, which is a binary structural check.

**Verification Query:** Does the Tail have an edge like `created_inv` or `directed_inv` from the Head, but have zero `actedIn` edges in its own complete neighbor list?

**Where to Check:** The Tail's neighbor list and the Head's neighbor list.

**Accept if:** The Tail is a neighbor of the Head via a relation like `created_inv` or `directed_inv`, AND the Tail's own neighbor list contains no `actedIn` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Pat Conroy`): His neighbors are `- created -> Conrack`, `- created -> The Lords of Discipline (film)`, `- hasGender -> male`, `- wasBornIn -> Atlanta`. This list contains zero `actedIn` edges. — Correct answer contrast: `Don McKellar` is a correct answer for `The Red Violin` and is linked via `created_inv`. However, his neighbor list includes `- actedIn -> Childstar`, `- actedIn -> Existenz`, etc., so this negative pattern does not fire on him.

**Rationale:** This pattern is highly effective at disqualifying candidates who are involved in a film's production but not as actors. The contrast between having a creative role and having no acting history in the KG is a very precise negative signal.

### Pattern 3.2: Pre-existing Non-`actedIn_inv` Edge

**Signal:** [Positive] — The existence of any direct relationship between the film (Head) and a person (Tail) indicates a strong association, increasing the likelihood that the person might also have an acting role.

**Confidence:** [Medium] — This signal is strong for identifying relevant individuals but is not by itself proof of an acting role; some directors or writers do not act in their films. It's a powerful candidate generation signal that needs confirmation.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an edge between two entities in the graph.

**Verification Query:** Does a direct edge already exist between the Head and the Tail, with a relation type other than `actedIn_inv`?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Tail entity appears in the Head's neighbor list connected by any relation (e.g., `created_inv`, `directed_inv`, `wroteMusicFor_inv`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jacques Demy`): For the query on `The Young Girls of Rochefort`, the head's neighbor list includes `- created_inv -> \`\_\_Jacques Demy\`` and `- directed_inv -> \`\_\_Jacques Demy\``. — Hard Negative contrast: For the same query, the hard negative `Isabelle Huppert` is not present in `The Young Girls of Rochefort`'s neighbor list.

**Rationale:** People credited with a film in one role (e.g., director, writer, composer) are often closely involved and sometimes take on acting roles as well. This pattern flags candidates who are already known to be associated with the work, making them highly plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Genre/Skill Match

**Signal:** [Positive] — This pattern leverages domain knowledge that casting often aligns an actor's known skills with a film's genre.

**Confidence:** [Low] — Actors are often versatile and may act outside their typical genre, so this is a soft signal. However, it is useful for ranking plausible candidates and breaking ties.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's description mention a skill or specialty (e.g., "comedian", "singer", "dancer") that aligns with the genre of the Head entity (e.g., "comedy", "musical") mentioned in its description?

**Where to Apply:** Compare genre keywords in the Head's description with skill/specialty keywords in the Tail's description.

**Accept if:** The Head's description identifies it as a specific genre (e.g., "musical film"), and the Tail's description identifies them as having a corresponding skill (e.g., "singer", "dancer").

**Concrete Example:**
- For `[Positive]`: Principle: "Casting often matches an actor's skills to a film's genre." — Correct answer type: For `The Young Girls of Rochefort` (a "musical film"), correct answer `Gene Kelly` is described as a "legendary American dancer, actor, singer," which is a perfect skill match. — Hard Negative contrast: Hard negative `Isabelle Huppert` is a "highly acclaimed French actress," but her description does not mention the specific singing or dancing skills typically sought for a musical, making her a less likely candidate on this dimension.

**Rationale:** This pattern captures an element of real-world casting logic. When structural and basic textual signals are equal among candidates (e.g., all are French actresses), this semantic match between the work's genre and the performer's specialty can provide a crucial tie-breaking signal.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply first to prune candidates who are linked to the film in non-acting roles and have no acting history.  |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply as a fundamental check; the candidate must be a performer.                                          |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use to strongly boost the score of candidates who are already linked to the film in any capacity.         |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a tie-breaker when multiple plausible actors are candidates based on stronger signals.             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-precision negative filter that can quickly and reliably eliminate a specific class of incorrect candidates (e.g., the author of the source novel who did not act).
- **Pattern 2.1** is ranked second as it enforces a fundamental and highly reliable type constraint. A candidate that is not a performer is definitively wrong. It is ranked below 3.1 only because 3.1 targets a more complex, but also very precise, negative case.
- **Pattern 3.2** is ranked third because it is a strong positive indicator of relevance. While not as precise as the top two patterns (as it can fire on hard negatives), the existence of a prior link is a powerful signal for candidate generation and scoring.
- **Pattern 4.1** is ranked last because it is the most subjective and lowest-confidence pattern. It relies on interpreting descriptions for genre and skills, which is a "soft" signal best used for tie-breaking among otherwise equally plausible candidates.