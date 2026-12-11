# Relation Analysis: `wroteMusicFor`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically a composer or musician) created the musical score or songs for the Tail (a creative work, typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Business Entity

**Signal:** [Negative] — A person writes music for a creative work like a film, not for a business entity like a private equity firm.

**Confidence:** [High] — This is a strong ontological mismatch. The `wroteMusicFor` relation applies to creative works, not corporate entities.

**Verification Type:** [Semantic] — This requires interpreting the description to identify the entity's type, as the name alone may not be sufficient.

**Verification Query:** Does the Tail's description identify it as a business, company, firm, or organization?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords indicating a business, such as "firm", "company", "partners", or "private equity".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Elevation Partners`): "Elevation Partners is a private equity firm..." — Correct answer contrast: `Beyond the Clouds (1995 film)` is described as a "drama film", which is a creative work, not a business.

**Rationale:** This pattern reliably filters out candidates that are fundamentally the wrong type of entity for this relation. While most hard negatives are of the correct type (films), this pattern provides a definitive exclusion for those that are not.

### Pattern 2.2: Tail is a Film or Musical

**Signal:** [Positive] — The `wroteMusicFor` relation typically connects a composer to a film or musical, so candidates of this type are plausible.

**Confidence:** [Medium] — This is a necessary condition for a candidate to be correct, but it is not sufficient, as most hard negatives are also films. It serves as a good baseline filter.

**Verification Type:** [Semantic] — Identifying an entity as a film requires interpreting descriptive keywords, not just a simple name match.

**Verification Query:** Does the Tail's name or description identify it as a film, movie, or musical?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The description contains keywords like "film", "movie", "musical", "comedy", "drama", or the name contains a suffix like `(film)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Boogie Nights`): "Boogie Nights is a 1997 American drama film..." — Hard Negative contrast: `Elevation Partners` is described as a "private equity firm", which does not match the expected type.

**Rationale:** This pattern establishes that the candidate is of the correct ontological type to be the object of the `wroteMusicFor` relation. It's a fundamental check that increases confidence in a candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Head and Tail Already Connected by Another Relation

**Signal:** [Negative] — If a specific, different relationship already exists between the Head and Tail, it is unlikely this one also holds, especially if the existing relation implies a different context (e.g., `created` a company).

**Confidence:** [High] — The existence of a different typed relation is a strong, explicit piece of information that usually precludes another primary relationship like `wroteMusicFor`.

**Verification Type:** [Deterministic] — The presence of an edge in the graph is a binary, observable fact.

**Verification Query:** Does an edge representing a relation other than `wroteMusicFor` already exist between the Head and the Tail in either direction?

**Where to Check:** The neighbor lists of both the Head and Tail entities.

**Accept if:** An edge such as `(Head, some_relation, Tail)` or `(Tail, some_relation_inv, Head)` is found in the graph, where `some_relation` is not `wroteMusicFor`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Elevation Partners` for query `(Bono, wroteMusicFor, ?)`): The entity `Elevation Partners` has the neighbor `- created_inv -> \`Bono\``, indicating an existing `(Bono, created, Elevation Partners)` triple. — Correct answer contrast: `Beyond the Clouds (1995 film)` has no pre-existing edges connecting it to `Bono`.

**Rationale:** This pattern leverages existing facts in the graph as strong evidence. If Bono `created` Elevation Partners, he didn't also `wroteMusicFor` it in the sense of a film score. This is a powerful and precise negative signal.

### Pattern 3.2: Candidate is Known to Have a Composer

**Signal:** [Positive] — The presence of an incoming `wroteMusicFor_inv` edge indicates that the candidate is the correct type of entity (a work that has a composer), making it more plausible than a similar entity with no such information.

**Confidence:** [Low] — This is a weak signal because many hard negatives also have composers. Its primary value is in slightly down-ranking candidates that are films but have no composer information at all in the KG, as they might be less prominent or incorrectly categorized.

**Verification Type:** [Deterministic] — The presence of a `wroteMusicFor_inv` edge is a verifiable fact from the entity's neighbor list.

**Verification Query:** Does the Tail have at least one incoming edge of type `wroteMusicFor_inv` from any entity?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The neighbor list contains at least one edge of type `wroteMusicFor_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`La Grande Vadrouille`): `- wroteMusicFor_inv -> \`Georges Auric\`` (this is the held-out fact, but in a real scenario, other composers could be listed). A better example is `Blonde Venus`, which has `- wroteMusicFor_inv -> \`Ralph Rainger\`` and others. — Hard Negative contrast: `Midnight (1939 film)` has no `wroteMusicFor_inv` edges listed in its dictionary entry, making it a slightly less likely candidate than a film that is known to have a composer.

**Rationale:** This pattern acts as a structural confirmation of the entity's type. While not highly discriminative, it provides a small positive signal based on the candidate's existing relational patterns, reinforcing that it fits the expected role.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Composer-Film Era and Genre Match

**Signal:** [Positive] — A composer's musical style and active era often align with the films they score. This provides a strong signal for discriminating between otherwise plausible film candidates.

**Confidence:** [Medium] — This requires some inference about style and era, but it is a common real-world principle in film production. It is more discriminative than simple type-checking.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the general style and active era of the Head (composer) align with the release year and genre of the Tail (film)?

**Where to Apply:** Assess the Head's description (e.g., "alternative rock," "French composer") and the Tail's name/description (e.g., "(1997 film)," "pre-Code drama") for stylistic and temporal compatibility.

**Accept if:** There is a plausible match between the composer's genre/era and the film's genre/era (e.g., modern rock musician for a modern film, or a classical composer for a mid-20th-century European film).

**Concrete Example:**
- For `[Positive]`: Principle: "Composers tend to work on films that match their style and active time period." — Correct answer type: `Michael Penn`, described as an "alternative rock" singer-songwriter, is a plausible match for `Boogie Nights`, a 1997 film. `Georges Auric`, a "French composer" from the Les Six group, is a plausible match for `The Wages of Fear`, a 1953 French thriller. — Hard Negative contrast: It would be a stylistic and temporal mismatch for `Leo Robin` (a Golden Age of Hollywood songwriter) to score `Last Night (1998 film)`, a modern Canadian apocalyptic drama.

**Rationale:** This pattern moves beyond simple type-checking to use domain-specific reasoning about the film industry. It helps to explain why certain plausible-seeming films are incorrect candidates and provides a powerful signal for selecting the correct one from a list of films from different eras or genres.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first; a strong, precise exclusion rule.                      |
| 2    | 2.1        | Negative | High       | Semantic          | Always apply; a strong exclusion for candidates of the wrong ontological type. |
| 3    | 4.1        | Positive | Medium     | Semantic          | To discriminate between plausible film candidates when negative rules don't fire. |
| 4    | 2.2        | Positive | Medium     | Semantic          | As a baseline check that the candidate is the correct type (a creative work). |
| 5    | 3.2        | Positive | Low        | Deterministic     | As a weak confirmation signal if other patterns are ambiguous.             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-precision negative filter. An existing, different relation is a very strong signal that the `wroteMusicFor` relation does not hold.
- **Pattern 2.1 is ranked second** as another high-precision negative filter. Identifying a candidate as a business entity is a definitive exclusion based on the relation's semantics.
- **Pattern 4.1 is ranked third** because it is the most discriminative positive pattern. After filtering out invalid candidates, this pattern uses domain knowledge to distinguish between plausible films, which is the core challenge for this relation.
- **Pattern 2.2 is ranked fourth** as a foundational positive type check. It's less precise than the GK pattern because most hard negatives are also films, but it's essential for establishing basic plausibility.
- **Pattern 3.2 is ranked last** because it has the lowest confidence. While it confirms the candidate is of a type that has composers, this fact is true for many hard negatives, making it the least discriminative signal.