# Relation Analysis: `dealsWith_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity has a trade or diplomatic relationship with the Head entity, corresponding to the base relation `(Tail, dealsWith, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Exclusion of Existing `dealsWith` Partner

**Signal:** [Negative] — This pattern identifies candidates that already have a `dealsWith` relationship in the opposite direction, which appears to be a strong exclusion criterion in this dataset.

**Confidence:** [High] — This pattern correctly identifies and filters four out of five hard negatives in the sample case, while not firing on the correct answer.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between two entities.

**Verification Query:** Does the Head have an existing `dealsWith` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing `dealsWith` edges.

**Accept if:** An edge of the form `(Head, dealsWith, Tail)` is found in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Tanzania`): In the `Rwanda` entity's dictionary entry: "- dealsWith -> `Tanzania`" — Correct answer contrast: The `Rwanda` entity's dictionary entry has no `dealsWith` edge pointing to the correct answer `Burundi`.

**Rationale:** The `dealsWith` relation in this graph is directed and not always symmetric. If `(Head, dealsWith, Tail)` already exists, the inverse `(Tail, dealsWith, Head)` (which is what `(Head, dealsWith_inv, Tail)` represents) is unlikely to also be true. This pattern effectively filters out candidates that a model might confuse due to the apparent symmetry of the "deals with" concept.

### Pattern 3.2: Geographic Neighbor

**Signal:** [Positive] — This pattern suggests that countries are more likely to have significant dealings with their immediate geographic neighbors.

**Confidence:** [Medium] — The correct answer is a neighbor, but so are several hard negatives. However, this signal successfully filters out non-neighboring candidates, making it a useful, albeit not perfectly precise, indicator.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a `hasNeighbor` edge.

**Verification Query:** Does the Tail have a `hasNeighbor` edge pointing to the Head?

**Where to Check:** The Tail entity's list of outgoing `hasNeighbor` edges.

**Accept if:** An edge of the form `(Tail, hasNeighbor, Head)` is found in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Burundi`): "- hasNeighbor -> `Rwanda`" — Hard Negative contrast: The `Central African Republic` entity's dictionary entry does not list `Rwanda` as a neighbor.

**Rationale:** International relations, particularly trade, are often strongest between countries that share a border due to logistical and historical ties. While not all partners are neighbors, the presence of a `hasNeighbor` edge is a strong positive signal.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with an existing `dealsWith` link. |
| 2    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to remaining candidates to favor those that are geographic neighbors.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a highly precise negative filter. It identifies a common error mode where a model incorrectly assumes symmetry for the `dealsWith` relation. Applying this first removes the most confusing hard negatives with high confidence.
- **Pattern 3.2 is ranked second**. It provides a strong positive signal based on geographic proximity. After the most likely incorrect candidates are filtered out by Pattern 3.1, this pattern helps to promote the correct candidate from the remaining options. In the sample case, it correctly distinguishes the answer `Burundi` from the hard negative `Central African Republic`, both of which pass the filter of Pattern 3.1.