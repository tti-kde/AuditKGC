# Relation Analysis: `worksAt_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) is employed by or professionally affiliated with the Head entity (an institution or organization).

---

## 2. Textual Patterns

### Pattern 2.1: Person Candidate

**Signal:** [Positive] — This is a fundamental type constraint; the `worksAt` relation connects a person to their workplace, so the inverse requires the Tail to be a person.

**Confidence:** [High] — This is a definitional requirement of the relation. If the Tail is not a person, the relation cannot hold.

**Verification Type:** [Semantic] — Personhood is inferred from descriptive text or the presence of person-specific relations like `hasGender`, not a literal string match.

**Verification Query:** Does the Tail entity's description or its graph neighbors indicate that it is a person?

**Where to Look:** The Tail's `hasGender` relations or its description for professional titles.

**Accept if:** The Tail has a `hasGender` edge, or its description contains a title for a human profession (e.g., "immunologist", "surgeon", "researcher", "professor").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Baruj Benacerraf`): "- hasGender -> `male`" — Hard Negative contrast: "This pattern is a basic type filter; all provided hard negatives are also people and would pass this check. The true contrast is an entity like the Head, `Harvard Medical School`, which is an institution and has no `hasGender` relation."

**Rationale:** The `worksAt` relation's domain is a person and its range is an organization. Therefore, for the inverse relation `worksAt_inv`, the Head must be an organization and the Tail must be a person. This pattern enforces this basic type constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Award Winner

**Signal:** [Positive] — This is evidence for the candidate, as prestigious institutions tend to employ highly decorated individuals who are leaders in their field.

**Confidence:** [High] — The presence of major awards is a strong, objective indicator of the kind of high-caliber individual sought by top-tier institutions like the Head.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of `hasWonPrize` edges in the graph.

**Verification Query:** Does the Tail have at least one outgoing `hasWonPrize` edge?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail entity has one or more relations of the type `hasWonPrize`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mario Capecchi`): "- hasWonPrize -> `Nobel Prize in Physiology or Medicine`" — Hard Negative contrast: The dictionary entry for `Richard Pestell` shows no `hasWonPrize` edges.

**Rationale:** World-class institutions like `Harvard Medical School` are highly likely to employ Nobel laureates and winners of other prestigious awards. While not a requirement, the presence of such an award is a very strong positive signal that distinguishes top-tier candidates.

### Pattern 3.2: Shared Specific Location

**Signal:** [Positive] — This is evidence for the candidate, as people typically live or have a professional presence in the same geographical area as their employer.

**Confidence:** [Medium] — This is a strong heuristic, especially for specific locations like a city. However, people can commute, work remotely, or have affiliations in different locations, and broad locations like "United States" provide a weaker signal.

**Verification Type:** [Semantic] — This pattern requires matching different relation types that all indicate location (e.g., `isLocatedIn`, `livesIn`, `diedIn`).

**Verification Query:** Does the Tail share a location-based neighbor (via `livesIn`, `diedIn`, or `wasBornIn`) with a location neighbor of the Head (via `isLocatedIn`)?

**Where to Check:** The neighbors of the Head linked by `isLocatedIn` and the neighbors of the Tail linked by `livesIn`, `diedIn`, or `wasBornIn`.

**Accept if:** There is a non-empty intersection between the Head's location neighbors and the Tail's location neighbors.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Joseph Murray`): "- diedIn -> `Boston`" — The Head entity `Harvard Medical School` has the neighbor "- isLocatedIn -> `Boston`". Hard Negative contrast: `Tsui Lap-chee` has the neighbor "- livesIn -> `Hong Kong`", which does not overlap with the Head's locations.

**Rationale:** A shared geographical location between a person and an institution is a strong indicator of a potential employment relationship. This signal is stronger for more specific locations (city) than for broader ones (country).

### Pattern 3.3: Alumni Candidate

**Signal:** [Negative] — This is evidence against the candidate because graduating from an institution is a common path that produces many more non-employees than employees, creating a large pool of plausible but incorrect candidates.

**Confidence:** [Medium] — While some alumni do stay on to work at their alma mater, the sample data shows this path is more likely to lead to a hard negative (4 of 5 negatives are alumni) than a correct answer (1 of 9 correct answers is an alumnus). It's a strong confounding signal that warrants suspicion.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a `graduatedFrom` edge between the Tail and the Head.

**Verification Query:** Does the Tail have a `graduatedFrom` edge pointing to the Head?

**Where to Check:** The existing relations between the Tail and the Head, specifically looking for a `(Tail, graduatedFrom, Head)` triple.

**Accept if:** An edge `(Tail, graduateduatedFrom, Head)` exists in the graph. This can be checked by seeing if the Head has a `graduatedFrom_inv` edge to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Charles Grafton Page`): The entity dictionary for `Harvard Medical School` shows the edge "- graduatedFrom_inv -> `Charles Grafton Page`". — Correct answer contrast: The dictionary entry for `Baruj Benacerraf` shows he graduated from `Columbia University` and `VCU Medical Center`, not `Harvard Medical School`.

**Rationale:** The `graduatedFrom` relationship creates a very strong topical connection, making candidates highly plausible. However, most graduates move to other institutions for work. This pattern flags this common confounding case, acting as a useful negative filter unless overridden by stronger positive evidence.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Field Alignment

**Signal:** [Positive] — This is evidence for the candidate, as institutions hire experts whose field of study is relevant to the institution's core mission.

**Confidence:** [Medium] — This is a strong plausibility filter. While interdisciplinary appointments exist, a candidate whose expertise directly aligns with the institution's domain (e.g., a biologist at a medical school) is a much more likely employee than one from a completely unrelated field.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail's described field of expertise semantically aligned with the Head institution's domain?

**Where to Apply:** The entity descriptions of the Head and Tail. Compare the Head's institutional type (e.g., "medical school") with the Tail's professional description (e.g., "immunologist", "physicist").

**Accept if:** The Tail's profession is within the domain of the Head institution. For a medical school, this includes fields like biology, genetics, medicine, psychology, etc., but is less likely to include fields like electrical engineering or theoretical physics.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical schools primarily employ faculty and researchers from the medical and life sciences." — Correct answer type: `Baruj Benacerraf` is described as an "immunologist," a core discipline for a medical school. — Hard Negative contrast: `Charles Grafton Page` is described as an "inventor and electrical engineer." While he has a medical degree, his primary field is less aligned with the typical faculty profile of a modern medical school.

**Rationale:** This pattern uses domain knowledge to assess the semantic fit between a person's expertise and an institution's focus. It provides a crucial layer of reasoning when structural signals are ambiguous or absent, helping to filter out candidates who are structurally plausible but thematically mismatched.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply; this is a highly precise signal for a top-tier candidate.    |
| 2    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | When a `graduatedFrom` link exists; it's a strong confounding signal.        |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | When a candidate shares a specific geographic location (city/state) with the Head. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general plausibility check, especially if structural signals are weak. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | As a fundamental type constraint; all candidates must be people.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Award Winner)** is ranked first because it is the most precise positive signal. Winning a major award is a strong, objective feature that directly correlates with the caliber of faculty at a top institution.
- **Pattern 3.3 (Alumni Candidate)** is ranked second because it addresses the most common and difficult source of hard negatives. Identifying and down-weighting alumni is critical for precision, so this negative filter must be applied with high priority.
- **Pattern 3.2 (Shared Specific Location)** is ranked third. It is a reliable positive signal but less precise than winning an award, and it can fire on both correct and incorrect candidates (e.g., those who graduated and stayed in the city but work elsewhere).
- **Pattern 4.1 (Field Alignment)** is ranked fourth as a semantic fallback. It provides a crucial domain-based plausibility check when structural signals are conflicting or absent.
- **Pattern 2.1 (Person Candidate)** is ranked last because, while being a high-confidence and necessary condition, it provides the least discrimination among the plausible candidates provided in the sample, all of which are people. It functions as a baseline filter.