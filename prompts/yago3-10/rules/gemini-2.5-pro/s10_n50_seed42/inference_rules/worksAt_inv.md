# Relation Analysis: `worksAt_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) is an employee of the Head entity (an institution, such as a university, company, or agency).

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Employment Mention in Description

**Signal:** [Positive] — This pattern captures direct textual evidence of the employment relationship.

**Confidence:** [High] — A direct statement in an entity's description is a very strong and reliable signal.

**Verification Type:** [Deterministic] — This pattern checks for a literal string match or a close variant.

**Verification Query:** Does the Tail's description text explicitly state that they work at, or are a professor at, the Head entity?

**Where to Look:** The description field of the Tail entity.

**Accept if:** The Tail's description contains a phrase like "professor at [Head name]", "works at [Head name]", or similar direct statement of employment.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ellen Silbergeld`): "Ellen Silbergeld is an environmental health scientist and professor at Johns Hopkins University, known for her research on the impact of industrial food production on public health and the..." — Hard Negative contrast: The description for `Henry Andrews Bumstead` ("Henry Andrews Bumstead is an Academy Award-winning production designer...") does not mention employment at `Johns Hopkins University`.

**Rationale:** This pattern identifies explicit statements of fact embedded in the entity descriptions. When present, it is the most reliable form of evidence for the relation, as it directly confirms the `(Tail, worksAt, Head)` triple.

---

## 3. Structural Patterns

### Pattern 3.1: Alumni Status as a Negative Signal

**Signal:** [Negative] — The presence of an alumni relationship is strong evidence against a candidate being a current employee, as these are often mutually exclusive roles in the context of hard negative mining.

**Confidence:** [High] — Across numerous samples, candidates with a `graduatedFrom_inv` link to the Head are consistently hard negatives, while correct answers typically lack this link.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Does an edge of type `graduatedFrom_inv` exist from the Head to the Tail?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Tail entity appears in the Head's neighbor list with the relation `graduatedFrom_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Brad R. Roth`): For the query head `Harvard Law School`, its neighbor list contains `- graduatedFrom_inv -> \`Brad R. Roth\``. — Correct answer contrast: The correct answer `Aaron Twerski` does not have a `graduatedFrom_inv` edge from `Harvard Law School` in the provided data.

**Rationale:** This pattern is highly effective because many hard negatives are intentionally chosen from the pool of an institution's prominent alumni. While it is possible for someone to work at their alma mater (as seen in a few correct examples), it is far more common in this dataset for this link to indicate a non-employee relationship, making it a powerful negative heuristic.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Academic or Research Profession

**Signal:** [Positive] — This pattern favors candidates whose profession aligns with the primary function of the Head institution, which is often academic or research-oriented.

**Confidence:** [Medium] — This is a strong heuristic for academic institutions but is not universally applicable (e.g., for agencies or companies) and requires semantic interpretation of the Tail's profession.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Tail's description, is their primary profession academic, scientific, or research-based (e.g., professor, scholar, scientist, researcher)?

**Where to Apply:** The description of the Tail entity, interpreted in the context of the Head entity's type (e.g., university, research institute).

**Accept if:** The Tail's profession is one that is typically found at an institution like the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Universities and research centers primarily employ academics and scientists." — Correct answer type: `B. F. Skinner` ("psychologist, behaviorist, author, and inventor") has a profession that is a natural fit for a university like the `University of Minnesota`. — Hard Negative contrast: `Rutherford B. Hayes` ("19th President of the United States") and `Chuck Schumer` ("prominent American politician") have primary professions in government/politics, making them unlikely employees of `Harvard Law School` or `Brooklyn Law School` in the `worksAt` sense, despite being alumni.

**Rationale:** This pattern leverages domain knowledge about employment. It helps to correctly deprioritize candidates who are famous alumni but whose careers are in different sectors (e.g., politics, media, fiction writing), which is a common characteristic of hard negatives for this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A positive match is a near-certain indicator.          |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify candidates, especially when Pattern 2.1 does not fire. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general plausibility check, especially for non-alumni candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it represents direct, explicit textual evidence of the relationship. It is the most precise and reliable signal available.
- **Pattern 3.1 is ranked second** because it is a highly effective and precise *negative* heuristic tailored to the structure of the dataset, where alumni are frequently used as hard negatives. Its deterministic nature makes it more reliable than a semantic check. It is ranked below 2.1 because 2.1 can correctly identify the few cases where a person works at their alma mater, overriding this negative signal.
- **Pattern 4.1 is ranked third** as it provides a useful semantic fallback. It helps assess the plausibility of a candidate when the more deterministic signals are absent. It is less precise than the structural and explicit textual patterns but is crucial for distinguishing between candidates with similar structural profiles (e.g., two non-alumni) based on real-world logic.