# Relation Analysis: `created`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a person, was a primary force in the conception and formation of the Tail entity, which is a creative work (like a film or book) or an institution (like a college).

---

## 2. Textual Patterns

### Pattern 2.1: Head Profession is Creator

**Signal:** [Positive] — The Head's description explicitly states a profession consistent with creating things like films, books, or institutions.

**Confidence:** [Medium] — This is a strong indicator of capability but doesn't confirm the creation of a specific Tail, as a creator may have many works, not all of which are in the graph.

**Verification Type:** [Semantic] — The query requires interpreting the Head's description for roles like "author", "screenwriter", "filmmaker", or "monarch".

**Verification Query:** Does the Head's description contain keywords indicating a profession associated with creation (e.g., author, screenwriter, filmmaker, monarch, founder)?

**Where to Look:** The Head entity's description text.

**Accept if:** The description contains one or more of the following or synonymous keywords: "author", "screenwriter", "playwright", "filmmaker", "director", "monarch".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Howard E. Koch`): "Howard E. Koch is a renowned American **screenwriter** and **playwright**..." — Hard Negative contrast: While not present in the samples, a Head described only as a "biologist" would not trigger this pattern for a film, making it less likely.

**Rationale:** This pattern establishes the Head's fundamental capability and likelihood of being a creator in the context of the knowledge graph. It's a necessary precondition for most instances of this relation.

### Pattern 2.2: Tail is a Person

**Signal:** [Negative] — The `created` relation in this dataset links creators to works or institutions, not to other people in a social or biological sense.

**Confidence:** [High] — If the Tail is a person, it is almost certainly an incorrect candidate for this relation, which is not used for parentage or mentorship.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to determine if it refers to a human being.

**Verification Query:** Does the Tail's name or description indicate that the entity is a person?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The description contains keywords like "nobleman", "monarch", "actor", "wife of", "duke", or the name follows a clear person-naming convention and lacks institutional or work-related suffixes like "(film)".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richard of York, 3rd Duke of York`): "Richard of York, 3rd Duke of York was a prominent English **nobleman** and military leader..." — Correct answer contrast: The correct answer for the same query, `Eton College`, is described as a "prestigious and historic independent **boarding school**".

**Rationale:** This pattern provides a powerful and highly reliable filter to eliminate a common type of incorrect candidate, as seen in the `Henry VI of England` sample case, where all hard negatives are people.

---

## 3. Structural Patterns

### Pattern 3.1: Head Directed Tail

**Signal:** [Positive] — A director is a key creative role, and in many cases, the director is also credited as a writer or creator.

**Confidence:** [Medium] — This is a strong signal of creative involvement. However, a person can direct multiple films but only be credited as a "creator" for a subset of them, so it's not a perfect predictor.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does a `directed` edge exist from the Head to the Tail entity?

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The graph contains the edge `(Head, directed, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Contender (2000 film)`): The `Rod Lurie` entity has the edge `- directed -> The Contender (2000 film)`. — Hard Negative contrast: For the same query, `Man About Town (2006 film)` is a hard negative, and `Rod Lurie`'s neighbors do not include a `directed` edge to it.

**Rationale:** This structural pattern captures a common overlap in creative roles. When present, the `directed` relationship makes the `created` relationship significantly more plausible than for a candidate with no such link.

### Pattern 3.2: Head Acted In Tail

**Signal:** [Negative] — This signals that the Head's role in the creative work might be limited to acting, which is distinct from creating (writing, founding).

**Confidence:** [Medium] — While some individuals are writer-actors, an `actedIn` link often points to a non-creator role. This pattern is a useful heuristic for discriminating against candidates where the Head's involvement was likely as a performer.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does an `actedIn` edge exist from the Head to the Tail entity?

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The graph contains the edge `(Head, actedIn, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cars 2`): The `Owen Wilson` entity has the edge `- actedIn -> Cars 2`. — Correct answer contrast: The correct answer for the same query, `The Royal Tenenbaums`, does not have an `actedIn` edge from `Owen Wilson` in the provided sample data, making this a discriminative signal.

**Rationale:** In Sample Case 1, this pattern correctly flags all five hard negatives. The Head's relationship to these films is as an actor, whereas he was a co-writer (creator) of the correct answer. This pattern effectively separates these distinct types of contribution.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator-Creation Type Compatibility

**Signal:** [Positive] — This pattern serves as a basic plausibility check based on the general types of the entities involved.

**Confidence:** [Low] — This is a broad, low-precision signal that is useful when more specific textual or structural evidence is unavailable. It confirms that the pairing is plausible but doesn't discriminate well between multiple plausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of their entity types, is it plausible for the Head entity to create the Tail entity?

**Where to Apply:** The entity types as inferred from their names and descriptions.

**Accept if:** The Head-Tail pairing matches a known creator-creation archetype (e.g., Person -> Film, Person -> Book, Monarch -> Institution).

**Concrete Example:**
- For `[Positive]`: Principle: "Authors, journalists, and screenwriters create narrative works like films." — Correct answer type: The query `(Aghajani Kashmeri, created, Amar (film))` represents an `(Author, created, Film)` pairing, which is a highly plausible archetype. — Hard Negative contrast: A pairing like `(Biologist, created, Film)` would be considered less plausible and would not fire this pattern without more specific evidence of that person's filmmaking activities.

**Rationale:** This pattern captures the fundamental semantic coherence of the `created` relation. It's a fallback mechanism that relies on common-sense understanding of roles and artifacts, providing a weak positive signal when more direct evidence is missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Negative | High       | Semantic          | Always apply first; a strong, reliable filter to remove invalid candidates. |
| 2    | 3.1        | Positive | Medium     | Deterministic     | Apply to remaining candidates; a strong structural hint of creation.       |
| 3    | 3.2        | Negative | Medium     | Deterministic     | Apply to remaining candidates; a structural hint of a non-creator role.    |
| 4    | 2.1        | Positive | Medium     | Semantic          | Apply if no structural signals; confirms the Head has a creator profession. |
| 5    | 4.1        | Positive | Low        | Semantic          | Use as a final plausibility check if all other signals are ambiguous.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because it is a high-confidence negative filter that can decisively eliminate a class of incorrect candidates (persons) based on a clear semantic violation of the relation's meaning.
- **Pattern 3.1** is ranked second because it is a specific, observable structural link (`directed`) that strongly implies the kind of deep creative involvement associated with the `created` relation. It is more precise than general textual properties.
- **Pattern 3.2** is ranked third as it is also a specific structural signal. It provides negative evidence by suggesting an alternative, non-creative role (`actedIn`). It is ranked below 3.1 because the link between directing and creating is stronger than the link between acting and *not* creating.
- **Pattern 2.1** is ranked fourth. It is a crucial textual check on the Head's profession, but it is less precise than the structural patterns because a creator may not have created every plausible work they are associated with.
- **Pattern 4.1** is ranked last as it is the most general and lowest-confidence signal. It provides a basic sanity check for type compatibility and is best used as a fallback when no other evidence is available.