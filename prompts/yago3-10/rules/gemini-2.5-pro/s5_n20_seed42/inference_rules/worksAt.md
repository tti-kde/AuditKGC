# Relation Analysis: `worksAt`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically an academic or researcher) is employed by or holds a professional position at the Tail (an institution, typically a university or research institute).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Institution, Not a Building

**Signal:** [Negative] — This is a negative signal because one works for an organization, not a physical structure, and confusing the two is a common error.

**Confidence:** [High] — The distinction between an institution and a building it occupies is fundamental. If a candidate is explicitly a "building," it is very unlikely to be an employer.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to understand its type.

**Verification Query:** Does the Tail's name or description explicitly identify it as a "building"?

**Where to Look:** The Tail entity's name and description text.

**Accept if:** The Tail's name contains the suffix "(building)" or its description includes the phrase "university building" or similar, indicating it is a structure rather than an organization.

**Concrete Example:**
- Hard Negative (`Sorbonne (building)`): Name is "Sorbonne (building)" and description states it is a "historic university building".
- Correct answer contrast: `University of Paris` is described as a "public research university," an organization, not a building.

**Rationale:** This pattern disqualifies candidates that are physical locations rather than the organizations that employ people. While an institution may be located in a specific building, the `worksAt` relation connects a person to the employing organization itself.

---

## 3. Structural Patterns

### Pattern 3.1: Alma Mater Is Not Workplace

**Signal:** [Negative] — The data suggests that academics often pursue careers at institutions different from where they completed their studies, making their alma mater a plausible but frequently incorrect candidate.

**Confidence:** [Medium] — This pattern holds for most but not all sample cases. It serves as a strong heuristic for pruning likely hard negatives, but it is not a universal rule.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a `graduatedFrom` edge.

**Verification Query:** Does a `graduatedFrom` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's direct outgoing edges.

**Accept if:** The graph contains the triple `(Head, graduatedFrom, Tail)`.

**Concrete Example:**
- Hard Negative (`Brown University` for query `Wen-Hsiung Li`): The sample data notes "Existing relations with Head: [graduatedFrom]". The entity dictionary for `Wen-Hsiung Li` confirms: `- graduatedFrom -> \`Brown University\``.
- Correct answer contrast: For the same query, the correct answer `University of Chicago` has no `graduatedFrom` edge from `Wen-Hsiung Li`.

**Rationale:** In the provided samples, a person's alma mater is more often a hard negative than a correct answer for `worksAt`. This pattern captures this common near-miss scenario, effectively down-ranking candidates that are only linked to the Head through education.

### Pattern 3.2: Advisor's Workplace Is Not Workplace

**Signal:** [Negative] — This pattern captures a specific academic career path dynamic where a person does not work at the same institution as their direct academic advisor.

**Confidence:** [High] — In the sample where this signal is present, it perfectly separates hard negatives from correct answers, suggesting it's a reliable, high-precision exclusion rule.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head's academic advisor work at the Tail institution?

**Where to Check:** A 2-hop path from the Head: `(Head, hasAcademicAdvisor, Person)` and `(Person, worksAt, Tail)`.

**Accept if:** There exists a person `P` such that the edges `(Head, hasAcademicAdvisor, P)` and `(P, worksAt, Tail)` both exist.

**Concrete Example:**
- Hard Negative (`Princeton University` for query `Nathan Jacobson`): The Head has an edge `- hasAcademicAdvisor -> \`Joseph Wedderburn\``. The sample data indicates `Joseph Wedderburn` is a common neighbor for the hard negative `Princeton University`, implying he worked there.
- Correct answer contrast: The correct answers for this query (`Johns Hopkins University`, `Yale University`, etc.) are not listed as workplaces for `Joseph Wedderburn`.

**Rationale:** This pattern identifies a strong negative signal based on academic lineage. The sample data suggests that an individual is unlikely to be employed at the same institution as their Ph.D. advisor, making this a powerful filter.

### Pattern 3.3: Shared Professional Influence Path

**Signal:** [Positive] — The existence of a shared professional contact suggests the Head and the Tail institution belong to the same academic community, increasing the plausibility of an employment relationship.

**Confidence:** [Low] — This signal often fires for both correct answers and hard negatives, as influential figures can be connected to multiple institutions. It is best used as a weak positive indicator rather than a primary discriminator.

**Verification Type:** [Semantic] — This pattern groups `influences` and `influences_inv` as a "professional influence" relationship.

**Verification Query:** Does the Head influence, or was the Head influenced by, a person `P` who works at the Tail institution?

**Where to Check:** A 2-hop path: `(Head, [influences/influences_inv], Person)` and `(Person, worksAt, Tail)`.

**Accept if:** A path `(Head, R, P, worksAt, Tail)` exists, where `P` is a person and `R` is either `influences` or `influences_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Duke University` for `Jane S. Richardson`): The Head has an edge `- influences_inv -> \`Fred Brooks\``. The Tail `Duke University` has an edge `- worksAt_inv -> \`Fred Brooks\``, indicating `Fred Brooks` works there.
- Hard Negative contrast: For the same query, the hard negative `Harvard University` also has a `worksAt_inv` edge to `Fred Brooks`. This demonstrates the pattern's low precision, but its presence is still a better signal than its absence.

**Rationale:** This pattern identifies candidates that are part of the Head's direct academic network. While not perfectly precise, it helps surface relevant institutions within a person's sphere of influence, which is a necessary (though not sufficient) condition for employment.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Institutional Prestige and Specialization

**Signal:** [Positive] — This is a positive signal because prominent researchers typically work at institutions with strong reputations and programs in their specific field.

**Confidence:** [Medium] — This heuristic is generally reliable for establishing a set of plausible employers, but it requires external domain knowledge and may not distinguish between several top-tier institutions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail institution a reputable university or research center with a strong program in the Head's stated field of expertise?

**Where to Apply:** The Head's description (to identify their field, e.g., "biochemist," "mathematician") and the Tail's description and general reputation.

**Accept if:** The Tail is an institution (e.g., a major research university) known for excellence in the Head's discipline.

**Concrete Example:**
- For `[Positive]`: Principle: "World-class researchers are typically affiliated with world-class research institutions." — Correct answer type: For `Jane S. Richardson`, a "biochemist and professor," the correct answer `Duke University` is known for its "top-ranked medical center," implying strong life sciences and biochemistry programs. — Hard Negative contrast: A hypothetical candidate like a small, teaching-focused college without a significant research program in biochemistry would be a very poor fit, even if it were geographically close.

**Rationale:** This pattern uses real-world knowledge about academia to assess the fit between a person's professional profile and a potential employer. It is especially useful when structural graph signals are sparse or absent, as it provides a strong baseline for plausibility.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out semantically incorrect candidates (e.g., buildings). |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter to exclude advisor's workplaces.          |
| 3    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply to down-rank or filter candidates that are the Head's alma mater.     |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to assess the baseline plausibility of a candidate based on academic fit. |
| 5    | 3.3        | [Positive] | [Low]      | [Semantic]        | Use as a final, weak signal to rank plausible candidates that remain.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence, semantic type-check that can immediately disqualify fundamentally incorrect candidates.
- **Pattern 3.2** is ranked second due to its high precision as an exclusion rule observed in the data. It targets a very specific and reliable negative signal.
- **Pattern 3.1** is ranked third. It is another strong negative filter, but ranked below 3.2 because the data includes a counterexample, making it slightly less reliable.
- **Pattern 4.1** is ranked fourth. It acts as a broad, positive filter to establish a set of plausible candidates based on real-world logic. It is placed after the high-precision negative filters, which can prune candidates within this plausible set.
- **Pattern 3.3** is ranked last because it has the lowest precision. While it indicates a connection, it frequently fires for hard negatives. It is best used as a tie-breaker among candidates that have passed all higher-priority checks.