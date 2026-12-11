# Relation Analysis: `worksAt`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically an academic or researcher) is employed by or professionally affiliated with the Tail entity (an organization, typically a university or research institute).

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Head Graduated From Candidate Institution

**Signal:** [Negative] — This pattern is a common source of plausible but incorrect candidates (false positives), as academics often pursue careers at institutions different from their alma mater.

**Confidence:** [Medium] — While not a universal rule (e.g., Sample 3), this pattern correctly identified a hard negative in 3 out of the 4 samples where it occurred, making it a useful negative signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and the Candidate Tail.

**Verification Query:** "Does an edge `(Head, graduatedFrom, Candidate_Tail)` exist in the graph?"

**Where to Check:** The Head entity's outgoing `graduatedFrom` edges.

**Accept if:** The Head has a `graduatedFrom` edge pointing to the Candidate Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Brown University` for head `Wen-Hsiung Li`): In Sample 1, the Head `Wen-Hsiung Li` has an edge `- graduatedFrom -> \`Brown University\``, but `Brown University` is a hard negative, not a correct answer.
- Correct answer contrast: For the same query, the correct answer `University of Chicago` does not have a `graduatedFrom` edge from `Wen-Hsiung Li`.

**Rationale:** This pattern captures a common near-miss scenario. An individual's alma mater is strongly related to them but is often not their place of employment later in their career. Flagging this as a negative signal helps to correct for this common model bias.

### Pattern 3.2: Shared Country Location

**Signal:** [Positive] — People typically work in a country where they hold citizenship or have established residency.

**Confidence:** [High] — This is a strong real-world constraint that serves as an excellent filter for plausible candidates.

**Verification Type:** [Semantic] — This may require traversing `isLocatedIn` chains (e.g., from a city to a country) or checking multiple residency-related edges (`isCitizenOf`, `wasBornIn`, `diedIn`).

**Verification Query:** "Is the Candidate Tail located in a country that the Head is a citizen of, was born in, or died in?"

**Where to Check:** The Head's `isCitizenOf`, `wasBornIn`, and `diedIn` neighbors, and the Candidate Tail's `isLocatedIn` neighbors.

**Accept if:** The Candidate Tail has an `isLocatedIn` edge to a country that is also a neighbor of the Head via `isCitizenOf`, or is the country associated with the Head's `wasBornIn` or `diedIn` location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of Chicago` for head `Wen-Hsiung Li`): `Wen-Hsiung Li`: `- isCitizenOf -> \`United States\`` — `University of Chicago`: `- isLocatedIn -> \`United States\``.
- Hard Negative contrast: While this pattern also fires for many hard negatives in the samples (as they are geographically plausible), it would effectively rule out candidates from entirely different countries, making it a crucial baseline filter. For instance, it would disfavor a German university for `Wen-Hsiung Li`.

**Rationale:** This pattern enforces a strong geographical constraint. The absence of a shared country between a person and an institution makes a `worksAt` relationship highly improbable.

### Pattern 3.3: Fellow Alumni Work at Candidate Institution

**Signal:** [Positive] — The presence of fellow alumni at a candidate institution suggests a shared academic network, increasing the likelihood of employment.

**Confidence:** [Medium] — This path identifies strong candidates by leveraging network effects, but it is not perfectly precise, as top universities often have alumni working at many other top institutions (some of which are hard negatives).

**Verification Type:** [Deterministic] — This pattern is based on a specific 3-hop path in the graph.

**Verification Query:** "Does the Head share a `graduatedFrom` institution with any person who has a `worksAt` relationship with the Candidate Tail?"

**Where to Check:** This is a path query: `(Head)-[graduatedFrom]->(Institution)<-[graduatedFrom_inv]-(Person)<-[worksAt_inv]-(Candidate_Tail)`.

**Accept if:** There exists an institution `I` and a person `P` such that `(Head, graduatedFrom, I)`, `(P, graduatedFrom, I)`, and `(P, worksAt, Candidate_Tail)` are all true.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Columbia University` for head `Hyman Bass`): `Hyman Bass`: `- graduatedFrom -> \`University of Chicago\``. `Columbia University`: `- worksAt_inv -> \`Christian K. Wedemeyer\``. The `University of Chicago` entity has the edge `- graduatedFrom_inv -> \`Christian K. Wedemeyer\``. The shared link is `University of Chicago`.
- Hard Negative contrast: For the query `(Hyman Bass, worksAt, ?)`, the hard negative `Harvard University` also has this path via `Saunders Mac Lane`, who graduated from `University of Chicago` and worked at `Harvard`. This shows the pattern is not perfectly discriminative but is good for identifying plausible candidates.

**Rationale:** This pattern models the "school ties" phenomenon, where individuals from the same academic program often find their way into similar professional circles. It's a powerful signal for identifying plausible career moves.

### Pattern 3.4: Academic Advisor Works at Candidate Institution

**Signal:** [Negative] — The sample data shows that an advisor's institution is a source of hard negatives, suggesting that advisees often establish their careers at different institutions.

**Confidence:** [Low] — This pattern is based on a single, clear example in the sample data. While the evidence is limited, the pattern itself is specific and captures a very plausible near-miss scenario.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path.

**Verification Query:** "Does the Head's academic advisor (connected via `hasAcademicAdvisor`) have a `worksAt` relationship with the Candidate Tail?"

**Where to Check:** The path `(Head)-[hasAcademicAdvisor]->(Advisor)<-[worksAt_inv]-(Candidate_Tail)`.

**Accept if:** There exists a person `A` such that `(Head, hasAcademicAdvisor, A)` and `(A, worksAt, Candidate_Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Princeton University` for head `Nathan Jacobson`): `Nathan Jacobson`: `- hasAcademicAdvisor -> \`Joseph Wedderburn\``. `Princeton University`: `- worksAt_inv -> \`Joseph Wedderburn\``.
- Correct answer contrast: For the same query, the correct answer `Johns Hopkins University` does not have a `worksAt_inv` edge to `Joseph Wedderburn`.

**Rationale:** This pattern identifies a strong but misleading academic connection. While it's plausible for a person to follow their advisor, the data suggests this is a common feature of high-ranking incorrect candidates, making it a useful negative signal to correct for this bias.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Field of Study and Institutional Strength Match

**Signal:** [Positive] — Academics and researchers are likely to be employed by institutions that have a strong reputation or significant activity in their specific field of expertise.

**Confidence:** [Medium] — This is a strong indicator for filtering out irrelevant institutions but has lower precision when discriminating between top-tier institutions, which are often strong in multiple fields.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Candidate Tail known for having a strong department or research group in the Head's stated field of expertise?"

**Where to Apply:** The Head's description (to identify their field, e.g., "mathematician," "biochemist") and general knowledge about the Candidate Tail's academic reputation.

**Accept if:** The Head is an expert in field X, and the Candidate Tail is an institution with a known strength or program in field X.

**Concrete Example:**
- For `[Positive]`: Principle: "Academics tend to be employed by institutions with reputable programs in their specific discipline." — Correct answer type: For `Hyman Bass` (a "distinguished mathematician"), a correct answer like `Columbia University` is known to have a world-class mathematics department. — Hard Negative contrast: Hard negatives like `Harvard University` and `University of Chicago` also have elite math departments, which is why this signal helps identify plausible candidates but does not perfectly distinguish the correct one among a set of strong alternatives.

**Rationale:** This pattern captures the essential semantic fit between a person's professional expertise and an institution's academic focus. It serves as a valuable heuristic when more direct structural signals are absent or ambiguous.

### Pattern 4.2: Candidate is a Component, Not the Main Institution

**Signal:** [Negative] — The `worksAt` relation should point to the employing organization as a whole, not a physical building, sub-faculty, or administrative part of it.

**Confidence:** [High] — This is a strong ontological rule. Employment is a formal relationship with an organization, not one of its constituent parts.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge or its name, is the Candidate Tail a component, building, or faculty of a larger university, rather than the university itself?"

**Where to Apply:** The name and description of the Candidate Tail, looking for keywords like "building," "faculty of," "department of," or other indicators of a part-whole relationship.

**Accept if:** The Candidate Tail appears to be a sub-part of a larger institution that could also be a candidate.

**Concrete Example:**
- For `[Negative]`: Principle: "Employment is a relationship with a corporate entity, not its physical assets or administrative sub-units." — Hard Negative type: For the query on `Jean Baptiste Perrin`, candidates like `Sorbonne (building)` and `fr/Faculté des sciences de Paris` are hard negatives because they are parts of the `University of Paris`. — Correct answer contrast: The correct answer `University of Paris` represents the whole institution and the legal employer.

**Rationale:** This pattern prevents incorrect inferences where a model associates a person with a famous building or department they are affiliated with, rather than the parent institution that formally employs them. It provides a highly precise rule for disqualifying certain types of candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.2        | [Negative] | [High]     | [Semantic]        | Always apply first to prune candidates that are parts, not whole institutions. |
| 2    | 3.2        | [Positive] | [High]     | [Semantic]        | As a strong filter; a mismatch in country is a powerful negative signal.   |
| 3    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | When the Head graduated from the candidate; this is a strong negative indicator. |
| 4    | 3.4        | [Negative] | [Low]      | [Deterministic]   | When the Head's advisor works at the candidate; a specific negative pattern.   |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | To find positive evidence via shared academic networks (fellow alumni).      |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general fallback to check for semantic fit between person and institution. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.2** is ranked first because it is a highly precise, ontological rule that immediately disqualifies structurally incorrect candidates (e.g., buildings).
- **Pattern 3.2** is ranked second as it provides a near-certain geographical filter. A country mismatch is a very strong reason to reject a candidate.
- **Pattern 3.1** is ranked third because the data shows that `graduatedFrom` is a frequent and reliable indicator of a hard negative, making it a precise exclusionary signal.
- **Pattern 3.4** is ranked fourth. It is another specific, precise negative signal targeting a plausible but incorrect academic connection, though it is based on less evidence than 3.1.
- **Pattern 3.3** is ranked fifth. It's a strong positive signal for finding good candidates but is less precise than the negative patterns above it, as it can fire on both correct answers and hard negatives.
- **Pattern 4.1** is ranked last. It is the most general and least precise pattern, useful for establishing baseline plausibility but not for discriminating between several strong, semantically similar candidates.