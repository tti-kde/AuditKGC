# Relation Analysis: `worksAt`

## 1. Basic Properties

**Core Meaning:** The Head (a person) is employed by or professionally affiliated with the Tail (an organization, typically an academic or research institution).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Institution

**Signal:** [Positive] — The `worksAt` relation typically connects a person to an institutional entity, and the names of these entities often contain explicit type identifiers.

**Confidence:** [High] — The presence of keywords like "University," "College," or "Institute" is a very strong indicator that the candidate entity is of the correct type.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name.

**Verification Query:** Does the Tail entity's name contain any of the following keywords: "University", "College", "Institute", "Academia", or "École"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified institutional keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of Chicago`): "University of Chicago" — Hard Negative contrast: A candidate like `Sorbonne (building)` lacks these keywords.

**Rationale:** This pattern effectively filters for candidates that are of the correct ontological type (organization/institution) based on common naming conventions. It is a reliable first-pass filter.

### Pattern 2.2: Tail is a Building

**Signal:** [Negative] — A person works for an organization, not a physical building. A suffix like "(building)" indicates a type mismatch.

**Confidence:** [High] — This is a clear and unambiguous disqualifier based on the entity's name, indicating it is a location or structure rather than an employer.

**Verification Type:** [Deterministic] — This is a simple substring match for a disqualifying suffix.

**Verification Query:** Does the Tail entity's name end with the string "(building)"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "(building)".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Sorbonne (building)`): "Sorbonne (building)" — Correct answer contrast: The correct answer `University of Paris` does not contain this disqualifying suffix.

**Rationale:** This pattern identifies entities that are explicitly marked as physical structures rather than organizations. The `worksAt` relation requires an organizational entity as its tail, so this pattern is a highly precise negative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Negative - Alma Mater

**Signal:** [Negative] — While not impossible, it is less common for a person's workplace to be the same as their alma mater in these samples; this link frequently appears for high-ranking hard negatives.

**Confidence:** [Medium] — This pattern correctly identifies a hard negative in 4 out of 5 sample cases. However, Sample 3 shows an exception (`Jean Baptiste Perrin` at `École Normale Supérieure`), so it is not a universal rule, but a strong heuristic.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge between the Head and the Tail.

**Verification Query:** Does a `graduatedFrom` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's direct neighbors.

**Accept if:** The graph contains the edge `(Head, graduatedFrom, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Brown University`): For the query `(Wen-Hsiung Li, worksAt, ?)`, the entity dictionary shows `Wen-Hsiung Li`: `- graduatedFrom -> \`Brown University\``. — Correct answer contrast: The correct answer `University of Chicago` is not a `graduatedFrom` neighbor of `Wen-Hsiung Li`.

**Rationale:** In academia, it is common to pursue a career at institutions different from where one obtained their degree. The model often suggests the alma mater as a candidate due to strong semantic similarity, making this a frequent and important "near miss" to correct for.

### Pattern 3.2: Negative - Advisor's Workplace

**Signal:** [Negative] — The samples show that a candidate institution where the Head's academic advisor works is a "near miss" hard negative, not a correct answer.

**Confidence:** [High] — This pattern describes a specific, complex structural relationship that was observed for hard negatives in the samples (e.g., Sample 2, Sample 5). It's a precise indicator of a plausible but incorrect connection.

**Verification Type:** [Deterministic] — This checks for a specific 2-hop path between the Head and Tail.

**Verification Query:** Does the Head have a `hasAcademicAdvisor` edge to an entity `X`, who in turn has a `worksAt_inv` edge from the Tail?

**Where to Check:** Neighbors of the Head and the Tail.

**Accept if:** A common neighbor `X` exists such that `(Head, hasAcademicAdvisor, X)` and `(Tail, worksAt_inv, X)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`University of Chicago`): For the query `(Hyman Bass, worksAt, ?)`, the dictionary shows `Hyman Bass`: `- hasAcademicAdvisor -> \`Irving Kaplansky\`` and `University of Chicago`: `- worksAt_inv -> \`Irving Kaplansky\``. — Correct answer contrast: The correct answer `Columbia University` does not have `Irving Kaplansky` as a `worksAt_inv` neighbor.

**Rationale:** This pattern captures a common confounding scenario where a person is linked to an institution via their advisor's career. While a plausible connection, the data shows it's a feature of incorrect candidates, likely because the Head's own career path diverges from their advisor's.

### Pattern 3.3: Co-worker was Influenced by Head

**Signal:** [Positive] — If someone who works at the Tail institution was influenced by the Head, it suggests a professional connection and a shared field of work, making the employment relationship more likely.

**Confidence:** [Medium] — This indicates a relevant professional connection. However, it can sometimes fire for hard negatives as well, making it a good signal but not a definitive one.

**Verification Type:** [Semantic] — The `influences` relation is semantic, and this pattern chains it with a structural one.

**Verification Query:** Does the Head have an `influences` edge to a person `X`, who in turn has a `worksAt_inv` edge from the Tail?

**Where to Check:** Neighbors of the Head and the Tail.

**Accept if:** A common neighbor `X` exists such that `(Head, influences, X)` and `(Tail, worksAt_inv, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`University of Paris`): For the query `(Jean Baptiste Perrin, worksAt, ?)`, the dictionary shows `Jean Baptiste Perrin`: `- influences -> \`Léon Brillouin\`` and `University of Paris`: `- worksAt_inv -> \`Léon Brillouin\``. — Hard Negative contrast: The hard negative `Sorbonne (building)` has no `worksAt_inv` neighbors and thus cannot satisfy this condition.

**Rationale:** This pattern identifies a mentor-mentee or senior-junior colleague relationship within the same institution. This is a strong indicator of a shared professional environment.

### Pattern 3.4: Co-worker Influenced Head

**Signal:** [Positive] — If the Head was influenced by a person `X` who works at the Tail institution, it suggests the Head followed their influencer to that institution or joined a center of excellence in their field.

**Confidence:** [Medium] — This is a strong indicator of a shared professional environment. Its confidence is medium because, as seen in Sample 4, it can fire on a hard negative (`Harvard University`) that is also disqualified by a higher-precision negative rule (`graduatedFrom`).

**Verification Type:** [Semantic] — The `influences` relation is semantic.

**Verification Query:** Does the Head have an `influences_inv` edge to a person `X`, who in turn has a `worksAt_inv` edge from the Tail?

**Where to Check:** Neighbors of the Head and the Tail.

**Accept if:** A common neighbor `X` exists such that `(Head, influences_inv, X)` and `(Tail, worksAt_inv, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Duke University`): For the query `(Jane S. Richardson, worksAt, ?)`, the dictionary shows `Jane S. Richardson`: `- influences_inv -> \`Fred Brooks\`` and `Duke University`: `- worksAt_inv -> \`Fred Brooks\``. — Hard Negative contrast: The hard negative `Princeton University` has no common neighbors with `Jane S. Richardson` and cannot satisfy this condition.

**Rationale:** This pattern suggests the Head is working in the same institution as a key figure in their field who influenced them. This is a strong indicator of a valid professional affiliation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Match

**Signal:** [Positive] — The `worksAt` relation requires the Tail to be an organization capable of employing someone.

**Confidence:** [High] — This is a fundamental ontological constraint. If the candidate is not an organization, the relation cannot hold.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity an organization (like a university, company, or institute) rather than a physical object, a building, a geographical location, or an abstract concept?

**Where to Apply:** The Tail entity's name and description.

**Accept if:** The Tail can be classified as an organization that can have employees.

**Concrete Example:**
- For `[Positive]`: Principle: "People work for organizations, not for buildings." — Correct answer type: `University of Paris` is an organization. — Hard Negative contrast: `Sorbonne (building)` is a physical structure, not an employing entity. An expert knows one can work *at* the University of Paris, which is housed *in* the Sorbonne, but the employer is the university.

**Rationale:** This pattern uses basic world knowledge to enforce the correct entity types for the relation. It is highly reliable for pruning candidates that are semantically or ontologically nonsensical, which might be proposed by a model due to textual or associative proximity (e.g., a building being associated with the university it houses).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify entities explicitly marked as buildings.  |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | Always apply as a fundamental check; disqualify if Tail is not an organization. |
| 3    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply to penalize candidates that are the Head's alma mater.               |
| 4    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply to penalize candidates that are the workplace of the Head's advisor. |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate is an institutional entity by name.         |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Look for shared colleagues the Head has influenced.                        |
| 7    | 3.4        | [Positive] | [Medium]   | [Semantic]        | Look for shared colleagues who have influenced the Head.                   |

**Application order:** Apply patterns top-down. High-precision negative patterns (2.2, 3.1, 3.2) and the fundamental ontological check (4.1) are applied first to prune the most likely incorrect candidates. Positive patterns (2.1, 3.3, 3.4) are then used to find supporting evidence among the remaining candidates.

**Priority rationale:**

- **Pattern 2.2 (Negative - Tail is a Building)** is ranked first because it is a deterministic, high-confidence disqualifier based on an explicit name tag.
- **Pattern 4.1 (Ontological Type Match)** is ranked second. It is a fundamental, high-confidence check on the entity type. It is ranked just below 2.2 because it is semantic, whereas 2.2 is a purely deterministic check on a subset of what 4.1 covers.
- **Pattern 3.1 (Negative - Alma Mater)** is ranked third. It is a highly effective heuristic for eliminating common "near miss" hard negatives. Its medium confidence reflects the one exception, but its high utility in practice warrants a high rank.
- **Pattern 3.2 (Negative - Advisor's Workplace)** is ranked fourth. It is another high-precision negative pattern that identifies a specific type of plausible-but-incorrect candidate.
- **Pattern 2.1 (Tail is an Institution)** is ranked fifth. It's a strong positive signal for establishing the correct candidate type, but it's less precise than the negative rules because many hard negatives are also institutions.
- **Patterns 3.3 and 3.4 (Co-worker Influence Paths)** are ranked last. They are valuable positive signals that find evidence of a shared professional environment but have medium confidence because they can sometimes fire on hard negatives, especially if a higher-priority negative rule also applies. They are best used as supporting evidence when stronger negative signals are absent.