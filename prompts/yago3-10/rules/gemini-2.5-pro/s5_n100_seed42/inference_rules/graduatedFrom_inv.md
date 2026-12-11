# Relation Analysis: `graduatedFrom_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an educational institution, and the Tail is a person who graduated from that institution.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Explicit Graduation Edge

**Signal:** [Positive] — This pattern represents the explicit ground truth for the inverse relation.

**Confidence:** [High] — The presence of a `graduatedFrom` edge from the Tail to the Head is the strongest possible evidence, even if the knowledge graph is incomplete.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type and target.

**Verification Query:** Does the Tail entity have a `graduatedFrom` edge pointing to the Head entity or a known alias of the Head?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbors include a `graduatedFrom` edge pointing to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Albert Speer`): "- graduatedFrom -> `Technical University Munich`" — Hard Negative contrast: The entry for `Anton Zeilinger` does not contain a `graduatedFrom` edge pointing to `Technische Universität München`.

**Rationale:** This pattern directly verifies the base relation `(Tail, graduatedFrom, Head)`, which is the definition of the `graduatedFrom_inv` relation being queried. While its absence is not proof of falsehood due to KG incompleteness, its presence is very strong positive evidence.

### Pattern 3.2: Shared Geographic Area (State/Country)

**Signal:** [Positive] — This suggests the Tail has a plausible geographic connection to the Head institution, which is common for alumni.

**Confidence:** [Medium] — This pattern is a good heuristic for filtering candidates but has low precision, as many individuals (politicians, local figures) are associated with a region without having attended a specific university there.

**Verification Type:** [Semantic] — It requires matching a location across different relationship types (e.g., `isLocatedIn` vs. `isPoliticianOf`).

**Verification Query:** Does the Head have an `isLocatedIn` edge to a state or country that the Tail also has an edge to (e.g., via `isPoliticianOf`, `wasBornIn`, `livesIn`, `isCitizenOf`)?

**Where to Check:** The neighbor lists of both the Head and the Tail entities.

**Accept if:** The Head and Tail share a common, non-city-level geographic neighbor.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jim Folsom`): "- isPoliticianOf -> `Alabama`" — Hard Negative contrast: `Phil McGraw` (a correct answer for a different query) has no geographic neighbors that overlap with the location of `Samford University` (`Alabama`).

**Rationale:** Universities often draw students from their surrounding state or country. Therefore, an alumnus is likely to have some connection to that broader geographic area, such as being a politician for that state or having been born there. This pattern helps establish a plausible context.

### Pattern 3.3: `livesIn` the University's City

**Signal:** [Negative] — This pattern identifies candidates whose primary connection to the Head's location is residency, which is a common feature of hard negatives that are local figures but not alumni.

**Confidence:** [Medium] — While some alumni do live in their university's city, this feature is significantly overrepresented in the hard negatives in the sample data, making it a useful negative signal.

**Verification Type:** [Deterministic] — This pattern checks for a specific relation (`livesIn`) to a specific shared neighbor.

**Verification Query:** Does the Head have an `isLocatedIn` edge to a city-level location, and does the Tail have a `livesIn` edge pointing to that same city-level location?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The Head is located in a city where the Tail also `livesIn`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ben Nelson`): "- livesIn -> `Omaha, Nebraska`" — Correct answer contrast: The entry for `J. James Exon` (a correct answer for the same query regarding `University of Nebraska Omaha`) does not have a `livesIn` edge to `Omaha, Nebraska`.

**Rationale:** Models often select hard negatives based on strong but incorrect associations. A person living in a university's city has a strong location-based association. This pattern captures this specific failure mode, where local figures are mistaken for alumni.

### Pattern 3.4: `worksAt` Relationship with Head

**Signal:** [Negative] — This suggests the candidate's primary academic relationship with the institution is as faculty or staff, which can be confused with being an alumnus.

**Confidence:** [Low] — An individual can both graduate from and work at the same institution. However, in the provided samples, this feature is more common among hard negatives, suggesting it's a source of model confusion.

**Verification Type:** [Deterministic] — This is a direct check for a `worksAt` or `worksAt_inv` edge.

**Verification Query:** Does the Tail entity have a `worksAt` or `worksAt_inv` edge connecting to the Head entity?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The Tail has a `worksAt` or `worksAt_inv` edge pointing to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Larry Laudan`): "- worksAt_inv -> `University of Texas School of Law`" — Correct answer contrast: The entry for `Joe M. Kilgore` (a correct answer for the same query) has no `worksAt` or `worksAt_inv` edge to the head.

**Rationale:** The `worksAt` relation indicates a strong, distinct connection between a person and a university. While not mutually exclusive with `graduatedFrom`, its presence in hard negatives suggests that models may confuse these two strong academic relationships. This pattern serves as a weak negative signal to disambiguate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Professional Alignment with Institution Type

**Signal:** [Positive] — This pattern leverages domain knowledge that specialized institutions tend to produce graduates in corresponding fields.

**Confidence:** [Medium] — This is a strong signal for specialized institutions (e.g., law schools, technical universities) but less useful for general liberal arts universities. It requires semantic interpretation of the Tail's profession.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail's profession, as indicated by their description or activities, a typical or plausible outcome for a graduate of an institution of the Head's type?

**Where to Apply:** The Head entity's name/type and the Tail entity's description.

**Accept if:** The Tail's profession aligns with the Head's specialization (e.g., the Tail is a politician and the Head is a law school; the Tail is a scientist and the Head is a technical university).

**Concrete Example:**
- For `[Positive]`: Principle: "Specialized educational institutions, like law schools, are a primary source of professionals in that field, such as politicians and lawyers." — Correct answer type: `John Connally`, a prominent politician, is a plausible graduate of the `University of Texas School of Law`. — Hard Negative contrast: `John Varley (author)`, a science fiction writer, is a less typical graduate of a law school, making him a less likely candidate despite his Texas connection.

**Rationale:** This pattern moves beyond simple structural or textual matches to incorporate real-world expectations about education and career paths. It is particularly useful for discriminating between candidates who share similar geographic properties but have different professional backgrounds, providing a signal where structural patterns alone are insufficient.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest evidence.                        |
| 2    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply as a strong negative filter, especially for city-based universities. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply when the Head is a specialized institution to assess candidate fit.   |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use as a general filter to establish plausible geographic context.         |
| 5    | 3.4        | [Negative] | [Low]      | [Deterministic]   | Use as a weak tie-breaker when other signals are ambiguous.                |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the direct verification of the relation's ground truth.
- **Pattern 3.3** is ranked second because it is a surprisingly effective negative heuristic that identifies a common class of hard negatives with high precision in the sample data.
- **Pattern 4.1** is ranked third. It requires semantic reasoning but provides a powerful, high-precision signal when applicable (for specialized schools), allowing it to distinguish between candidates that other patterns cannot.
- **Pattern 3.2** is ranked fourth because it is a good, broad-coverage filter for establishing plausibility but has low precision and is often shared by both correct and incorrect candidates.
- **Pattern 3.4** is ranked last because it is the weakest signal, based on a statistical correlation in the sample data that may reflect model confusion rather than a firm ontological rule. It should only be used for tie-breaking.