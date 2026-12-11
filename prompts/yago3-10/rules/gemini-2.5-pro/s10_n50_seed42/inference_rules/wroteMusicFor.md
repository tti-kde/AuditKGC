# Relation Analysis: `wroteMusicFor`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) created, composed, or arranged the musical score or songs for the Tail entity (a creative work, typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Incompatible Tail Type

**Signal:** [Negative] — This pattern identifies candidates that are not the type of work that has a musical score, making them highly unlikely answers.

**Confidence:** [High] — If a candidate is explicitly described as a novel, character, or concept, it is almost certainly not a valid tail for this relation.

**Verification Type:** [Semantic] — This requires interpreting the entity's description to determine its fundamental type, as keywords can be ambiguous.

**Verification Query:** Does the Tail's description identify it as something other than a film, movie, musical, or television show (e.g., a novel, a character, a concept, an organization)?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains keywords like "novel", "character", "organization", "concept", "phrase", "deity", or "non-profit organization" that define the entity as something other than a media production.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Funny Dirty Little War`): "Funny Dirty Little War is a satirical **novel** written by Argentine author Osvaldo Soriano..." — Correct answer contrast: The correct answer for the same query, `Capone (film)`, is described as a "biographical crime drama **film**".

**Rationale:** The relation `wroteMusicFor` specifically connects a composer to a work that includes music, such as a film or musical. Entities like novels, fictional characters, or organizations do not have musical scores written for them in the same sense, making this a powerful exclusion criterion.

### Pattern 2.2: Head Biography Corroboration

**Signal:** [Positive] — A mention of the Tail work in the Head's official biography is a very strong, direct confirmation of the relationship.

**Confidence:** [High] — An entity's own description is a highly reliable source of information about its most notable works. This is a direct textual assertion of the link.

**Verification Type:** [Deterministic] — This pattern relies on a direct substring match between the Tail's name and the Head's description text.

**Verification Query:** Does the Head's description text contain a phrase that matches the Tail entity's name?

**Where to Look:** The full description text of the Head entity.

**Accept if:** The Head's description contains the name of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Queen of the Damned`): The description for Head `Richard Gibbs` states he is "known for his work on numerous Hollywood films and television shows, including "Dr. Dolittle," "**Queen of the Damned**," and "Battlestar Galactica."" — Hard Negative contrast: The description for `Richard Gibbs` does not contain the name of the hard negative `Summer School (1987 film)`.

**Rationale:** While not always present, when a composer's biography explicitly lists a film they worked on, it serves as definitive evidence. This pattern is exceptionally precise, though its coverage is limited to composers whose descriptions include a filmography.

---

## 3. Structural Patterns

### Pattern 3.1: Composer's Additional Creative Credit

**Signal:** [Positive] — This indicates the composer was deeply involved in the production, often taking on multiple key creative roles, which strengthens the likelihood of them also handling the music.

**Confidence:** [High] — A direct structural link between the Head and Tail for a major creative role (creator, director, actor) is strong evidence of a close professional relationship, making a musical contribution highly plausible.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicit edge types in the graph.

**Verification Query:** Does the Head entity have a `created`, `directed`, or `actedIn` edge pointing to the Tail entity?

**Where to Check:** The outgoing neighbors of the Head entity.

**Accept if:** An edge of type `created`, `directed`, or `actedIn` exists from the Head to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Angadi Theru`): The entity dictionary for `G. V. Prakash Kumar` shows the edge: `- created -> \`\_\_Angadi Theru\``. — Hard Negative contrast: For the same query, the hard negative `Arul` has no such incoming edge from `G. V. Prakash Kumar`. Its dictionary shows `- created_inv -> \`\_\_Hari (director)\`` and `- created_inv -> \`\_\_Harris Jayaraj\``, indicating different creators.

**Rationale:** It is common for multi-talented individuals in filmmaking to contribute in several capacities. For instance, a director might also compose the score for their own film. The presence of another primary creative relation between the Head and Tail is a very strong positive signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental real-world logic of the relation: a person who creates music provides it for a work that requires music.

**Confidence:** [High] — This is a foundational check. If the entities do not conform to these types, the relation is impossible. Its confidence is high for filtering, but low for discriminating between plausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on domain knowledge, is the Head a person capable of writing music and is the Tail a type of work that has a musical score?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of general knowledge about music and film production.

**Accept if:** The Head is identifiable as a person with a musical profession (e.g., composer, musician, songwriter) and the Tail is identifiable as a creative work that incorporates a musical score (e.g., film, musical, TV show, play).

**Concrete Example:**
- For `[Positive]`: Principle: "Composers create music for media productions like films." — Correct answer type: For `(Conrad Salinger, wroteMusicFor, On the Town (film))`, the Head `Conrad Salinger` is a "composer and arranger" and the Tail `On the Town (film)` is a "musical comedy film". This perfectly aligns with the domain principle. — Hard Negative contrast: For `(David Grisman, wroteMusicFor, Funny Dirty Little War)`, the Head `David Grisman` is a "composer", but the Tail `Funny Dirty Little War` is a "satirical novel". Novels do not typically have musical scores written for them, violating the domain principle.

**Rationale:** This pattern captures the essential semantics of the `wroteMusicFor` relation. It serves as a powerful, broad-strokes filter to eliminate candidates that are categorically incorrect, even if they are textually or structurally similar to correct answers. It provides a baseline of plausibility before more specific patterns are applied.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Deterministic]   | When the Head's description is detailed enough to list their works.        |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the composer has multiple creative roles in the same production.        |
| 3    | 2.1        | [Negative] | [High]     | [Semantic]        | To prune candidates that are not media productions (e.g., novels, people). |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fundamental filter to ensure both Head and Tail are of a valid type.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 is ranked first** because a direct textual mention in the Head's own biography is the most explicit and reliable form of evidence possible, equivalent to a direct citation.
- **Pattern 3.1 is ranked second** as it relies on a direct, unambiguous structural link in the graph. It is slightly less precise than 2.2 only because a person could direct a film without also composing for it, but it remains an extremely strong signal.
- **Pattern 2.1 is ranked third** because it is a highly reliable negative filter. It precisely removes categorically incorrect candidates (like novels or characters) and is crucial for cleaning the candidate pool.
- **Pattern 4.1 is ranked last** because it is the most general pattern. While essential for establishing basic plausibility (the Head is a composer, the Tail is a film), it has the least discriminative power among a set of already-plausible candidates (e.g., distinguishing the correct film from other films). It serves as a foundational check rather than a fine-grained selection tool.