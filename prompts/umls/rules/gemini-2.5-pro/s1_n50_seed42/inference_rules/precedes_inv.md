# Relation Analysis: `precedes_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity has a `precedes` relationship to the Tail entity. (Note: Based on empirical data, this relation behaves as a synonym for `precedes`, not its logical inverse).

---

## 2. Textual Patterns

### Pattern 2.1: Required Entity Type Suffix

**Signal:** [Positive] — This pattern identifies candidates that belong to the correct semantic type ("function"), which is a strong inclusion criterion for this relation.

**Confidence:** [High] — All correct answers in the sample data adhere to this naming convention, while most hard negatives do not.

**Verification Type:** [Deterministic] — This is a simple string match on the entity name.

**Verification Query:** Does the Tail entity's name end with the word "function"?

**Where to Look:** The end of the Tail entity's name.

**Accept if:** The Tail entity name ends with the suffix " function".

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): "molecular function" — Hard Negative contrast: The name of `diagnostic procedure` does not end with "function".

**Rationale:** The relation connects different types of biological functions. Entity names ending in "function" are strong indicators of being the correct type, effectively filtering out entities from other categories like concepts or procedures.

### Pattern 2.2: Disqualifying Entity Type Keywords

**Signal:** [Negative] — The presence of keywords like "concept" or "procedure" indicates the candidate belongs to a semantic type that is incompatible with this relation.

**Confidence:** [High] — This pattern reliably identifies and excludes several hard negatives that are categorically different from the correct answers.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "concept" or "procedure"?

**Where to Look:** The entire Tail entity name.

**Accept if:** The Tail entity name contains "concept" or "procedure".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`temporal concept`): "temporal concept" — Correct answer contrast: The name `molecular function` does not contain "concept" or "procedure".

**Rationale:** The relation is defined between biological functions. Entities representing abstract concepts or procedural steps are not valid participants in this relationship, making their presence a strong negative signal.

### Pattern 2.3: Non-Reflexive Condition

**Signal:** [Negative] — A process or function cannot precede itself, making reflexive relationships invalid.

**Confidence:** [High] — This is a logical constraint that holds true for temporal or sequential relations. The presence of the head entity as a hard negative confirms this.

**Verification Type:** [Deterministic] — This is a direct string comparison between the Head and Tail entity names.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): The entity `cell function` is identical to the Head. — Correct answer contrast: The entity `molecular function` is not the same as the Head `cell function`.

**Rationale:** The `precedes` relation implies a sequence or dependency where the two participants must be distinct. Therefore, a candidate that is identical to the head entity can be immediately disqualified.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `precedes` Edge

**Signal:** [Positive] — The observed data shows a direct correlation where if `(Head, precedes_inv, Tail)` is true, a `(Head, precedes, Tail)` edge exists in the graph.

**Confidence:** [High] — This pattern correctly identifies all provided correct answers. While it also includes one hard negative, it is the most direct and powerful structural signal available.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head entity have an outgoing `precedes` edge to the Tail entity?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** An edge of type `precedes` exists from the Head to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): The Head `cell function` has the neighbor `- precedes -> \`\_\_molecular function\``. — Hard Negative contrast: The entity dictionary for `cell function` shows no `precedes` edge to `diagnostic procedure`.

**Rationale:** Despite the confusing `_inv` suffix, the empirical evidence from the samples shows that this relation's ground truth is directly manifested as a `precedes` edge from the Head to the Tail. This is the most reliable structural indicator.

### Pattern 3.2: High Neighbor Similarity

**Signal:** [Positive] — Entities connected by this relation are semantically very similar and operate within the same biological context, leading to a large overlap in their graph neighbors.

**Confidence:** [Medium] — This is a strong heuristic that helps differentiate closely related candidates, but the exact threshold for "high" similarity can be soft.

**Verification Type:** [Semantic] — It relies on a quantitative measure (Jaccard similarity) which requires interpretation of a threshold (e.g., >0.8).

**Verification Query:** Is the Jaccard similarity of the neighbor sets of the Head and Tail entities greater than 0.8?

**Where to Check:** The common neighbor overlap statistics provided for the Head and Tail entities.

**Accept if:** The Jaccard similarity score is high (e.g., > 0.8).

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): The Jaccard similarity with `cell function` is 0.921. — Hard Negative contrast: The hard negative `mental process` has a noticeably lower Jaccard similarity of 0.735.

**Rationale:** The high Jaccard similarity indicates that the Head and Tail entities are part of a tightly-knit cluster of concepts that are functionally related. This pattern helps to refine the candidates selected by Pattern 3.1, as candidates with lower similarity are less likely to be correct.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Domain Cohesion

**Signal:** [Positive] — This relation connects functions within a coherent biological hierarchy (e.g., molecular, cellular, organismal). A candidate from a different domain (e.g., cognitive science) is less likely to be correct.

**Confidence:** [Medium] — This requires domain knowledge to distinguish between sub-fields of biology and related sciences, which can be nuanced.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail entities both belong to the same general domain of biological function (e.g., molecular/cellular biology, general physiology), as opposed to a more specialized domain like cognitive science?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of general biological and scientific domain knowledge.

**Accept if:** The Head and Tail entities can be classified within the same broad functional domain.

**Concrete Example:**
- For `[Positive]`: Principle: "The relation connects functions at different scales within the same biological hierarchy." — Correct answer type: `molecular function` is a fundamental component of the hierarchy that includes `cell function`. — Hard Negative contrast: `mental process` relates to cognition, a distinct (though related) domain from the general cellular/physiological focus of `cell function`.

**Rationale:** This pattern provides a semantic fallback to resolve ambiguity when structural and textual signals are not perfectly discriminative. It explains why `mental process`, despite being a "function" and having a `precedes` edge, is a hard negative: it represents a shift in domain from general biology to cognitive science, which is not a typical `precedes` link from `cell function`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Negative] | [High]     | [Deterministic]   | Always apply first; immediately disqualifies reflexive candidates.         |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply; disqualifies candidates of a clearly incorrect semantic type. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The primary structural evidence for a candidate's validity.                |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | A strong textual check for the required semantic type ("function").        |
| 5    | 3.2        | [Positive] | [Medium]   | [Semantic]        | To rank or filter candidates that pass pattern 3.1.                        |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a final check to resolve ambiguity between closely related candidates.  |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.3, 2.2) should be used first to prune the search space. Then, the primary positive structural pattern (3.1) should be used to identify the strongest candidates. The remaining patterns (2.1, 3.2, 4.1) serve to confirm, rank, and resolve ambiguities among the candidates that pass the initial checks.

**Priority rationale:**

- **Pattern 2.3 (Non-Reflexive Condition)** is ranked first because it is an absolute, deterministic disqualifier with the highest precision.
- **Pattern 2.2 (Disqualifying Entity Type Keywords)** is ranked second as another high-precision, deterministic filter that removes categorically incorrect candidates based on name.
- **Pattern 3.1 (Direct `precedes` Edge)** is ranked third because it is the most direct and powerful piece of positive structural evidence, even if it's not perfectly precise on its own. Its presence is nearly a requirement.
- **Pattern 2.1 (Required Entity Type Suffix)** is ranked next as a strong textual correlate to Pattern 3.1. It confirms the candidate is of the correct type, but the structural edge in 3.1 is more direct evidence of the specific relationship.
- **Pattern 3.2 (High Neighbor Similarity)** is a secondary, semantic pattern used to refine the candidate set from 3.1. It's good for ranking but less precise than a direct edge check.
- **Pattern 4.1 (Semantic Domain Cohesion)** is ranked last as it requires external domain knowledge and is most useful as a tie-breaker when structural and textual signals are ambiguous (as with the `mental process` hard negative).