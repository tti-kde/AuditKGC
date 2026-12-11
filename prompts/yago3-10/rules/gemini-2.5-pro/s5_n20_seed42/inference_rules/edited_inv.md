# Relation Analysis: `edited_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a person who served as an editor for the Head, which is a film. This is the inverse of the `edited` relation, meaning `(Tail, edited, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is an Editor by Name Suffix

**Signal:** [Positive] — The parenthetical suffix is an explicit declaration of the entity's profession, making it a plausible candidate.

**Confidence:** [Medium] — While the suffix is a strong indicator of the candidate's profession, many hard negatives also share this feature, limiting its discriminative power for ranking.

**Verification Type:** [Deterministic] — This is a simple, literal string match on the entity's name.

**Verification Query:** Does the Tail's name contain the parenthetical suffix `(editor)` or `(film editor)`?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name string ends with ` (editor)` or ` (film editor)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mark Warner (film editor)`): "Mark Warner (film editor)" — Hard Negative contrast: For the same query, the correct answer `Bud Molin` (in Sample 5) does not have this suffix, indicating this pattern has incomplete coverage. However, it correctly identifies other answers like `Robert L. Simpson (film editor)`.

**Rationale:** In knowledge graphs, parenthetical suffixes are a common convention for disambiguating entities with the same name. The presence of `(editor)` or `(film editor)` is a deliberate assertion of the entity's role, making it a reliable, if not fully discriminative, signal.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Editor by Profession

**Signal:** [Positive] — This is a fundamental type constraint; a candidate for an editing role must have a history of editing.

**Confidence:** [High] — This is a necessary condition. An entity with no `edited` edges cannot be the answer. It serves as a powerful filter.

**Verification Type:** [Deterministic] — The check involves counting the presence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `edited` edge to any film?

**Where to Check:** The Tail's neighbor list and graph properties.

**Accept if:** The Tail entity has one or more outgoing `edited` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bud Molin`): `- edited -> Fatal Instinct` — Hard Negative contrast: A hypothetical candidate like an actor with only `actedIn` edges would be disqualified. All provided hard negatives are also editors, so this pattern acts as a type filter rather than a ranker in this specific sample set.

**Rationale:** The relation `edited_inv` presupposes that the tail entity is an editor. Verifying that the candidate has performed this role on other projects (i.e., has outgoing `edited` edges) is the most basic structural confirmation of their suitability for the role. The provided entity descriptions are highly unreliable, making this structural check the only dependable way to establish a candidate's profession.

### Pattern 3.2: Candidate is Not a Hyper-Prolific Editor

**Signal:** [Negative] — This pattern fires on candidates who are exceptionally prolific, which in the sample data correlates strongly with being a hard negative.

**Confidence:** [Low] — This is a heuristic that seems to counteract a potential popularity bias in the hard negative sampling. It is counter-intuitive and may not generalize well, but it is consistent across all provided samples.

**Verification Type:** [Semantic] — The threshold for "hyper-prolific" is not fixed and depends on the distribution of edge counts in the graph.

**Verification Query:** Does the Tail have a very large number of outgoing `edited` edges (e.g., more than 20)?

**Where to Check:** The Tail's graph properties, specifically the count of outgoing `edited` edges.

**Accept if:** The count of `edited` edges for the Tail is greater than 20.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Don Zimmerman (film editor)`): "Top relations: edited(25)" — Correct answer contrast: The correct answer for that query, `Mark Warner (film editor)`, has `edited(15)`, which is a lower count and does not fire the pattern. This holds for all 5 samples, where the correct answer has a lower `edited` count than the top hard negatives.

**Rationale:** The hard negatives provided seem to be "generic popular editors" suggested by a model with a popularity bias. These editors have worked on many films (e.g., >20). The correct answers in the samples are consistently less prolific. This pattern captures this observation, disfavoring candidates who are "too popular" as they are more likely to be incorrect suggestions from a biased model.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Shared Collaborator Principle

**Signal:** [Positive] — A prior working relationship, especially with a director, is a very strong indicator of a future collaboration.

**Confidence:** [High] — The director-editor relationship is famously close in filmmaking, and repeat collaborations are extremely common. This is a strong real-world prior.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Has the Tail previously edited a film for the same director who directed the Head film?

**Where to Apply:** This requires identifying the director of the Head film (from its `directed_inv` neighbor) and then checking if that director is also associated with any of the films the Tail has edited (the Tail's `edited` neighbors).

**Accept if:** The Tail and Head share a director on a different project, indicating a prior working relationship.

**Concrete Example:**
- For `[Positive]`: Principle: "Creative teams, especially director-editor pairs, often collaborate on multiple projects." — Correct answer type: For `Sibling Rivalry (film)` (directed by Carl Reiner), the correct editor `Bud Molin` also edited `The Jerk`, which was also directed by Carl Reiner. This demonstrates a prior successful collaboration. — Hard Negative contrast: An editor who has never worked with Carl Reiner is a less likely candidate, regardless of their own prestige or skill, because they lack this established trust and workflow.

**Rationale:** This pattern captures a fundamental aspect of the film industry that is not represented by simple graph proximity. The choice of an editor is a critical creative decision, and directors frequently rely on a trusted circle of collaborators. This domain knowledge provides a powerful predictive signal that can overcome sparse graph data or noisy textual features.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | High       | Deterministic     | Always; as a mandatory filter. Candidate must be an editor.                |
| 2    | 4.1        | [Positive] | High       | Semantic          | When collaborator information is available; this is a very strong signal.  |
| 3    | 2.1        | [Positive] | Medium     | Deterministic     | As a good textual hint to confirm a candidate's profession.                |
| 4    | 3.2        | [Negative] | Low        | Semantic          | As a tie-breaker to penalize overly popular/generic candidates.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a non-negotiable prerequisite. An entity cannot be the editor of a film if they are not an editor by profession. This is the most precise filter.
- **Pattern 4.1** is ranked second. When evidence of a prior collaboration exists, it is the single strongest indicator of correctness, reflecting real-world hiring practices in the film industry. Its precision is very high, though its applicability may be limited by data sparsity.
- **Pattern 2.1** is ranked third as a reliable textual signal that confirms the candidate's profession. It is less fundamental than the structural check (3.1) and less powerful than the collaborator principle (4.1), but it provides useful, explicit evidence from the entity's name.
- **Pattern 3.2** is ranked last because it is a low-confidence heuristic. It is derived from an observed correlation in the sample data (prolific editors being hard negatives) and acts as a useful tie-breaker, but it is less grounded in causal domain principles than the other patterns.