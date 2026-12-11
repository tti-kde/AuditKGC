# Relation Analysis: `actedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically an actor or actress) performed in the Tail entity (a creative work, typically a film or television series).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Film by Name Convention

**Signal:** [Positive] — The naming convention explicitly types the entity as a film or TV series, which is the correct object for this relation.

**Confidence:** [Medium] — This is a good indicator of the correct entity type, but many hard negatives also share this feature, so it is not a definitive signal on its own.

**Verification Type:** [Deterministic] — This pattern relies on a simple, observable substring match in the entity's name.

**Verification Query:** Does the Tail's name end with a suffix like "(film)", "(YYYY film)", or "(TV miniseries)"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains a suffix such as `(film)`, a year in parentheses like `(1990 film)`, or `(TV miniseries)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Fear (1990 film)`): "Fear (1990 film)" — Hard Negative contrast: In the same query for `Lauren Hutton`, the hard negative `I Love You Phillip Morris` does not have this explicit film suffix.

**Rationale:** This naming convention is a strong, explicit signal that the entity is a film or TV show, the correct type for the tail of an `actedIn` relation. While not sufficient by itself, its presence increases the likelihood that the candidate is valid.

---

## 3. Structural Patterns

### Pattern 3.1: Indirect Connection via Spouse

**Signal:** [Negative] — This pattern indicates the candidate film is associated with the Head's spouse, not the Head themself, which is a common source of false positives.

**Confidence:** [High] — This is a classic confounder in movie knowledge graphs. The sample data shows this pattern reliably identifies hard negatives by uncovering a plausible but incorrect association.

**Verification Type:** [Deterministic] — This pattern is confirmed by checking for a specific 2-hop path in the graph.

**Verification Query:** Does the Head share a common neighbor with the Tail, where the edge from the Head to the common neighbor is `isMarriedTo` and the edge from the Tail to the common neighbor is `actedIn_inv`?

**Where to Check:** The 1-hop neighbors of the Head and the Tail entities.

**Accept if:** There exists an entity `X` such that the graph contains both `(Head) -isMarriedTo-> (X)` and `(Tail) -actedIn_inv-> (X)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Dick Tracy (1990 film)` for head `Annette Bening`): The head has `isMarriedTo -> \`Warren Beatty\`` and the candidate has `actedIn_inv -> \`Warren Beatty\``. — Correct answer contrast: The correct answers for `Annette Bening`, such as `The American President`, have no common neighbors with the head entity.

**Rationale:** This pattern identifies films that are strongly associated with the head entity's spouse. Models often confuse the spouse's filmography with the head's. Explicitly identifying this specific confounding path is a high-precision way to eliminate incorrect candidates.

### Pattern 3.2: Tail Lacks Actors

**Signal:** [Negative] — A candidate film with no known actors in the graph is structurally anomalous and an unlikely answer for an `actedIn` query.

**Confidence:** [High] — While a graph may be incomplete, a complete absence of `actedIn_inv` edges for a film entity is a very strong negative indicator, suggesting it's not a typical cinematic work or is a data error.

**Verification Type:** [Deterministic] — This is a check for the absence of a specific edge type on the Tail candidate's neighbor list.

**Verification Query:** Does the Tail candidate have zero `actedIn_inv` edges in its neighbor list?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The Tail's neighbor list does not contain any `actedIn_inv` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Destricted`): Its neighbors are `created_inv -> \`Matthew Barney\``, `directed_inv -> \`Larry Clark\``, `directed_inv -> \`Matthew Barney\``, `isLocatedIn -> \`United Kingdom\``, `isLocatedIn -> \`United States\``. There are no `actedIn_inv` edges. — Correct answer contrast: For the same query (`Bijou Phillips`, `actedIn`, ?), the correct answer `Bully (2001 film)` has multiple `actedIn_inv` neighbors, such as `actedIn_inv -> \`Brad Renfro\``.

**Rationale:** The `actedIn` relation populates the `actedIn_inv` edges on film entities. A candidate that purports to be a film but has no actors structurally linked to it is a highly suspect candidate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Mismatch

**Signal:** [Negative] — The candidate entity, based on its description, belongs to an ontological category that is incompatible with being a film or TV show.

**Confidence:** [High] — If an entity is explicitly described as a "musical duo" or "virtual reality platform," it cannot be a film, even if the graph data is noisy or inconsistent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail's description identify it as an entity type that cannot be a film or TV show (e.g., a musical group, a software platform, a real person)?

**Where to Apply:** The Tail's name and description, interpreted with common-sense knowledge about entity types.

**Accept if:** The entity's description defines it as a type that is ontologically distinct from a creative work, such as a musical group, a software product, a company, or a generic concept not tied to a specific work.

**Concrete Example:**
- For `[Negative]`: Principle: "The object of `actedIn` must be a creative work like a film or TV show; a musical group or software platform is not such a work." — Hard Negative type: `Deuces Wild` is described as a "musical duo". `Private Worlds` is described as a "virtual reality platform". These are not films. — Correct answer contrast: Correct answers are either explicitly described as films (e.g., `American Gigolo`) or are about subjects that can be made into films (e.g., `The American President` (a role), `Becky Sharp` (a character)). None are described as a fundamentally incompatible entity type like a band or software.

**Rationale:** This pattern uses domain knowledge about what constitutes a "film" to override potentially noisy structural links or ambiguous entity names. It catches cases where an entity's fundamental type is incompatible with the relation, providing a high-precision filter against certain types of data errors or ambiguities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are connected to the Head only via a spouse. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify film candidates that have no actors listed in the graph.     |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | To disqualify candidates whose description identifies them as a non-film type. |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | To favor candidates explicitly named as films, especially when other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a very specific, high-confidence confounding pattern (association through a spouse) that is a known challenge for this domain. Its precision is expected to be extremely high.
- **Pattern 3.2** is ranked second. It is another high-precision, deterministic structural filter. A film with no actors is a strong structural anomaly, making this a reliable negative signal.
- **Pattern 4.1** is ranked third. It is also a high-confidence negative filter but relies on semantic interpretation of text, which can be slightly less reliable than deterministic structural checks. It is crucial for handling cases where graph structure is misleading but the description is clear.
- **Pattern 2.1** is ranked last. As a positive signal, it helps identify correctly-typed candidates, but its lower confidence (as many hard negatives also satisfy it) means it should be used as a supporting feature rather than a primary filter. The high-precision negative patterns should be applied first to narrow down the candidate pool.