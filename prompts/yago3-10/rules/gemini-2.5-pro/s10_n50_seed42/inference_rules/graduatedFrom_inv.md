# Relation Analysis: `graduatedFrom_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an educational institution, and the Tail is a person who graduated from it.

---

## 2. Textual Patterns

### Pattern 2.1: Professional Field Alignment

**Signal:** [Positive] — This is positive because a person's profession is often related to their higher education, especially for specialized fields.

**Confidence:** [High] — This signal is highly reliable for specialized institutions (e.g., military academies, art schools) as they provide targeted training. Its confidence is lower for general-purpose universities.

**Verification Type:** [Semantic] — This requires interpreting the Tail's profession from their description and matching it to the Head institution's specialization.

**Verification Query:** Does the Tail's description indicate a profession (e.g., "animator", "military officer", "scientist") that aligns with the known specialization of the Head institution (e.g., "art university", "military academy", "research university")?

**Where to Look:** The Tail's entity description for profession keywords, and the Head's name and description for its specialization.

**Accept if:** The Tail's profession is thematically consistent with the Head's focus.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Pervez Musharraf`): "Pervez Musharraf is a retired **four-star general** of the Pakistan Army..." — Hard Negative contrast: For query `(Pakistan Military Academy, graduatedFrom_inv, ?)`, the hard negative `Muhammad Mian Soomro` is described as a "**politician and businessman**", a field not directly related to a military academy.

**Rationale:** People typically attend institutions that provide training for their chosen career. This pattern is extremely discriminative when the institution has a clear specialization, as seen with `California Institute of the Arts` (all correct tails are in film/arts) and `Pakistan Military Academy` (all correct tails are military officers).

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is Faculty

**Signal:** [Positive] — This is positive because it is common for academics to have graduated from the same institution where they later work.

**Confidence:** [High] — The presence of a `worksAt` edge is a strong, explicit link between the person and the institution, making an alumni relationship very plausible.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge in the graph.

**Verification Query:** Does a `(Tail, worksAt, Head)` edge exist in the graph?

**Where to Check:** The neighbor list of the Head entity for a `worksAt_inv` edge to the Tail, or the neighbor list of the Tail for a `worksAt` edge to the Head.

**Accept if:** The Tail entity has a `worksAt` relation pointing to the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lund University`): `- worksAt_inv -> \`\_\_Lars Hörmander\`` — Hard Negative contrast: For the query `(Lund University, graduatedFrom_inv, ?)`, the hard negative `Carl Bildt` has no `worksAt` relationship with `Lund University` in the provided data.

**Rationale:** This pattern identifies a direct, formal relationship between the candidate and the institution. While not all faculty are alumni, there is a very high correlation, making this a high-precision signal.

### Pattern 3.2: Shared Academic Connection

**Signal:** [Positive] — This is positive because academic networks are tight-knit; a student's advisor is very likely to be affiliated with their university.

**Confidence:** [High] — This indicates a specific, non-geographic link within the academic domain, which is a stronger signal than just co-location.

**Verification Type:** [Semantic] — It requires identifying that the shared neighbor is a person involved in an academic relationship.

**Verification Query:** Do the Head and Tail share a common neighbor that is a person, where the link to that person suggests an academic relationship (e.g., `hasAcademicAdvisor`, `worksAt_inv`)?

**Where to Check:** The common neighbors between the Head and the Tail entity.

**Accept if:** A shared neighbor is a person connected via an academic-themed relation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lars Hörmander`): `- hasAcademicAdvisor -> \`\_\_Marcel Riesz\`` — The Head `Lund University` also has a connection to this person: `- worksAt_inv -> \`\_\_Marcel Riesz\``. — Hard Negative contrast: For the same query, hard negative `Carl Bildt` shares only the neighbor `Sweden` with `Lund University`, which is a location, not a specific academic connection.

**Rationale:** This pattern captures the structure of academic lineage. If a candidate's advisor is a professor at the Head institution, it creates a strong `(student)-[advises]->(professor)-[works_at]->(university)` path, making the `graduatedFrom` link highly probable.

### Pattern 3.3: Shared Geographic Proximity

**Signal:** [Positive] — This is positive because people often live, work, or are born near the universities they attend.

**Confidence:** [Medium] — The signal is useful but can be noisy. It is stronger for specific locations like cities (`Fresno`) than for broad regions (`Pakistan`, `California`), which may be shared by many unrelated entities.

**Verification Type:** [Semantic] — This involves matching location names, which can have variations, and understanding that relations like `livesIn`, `wasBornIn`, and `isLocatedIn` all point to geographic entities.

**Verification Query:** Does the Tail have a `livesIn`, `wasBornIn`, or `isPoliticianOf` edge to a location entity that the Head also has an `isLocatedIn` edge to?

**Where to Check:** The neighbor lists of the Head and Tail entities for common location entities.

**Accept if:** The Head and Tail share a common neighbor that is a geographic location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jim Costa`): `- livesIn -> \`\_\_Fresno\`` — The Head `California State University, Fresno` also has a connection: `- isLocatedIn -> \`\_\_Fresno\``. — Hard Negative contrast: For the query `(California Institute of the Arts, graduatedFrom_inv, ?)`, the correct answers are all filmmakers/animators with no location overlap, while the hard negatives are all politicians who share the `California` neighbor, demonstrating the noise in this signal for broad locations.

**Rationale:** This pattern works as a general heuristic. While not definitive, a shared specific location makes a candidate more plausible than one with no geographic connection. Its weakness is that many people can be associated with a location without being associated with its university.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Chronological Consistency

**Signal:** [Negative] — This is negative because if it's chronologically impossible for the person to have attended the institution, they must be an incorrect answer.

**Confidence:** [High] — This is a hard constraint based on real-world logic. If a person's lifespan does not overlap appropriately with an institution's period of operation, they cannot be an alumnus.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Tail's likely birth/active years (inferred from their description) and the Head's operational years (inferred from its name or description), is it chronologically impossible for the Tail to have graduated from the Head?

**Where to Apply:** The entity names and descriptions for dates, birth years, or other chronological indicators.

**Accept if:** The Tail's lifespan (e.g., born after the institution closed) makes graduation impossible.

**Concrete Example:**
- For `[Negative]`: Principle: "A person cannot graduate from an institution that ceased to exist before they were of university age." — Hard Negative type: A hypothetical candidate born in 1975 could not be a graduate of the `Catholic University of Leuven (1834–1968)`. — Correct answer contrast: A real answer, `Gaston Eyskens` (born 1905), lived during the university's operational period and could have graduated from it.

**Rationale:** This pattern applies a fundamental real-world constraint that may not be explicitly captured by other graph patterns. It serves as a powerful filter to eliminate impossible candidates, especially when historical entities or institutions are involved.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When a candidate has a `worksAt` edge to the head institution.             |
| 2    | 3.2        | [Positive] | [High]     | [Semantic]        | When a candidate shares a personal academic connection (e.g., advisor) with the head. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Especially when the head is a specialized institution (e.g., arts, military). |
| 4    | 4.1        | [Negative] | [High]     | [Semantic]        | As a filter to disqualify candidates based on impossible timelines.        |
| 5    | 3.3        | [Positive] | [Medium]   | [Semantic]        | As a general heuristic when stronger signals are absent.                   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Candidate is Faculty)** is ranked first because it represents a direct, verifiable, and high-precision structural link (`worksAt`) between the candidate and the institution.
- **Pattern 3.2 (Shared Academic Connection)** is second. It is also a high-precision structural signal, but it is slightly more indirect than being a faculty member and likely has lower coverage.
- **Pattern 2.1 (Professional Field Alignment)** is third. It is a very strong semantic signal, especially for specialized institutions, often outperforming generic structural clues. It is ranked below the direct structural links because its applicability depends on the type of institution.
- **Pattern 4.1 (Chronological Consistency)** is ranked fourth. As a high-confidence negative filter, it can definitively rule out candidates. It is placed after the primary positive signals.
- **Pattern 3.3 (Shared Geographic Proximity)** is ranked last. It is the most general and potentially noisy signal. It serves as a useful fallback heuristic when no other pattern fires but is easily overridden by other evidence due to its lower precision.