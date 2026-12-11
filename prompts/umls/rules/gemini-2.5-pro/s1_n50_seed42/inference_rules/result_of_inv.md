# Relation Analysis: `result_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a process, phenomenon, or condition that causes or leads to the Head entity. This is the inverse of the `result_of` relation, so a query `(Head, result_of_inv, Tail)` is equivalent to the triple `(Tail, result_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Concept, Attribute, or Result

**Signal:** [Negative] — This pattern identifies candidates that are ontologically incompatible with being a cause or process, such as abstract concepts, measurements, or locations.

**Confidence:** [High] — The `result_of` relation connects causes to effects. Entities that are themselves results, attributes, or abstract concepts are not causes, making this a reliable negative filter.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name, which is a binary check.

**Verification Query:** Does the Tail entity's name contain any of the keywords: "concept", "attribute", "result", "junction", or "space"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity's name contains one of the following substrings: "concept", "attribute", "result", "junction", "space".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`qualitative concept`): The name contains the disqualifying keyword "concept". — Correct answer contrast: Correct answers like `neoplastic process` or `organism function` do not contain these keywords. Other hard negatives captured include `clinical attribute`, `laboratory or test result`, and `body space or junction`.

**Rationale:** The `result_of_inv` relation implies the Tail is a cause or process. Entities whose names identify them as abstract concepts, attributes of other entities, or the results of measurements are ontologically distinct from causal processes and can be confidently excluded.

### Pattern 2.2: Candidate is a Process, Function, or Condition

**Signal:** [Positive] — The relation `result_of_inv` links a result (Head) to its cause (Tail), which is typically a process, function, dysfunction, disease, or other condition.

**Confidence:** [Medium] — This pattern has high coverage across correct answers, but its precision is limited as some hard negatives (e.g., `cell function`) also match. It serves as a good general heuristic.

**Verification Type:** [Deterministic] — The pattern relies on a straightforward keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain keywords indicative of a process or condition, such as "function", "process", "dysfunction", "abnormality", "syndrome", "disease", "phenomenon", or "effect"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity's name contains one of the keywords listed in the verification query.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): The name contains the keyword "function". — Hard Negative contrast: Hard negatives like `qualitative concept` or `idea or concept` lack any of these keywords, indicating they are not processes or conditions.

**Rationale:** In this biomedical knowledge graph, entity names are strong indicators of their semantic type. Keywords like "process" or "disease" strongly suggest the entity is a dynamic or stative condition capable of causing a result, which aligns with the semantics of the `result_of_inv` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Process of the Head

**Signal:** [Positive] — If the candidate Tail is a known sub-process of the Head, it implies a direct and intimate functional relationship, making a causal link highly probable.

**Confidence:** [High] — This pattern is very precise. In the sample data, it fires for several correct answers and does not fire for the most challenging hard negatives (`cell function`, `acquired abnormality`), making it an excellent discriminator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Tail, process_of, Head)` exist in the knowledge graph?

**Where to Check:** The neighbor list of the Head entity for an incoming `process_of` edge (i.e., `process_of_inv -> Tail`) or the neighbor list of the Tail for an outgoing `process_of` edge.

**Accept if:** The graph contains the triple `(Tail, process_of, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): The dictionary for the Head `genetic function` contains the edge `- process_of_inv -> \`organ or tissue function\``, which is equivalent to `(organ or tissue function, process_of, genetic function)`. — Hard Negative contrast: For the hard negative `cell function`, the dictionary for `genetic function` does not contain a `process_of_inv` edge pointing to it.

**Rationale:** The `process_of` relation signifies a strong part-whole or sub-process relationship. In biological systems, the execution of a sub-process (Tail) directly contributes to and can be seen as "resulting in" the parent process (Head). This structural link is a powerful proxy for a specific kind of causality.

### Pattern 3.2: High Common Neighbor Overlap

**Signal:** [Positive] — Entities that are causally related typically exist in the same biological or conceptual context, and therefore share a significant number of neighboring entities.

**Confidence:** [Low] — While this pattern helps filter out contextually distant candidates (e.g., `qualitative concept`), it is not precise enough to distinguish between closely related correct answers and hard negatives (e.g., `organ or tissue function` vs. `cell function`), which can both have high overlap.

**Verification Type:** [Semantic] — Determining "high" overlap requires setting a threshold on a continuous score (Jaccard similarity), which is an act of interpretation.

**Verification Query:** Is the Jaccard similarity of the 1-hop neighbors of the Head and the Tail candidate above a moderate threshold (e.g., 0.4)?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The Jaccard similarity of the neighbor sets is greater than 0.4.

**Concrete Example:**
- For `[Positive]`: Correct answer (`physiologic function`): Jaccard similarity with the Head `genetic function` is 0.909, indicating they are deeply embedded in the same context. — Hard Negative contrast: The hard negative `qualitative concept` has a Jaccard similarity of only 0.086, as its neighbors are related to research and evaluation, not biological functions.

**Rationale:** High Jaccard similarity is a general indicator of semantic relatedness. For a causal relationship to exist, the cause and effect must be related. This pattern uses shared context as a proxy for relatedness, providing a useful but coarse signal.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided textual and structural patterns are sufficiently powerful to model this relation. The textual patterns effectively capture the ontological constraints (a cause must be a process/event, not an attribute/concept), while the structural patterns identify specific, observable relationships (`process_of`) and general contextual similarity. A separate general knowledge pattern would be redundant with these more direct signals.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | First-pass filter to eliminate ontologically invalid candidates.           |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Primary positive signal; check for a direct `process_of` structural link.  |
| 3    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | Broader positive signal when Pattern 3.1 does not fire.                    |
| 4    | 3.2        | [Positive] | [Low]      | [Semantic]        | Fallback signal based on general contextual similarity.                    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-confidence negative filter that can quickly eliminate a class of incorrect candidates based on fundamental ontological principles, greatly reducing the search space.
- **Pattern 3.1** is ranked second because it is a very high-precision, deterministic positive pattern. The `(Tail, process_of, Head)` structure is a strong, specific indicator of the kind of causal relationship `result_of_inv` represents, and it successfully distinguishes very similar correct and incorrect candidates.
- **Pattern 2.2** is ranked third as a fallback positive signal. It has broader coverage than 3.1 but lower precision. It correctly identifies the general *type* of entity that can be a cause, which is useful when the more specific `process_of` link is not present.
- **Pattern 3.2** is ranked last because it is the least precise. While high neighbor overlap is a necessary condition for this relation, it is not sufficient, as demonstrated by hard negatives with high Jaccard scores. It serves as a final, weak confirmation of contextual relevance.