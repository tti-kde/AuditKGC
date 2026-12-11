# Relation Analysis: `directed`

## 1. Basic Properties

**Core Meaning:** The Head entity, a person, served as the director for the Tail entity, a creative work (typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Non-Film Entity Type

**Signal:** [Negative] — This pattern identifies candidates that are explicitly not films, making them ineligible for the `directed` relation.

**Confidence:** [High] — An entity's description of itself as a "podcast," "town," or "studio" is a strong disqualifier for being a film directed by someone.

**Verification Type:** [Semantic] — This requires interpreting the description to determine the entity's fundamental type, which is not a literal string match.

**Verification Query:** Does the Tail's description identify it as a type of entity that is not a film or movie (e.g., a podcast, location, company, book, person)?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains phrases like "is a podcast," "is a historic town," "is a seafood restaurant," "is a legal consulting firm," or "is a martial arts and fitness studio."

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Casual Sex?`): "Casual Sex? is a podcast hosted by comedians Chris Sowa and Dave Neal..." — Correct answer contrast: The description for `Stripes (film)` identifies it as a "...comedy film," which is a valid type.

**Rationale:** The `directed` relation specifically applies to creative works like films. If a candidate entity is explicitly defined as something else, it cannot be a correct tail. This is a powerful and reliable filter for eliminating incorrect entity types.

### Pattern 2.2: Director Mentioned in Film Description

**Signal:** [Positive] — This pattern finds direct textual confirmation of the relationship in the Tail entity's own description.

**Confidence:** [High] — An explicit mention of "directed by [Head's Name]" in the film's summary is the strongest possible evidence short of a direct edge.

**Verification Type:** [Deterministic] — This pattern relies on a direct string match of the Head's name in a specific context within the Tail's description.

**Verification Query:** Does the Tail's description contain the phrase "directed by" followed by the Head entity's name?

**Where to Look:** The description of the Tail entity.

**Accept if:** The text contains the literal phrase "directed by" followed by a string that matches the Head entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Stripes (film)`): "Stripes (film) is a 1981 American comedy film directed by Ivan Reitman..." — Hard Negative contrast: The description for `National Lampoon's Vacation` states it was "directed by Harold Ramis," not Ivan Reitman.

**Rationale:** This pattern captures the most direct and unambiguous textual evidence for the relationship. When present, it is highly reliable. Its absence does not disprove the relation, as descriptions can be incomplete, but its presence is a very strong positive signal.

---

## 3. Structural Patterns

### Pattern 3.1: Creator-Director Overlap

**Signal:** [Positive] — This pattern leverages the observation that in this dataset, individuals who `created` a film are often also the ones who `directed` it.

**Confidence:** [Medium] — This pattern is a strong indicator in several sample cases, but it is not universally true and can have false positives (e.g., `Circle of Iron`). Its reliability is moderate.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge in the graph.

**Verification Query:** Does the Tail entity have a `created_inv` edge pointing to the Head entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include an edge of the form `created_inv -> [Head Name]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Game of Death`): `- created_inv -> \`\_\_Bruce Lee\`` — Hard Negative contrast: The entity `Heart of Dragon` does not have a `created_inv` edge pointing to `Bruce Lee` in its neighbor list.

**Rationale:** In the context of filmmaking, the roles of creator/writer and director are often intertwined. For the queries involving `Bruce Lee` and `Antonio Margheriti`, this structural link correctly identifies the answers. While not a perfect proxy for `directed`, the `created` relation provides a valuable structural heuristic when direct textual evidence is absent.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Compatibility

**Signal:** [Positive] — This pattern serves as a basic sanity check, ensuring that the Head and Tail entities are of compatible types for the `directed` relation to be plausible.

**Confidence:** [Low] — This is a weak signal as many directors exist and many films exist, so it doesn't discriminate well among valid candidates. However, it's effective at filtering out fundamentally incorrect pairings that other patterns might miss.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity descriptions, is the Head a person known as a film director, and is the Tail a creative work like a film or movie?

**Where to Apply:** The descriptions of both the Head and Tail entities.

**Accept if:** The Head's description identifies them as a "director" or "filmmaker," and the Tail's description identifies it as a "film," "movie," or a specific film genre (e.g., "comedy film," "adventure film").

**Concrete Example:**
- For `[Positive]`: Principle: "The `directed` relation connects a person (director) to a creative work (film)." — Correct answer type: `Gus Meins` is described as a "film director" and `Our Gang Follies of 1936` is described as a "musical comedy film," which are compatible types. — Hard Negative contrast: For the query `(Fred Niblo, directed, ?)`, the candidate `York, Western Australia` is a "historic town," which is not a type of entity that can be directed.

**Rationale:** This pattern establishes the fundamental semantic constraint of the relation. It is most useful as a fallback or a baseline requirement when more specific textual or structural signals are absent. It prevents nonsensical inferences, such as a person directing a city or a podcast directing a film.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive]            | [High]     | [Deterministic]   | Always apply first; this is the most precise positive signal.              |
| 2    | 2.1        | [Negative]            | [High]     | [Semantic]        | Apply early to filter out candidates that are clearly the wrong entity type. |
| 3    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | Apply when Pattern 2.2 does not fire; a good structural proxy.             |
| 4    | 4.1        | [Positive]            | [Low]      | [Semantic]        | Use as a fallback sanity check when all other signals are absent.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 is ranked first** because it represents direct, explicit textual evidence of the relationship ("directed by..."). It has the highest precision.
- **Pattern 2.1 is ranked second** because it is a high-confidence filter. Eliminating candidates that are demonstrably not films is a crucial and efficient step that prevents incorrect inferences based on weaker, coincidental signals.
- **Pattern 3.1 is ranked third** as it provides a good structural heuristic (`created` as a proxy for `directed`) that is effective in this dataset. It is less precise than direct textual evidence but more specific than a general type check.
- **Pattern 4.1 is ranked last** because it is the most general and least discriminative. It establishes basic type compatibility, which is a necessary but not sufficient condition, making it a useful fallback but a poor primary signal.