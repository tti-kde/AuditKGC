# Relation Analysis: `worksAt_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) works at the Head entity (an organization, such as a university, company, or research institute).

---

## 2. Textual Patterns

N/A

**Rationale for Omission:** The primary textual signal is the type of entity (person vs. organization), which can be inferred from descriptions. For example, correct Tail entities are described as "mathematician," "chemist," or "computer scientist," while Head entities are described as "university," "company," or "academic institution." However, the provided Hard Negative candidates are also all people with similar professional descriptions. Therefore, basic entity typing is not discriminative enough to distinguish correct answers from hard negatives in this sample set, and no other reliable textual patterns (e.g., name-based conventions) were observed.

---

## 3. Structural Patterns

### Pattern 3.1: Indirect Academic Connection

**Signal:** [Negative] — This pattern identifies a candidate who is linked to the Head organization via an academic advisory role to a third party, which is a common "near miss" relationship that does not imply direct employment.

**Confidence:** [High] — When this specific 2-hop path exists, it strongly suggests an academic-advisory relationship rather than an employment one, making it a reliable disqualifier.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific sequence of edges in the graph.

**Verification Query:** Does the Tail have a `hasAcademicAdvisor_inv` edge to an entity `X` that is also a neighbor of the Head via any relation?

**Where to Check:** The neighbor lists of both the Head and the Tail candidate.

**Accept if:** There exists a common neighbor entity `X` between the Head and the Tail, where the path from the Tail to `X` is `hasAcademicAdvisor_inv`.

**Concrete Example:**
- Hard Negative (`William Henry Perkin, Jr.` for query `(University of Fribourg, worksAt_inv, ?)`):
  - `University of Fribourg` dictionary: `- graduatedFrom_inv -> Chaim Weizmann`
  - `William Henry Perkin, Jr.` dictionary: `- hasAcademicAdvisor_inv -> Chaim Weizmann`
  The shared neighbor `Chaim Weizmann` connects the candidate to the university, but as an advisor to an alumnus, not as an employee.
- Correct answer contrast: The correct answer `Johannes van der Corput` has no such indirect academic connection to `University of Fribourg`.

**Rationale:** This pattern is reliable because it pinpoints a frequent source of ambiguity in academic knowledge graphs: distinguishing between direct employment and indirect academic lineage. A person who advised an alumnus of a university is related to that university, but is not an employee.

### Pattern 3.2: Is a Politician, Not an Academic

**Signal:** [Negative] — This pattern identifies candidates whose primary role is political, making them unlikely to be academic employees of a university, even if they are alumni.

**Confidence:** [High] — For academic institutions, a primary political affiliation is a very strong indicator that the person's main role is not academic employment, making this a precise negative signal.

**Verification Type:** [Deterministic] — The pattern checks for the presence of specific, explicit relation types (`isPoliticianOf`, `isAffiliatedTo`).

**Verification Query:** Does the Tail have an outgoing `isPoliticianOf` or `isAffiliatedTo` edge?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains an `isPoliticianOf` edge or an `isAffiliatedTo` edge pointing to a political party.

**Concrete Example:**
- Hard Negative (`Joseph Wirth` for query `(University of Fribourg, worksAt_inv, ?)`): The entity dictionary for `Joseph Wirth` shows `- isPoliticianOf -> Germany` and `- isAffiliatedTo -> Centre Party (Germany)`.
- Correct answer contrast: The correct answer for that query, `Johannes van der Corput`, is a mathematician and has multiple `worksAt` edges to other universities, but no political affiliations are listed in his graph properties.

**Rationale:** This pattern effectively distinguishes "famous alumni" who went into politics from academic staff. While a person can be both, the presence of explicit political relations in the graph often signifies that politics is their primary identifier, making an academic employment relation less likely.

### Pattern 3.3: Lacks Other Professional Affiliations

**Signal:** [Negative] — This pattern identifies candidates who, despite a potential link to the Head (e.g., location or graduation), have no recorded `worksAt` history, suggesting their fame or connection stems from something other than a professional career that would involve such roles.

**Confidence:** [Medium] — This pattern's reliability depends on the completeness of the knowledge graph. However, in a graph where most professionals have at least one `worksAt` edge, its absence is a significant negative indicator.

**Verification Type:** [Deterministic] — The pattern checks for the absence of any `worksAt` edges for the candidate entity.

**Verification Query:** Does the Tail have zero outgoing `worksAt` edges in its neighbor list?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's entity dictionary entry contains no lines starting with `worksAt ->`.

**Concrete Example:**
- Hard Negative (`Mike Lazaridis` for query `(University of Waterloo, worksAt_inv, ?)`): The entity dictionary for `Mike Lazaridis` shows he graduated from Waterloo and lives in the area, but lists no `worksAt` edges. He is famous as an entrepreneur/founder, not an academic employee.
- Correct answer contrast: All correct answers for the `University of Waterloo` query (`Bertram Fraser-Reid`, `Lee Smolin`, `Crispin Nash-Williams`, `Robert Mundell`) have `worksAt` edges to other institutions, indicating they are career academics/researchers.

**Rationale:** The `worksAt` relation is characteristic of professionals and academics who often have careers spanning multiple institutions. A candidate lacking any such history is likely known for a different reason (e.g., an entrepreneur, artist, or politician), making them a poor fit for this relation.

### Pattern 3.4: Has Multiple Other `worksAt` Affiliations

**Signal:** [Positive] — The candidate having a history of working at several other similar organizations is strong evidence that they are the correct type of entity (a career academic/professional) for this relation.

**Confidence:** [Medium] — While not a guarantee (some hard negatives also have this feature), this signal is far more prevalent in correct answers and its presence significantly increases the likelihood of a candidate being correct.

**Verification Type:** [Semantic] — The condition "multiple" requires a threshold (e.g., > 1), which is a semantic choice.

**Verification Query:** Does the Tail have more than one outgoing `worksAt` edge to other entities?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The count of `worksAt` edges on the Tail entity is greater than 1.

**Concrete Example:**
- Correct answer (`Léon Brillouin` for query `(IBM, worksAt_inv, ?)`): The entity dictionary for `Léon Brillouin` lists seven `worksAt` edges (e.g., `- worksAt -> Brown University`, `- worksAt -> Columbia University`).
- Hard Negative contrast: `Ken Thompson`, a hard negative for the same query, has only one `worksAt` edge. `Mike Lazaridis`, a hard negative for the Waterloo query, has zero. This pattern helps identify prolific professionals who are plausible employees.

**Rationale:** This pattern identifies candidates who are established professionals or academics with a documented career path. Such individuals are the most probable candidates for a `worksAt` relationship. This pattern provides a strong positive signal that counterbalances ambiguous negative signals (like having also graduated from the same institution).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Field-Institution Congruence

**Signal:** [Positive] — A candidate is more likely to be correct if their professional expertise aligns with the Head organization's primary function or industry.

**Confidence:** [Medium] — This is a strong common-sense heuristic, but interdisciplinary roles and non-obvious connections are possible. It is most useful when structural signals are weak or ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires interpreting the alignment between a person's field and an organization's purpose.

**Verification Query:** Is the Tail's professional field, as described in their definition, congruent with the known purpose or industry of the Head organization?

**Where to Apply:** The entity descriptions for both the Head and the Tail.

**Accept if:** The person's field (e.g., "computer scientist," "oncologist," "economist") is a field of study or industry typically associated with the Head organization (e.g., "technology company," "healthcare university," "economics department").

**Concrete Example:**
- Principle: "People are hired for jobs relevant to their expertise."
- Correct answer type: For the query `(Thomas Jefferson University, worksAt_inv, ?)`, the Head is a university with a "strong emphasis on healthcare education and research." The correct answer, `Richard Pestell`, is described as a "renowned oncologist, researcher, and academic leader," which is a perfect fit.
- Hard Negative contrast: A hard negative for the same query, `Ian Plimer`, is a "geologist." While a university might employ a geologist, it is a much weaker and less specific fit for a healthcare-focused university than an oncologist.

**Rationale:** This pattern captures the fundamental real-world constraint that employment is based on relevance. When structural graph data is sparse or ambiguous, this semantic check on the compatibility between the person's profession and the organization's mission provides a crucial signal for discriminating between plausible and implausible candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates who are primarily identified as politicians.      |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates linked via indirect academic advisory paths.      |
| 3    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | To disqualify candidates who lack any professional `worksAt` history.      |
| 4    | 3.4        | [Positive] | [Medium]   | [Semantic]        | To positively score candidates who are established career professionals.    |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback/tie-breaker when structural signals are ambiguous or absent. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.2, 3.1, 3.3) are applied first to prune the most common types of hard negatives. If a candidate is not eliminated, the positive structural pattern (3.4) is used to assess if they fit the profile of a career professional. Finally, the general knowledge pattern (4.1) serves as a semantic tie-breaker, especially useful when structural data is sparse.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** `Is a Politician` is ranked first due to its high precision. It identifies a specific class of "famous alumni" that are almost never academic employees, making it a very reliable filter.
- **Rank 2 (Pattern 3.1):** `Indirect Academic Connection` is also a high-precision negative pattern that identifies a specific, non-employment relationship structure common in academic graphs.
- **Rank 3 (Pattern 3.3):** `Lacks Other Professional Affiliations` is a slightly less confident negative pattern because it relies on the KG's completeness, but it is extremely effective at filtering candidates like entrepreneurs or artists who are linked by geography or alumni status but not employment.
- **Rank 4 (Pattern 3.4):** `Has Multiple Other worksAt Affiliations` is the most reliable positive structural signal. It's ranked below the negative patterns because its absence is a more definitive signal (per Pattern 3.3) than its presence. However, it's the best way to confirm a candidate is the *right type* of person for this relation.
- **Rank 5 (Pattern 4.1):** `Field-Institution Congruence` is ranked last as it is a semantic fallback. It is less precise than structural patterns but essential for resolving ambiguity and handling cases with sparse structural evidence.