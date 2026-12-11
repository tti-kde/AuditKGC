# Relation Analysis: `actedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (an actor) performed a role in the Tail entity (a creative work, typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Tail's Description Mentions Head as Actor

**Signal:** [Positive] — The Tail's description explicitly confirming the Head's participation is the strongest possible evidence for this relation.

**Confidence:** [High] — This pattern represents direct, verifiable evidence of the relationship, making it highly reliable.

**Verification Type:** [Semantic] — This requires interpreting phrases like "starring," "featuring," or "with," not just a literal name match.

**Verification Query:** Does the Tail's description contain a phrase indicating the Head entity performed in it (e.g., "starring [Head's Name]")?

**Where to Look:** The full text of the Tail entity's description.

**Accept if:** The Tail's description contains the Head's name in a context of performance or casting.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Duke Steps Out`): "starring William Haines" — Hard Negative contrast: The description for `London After Midnight (film)` mentions "starring Lon Chaney," but not the Head entity `William Haines`.

**Rationale:** This pattern directly confirms the `actedIn` relationship using descriptive text associated with the film. It is the most precise textual signal available.

### Pattern 2.2: Tail is Not a Creative Work

**Signal:** [Negative] — This pattern identifies candidates that are ontologically incompatible with the `actedIn` relation, making them strong negatives.

**Confidence:** [High] — An actor cannot "act in" a clothing brand, a geographical route, or a retail store. If the description confirms an incompatible type, the candidate can be confidently rejected.

**Verification Type:** [Semantic] — This requires understanding the entity type from descriptive phrases like "clothing brand," "bridal boutique," or "historical route."

**Verification Query:** Does the Tail's description identify it as a business, brand, location, or other non-performance entity type?

**Where to Look:** The full text of the Tail entity's description.

**Accept if:** The Tail's description contains phrases that classify it as a physical object, location, organization, or brand, rather than a creative work.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Our Blushing Brides`): "is a bridal boutique" — Correct answer contrast: The description for `The Duke Steps Out` identifies it as a "comedy film," which is a valid entity type for an actor to act in.

**Rationale:** This pattern effectively disqualifies candidates whose names might be ambiguous (e.g., could be a film title) but whose descriptions clarify they are not creative works. This is a powerful filter for hard negatives arising from entity name collisions.

### Pattern 2.3: Tail is a Film

**Signal:** [Positive] — The `actedIn` relation requires the Tail to be a creative work, so identifying it as a film is a necessary condition.

**Confidence:** [Medium] — While this pattern correctly filters out non-film entities, many hard negatives are also films. Therefore, it is a good prerequisite check but lacks high precision on its own.

**Verification Type:** [Semantic] — This pattern looks for various synonyms and types of film, such as 'movie', 'musical', 'comedy', 'horror', or 'revue'.

**Verification Query:** Does the Tail's description contain keywords indicating it is a film or a similar creative work?

**Where to Look:** The full text of the Tail entity's description.

**Accept if:** The Tail's description contains words like "film," "movie," "musical," "comedy," "horror," or "revue."

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Hollywood Revue of 1929`): "is a musical variety film" — Hard Negative contrast: The description for `Montana Moon` identifies it as a "western wear clothing brand," which is not a film.

**Rationale:** This pattern establishes the basic type compatibility for the Tail entity. It is a fundamental check that helps narrow the field of potential candidates, even if it doesn't distinguish between plausible films.

---

## 3. Structural Patterns

N/A

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic rule that the `actedIn` relation connects a person to a creative work.

**Confidence:** [Medium] — This principle is universally true for the relation but serves as a baseline requirement rather than a fine-grained discriminator between plausible candidates (e.g., between two different films).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a person/performer and is the Tail a creative work like a film, play, or show?

**Where to Apply:** The entity types of the Head and Tail, as inferred from their names and descriptions.

**Accept if:** The Head entity is understood to be a person (specifically an actor/performer) and the Tail entity is understood to be a creative work in which a person can perform.

**Concrete Example:**
- For `[Positive]`: Principle: "The `actedIn` relation connects a performer to a performance." — Correct answer type: `William Haines` is an actor, and `The Duke Steps Out` is a film; this pairing is ontologically valid. — Hard Negative contrast: `Montana Moon`, understood from its description to be a "clothing brand," is not a type of entity an actor can perform in.

**Rationale:** This pattern captures the core semantics of the `actedIn` relation. It is useful as a fallback when textual descriptions are sparse or missing, forcing a check on whether the proposed relationship is plausible based on the fundamental types of the entities involved.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Semantic]        | Always apply first; this is direct evidence of the relation.               |
| 2    | 2.2        | [Negative]            | [High]     | [Semantic]        | Apply as a high-confidence filter to reject ontologically invalid candidates. |
| 3    | 2.3        | [Positive]            | [Medium]   | [Semantic]        | Use to confirm the Tail is of a valid type (film/creative work).           |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a general sanity check or when textual signals are weak/ambiguous.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it provides direct, explicit evidence of the specific `(Head, actedIn, Tail)` triple from the Tail's own description. It is the most precise and reliable signal.
- **Pattern 2.2 is ranked second** because it is a highly precise negative filter. If an entity's description explicitly states it is not a creative work, it can be confidently disqualified, which is very effective against the observed hard negatives.
- **Pattern 2.3 is ranked third** as it establishes a necessary, but not sufficient, condition. It's a good filter but less precise than the patterns above it, as many hard negatives are also films.
- **Pattern 4.1 is ranked last** because it represents the most general form of reasoning. It captures the same type-checking logic as patterns 2.2 and 2.3 but at a more abstract, ontological level, making it a useful fallback when direct textual evidence is unavailable.