# Relation Analysis: `hasGender`

## 1. Basic Properties

**Core Meaning:** The relation links a person entity (Head) to their gender concept (Tail).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Gender Noun

**Signal:** [Positive] — This is a fundamental type constraint; the object of `hasGender` must be a gender concept, which in this dataset are the entities named 'male' and 'female'.

**Confidence:** [High] — This is a definitional property of the relation. If the candidate is not one of these two entities, it is incorrect.

**Verification Type:** [Deterministic] — This is a direct string comparison against a fixed set of valid names.

**Verification Query:** "Is the Tail entity's name exactly 'male' or 'female'?"

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name is either "male" or "female".

**Concrete Example:**
- For `[Positive]`: Correct answer (`male`): "male" — Hard Negative contrast: The name of `Zou Department` is "Zou Department", which is not 'male' or 'female'.

**Rationale:** The range of the `hasGender` relation is a small, fixed set of gender concepts. This pattern acts as a primary filter, immediately disqualifying any candidate that is not a valid gender entity by name.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Gender Hub

**Signal:** [Positive] — This pattern identifies the candidate as a valid gender concept by observing that many other entities in the graph already have this gender.

**Confidence:** [High] — The correct tail entities (`male`, `female`) are hubs for incoming `hasGender_inv` edges. The absence of such edges is a strong indicator that the candidate is not a gender concept.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** "Does the Tail have at least one incoming `hasGender_inv` edge?"

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The Tail's neighbors include any edge of type `hasGender_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`female`): "- hasGender_inv -> `Adelaide of Aquitaine`" — Hard Negative contrast: `Zou Department` has "No neighbors in the current training subgraph.".

**Rationale:** This pattern uses the graph structure to confirm the entity type of the candidate. A valid gender will be the object of this relation for many subjects, making it a hub for `hasGender_inv` relations.

### Pattern 3.2: Head's Affiliation Indicates Female Gender

**Signal:** [Positive] — This pattern provides strong evidence for the `female` candidate by observing the Head's affiliation with explicitly female-only groups.

**Confidence:** [High] — Affiliation with a team or group explicitly designated for women (e.g., "women's team", "Frauenfußball") is a near-certain indicator of gender.

**Verification Type:** [Semantic] — It requires matching keywords like "women", "Frauen", or "Juniorinnen" within the names of neighboring entities.

**Verification Query:** "Does the Head have an `isAffiliatedTo` or `playsFor` edge pointing to an entity whose name contains a female-specific keyword like '(women)', 'women\\'s', 'Frauen', or 'Juniorinnen'?"

**Where to Check:** The names of the Head's neighbors connected by `isAffiliatedTo` or `playsFor` relations.

**Accept if:** The condition is met. This pattern's firing provides positive evidence for the `female` candidate and negative evidence for the `male` candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`female`): For the head `Aferdita Kameraj`, the graph contains "- isAffiliatedTo -> `BV Cloppenburg (women)`". The presence of "(women)" strongly supports the `female` candidate. — Hard Negative contrast: For the query on `Dan Thomson` (correct answer `male`), none of his affiliations (e.g., `Aberdeen F.C.`) contain female-specific keywords, so this pattern does not fire to support `female`.

**Rationale:** In many domains, particularly sports, teams are segregated by gender. An affiliation with an explicitly female-named team is a highly reliable signal for inferring the gender of a person.

### Pattern 3.3: Head and Tail are Similar Entities

**Signal:** [Negative] — This pattern identifies when a candidate is a peer of the Head (e.g., another player on the same team) rather than an abstract concept like gender.

**Confidence:** [Medium] — It is very effective at filtering out "similar person" hard negatives, but it does not apply to hard negatives of other types (like locations or organizations).

**Verification Type:** [Deterministic] — It checks for a non-empty intersection of neighbor sets between the Head and the candidate Tail.

**Verification Query:** "Do the Head and the Tail share one or more common neighbors?"

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** The set of neighbors for the Head and the set of neighbors for the Tail have at least one entity in common.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Aylin Yaren` for head `Aferdita Kameraj`): `Aferdita Kameraj` is affiliated with `BV Cloppenburg (women)`. `Aylin Yaren` is also affiliated with `BV Cloppenburg (women)`. They share a neighbor. — Correct answer contrast: The correct answer `female` has no neighbors in common with `Aferdita Kameraj`.

**Rationale:** If a candidate entity shares neighbors with the Head (a person), it is highly likely to be another entity of the same type (another person), and not a gender concept. This is a strong disqualifying signal for a common class of hard negatives.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Gender Implied by First Name

**Signal:** [Positive] — This pattern uses common knowledge about given names to infer gender when more direct signals are unavailable.

**Confidence:** [Medium] — While many names have strong gender associations, some are ambiguous, unisex, or unfamiliar across cultures. It serves as a useful heuristic rather than a definitive rule.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on common naming conventions, is the Head's first name strongly associated with the gender of the Tail candidate?"

**Where to Apply:** The first word of the Head entity's name.

**Accept if:** The Head's first name is culturally associated with the gender represented by the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Principle: "In many cultures, first names are strongly indicative of gender." — Correct answer type: For the query `(Kay Tse, hasGender, female)`, the name "Kay" is predominantly a female name, which supports the `female` candidate. — Hard Negative contrast: For the query `(Dan Thomson, hasGender, female)`, the name "Dan" is a common male name, which would disfavor the `female` candidate.

**Rationale:** A person's first name is often a strong, if not perfect, indicator of their gender. This pattern provides a valuable signal when structural or descriptive data is sparse or absent, allowing for a reasonable inference based on widely held social conventions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first to filter candidates to the correct entity type (`male`/`female`). |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a primary structural filter to confirm the candidate is a gender concept. |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply to decide between `male` and `female` when the Head has gendered affiliations. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to decide between `male` and `female` based on the Head's name. |
| 5    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Use to disqualify "similar person" candidates that were not filtered by 2.1/3.1. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (2.1)** and **Rank 2 (3.1)** are ranked first because they are high-confidence, deterministic filters that establish the fundamental type constraint on the tail entity. Any candidate failing these is invalid.
- **Rank 3 (3.2)** is ranked next as it is a high-precision positive signal that helps select the correct gender (`female`) from the two valid options based on strong structural evidence.
- **Rank 4 (4.1)** is the primary fallback for deciding between `male` and `female`. It is ranked below the structural signal (3.2) because name-based heuristics are generally less reliable than explicit affiliations.
- **Rank 5 (3.3)** is ranked last. While it is a useful negative filter for a specific class of hard negatives (similar people), its primary function of eliminating non-gender entities is largely accomplished by the top-ranked patterns (2.1 and 3.1). It serves as a final check to clean up any remaining invalid candidates.