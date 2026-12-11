# Relation Analysis: `directed`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically a filmmaker) is the director of the Tail entity (a creative work, typically a film or television show).

---

## 2. Textual Patterns

### Pattern 2.1: Conflicting Director Mentioned

**Signal:** [Negative] — This pattern identifies candidates that explicitly name a different director, which strongly disqualifies them.

**Confidence:** [High] — An explicit mention of another director in the description is a very reliable negative signal.

**Verification Type:** [Semantic] — Requires parsing the description to find a "directed by" phrase and comparing the named entity to the Head.

**Verification Query:** Does the Tail's description contain a phrase like "directed by [Person's Name]" where the person's name is not the Head entity?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains a phrase indicating direction by a person other than the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Swimfan`): "Swimfan is a psychological thriller film released in 2002, directed by John Polson..." — Correct answer contrast: The description for `Tower of Terror (film)` does not mention a director, so the condition does not fire.

**Rationale:** If a film's summary explicitly credits a specific director, it is highly unlikely that the Head entity also directed it, unless it's a co-direction scenario not mentioned. This is a strong rule for exclusion.

### Pattern 2.2: Film Suffix in Name

**Signal:** [Positive] — The `(film)` suffix is a conventional way to disambiguate a film from other entities with the same name (e.g., a book, a ride, a place).

**Confidence:** [High] — This naming convention is a strong, explicit indicator of the entity's type, which aligns with the expected type for the `directed` relation.

**Verification Type:** [Deterministic] — This is a simple, unambiguous string match at the end of the entity's name.

**Verification Query:** Does the Tail's name end with the exact substring " (film)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The entity name ends with ` (film)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tower of Terror (film)`): "Tower of Terror (film)" — Hard Negative contrast: The name `Swimfan` does not end with this suffix.

**Rationale:** This pattern captures a common disambiguation practice in knowledge graphs. While not all films will have this suffix, its presence is a very strong positive signal that the entity is indeed a film, the correct type for this relation's object.

### Pattern 2.3: Tail is a Creative Work

**Signal:** [Positive] — This pattern verifies that the Tail entity is of the correct semantic type (a creative work) to be the object of the `directed` relation.

**Confidence:** [Medium] — This is a good type filter to exclude entities like universities or locations, but it does not distinguish between the correct film and other incorrect films (Hard Negatives).

**Verification Type:** [Semantic] — It requires identifying keywords related to creative works within the description text.

**Verification Query:** Does the Tail's description contain keywords such as "film", "movie", "series", or "show"?

**Where to Look:** The Tail entity's description.

**Accept if:** The description contains keywords indicating it is a film or television production.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tower of Terror (film)`): "Tower of Terror (film) is a made-for-TV movie..." — Hard Negative contrast: The description for `New York University` ("...prestigious private research university...") lacks these keywords.

**Rationale:** The `directed` relation connects a person to a creative work. This pattern uses description text to confirm the Tail entity belongs to the class of "creative works," which is a necessary condition.

---

## 3. Structural Patterns

### Pattern 3.1: Creator-Created Path

**Signal:** [Positive] — The `created` relation is a strong semantic proxy for `directed`, especially when the Head is a filmmaker.

**Confidence:** [High] — The existence of a `(Head, created, Tail)` path is a very strong indicator that the Head has a primary creative role, often as a director or writer/director, for the Tail.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, created, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has an outgoing `created` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tower of Terror (film)`): The Head `D. J. MacHale` has the edge `- created -> \`Tower of Terror (film)\``. — Hard Negative contrast: For `Swimfan`, there is no `created` edge from `D. J. MacHale` in the graph.

**Rationale:** In many knowledge graphs, `created` is used for the primary authorial or directorial credit. Finding this edge is almost equivalent to finding a synonym for the `directed` relation itself, making it a highly precise signal.

### Pattern 3.2: Incompatible Existing Relation

**Signal:** [Negative] — The existence of a pre-existing relationship that is semantically incompatible with `directed` serves as a strong disqualifier.

**Confidence:** [High] — A person cannot both direct and graduate from a university in the same relational sense. The presence of a relation like `graduatedFrom` rules out `directed`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge with a different relation type between the Head and Tail.

**Verification Query:** Does an edge exist between the Head and Tail with a relation type that is semantically incompatible with `directed`, such as `graduatedFrom`, `wasBornIn`, or `isLocatedIn`?

**Where to Check:** The Head entity's outgoing edges or the Tail's incoming edges.

**Accept if:** An edge like `(Head, graduatedFrom, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`New York University`): The Head `D. J. MacHale` has the edge `- graduatedFrom -> \`New York University\``. — Correct answer contrast: No such incompatible edge exists between `D. J. MacHale` and `Tower of Terror (film)`.

**Rationale:** This pattern leverages mutual exclusivity between relations. If the graph already defines a specific, non-directorial relationship between two entities, it's strong evidence they are not linked by the `directed` relation.

### Pattern 3.3: Film-like Structural Signature

**Signal:** [Positive] — This pattern identifies candidates that have the typical structural connections of a film entity, such as actors, composers, and editors.

**Confidence:** [Medium] — This is a good structural type filter, confirming the candidate is likely a film. However, like its textual counterpart (2.3), it doesn't distinguish the correct film from other incorrect films.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific incoming relation types on the Tail entity.

**Verification Query:** Does the Tail have incoming edges with relation types like `actedIn_inv`, `wroteMusicFor_inv`, or `edited_inv`?

**Where to Check:** The Tail entity's incoming edges.

**Accept if:** The Tail has one or more neighbors connected by relations typical for a creative work.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tower of Terror (film)`): `- actedIn_inv -> \`Kirsten Dunst\`` — Hard Negative contrast: `New York University` has neighbors like `- graduatedFrom_inv -> \`Alan Greenspan\``, which indicates it is not a film.

**Rationale:** Entities in a knowledge graph have characteristic "structural signatures" based on their type. Films are connected to people via relations like `actedIn`, `wroteMusicFor`, etc. This pattern checks for that signature to confirm the entity type.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern applies the fundamental real-world constraint that the `directed` relation connects a person to a creative work.

**Confidence:** [Low] — This is a fallback pattern for when KG signals are sparse. It requires interpreting the nature of entities, which can be ambiguous, but it provides a basic sanity check.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a person and is the Tail entity a creative work (like a film, TV show, or play)?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of general world knowledge.

**Accept if:** The Head can be classified as a person and the Tail can be classified as a directable creative work.

**Concrete Example:**
- For `[Positive]`: Principle: "The 'directed' relation connects a human creator to a creative work." — Correct answer type: `Tower of Terror (film)` is a film, a type of creative work. — Hard Negative contrast: `New York University` is an educational institution, which is not a type of entity that is "directed" in a cinematic sense.

**Rationale:** This pattern encodes the core semantics of the relation. It is most useful when textual and structural patterns are absent or misleading. It prevents nonsensical inferences, such as a person directing a city or a university.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a `created` edge is a powerful proxy for `directed`.   |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to disqualify candidates.                 |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter to disqualify structurally-linked but incorrect candidates. |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | When present, the `(film)` suffix is a very strong positive signal.        |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use to confirm the Tail has the structural properties of a film.           |
| 6    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Use to confirm the Tail has the textual properties of a film.              |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a general semantic fallback when other signals are not present.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1 - Creator-Created Path):** This is ranked first because the `created` relation is a very close semantic proxy for `directed` and provides direct, high-precision structural evidence.
- **Rank 2 & 3 (2.1 - Conflicting Director, 3.2 - Incompatible Relation):** These negative patterns are ranked next as they are highly precise disqualifiers. Finding explicit evidence *against* a candidate is often more reliable than finding weak evidence for it.
- **Rank 4 (2.2 - Film Suffix):** This deterministic textual pattern is highly precise when it fires, making it a strong positive signal, though its coverage may be limited.
- **Rank 5 & 6 (3.3 - Film-like Signature, 2.3 - Tail is Creative Work):** These are medium-confidence type-checking patterns. They are good for filtering out incorrect entity types (like universities) but don't distinguish between multiple valid film candidates. The structural pattern is ranked slightly higher as it relies on curated graph connections rather than NLP on descriptions.
- **Rank 7 (4.1 - Ontological Type Constraint):** This general knowledge pattern is ranked last as it is the most general and least reliant on specific data artifacts. It serves as a final sanity check when all other, more concrete signals fail.