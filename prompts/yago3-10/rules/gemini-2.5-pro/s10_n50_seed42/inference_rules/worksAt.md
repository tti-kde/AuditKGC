# Relation Analysis: `worksAt`

## 1. Basic Properties

**Core Meaning:** The Head (a person) is professionally employed by or holds an academic position at the Tail (an organization, typically a university or research institute).

---

## 2. Textual Patterns

### Pattern 2.1: Non-Institutional Entity

**Signal:** [Negative] — This pattern identifies candidates that are not the type of organization that employs academics or researchers, making them highly unlikely answers.

**Confidence:** [High] — Descriptions clearly indicating a candidate is a sports team, a geographical location, or a building are strong disqualifiers.

**Verification Type:** [Semantic] — This requires interpreting the description to categorize the entity, as keywords alone may not be sufficient.

**Verification Query:** Does the Tail's name or description identify it as a sports team, a geographical location, or a building, rather than an academic, research, or scientific organization?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The description contains phrases like "rugby union team", "ice hockey team", "coastal town", or "university building".

**Concrete Example:**
- Hard Negative (`Cornish Pirates`): "Cornish Pirates is a professional rugby union team..." — Correct answer contrast: The correct answer for the same query, `Royal Geological Society of Cornwall`, is described as a "prestigious scientific organization," which is a plausible employer.

**Rationale:** The `worksAt` relation in this dataset predominantly links individuals (often academics) to institutions of research, education, or science. Entities that fall outside this category, such as sports clubs or geographical places, are fundamentally incompatible with the relation's semantics.

### Pattern 2.2: Institutional Name

**Signal:** [Positive] — The presence of keywords associated with academic or research institutions is a strong indicator of a plausible candidate type.

**Confidence:** [High] — The naming convention for universities and research institutes is very consistent.

**Verification Type:** [Deterministic] — This is a straightforward check for the presence of specific keywords in the entity's name.

**Verification Query:** Does the Tail's name contain any of the keywords: "University", "College", "Institute", "School", or "Society"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains one of the specified keywords.

**Concrete Example:**
- Correct answer (`University of California, Berkeley`): "University of California, Berkeley" — Hard Negative contrast: For the query `(Stephen G. Hall, worksAt, ?)`, the hard negative `Danbury Trashers` does not contain any of these keywords in its name.

**Rationale:** The vast majority of correct employers in the dataset are academic or research institutions. This pattern serves as a fundamental check for candidate type suitability. While not highly discriminative on its own (as many hard negatives are also universities), it effectively filters out a large class of irrelevant entities.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Geographic Location

**Signal:** [Positive] — A shared location between a person and an institution is a strong indicator of a potential employment relationship.

**Confidence:** [Medium] — While people often work where they live, this signal can also point to strong distractors, such as other institutions in the same city or an institution in a person's birthplace where they no longer reside.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges to a common location entity.

**Verification Query:** Does the Head have a `livesIn`, `wasBornIn`, or `diedIn` edge to a location entity that the Tail also has an `isLocatedIn` edge to?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail, looking for common location entities.

**Accept if:** A common neighbor entity representing a city, region, or country is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Joseph Henry Collins`): `livesIn -> \`\_\_Cornwall\``. The correct tail `Royal Geological Society of Cornwall` has the neighbor `isLocatedIn -> \`\_\_Cornwall\``. — Hard Negative contrast: For the same query, the hard negative `University of Cambridge` has no location neighbors in common with `Joseph Henry Collins`.

**Rationale:** People's professional lives are often geographically anchored to where they live. This pattern captures this strong real-world constraint. Its confidence is medium because while it's a powerful signal, academic mobility is common, and a shared location can also be a coincidence or point to multiple plausible employers in the same area.

### Pattern 3.2: Alumni Employment

**Signal:** [Positive] — It is common for individuals to be employed by their alma mater, making this a relevant, albeit noisy, signal.

**Confidence:** [Low] — While this pattern identifies several correct answers, an individual's alma mater is also one of the most common and compelling types of hard negatives. The connection is plausible but not reliable.

**Verification Type:** [Deterministic] — This is a direct check for a `graduatedFrom` edge between the Head and the Tail.

**Verification Query:** Does the Head have a `graduatedFrom` edge pointing to the Tail entity?

**Where to Check:** The Head's outgoing edges.

**Accept if:** The edge `(Head, graduatedFrom, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Janet Rowley`): `- graduatedFrom -> \`\_\_University of Chicago\``. The correct answer for the query is `University of Chicago`. — Hard Negative contrast: For the query `(Carl Wieman, worksAt, ?)`, the hard negative `Massachusetts Institute of Technology` also fires this pattern, as `Carl Wieman` has the edge `- graduatedFrom -> \`\_\_Massachusetts Institute of Technology\``.

**Rationale:** The `graduatedFrom` relationship establishes a strong, formal link between a person and an institution. This link often leads to employment opportunities, making it a valid positive signal. However, because many people graduate from one top institution and go on to work at another, this pattern frequently creates plausible but incorrect candidates, hence the low confidence.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Field of Expertise Match

**Signal:** [Positive] — An institution is a more likely employer if its focus aligns with the person's professional expertise.

**Confidence:** [Medium] — This provides a good semantic tie-breaker between multiple similar institutions, but the descriptions are often too general for this to be a high-precision signal on its own.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head's field of expertise, as mentioned in their description (e.g., "physicist," "geneticist"), align with the academic or research focus of the Tail institution, as mentioned in its description (e.g., "science and engineering," "art and design")?

**Where to Apply:** The descriptions of the Head and Tail entities.

**Accept if:** The Head's profession (e.g., "physicist") matches the domain of the Tail institution (e.g., "science, technology, engineering, and mathematics").

**Concrete Example:**
- For `[Positive]`: Principle: "A research scientist is likely to work at an institution known for scientific research." — Correct answer type: `Janet Rowley` is described as a "geneticist and pioneer in cancer research." The correct tail, `University of Chicago`, is described as a "prestigious private research university," which is a strong thematic match. — Hard Negative contrast: A geneticist would be an unlikely employee at an institution described solely as an "art and design college," such as `Rhode Island School of Design`.

**Rationale:** This pattern uses domain knowledge to assess the plausibility of an employment relationship. It is particularly useful when structural signals are ambiguous or absent, such as when choosing between several universities in the same location. It helps prune candidates that are of the correct type (e.g., "university") but have a completely unrelated academic focus.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to disqualify candidates that are not employer-type organizations. |
| 2    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply to find candidates with a strong geographical connection to the Head.      |
| 3    | 3.2        | [Positive] | [Low]      | [Deterministic]   | Apply when a `graduatedFrom` link exists; treat as a plausible but noisy signal. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker when multiple institutional candidates exist in the same location. |
| 5    | 2.2        | [Positive] | [High]     | [Deterministic]   | Use as a basic sanity check for candidate type if no other signals fire.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-precision negative filter. Correctly identifying and removing impossible answers is the most efficient first step.
- **Pattern 3.1** is ranked second because a shared geographic location is a powerful, concrete signal of a real-world connection, making a candidate significantly more likely than one in a different location.
- **Pattern 3.2** is ranked third. While noisy, the `graduatedFrom` link is a direct, specific structural connection between the Head and Tail, which is a stronger indicator of a specific relationship than a general semantic match.
- **Pattern 4.1** is ranked fourth as a fallback semantic pattern. It is useful for refining a candidate list when more precise structural signals are ambiguous or apply to multiple candidates (e.g., several universities in the same city).
- **Pattern 2.2** is ranked last because it is the least discriminative. While it has high confidence in identifying the correct *type* of entity, most plausible candidates will already satisfy this, so it offers little power in distinguishing the correct answer from hard negatives.