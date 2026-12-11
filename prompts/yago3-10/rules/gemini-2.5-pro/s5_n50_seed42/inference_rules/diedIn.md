# Relation Analysis: `diedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) ceased to be alive in the Tail entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Entity Type Constraint

**Signal:** [Positive] — This is a fundamental requirement for the relation to be valid.

**Confidence:** [High] — The `diedIn` relation semantically requires a person as the Head and a location as the Tail.

**Verification Type:** [Semantic] — This requires interpreting the entity's nature from its description and connections, not just a keyword match.

**Verification Query:** Is the Head entity a person and is the Tail entity a geographical location?

**Where to Look:** Entity descriptions and the types of relations associated with each entity. Person-like relations include `wasBornIn`, `hasGender`, `actedIn`. Location-like relations include `isLocatedIn`, `hasCapital_inv`.

**Accept if:** The Head's description or relations suggest it is a person, and the Tail's description or relations suggest it is a geographical location (e.g., city, country).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Washington, D.C.` for `Arthur Woods`): Head `Arthur Woods` has relations `wasBornIn` and `hasGender`, indicating a person. Tail `Washington, D.C.` is described as "the capital city of the United States", indicating a location.
- Hard Negative contrast: While no non-location hard negatives are provided, if a candidate were a person (e.g., `Alexander Hamilton`), it would fail this check as a person cannot die "in" another person in this context.

**Rationale:** This pattern enforces the basic semantic and ontological constraints of the `diedIn` relation. It serves as a fundamental filter to eliminate invalid candidate types.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Workplace or Affiliation Location

**Signal:** [Positive] — This indicates the Head had a significant, established presence in the Tail location.

**Confidence:** [Medium] — This is a strong indicator of presence, but a person may have worked in many locations throughout their life, so it can fire on hard negatives as well.

**Verification Type:** [Deterministic] — This pattern is based on a specific, observable 2-hop path in the graph.

**Verification Query:** Does the Head have an edge (e.g., `worksAt`, `playsFor`, `isAffiliatedTo`) to an organization entity, which in turn is located in the Tail entity?

**Where to Check:** 2-hop paths from the Head, looking for a join through an intermediate organization entity.

**Accept if:** A path exists such as `Head -> [worksAt|playsFor|isAffiliatedTo] -> Organization` and `Tail <- [isLocatedIn_inv] <- Organization`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich` for `Wolfgang Pauli`): `Wolfgang Pauli` has the edge `- worksAt -> \`ETH Zurich\``. The entity `Zürich` has the edge `- isLocatedIn_inv -> \`ETH Zurich\``.
- Hard Negative contrast: For the query on `Cochin Haneefa`, the correct answer `Chennai` has no such structural path. This pattern is not universally applicable but provides a strong signal when present. For the `Wolfgang Pauli` query, hard negatives like `Hamburg` also fire this pattern (`- worksAt -> \`University of Hamburg\``), which is why confidence is Medium, not High.

**Rationale:** People often spend significant time, including their final years, in the cities where their primary professional institutions are located. This pattern captures this strong life-location link.

### Pattern 3.2: Birthplace as a Negative Predictor

**Signal:** [Negative] — This pattern identifies a common false positive, where a strong life connection is incorrectly assumed to be the place of death.

**Confidence:** [High] — This pattern correctly identifies a hard negative in four of the five provided sample cases, indicating it's a reliable heuristic for this dataset.

**Verification Type:** [Deterministic] — The existence of a `wasBornIn` edge is a binary, observable fact.

**Verification Query:** Does the Head have a `wasBornIn` edge pointing to the Tail?

**Where to Check:** The direct 1-hop neighbors of the Head entity.

**Accept if:** The triple `(Head, wasBornIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Berkane` for `Zakaria Zerouali`): The entity `Zakaria Zerouali` has the edge `- wasBornIn -> \`Berkane\``.
- Correct answer contrast: The correct answer for this query, `Casablanca`, is not the target of a `wasBornIn` edge from `Zakaria Zerouali`. This contrast holds for all samples where this pattern fires.

**Rationale:** A person's birthplace is a very strong, permanent connection, which baseline models often latch onto. However, people frequently move away from their birthplace. The data shows that for `diedIn`, the birthplace is a much more common hard negative than a correct answer, making it a powerful signal for exclusion.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Professional Hub Association

**Signal:** [Positive] — This pattern uses real-world knowledge to connect a person's life work to a specific location.

**Confidence:** [Medium] — This is a powerful fallback when structural signals are sparse, but it can be ambiguous as a person's profession may have multiple hubs.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's profession or primary field of activity mentioned in its description, is the Tail a widely recognized major center for that field?

**Where to Apply:** The Head's description to identify a profession (e.g., "actress", "physicist") and general knowledge about world cities.

**Accept if:** The Head is described as being in a profession, and the Tail is a city known as a global or national hub for that profession.

**Concrete Example:**
- For `[Positive]`: Principle: "Individuals in specialized professions often cluster in the key geographical centers for those fields."
- Correct answer type: `Mildred Harris` is described as an "American actress who appeared in over 70 films during the silent film era". `Los Angeles` is the undisputed center of the American film industry.
- Hard Negative contrast: `Cheyenne, Wyoming`, her birthplace, is not a hub for the film industry. This general knowledge provides a strong signal for `Los Angeles` over other candidates when direct structural links are missing.

**Rationale:** This pattern captures strong real-world correlations that are often not fully encoded in the graph's structure. It is essential for resolving queries like (`Mildred Harris`, `diedIn`, ?) where direct graph connections between the head and the correct tail are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; a strong signal to disqualify a candidate.                   |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | As a fundamental filter; candidates failing this are invalid.              |
| 3    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | When looking for concrete structural evidence linking a person to a place. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when direct structural evidence (3.1) is absent or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 (Birthplace is Negative)** is ranked first because it is a highly precise, deterministic rule for pruning common false positives. Its high confidence and negative signal make it the most effective tool for improving precision.
- **Pattern 2.1 (Entity Type Constraint)** is ranked second. It is a fundamental, high-confidence check that ensures candidates are of the correct ontological type. It's a necessary sanity check before evaluating more complex signals.
- **Pattern 3.1 (Shared Workplace)** is ranked third. It relies on concrete, observable graph structure, which is generally more reliable than semantic interpretation. It is ranked below the negative birthplace pattern because it can fire on hard negatives, making it less precise for final discrimination, though it's a strong positive signal.
- **Pattern 4.1 (Professional Hub)** is ranked last. It is a semantic, general-knowledge pattern that acts as a crucial fallback when the graph is sparse, but it is inherently less precise and more subjective than structural patterns. It should be used when other signals are inconclusive.