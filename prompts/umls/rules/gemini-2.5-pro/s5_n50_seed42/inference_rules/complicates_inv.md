# Relation Analysis: `complicates_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a biological function, process, or condition) is made more complex, severe, or difficult to manage by the Tail (a substance, procedure, or another condition). This is the inverse of the `complicates` relation, meaning `(Tail, complicates, Head)` is the underlying assertion.

---

## 2. Textual Patterns

### Pattern 2.1: Self-Complication

**Signal:** [Negative] — An entity cannot logically complicate itself.

**Confidence:** [High] — This is a logical contradiction; if the candidate is the same as the head, it must be incorrect.

**Verification Type:** [Deterministic] — This is a simple string comparison of entity names.

**Verification Query:** Is the Tail entity identical to the Head entity?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Tail entity name is the same as the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): In Sample 4, for the query `(pathologic function, complicates_inv, ?)`, `pathologic function` is listed as a hard negative. — Correct answer contrast: All correct answers are distinct entities from the head (e.g., `pharmacologic substance` is not `pathologic function`).

**Rationale:** The relation `complicates` implies a relationship between two distinct entities. An entity cannot complicate itself in this framework. This pattern serves as a basic sanity check.

---

## 3. Structural Patterns

### Pattern 3.1: Non-Complicator Entity

**Signal:** [Negative] — If a candidate entity is never observed to complicate anything in the graph, it is unlikely to be the correct source of a `complicates` relation.

**Confidence:** [High] — The absence of any outgoing `complicates` edges is a strong indicator that the candidate entity does not belong to the class of "complicators".

**Verification Type:** [Deterministic] — This pattern relies on checking for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have zero outgoing `complicates` edges in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains no edges of the type `complicates`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid`): The neighbor list for `lipid` shows relations like `affects`, `causes`, and `interacts_with`, but contains no `- complicates -> ...` edges. — Correct answer contrast: For the same query (Sample 1), the correct answer `enzyme` has 15 outgoing `complicates` edges, such as `- complicates -> \`\_\_acquired abnormality\``.

**Rationale:** The `complicates_inv` relation requires the Tail to be the subject of a `complicates` triple. Entities that act as subjects for this relation form a distinct class. If a candidate is not in this class (i.e., has no outgoing `complicates` edges), it is a very strong signal that it is not a valid answer. This effectively filters out many incorrect entity types.

### Pattern 3.2: Hypernym Complication

**Signal:** [Positive] — If the Tail is known to complicate a general category to which the Head belongs, it is a strong candidate.

**Confidence:** [High] — This represents a logical deductive path: if a substance complicates a general function (e.g., `physiologic function`), it is very likely to complicate a specific type of that function (e.g., `mental process`).

**Verification Type:** [Deterministic] — This pattern involves checking for the presence of two specific edges in the graph.

**Verification Query:** Does the Tail have an outgoing `complicates` edge to an entity `X`, where `X` is a direct hypernym of the Head (i.e., the Head has an `isa` edge to `X`)?

**Where to Check:** The Tail's outgoing `complicates` edges and the Head's outgoing `isa` edges.

**Accept if:** The Tail's neighbor list contains an edge `- complicates -> \`\_\_X\`` AND the Head's neighbor list contains an edge `- isa -> \`\_\_X\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): In Sample 2, for the query `(congenital abnormality, complicates_inv, ?)`, the candidate `immunologic factor` has the edge `- complicates -> \`\_\_anatomical abnormality\``. The head `congenital abnormality` has the edge `- isa -> \`\_\_anatomical abnormality\``. — Hard Negative contrast: For the same query, the hard negative `neoplastic process` has outgoing `complicates` edges, but none to `anatomical abnormality`, so the pattern does not fire.

**Rationale:** This pattern formalizes a common form of reasoning in ontologies. It provides a precise structural path that connects the Tail to the Head via a shared, more general concept. It is highly effective at identifying plausible candidates that have passed the initial negative filters. While it may not distinguish between all correct answers and model-hard negatives (which often also satisfy this pattern), its presence is a strong positive signal.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided structural patterns are very strong and cover the majority of cases with high confidence. The remaining ambiguity, particularly with "model-hard" negatives that are plausible answers in their own right, suggests that the KG is either incomplete or that the distinctions are too subtle to be captured by a general rule. Over-engineering a general knowledge pattern to resolve these specific cases would likely not be robust. The structural patterns provide the most reliable and generalizable signals.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first as a basic sanity check.                                |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply to all candidates to filter out entire classes of incorrect entities. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to remaining candidates to find strong evidence for a connection.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is an absolute logical constraint. If a candidate is identical to the head, it is definitively wrong. Its precision is 100%.
- **Pattern 3.1** is ranked second. It is a highly precise negative filter that disqualifies candidates that do not belong to the structural class of "complicators". This single rule effectively prunes a large portion of the search space and explains many of the hard negatives across all samples.
- **Pattern 3.2** is ranked last. It is a powerful positive pattern for identifying strong candidates among those that survive the initial filters. However, it is ranked below the negative filters because its role is to find evidence *for* a candidate, whereas the primary goal is to first eliminate what is clearly *wrong*. Multiple candidates, including some hard negatives, may satisfy this pattern, so it is best used for scoring and ranking rather than absolute filtering.