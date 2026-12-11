# Relation Analysis: `wroteMusicFor`

## 1. Basic Properties

**Core Meaning:** The Head (a person) composed or wrote music (e.g., a score or songs) for the Tail (a creative work, typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Business or Organization

**Signal:** [Negative] — This signal provides strong evidence against a candidate because the relation `wroteMusicFor` applies to creative works, not corporate entities.

**Confidence:** [High] — The distinction between a creative work (like a film) and a business entity is fundamental and reliable. A description identifying a candidate as a firm or company is a clear disqualifier.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to understand its entity type (e.g., "firm," "company").

**Verification Query:** Does the Tail's description identify it as a business, firm, or organization?

**Where to Look:** The Tail's description text.

**Accept if:** The description contains keywords like "firm," "company," "partners," or "corporation," indicating it is a business entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Elevation Partners`): "Elevation Partners is a private equity **firm** founded in 2004 by prominent technology investor Roger McNamee and U2 lead singer Bono." — Correct answer contrast: `Beyond the Clouds (1995 film)` is described as a "drama **film**," which is a valid entity type for this relation.

**Rationale:** The `wroteMusicFor` relation connects a composer to a work that has a musical component, such as a film score or soundtrack. Business entities do not have musical scores in this sense, making them categorically incorrect candidates.

### Pattern 2.2: Tail is a Film

**Signal:** [Positive] — This signal provides evidence for a candidate because films are the most common type of entity for which music is written in this dataset.

**Confidence:** [Medium] — While being a film is a necessary prerequisite, many hard negatives are also films. Therefore, this pattern serves as a strong filter for invalid entity types but is not highly discriminative between plausible film candidates.

**Verification Type:** [Semantic] — This requires interpreting the Tail's name or description to identify it as a film.

**Verification Query:** Does the Tail's name or description contain keywords indicating it is a film (e.g., 'film', 'movie', 'comedy', 'drama', 'thriller')?

**Where to Look:** The Tail's name and description.

**Accept if:** The entity name contains a suffix like `(film)` or the description contains genre keywords or the word "film" or "movie".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Boogie Nights`): "Boogie Nights is a 1997 American drama **film** directed by Paul Thomas Anderson..." — Hard Negative contrast: `Elevation Partners` is described as a "private equity **firm**," which is not a film.

**Rationale:** This pattern establishes the basic type-compatibility for the tail of the relation. If a candidate is not a film or a similar creative work, it is highly unlikely to be a correct answer. This pattern is effective at filtering out categorically incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Competing Non-Musical Relation Exists

**Signal:** [Negative] — The existence of a different, non-musical relationship between the Head and Tail suggests their connection is not that of a composer and a work, making the `wroteMusicFor` relation unlikely.

**Confidence:** [High] — This is a deterministic check for a specific, conflicting structural fact in the graph. If a specific non-musical link (like `created` in the sense of 'founded') exists, it strongly argues against a musical one.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge type between the Head and Tail in the graph.

**Verification Query:** Does a direct edge exist between the Head and the Tail with a relation type that is not musical (e.g., `created`, `founded`, `hasSpouse`)?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An edge is found connecting the Head to the Tail with a relation other than `wroteMusicFor` or a similar musical contribution relation.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Elevation Partners`): The dictionary entry for `Bono` shows the edge `- created -> \`Elevation Partners\``. — Correct answer contrast: For the query `(Bono, wroteMusicFor, ?)`, the correct answer `Beyond the Clouds (1995 film)` has no direct structural edge connecting it to `Bono` in the provided data.

**Rationale:** This pattern identifies cases where the model may have confused two different types of relationships between entities. For example, Bono `created` (founded) Elevation Partners, which is a business relationship, not a creative one. The presence of this explicit, different relation is strong evidence against the `wroteMusicFor` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Temporal Mismatch

**Signal:** [Negative] — This signal disfavors a candidate because a composer cannot write music for a film released outside of their lifetime.

**Confidence:** [Medium] — This is a strong logical constraint. Its confidence is medium only because precise lifespan data may not always be available in the KG, and posthumous releases can occur. However, large mismatches are a reliable negative signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires using external knowledge about a person's lifespan and a film's release date.

**Verification Query:** Based on general knowledge of the Head's career and the Tail's release date, was the film released long after the composer's death or before their birth?

**Where to Apply:** The Head's description (for lifespan clues like "Golden Age" or death date) and the Tail's name or description (for its release year).

**Accept if:** The Tail's release year is clearly outside the Head's lifespan (e.g., more than a few years after death, or before birth).

**Concrete Example:**
- For `[Negative]`: Principle: "A person cannot compose music for a film made decades after their death." — Hard Negative type: A hypothetical candidate film from 2023 for the query `(Leo Robin, wroteMusicFor, ?)` would be a strong negative, as Leo Robin was a "Golden Age of Hollywood" songwriter who died in 1984. — Correct answer contrast: Genuine answers like `Easy Living (1937 film)` were released during his active career.

**Rationale:** This pattern applies a fundamental real-world constraint that is not always captured by structural or simple textual patterns. It is especially useful for pruning candidates that are plausible in genre or style but are chronologically impossible.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first; a competing structural relation is a strong disqualifier.    |
| 2    | 2.1        | Negative | High       | Semantic          | Apply to filter out candidates that are clearly not creative works.        |
| 3    | 4.1        | Negative | Medium     | Semantic          | Apply as a sanity check for temporal plausibility.                         |
| 4    | 2.2        | Positive | Medium     | Semantic          | Apply as a general positive signal if no strong negative patterns fire.    |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.1) are the most precise and should be used first to eliminate clearly incorrect candidates. The general knowledge pattern (4.1) provides another layer of negative filtering based on real-world constraints. The positive pattern (2.2) is less discriminative but serves as a final check for basic type compatibility if the candidate has not been eliminated.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, structural check for a conflicting fact in the graph. It is the most precise and reliable signal available.
- **Pattern 2.1 is ranked second** as it is also a high-confidence negative signal that disqualifies candidates based on a fundamental type mismatch, identified through their description.
- **Pattern 4.1 is ranked third** because it enforces a strong real-world constraint (temporal plausibility). It is ranked below the KG-observable patterns as it relies on general knowledge but is a powerful filter for anachronistic candidates.
- **Pattern 2.2 is ranked last** because it is a positive but lower-confidence signal. Many incorrect candidates are also films, so this pattern primarily serves to confirm a candidate is of the correct type rather than to distinguish it from other plausible candidates.