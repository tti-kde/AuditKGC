# Relation Analysis: `actedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a media production (e.g., a film) in which the Tail, an actor or actress, has performed.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Actor or Actress

**Signal:** [Positive] — This pattern confirms the candidate entity is of the correct semantic type (a performer) required by the relation.

**Confidence:** [High] — The description of an entity is a reliable source for its primary profession or role.

**Verification Type:** [Semantic] — This requires interpreting the description to identify the profession, as various terms like "actor," "actress," or "performer" can be used.

**Verification Query:** Does the Tail's description contain words like "actor," "actress," or "performer," indicating they are in the acting profession?

**Where to Look:** The Tail's entity description text.

**Accept if:** The description identifies the Tail as an actor or actress.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lana Turner`): "Lana Turner is a legendary American actress and Hollywood icon, known for her beauty, glamour, and talent on the silver screen during the Golden Age of Hollywood." — Hard Negative contrast: The description for `James Gould Cozzens` identifies him as a "novelist and ... author," not an actor.

**Rationale:** The relation `actedIn_inv` requires the Tail to be a person who acts. Identifying this profession in the entity's description is a fundamental and highly reliable signal for candidacy. This pattern effectively filters out entities that are related to the Head in other capacities, such as writers or directors.

### Pattern 2.2: Tail is a Non-Performer Creator

**Signal:** [Negative] — This pattern identifies candidates whose primary role (e.g., writer, author) is creative but not performative, making them unsuitable for an "actedIn" role.

**Confidence:** [High] — An entity described as a novelist or author is very unlikely to also be an actor in the same context, especially when linked to the source material.

**Verification Type:** [Semantic] — This requires interpreting the description to identify a specific non-acting creative profession.

**Verification Query:** Does the Tail's description primarily identify them as a "novelist," "author," or "writer"?

**Where to Look:** The Tail's entity description text.

**Accept if:** The description contains keywords indicating a non-performing creative role like "novelist," "author," or "writer."

**Concrete Example:**
- For `[Negative]`: Hard Negative (`James Gould Cozzens`): "James Gould Cozzens is an American novelist and Pulitzer Prize-winning author known for his literary works that often explore themes of morality, society, and human relationships." — Correct answer contrast: The description for `Jason Robards` identifies him as an "actor," with no mention of being a novelist or author.

**Rationale:** This pattern provides a strong negative signal by identifying a conflicting professional role. While some individuals have multiple talents, in the context of a film based on a novel, the novelist is a distinct and separate role from an actor. This pattern correctly disqualifies candidates who are related to the work in a non-acting capacity.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `actedIn` Edges

**Signal:** [Positive] — This pattern provides structural evidence that the candidate entity is an actor, reinforcing textual signals.

**Confidence:** [High] — The presence of outgoing `actedIn` edges to other productions is a definitive structural marker of an actor within the knowledge graph.

**Verification Type:** [Deterministic] — This involves a simple check for the existence of a specific edge type connected to the Tail.

**Verification Query:** Does the Tail have at least one outgoing `actedIn` edge to any other entity?

**Where to Check:** The Tail's list of outgoing edges in the Entity Dictionary.

**Accept if:** The Tail entity has one or more `actedIn` edges pointing to other entities.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jason Robards`): `- actedIn -> \`A Big Hand for the Little Lady\`` — Hard Negative contrast: The entity `James Gould Cozzens` has no outgoing `actedIn` edges in its neighbor list; its edges include `created`, `diedIn`, etc.

**Rationale:** This pattern uses the graph structure to validate a candidate's type. An entity that has acted in other films is structurally identifiable as an actor. This is a powerful signal that complements textual analysis and helps distinguish actors from other professionals like writers or directors who would have different structural signatures (e.g., `created`, `directed` edges).

### Pattern 3.2: Disqualifying Non-Acting Production Link to Head

**Signal:** [Negative] — This pattern identifies candidates that are already connected to the Head entity via a non-acting production role, which strongly suggests they are not an actor in this specific production.

**Confidence:** [High] — An existing, different relationship (like `created` or `directed`) to the Head provides a specific, alternative explanation for the entity's connection to the work, making the `actedIn` relationship highly improbable.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Tail and the Head.

**Verification Query:** Does the Tail have an existing edge pointing to the Head with a relation type like `created`, `directed`, `wroteMusicFor`, or `edited`?

**Where to Check:** The Tail's list of outgoing edges in the Entity Dictionary.

**Accept if:** An edge exists from the Tail to the Head with a relation type indicating a non-acting production role.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`James Gould Cozzens`): `- created -> \`By Love Possessed (film)\`` — Correct answer contrast: None of the correct answers (`Efrem Zimbalist, Jr.`, `Jason Robards`, etc.) have any pre-existing edges connecting them to the Head entity `By Love Possessed (film)`.

**Rationale:** This is a highly precise disqualification pattern. It leverages the fact that hard negatives are often entities related to the Head, but via a different relationship. Finding such a relationship (e.g., the candidate wrote the book the film is based on) is strong evidence against them also being an actor in the film.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Consistency

**Signal:** [Positive] — This pattern uses general world knowledge to ensure the candidate entities conform to the fundamental types required by the relation (Performer, Production).

**Confidence:** [Medium] — This is a reliable principle, but its application depends on interpreting entity names or having external knowledge, which can be less certain than direct KG data. It serves as a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and naming conventions, is the Head a media production and is the Tail a person known for performing?

**Where to Apply:** The names and types of the Head and Tail entities. Look for disambiguators like `(film)` or `(actor)` and apply general knowledge about famous individuals and media titles.

**Accept if:** The Head is identifiable as a creative work (film, show, play) and the Tail is identifiable as a person/performer.

**Concrete Example:**
- For `[Positive]`: Principle: "The `actedIn` relation connects a performer to a production." — Correct answer type: `George Hamilton (actor)` is a person, and the `(actor)` suffix in his name explicitly denotes his profession. The Head, `By Love Possessed (film)`, has a `(film)` suffix denoting its type. This pair perfectly matches the ontological requirements. — Hard Negative contrast: `James Gould Cozzens` is a person, but is famous as a novelist, not an actor. This creates an ontological mismatch in the *role* required by the `actedIn` relation.

**Rationale:** This pattern captures the essential semantics of the relation. It is particularly useful when KG descriptions or structural data are sparse or missing. For instance, if an actor is new to the KG and has no description or `actedIn` edges, their name might still signal their profession, allowing for a correct inference. It provides a robust baseline understanding of what constitutes a valid (Head, Tail) pair for this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first to disqualify candidates with a conflicting link to the Head. |
| 2    | 2.2        | [Negative]            | [High]     | [Semantic]        | Apply to disqualify candidates whose general profession is not acting.     |
| 3    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply to confirm the candidate is an actor based on their description.     |
| 4    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Apply to confirm the candidate is an actor based on their graph connections. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a fallback when other signals are weak or missing.                  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** This is the most precise pattern. A specific, conflicting structural link to the query's Head entity is the strongest possible evidence for disqualification.
- **Rank 2 (Pattern 2.2):** This is the next most precise disqualifier. Identifying a candidate as a "novelist" or "author" in their general description is strong evidence they are not an actor, even if they aren't directly linked to the Head as a creator.
- **Rank 3 (Pattern 2.1):** This is the most reliable positive signal. A textual description explicitly stating the candidate is an "actor" or "actress" is a primary, necessary condition for the relation to hold.
- **Rank 4 (Pattern 3.1):** This pattern is highly correlated with 2.1 but relies on graph structure instead of text. It's ranked slightly lower because a rich textual description can sometimes be more definitive than the presence/absence of certain edges in an incomplete graph.
- **Rank 5 (Pattern 4.1):** This general knowledge pattern is ranked last as it's the least precise and acts as a fallback. It relies on interpreting names or using external knowledge, which is less concrete than observing data directly present in the KG. It is essential for cases with sparse data.