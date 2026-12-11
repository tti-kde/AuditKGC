# Relation Analysis: `actedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) performed as an actor in the Tail entity (a creative work, typically a film or TV series).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Indicates a Film

**Signal:** [Positive] — This pattern identifies candidates that are explicitly labeled as films by naming convention, which is a strong indicator of the correct entity type.

**Confidence:** [Medium] — While this is a strong signal for the correct *type* of entity, many hard negatives are also films and may follow this convention, so it is not perfectly discriminative on its own.

**Verification Type:** [Deterministic] — This is a check for a specific, literal suffix in the entity name.

**Verification Query:** Does the Tail's name end with "(film)" or a year in parentheses followed by "film" (e.g., "(YYYY film)")?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name string matches the pattern `* (film)` or `* (#### film)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Fear (1990 film)`): "Fear (1990 film)" — Hard Negative contrast: The name of the hard negative `Mortal Thoughts` does not contain a "(film)" or "(YYYY film)" suffix.

**Rationale:** In this dataset, many film entities are disambiguated from other works or concepts by appending `(film)` or `(YYYY film)` to their names. This is a reliable, though not unique, marker for the correct type of Tail entity.

### Pattern 2.2: Head Name in Tail Description

**Signal:** [Positive] — A direct mention of the Head actor in the Tail's description is extremely strong evidence of the relationship.

**Confidence:** [High] — This is akin to a direct citation. If the film's summary explicitly lists the actor, the connection is almost certain.

**Verification Type:** [Semantic] — This requires searching for the Head's name within the Tail's description text, often preceded by context words like "starring".

**Verification Query:** Does the Tail's description contain the Head's name, particularly in a context like "starring [Head's name]"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description of the Tail entity contains the name of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Love Affair (1994 film)`): "Love Affair (1994 film) is a romantic drama film directed by Glenn Gordon Caron, starring Warren Beatty and **Annette Bening**." — Hard Negative contrast: The description for the hard negative `A Few Good Men` ("...follows the trial of two U.S. Marines...") does not mention the head entity `Annette Bening`.

**Rationale:** The description of a film often lists its main cast. Finding the Head entity's name in the Tail's description is a "smoking gun" signal that directly confirms the `actedIn` relationship. This pattern has high precision but may have low recall, as not all cast members are listed in short summaries.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Spouse/Partner Neighbor

**Signal:** [Negative] — This pattern identifies candidates that are plausible because they are linked to the Head's spouse/partner, a common source of compelling but incorrect predictions for `actedIn`.

**Confidence:** [High] — In the provided samples, this specific 2-hop path (`Head -isMarriedTo-> Person <-actedIn_inv- Tail`) is a consistent and reliable indicator of a hard negative.

**Verification Type:** [Deterministic] — This pattern checks for a precise structural path involving specific edge types.

**Verification Query:** Does the Head have an `isMarriedTo` edge to a person who also has an `actedIn_inv` edge from the Tail?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail.

**Accept if:** There exists a common neighbor entity `P` such that `(Head, isMarriedTo, P)` and `(Tail, actedIn_inv, P)` are both present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Dick Tracy (1990 film)`): The Head `Annette Bening` has the edge `- isMarriedTo -> \`Warren Beatty\``. The candidate `Dick Tracy (1990 film)` has the edge `- actedIn_inv -> \`Warren Beatty\``. — Correct answer contrast: The correct answer `The American President` does not share a common neighbor with `Annette Bening` via this `isMarriedTo` path.

**Rationale:** Models often incorrectly infer that if an actor is married to another actor, they likely appeared in the same movies. This pattern captures this specific failure mode, where a candidate film is strongly associated with the Head's spouse but not the Head themselves, making it a powerful negative signal.

### Pattern 3.2: Candidate Lacks `actedIn_inv` Edges

**Signal:** [Negative] — This pattern identifies candidates that are not films or shows with a listed cast in the knowledge graph.

**Confidence:** [High] — If an entity represents a work that can be acted in, it should have at least one `actedIn_inv` edge to an actor. The absence of any such edges is a strong indicator that it's the wrong type of entity or an incomplete entry.

**Verification Type:** [Deterministic] — This is a direct check for the presence or absence of a specific edge type connected to the candidate.

**Verification Query:** Does the Tail candidate have zero `actedIn_inv` edges in its neighbor list?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's list of neighbors does not contain any edges of the type `actedIn_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Destricted`): Its neighbor list is `- created_inv -> \`Matthew Barney\``, `- directed_inv -> \`Larry Clark\``, `- directed_inv -> \`Matthew Barney\``, `- isLocatedIn -> \`United Kingdom\``, `- isLocatedIn -> \`United States\``. It has no `actedIn_inv` edges. — Correct answer contrast: The correct answer `Bully (2001 film)` has four `actedIn_inv` edges listed in its neighbors.

**Rationale:** The `actedIn` relation requires the Tail to be a work with actors. An entity in the graph that has no `actedIn_inv` relations is, by definition, not a work with a known cast in this KG. This makes it an unsuitable candidate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Consistency

**Signal:** [Positive] — This pattern enforces the fundamental real-world constraint that the `actedIn` relation connects a person to a creative/performative work.

**Confidence:** [High] — This is a core ontological constraint for the relation. A candidate that violates this is fundamentally incorrect, regardless of other signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Head a person and is the Tail a creative work (like a film, TV series, or play), rather than a fictional character, concept, or object?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head entity is identifiable as a person (actor/actress) and the Tail entity is identifiable as a performative work.

**Concrete Example:**
- For `[Positive]`: Principle: "The tail of an `actedIn` relation must be a creative work like a film or TV series, not an abstract concept, platform, or character." — Correct answer type: `American Gigolo` is described as an "American crime drama film". — Hard Negative contrast: `Private Worlds` is described as a "virtual reality platform", which is not a creative work one can act in.

**Rationale:** Textual and structural patterns can sometimes be ambiguous. For example, a film might be named after a character, and its description might focus on the character. This general knowledge pattern serves as a high-level semantic check to ensure the candidate is of the correct ontological type (a creative work), filtering out candidates that are concepts, characters, or other objects that happen to have similar names or graph neighbors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates related to the Head's spouse.       |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply to prune candidates that are not works with a known cast in the KG.  |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply as a high-precision check; a positive hit is very strong evidence.   |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply as a robust semantic filter to ensure the candidate is a creative work. |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a final, weaker signal to favor candidates with film-like names.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise negative pattern that identifies a common and difficult source of false positives (relations through a spouse). Pruning these candidates early is very effective.
- **Pattern 3.2** is ranked second as another high-precision negative rule. A candidate without any `actedIn_inv` edges is fundamentally the wrong type or an empty placeholder, making this a very reliable filter.
- **Pattern 2.2** is ranked third because it is the strongest positive signal. A direct textual mention in the film's description is "smoking gun" evidence.
- **Pattern 4.1** is ranked fourth. It provides a crucial semantic check on the candidate's type, which is more robust than simple name-based heuristics. It correctly filters out non-film entities like `Private Worlds` or `The Lucky Guy`.
- **Pattern 2.1** is ranked last. While the `(film)` suffix is a useful indicator, it's less reliable than the other patterns, as it can appear on hard negatives. It serves as a good heuristic when stronger signals are absent.