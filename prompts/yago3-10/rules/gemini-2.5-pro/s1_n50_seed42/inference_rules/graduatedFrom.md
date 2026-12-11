# Relation Analysis: `graduatedFrom`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) attended and received a degree from the Tail entity (an educational institution).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Educational Institution

**Signal:** [Positive] — This is a fundamental type constraint; the relation is only valid if the Tail is an entity from which one can graduate.

**Confidence:** [High] — This is a definitional requirement of the `graduatedFrom` relation.

**Verification Type:** [Semantic] — This requires recognizing synonyms or descriptive phrases for educational institutions, not just a fixed keyword.

**Verification Query:** Does the Tail's name or description identify it as an educational institution (e.g., a university, college, or school)?

**Where to Look:** The Tail entity's name and description text.

**Accept if:** The Tail's name contains terms like "University", "College", "School", "Institute", or its description contains phrases like "academic programs", "graduate school", or "research university".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Baylor University`): "Baylor University is a private Christian university..." — Hard Negative contrast: This pattern fires for all provided hard negatives as they are all universities, but it serves as a crucial baseline filter against candidates of the wrong type (e.g., a city or a company).

**Rationale:** The `graduatedFrom` relation's range is restricted to educational institutions. This pattern enforces that ontological constraint using textual evidence. While not highly discriminative among the provided candidates (which are all of the correct type), it is the most fundamental check.

### Pattern 2.2: Geographic Association

**Signal:** [Positive] — People often attend universities in a state or country they are strongly associated with, such as their home state or where they built their career.

**Confidence:** [Medium] — This is a strong heuristic, as many people attend local institutions, but it is not a strict rule, as attendance at national or international universities is common.

**Verification Type:** [Semantic] — This requires matching place names between the Head's and Tail's descriptions, which may not be identically phrased.

**Verification Query:** Does the Tail's description mention a significant geographic location (e.g., state, country) that is also prominent in the Head's description?

**Where to Look:** The description fields for both the Head and Tail entities.

**Accept if:** A state or country name found in the Head's description is also present in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Baylor University`): The Head `Ann Richards`'s description states she was "Governor of Texas". The Tail `Baylor University`'s description states it is "located in Waco, Texas". — Hard Negative contrast: The description for `Harvard Law School` mentions it is "located in Cambridge, Massachusetts", which does not match the Head's primary location of "Texas".

**Rationale:** This pattern leverages the strong geographic ties that often exist between a person and their alma mater. It is effective at filtering out plausible but geographically distant institutions.

---

## 3. Structural Patterns

### Pattern 3.1: Confounding Personal Connection

**Signal:** [Negative] — A shared person in the 1-hop neighborhood suggests an alternative relationship path (e.g., the Head's child attended the university), which makes the candidate plausible but can be a strong indicator of a near-miss.

**Confidence:** [Medium] — This pattern identifies specific, common confounding relationships. While not universally applicable, when present, it is a strong signal that the candidate might be related to the Head in a way other than by direct graduation.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable graph structure: a shared node between two entities.

**Verification Query:** Do the Head and the Tail share a common 1-hop neighbor that is a person?

**Where to Check:** The 1-hop neighbor lists of the Head and the Tail entities.

**Accept if:** There exists an entity `X` such that `(Head, r1, X)` and `(Tail, r2, X)` are both in the graph, and `X` is identifiable as a person.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Harvard Business School`): Head `Ann Richards` has neighbor `- hasChild -> \`George W. Bush\``. Candidate `Harvard Business School` has neighbor `- graduatedFrom_inv -> \`George W. Bush\``. They share the neighbor `George W. Bush`. — Correct answer contrast: `Baylor University` has no common neighbors with `Ann Richards`.

**Rationale:** This pattern detects that the candidate university is the alma mater of a person closely related to the Head (in this case, a child, based on the provided graph data). This creates a strong but indirect association that often leads to incorrect predictions. Flagging this structure helps to correctly identify it as a confounding signal.

### Pattern 3.2: Confounding Location Connection

**Signal:** [Negative] — In the given sample, sharing a major geographic entity (like a state) as a direct 1-hop neighbor is a feature of hard negatives, not the correct answer. This suggests the model is over-relying on general location similarity.

**Confidence:** [Low] — This pattern is highly specific to the provided sample and may be an artifact of the hard negative selection for a prominent political figure. It contradicts the general intuition that shared location is a positive signal.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable graph structure: a shared location node.

**Verification Query:** Do the Head and the Tail share a common 1-hop neighbor that is a state or country?

**Where to Check:** The 1-hop neighbor lists of the Head and the Tail entities.

**Accept if:** The Head and Tail have a common neighbor that is a major geographic entity like a state or country.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`University of Texas at Austin`): Head `Ann Richards` has neighbor `- isPoliticianOf -> \`Texas\``. Candidate `University of Texas at Austin` has neighbor `- isLocatedIn -> \`Texas\``. They share the neighbor `Texas`. — Correct answer contrast: `Baylor University` does not share any 1-hop neighbors with `Ann Richards`.

**Rationale:** For a Head entity with a very strong connection to a location (like a governor of a state), any institution in that state becomes a plausible candidate. The model may incorrectly favor candidates that share this explicit location link. The absence of this link in the correct answer makes its presence a negative indicator in this context.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantics of the relation from a domain knowledge perspective.

**Confidence:** [High] — It is a definitional rule that a person graduates from an educational institution. This principle holds universally.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a person and is the Tail entity an academic institution capable of granting degrees?

**Where to Apply:** The entity types as understood from their names, descriptions, and general world knowledge.

**Accept if:** The Head is understood to be a person and the Tail is understood to be a university, college, school, or other degree-granting institution.

**Concrete Example:**
- For `[Positive]`: Principle: "The `graduatedFrom` relation connects a person to the institution that awarded them a degree." — Correct answer type: `Baylor University` is a university, an entity type that can grant degrees. — Hard Negative contrast: A candidate like `Austin, Texas` would be invalid because it is a city, not an institution that grants degrees. This pattern provides a baseline sanity check.

**Rationale:** This pattern captures the core, common-sense understanding of the relationship's domain (person) and range (institution). It serves as a crucial guardrail, ensuring that candidates are of a valid type, especially when textual or structural signals are sparse or missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply first to filter for candidates of the correct type.           |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | As a general knowledge complement to 2.1; confirms basic type validity.    |
| 3    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Apply to plausible candidates to favor those with geographic association.   |
| 4    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply to disfavor candidates that have a confounding connection via a person. |
| 5    | 3.2        | [Negative] | [Low]      | [Deterministic]   | Apply as a low-confidence tie-breaker to disfavor over-obvious locations.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence, fundamental filter for the correct entity type based on observable text.
- **Pattern 4.1** is ranked second as the general knowledge equivalent of 2.1, providing a robust semantic check that is essential but secondary to direct textual evidence.
- **Pattern 2.2** is ranked third. After filtering for type, this positive heuristic is the most powerful for narrowing the field to geographically plausible candidates.
- **Pattern 3.1** is ranked fourth. It is a precise negative pattern that identifies and down-weights candidates that are "close for the wrong reason" (i.e., connected via another person), making it a good tie-breaker.
- **Pattern 3.2** is ranked last because it is a low-confidence, sample-specific negative pattern. While useful in this specific case, its counter-intuitive nature makes it a last resort for discrimination among otherwise similar candidates.