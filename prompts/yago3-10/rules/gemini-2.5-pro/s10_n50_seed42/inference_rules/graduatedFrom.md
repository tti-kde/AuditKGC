# Relation Analysis: `graduatedFrom`

## 1. Basic Properties

**Core Meaning:** The Head (a person) has been awarded a degree or has formally completed a course of study at the Tail (an educational institution).

---

## 2. Textual Patterns

### Pattern 2.1: Invalid Tail Entity Type

**Signal:** [Negative] — This pattern identifies candidates that are fundamentally the wrong type of entity to be an answer for `graduatedFrom`.

**Confidence:** [High] — If a candidate is a company, a city, or a geographical district, it cannot be an institution one graduates from. This is a definitive exclusion criterion.

**Verification Type:** [Semantic] — Requires interpreting the entity's description to determine its fundamental type (e.g., company, location, person).

**Verification Query:** Does the Tail's name or description explicitly identify it as a non-educational entity type, such as a company, city, or administrative region?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's description contains keywords like "company", "city", "town", "district", or is otherwise clearly identifiable as a non-academic entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Google`): "Google is a multinational technology company specializing in internet-related services and products..." — Correct answer contrast: `Rochester Institute of Technology` is described as a "private research university", which is a valid entity type.

**Rationale:** The `graduatedFrom` relation has a strong domain constraint on the Tail entity: it must be an educational institution. This pattern uses high-confidence keywords to disqualify candidates that violate this constraint.

### Pattern 2.2: Valid Tail Entity Type

**Signal:** [Positive] — This pattern confirms that the candidate is the correct type of entity to be an answer for `graduatedFrom`.

**Confidence:** [Medium] — While being an educational institution is a necessary condition, many hard negatives are also educational institutions, so this signal alone is not sufficient to confirm a candidate.

**Verification Type:** [Semantic] — Requires interpreting the entity's name or description to identify it as an educational body.

**Verification Query:** Does the Tail's name or description identify it as an educational institution (e.g., university, college, school, institute)?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like "University", "College", "School", "Institute", "Academy", or its description explicitly states it is an educational institution.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Baylor University`): "Baylor University is a private Christian university..." — Hard Negative contrast: `Google` (from Sample 9) is a "multinational technology company", not a university. This pattern would not fire for it.

**Rationale:** This pattern enforces the basic type constraint for the `graduatedFrom` relation. It serves as a foundational check that a candidate is plausible, even if it doesn't distinguish between multiple plausible options.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Academic Lineage

**Signal:** [Positive] — This pattern identifies a strong, specific academic link between the Head and the Tail institution.

**Confidence:** [High] — An advisor/student relationship is a core part of academia and is tightly bound to institutional affiliation. Finding this link is very strong evidence.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable 2-hop path in the graph.

**Verification Query:** Does the Head share a neighbor `P` with the Tail, where `P` is a person connected to the Head via an academic relationship (e.g., `hasAcademicAdvisor`, `hasAcademicAdvisor_inv`) and to the Tail as an alumnus or faculty (`graduatedFrom_inv`, `worksAt_inv`)?

**Where to Check:** The 1-hop neighbors of the Head and the Tail entities.

**Accept if:** There exists an entity `P` such that `(Head, R1, P)` and `(Tail, R2, P)`, where `R1` is `hasAcademicAdvisor` or `hasAcademicAdvisor_inv`, and `R2` is `graduatedFrom_inv` or `worksAt_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Moscow State University` for `Sergey Ivanovich Vavilov`): `Sergey Ivanovich Vavilov`: `- hasAcademicAdvisor_inv -> \`Ilya Frank\`` and `Moscow State University`: `- graduatedFrom_inv -> \`Ilya Frank\``. — Hard Negative contrast: The hard negative `Saint Petersburg State University` does not list `Ilya Frank` as a neighbor in the provided data.

**Rationale:** Academic careers are often built on advisor-student relationships that are tied to specific universities. If a person's student or advisor is affiliated with a candidate university, it creates a highly probable link for graduation or work.

### Pattern 3.2: Shared Professional Associate

**Signal:** [Positive] — This pattern suggests that the Head and Tail are part of the same professional or academic ecosystem.

**Confidence:** [Medium] — This signal is good at identifying a set of plausible institutions for a person in a given field, but it often fires for multiple candidates, including hard negatives, reducing its precision for pinpointing the single correct answer.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable 2-hop path in the graph.

**Verification Query:** Does the Head share a personal connection `P` with the Tail, where `P` is connected to the Head via a professional relationship (e.g., `influences`, `influences_inv`) and is also an alumnus of the Tail (`graduatedFrom_inv`)?

**Where to Check:** The 1-hop neighbors of the Head and the Tail entities.

**Accept if:** There exists an entity `P` such that `(Head, R, P)` and `(Tail, graduatedFrom_inv, P)`, where `R` is a person-to-person professional relationship like `influences` or `influences_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of California, Berkeley` for `Thomas J. Sargent`): `Thomas J. Sargent`: `- influences -> \`William A. Barnett\`` and `University of California, Berkeley`: `- graduatedFrom_inv -> \`William A. Barnett\``. — Hard Negative contrast: `Carnegie Mellon University` also shares `William A. Barnett` and `John Muth` with `Thomas J. Sargent`, demonstrating that this pattern identifies a plausible set but is not perfectly discriminative.

**Rationale:** People within a specific professional field (e.g., economics) often attend a common set of top-tier universities. This pattern captures this affinity by finding a shared professional contact who is an alumnus of the candidate university, indicating the university is relevant to the Head's field.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Field of Study Alignment

**Signal:** [Positive] — A person's profession should logically align with the type or specialty of the institution they graduated from.

**Confidence:** [High] — When a candidate is a specialized institution (e.g., a film school, technical university, or law school), and the Head's profession directly matches that specialty, the connection is extremely likely.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail institution's name or description indicate a specialty (e.g., "Film School", "Technical University", "Law School") that aligns with the Head's known profession or field?

**Where to Apply:** The Head's description (for profession) and the Tail's name and description (for institutional specialty).

**Accept if:** The Head's profession (e.g., film director, engineer, politician) matches a specialization suggested by the Tail's name or type (e.g., "National Film School", "Technical University", "Law School").

**Concrete Example:**
- For `[Positive]`: Principle: "Professionals often graduate from schools that specialize in their field." — Correct answer type: For `Roman Polanski`, a "film director", the candidate `National Film School in Łódź` is a perfect fit. For `Necmettin Erbakan`, an "engineer", `Istanbul Technical University` is a highly logical choice. — Hard Negative contrast: For `Roman Polanski`, a generic candidate like `University of Paris` is plausible but lacks the specific alignment, making it a less likely choice compared to the specialized film school.

**Rationale:** This pattern leverages domain knowledge about professional training pathways. While many people attend general-purpose universities, the existence of a specialized institution that perfectly matches a person's specific career provides a very strong, targeted signal that structural analysis might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to quickly eliminate fundamentally invalid candidates.    |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When academic lineage relations (`hasAcademicAdvisor`) exist for the Head.   |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | When the Head has a specialized profession and a candidate is a specialized school. |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As a general structural check for professional affinity between Head and Tail. |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | As a basic check to confirm a candidate is a plausible type.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-precision negative filter. Eliminating candidates that are definitively the wrong type (cities, companies) is the most efficient first step.
- **Pattern 3.1** is ranked second. Although rare, the presence of a direct academic lineage (advisor/student) is an extremely strong positive signal, making it one of the most reliable predictors when available.
- **Pattern 4.1** is ranked third. It is also a high-precision signal that applies in specific scenarios (specialized professions). Its reliability in those cases is very high, making it more decisive than more general patterns.
- **Pattern 3.2** is ranked fourth. It is a more general and common structural pattern than 3.1. It is effective at identifying a group of plausible candidates but is less precise than the higher-ranked patterns at selecting the single correct answer from that group.
- **Pattern 2.2** is ranked last. It is a necessary but often insufficient condition. Since most hard negatives are also educational institutions, this pattern has the lowest discriminative power among the group, serving as a basic sanity check rather than a strong signal.