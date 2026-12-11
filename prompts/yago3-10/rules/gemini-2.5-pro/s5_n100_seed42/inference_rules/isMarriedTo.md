# Relation Analysis: `isMarriedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity are, or were, married to each other.

---

## 2. Textual Patterns

### Pattern 2.1: Mention in Description

**Signal:** [Positive] — An explicit mention of one person in the other's biographical description is strong evidence of a significant relationship.

**Confidence:** [High] — While not always specifying marriage, a direct name mention in a biography often points to a primary relationship like a spouse or a major collaborator, which is a strong signal in this context.

**Verification Type:** [Semantic] — This requires parsing the description to find a name and potentially contextual keywords, not just a substring match.

**Verification Query:** "Does the Head's description contain the Tail's name, or does the Tail's description contain the Head's name?"

**Where to Look:** The `Description` field of both the Head and Tail entities.

**Accept if:** The name of one entity appears in the description of the other.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Clint Eastwood`): `Sondra Locke`'s description: "best known for her collaborations with Clint Eastwood in several films during the 1970s and 1980s." — Hard Negative contrast: The description for `Geoffrey Lewis (actor)` does not mention `Sondra Locke`, despite their collaboration.

**Rationale:** Biographical summaries prioritize the most defining relationships and achievements. The inclusion of another person's name is a deliberate choice indicating their importance, which often correlates with marriage, especially for public figures.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Child

**Signal:** [Positive] — Sharing a child is one of the strongest and most direct indicators of a marital or long-term partnership.

**Confidence:** [High] — This is a canonical representation of a family unit in a knowledge graph.

**Verification Type:** [Deterministic] — This pattern is a direct check for a specific three-node graph structure.

**Verification Query:** "Do the Head and the Tail both have an outgoing `hasChild` edge pointing to the same entity?"

**Where to Check:** The neighbor lists of the Head and Tail for outgoing `hasChild` edges.

**Accept if:** There exists an entity `C` such that the graph contains both `(Head, hasChild, C)` and `(Tail, hasChild, C)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eddie Fisher (singer)`): `Debbie Reynolds` has `- hasChild -> Carrie Fisher` and `Eddie Fisher (singer)` has `- hasChild -> Carrie Fisher`. — Hard Negative contrast: `Conrad Salinger` has no `hasChild` edges and thus cannot share a child with `Debbie Reynolds`.

**Rationale:** Two individuals being the parents of the same child is a fundamental and highly reliable indicator of a spousal or equivalent long-term relationship.

### Pattern 3.2: Direct Kinship Exclusion

**Signal:** [Negative] — This pattern identifies a relationship (parent/child) that explicitly precludes a marital one.

**Confidence:** [High] — A person cannot be married to their own child or parent. This is a universally applicable exclusion rule.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Head and Tail.

**Verification Query:** "Is there an existing `hasChild` or `hasChild_inv` edge between the Head and the Tail?"

**Where to Check:** The neighbor lists for the Head and Tail entities for direct `hasChild` or `hasChild_inv` connections.

**Accept if:** The graph contains `(Head, hasChild, Tail)` or `(Head, hasChild_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Carrie Fisher`): For the query `(Debbie Reynolds, isMarriedTo, ?)`, the entity dictionary for `Debbie Reynolds` shows the edge `- hasChild -> Carrie Fisher`. — Correct answer contrast: No `hasChild` or `hasChild_inv` edge exists between `Debbie Reynolds` and the correct answer `Eddie Fisher (singer)`.

**Rationale:** This pattern enforces a fundamental social and biological constraint, making it an extremely reliable way to disqualify incorrect candidates who are in a different primary relationship with the head entity.

### Pattern 3.3: Shared Professional Collaborations

**Signal:** [Positive] — For individuals in creative fields, extensive collaboration often correlates with a close personal relationship, including marriage.

**Confidence:** [Medium] — Many collaborators are not married, so this signal is less certain than sharing a child. However, multiple shared projects strengthen the signal significantly.

**Verification Type:** [Semantic] — The strength of this signal depends on the *number* of shared neighbors, requiring interpretation rather than a binary check.

**Verification Query:** "Do the Head and Tail share two or more common neighbors via professional relations like `actedIn`, `directed`, or `wroteMusicFor`?"

**Where to Check:** Common neighbors between the Head and Tail, specifically through edges like `actedIn`, `directed`, etc.

**Accept if:** The Head and Tail share at least two common neighbors through professional collaboration relations.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Clint Eastwood`): `Sondra Locke` and `Clint Eastwood` share four `actedIn` neighbors: `Any Which Way You Can`, `Bronco Billy`, `Every Which Way but Loose (film)`, and `The Outlaw Josey Wales`. — Hard Negative contrast: `Geoffrey Lewis (actor)` shares three of these films, but the signal is strongest for `Clint Eastwood` who also has a textual link and is a more famous collaborator. The pattern is not perfect but provides evidence.

**Rationale:** While not definitive, a pattern of repeated, close professional work (e.g., starring in multiple films together) is a significant indicator of a bond that might be a marriage, especially when other signals are absent.

### Pattern 3.4: In-Law Exclusion

**Signal:** [Negative] — This pattern identifies and excludes in-laws (e.g., a child's spouse), which is a distinct relationship from being a spouse to the head entity.

**Confidence:** [High] — A person is not married to their son-in-law or daughter-in-law. This is a precise exclusion rule.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** "Does the Head have a child `X` who is married to the Tail?"

**Where to Check:** A 2-hop path from the Head: `Head -hasChild-> X -isMarriedTo-> Tail`.

**Accept if:** There exists an entity `X` such that the graph contains `(Head, hasChild, X)` and `(X, isMarriedTo, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Paul Simon`): For query `(Debbie Reynolds, isMarriedTo, ?)`, `Debbie Reynolds` has `- hasChild -> Carrie Fisher`, and `Carrie Fisher` has `- isMarriedTo -> Paul Simon`. — Correct answer contrast: The correct answer `Eddie Fisher (singer)` is not married to any of `Debbie Reynolds`'s children.

**Rationale:** This rule correctly distinguishes between a spouse and an in-law, preventing confusion between different types of familial relationships that might share common neighbors.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Opposite Gender

**Signal:** [Positive] — This pattern leverages the strong societal norm, reflected in this dataset, that marriage is between a male and a female.

**Confidence:** [High] — For the given data of historical figures and 20th-century celebrities, this is an extremely reliable filter that prunes a large number of incorrect candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Do the Head and the Tail have `hasGender` properties with opposite values (e.g., 'male' and 'female')?"

**Where to Apply:** The `hasGender` property of the Head and Tail entities.

**Accept if:** One entity has the property `hasGender -> male` and the other has `hasGender -> female`.

**Concrete Example:**
- For `[Positive]`: Principle: "In the historical and cultural context of the entities in this dataset, marriage is overwhelmingly a union between a man and a woman." — Correct answer type: For `(Robin Olds, isMarriedTo, Ella Raines)`, `Robin Olds` is `male` and `Ella Raines` is `female`. — Hard Negative contrast: For the same query, hard negatives like `Robert T. Frederick` and `William L. Kirk` are also `male`, making a marriage relationship with the `male` head `Robin Olds` highly improbable in this context.

**Rationale:** This pattern applies a fundamental piece of social context to the data. It is especially powerful in cases like Sample 3, where structurally similar (same-sex) peers are ranked highly by embedding models but are incorrect answers. It provides a signal that is independent of graph structure or textual mentions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | --- | --- | --- | --- | --- |
| 1 | 3.2 | [Negative] | [High] | [Deterministic] | Always apply first to prune impossible parent/child candidates. |
| 2 | 3.4 | [Negative] | [High] | [Deterministic] | Apply next to prune impossible in-law candidates. |
| 3 | 3.1 | [Positive] | [High] | [Deterministic] | The strongest positive signal; if this fires, the candidate is very likely correct. |
| 4 | 4.1 | [Positive] | [High] | [Semantic] | A powerful and broadly applicable filter based on gender, crucial when other signals are misleading. |
| 5 | 2.1 | [Positive] | [High] | [Semantic] | A direct mention in a biography is very strong evidence when available. |
| 6 | 3.3 | [Positive] | [Medium] | [Semantic] | A useful fallback for creative professionals when stronger familial signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.2, 3.4):** Negative, high-confidence, deterministic patterns are ranked first. Excluding impossible relationships like parent/child (3.2) and in-laws (3.4) is the most efficient first step.
- **Rank 3 (3.1):** The `Shared Child` pattern is the most reliable positive evidence of marriage in the graph structure. It's ranked highest among positive signals.
- **Rank 4 (4.1):** The `Opposite Gender` pattern is ranked highly due to its extremely high precision and broad applicability across all samples in this dataset. It is more reliable and has better coverage than specific textual or collaborative signals.
- **Rank 5 (2.1):** A `Mention in Description` is very strong evidence, but it is less frequently available than the gender or shared child signals, so it is ranked below them.
- **Rank 6 (3.3):** `Shared Professional Collaborations` is the least certain pattern. It's a useful heuristic for a specific domain (creative arts) but is ranked last as it's more correlational than causal compared to the other patterns.