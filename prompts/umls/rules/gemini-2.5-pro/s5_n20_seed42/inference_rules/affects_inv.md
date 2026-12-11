# Relation Analysis: `affects_inv`

## 1. Basic Properties

**Core Meaning:** The relationship `(Head, affects_inv, Tail)` means that the Tail entity has an effect on the Head entity. This is the inverse of the `affects` relation, so it is equivalent to `(Tail, affects, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Agent

**Signal:** [Positive] — This is a positive signal because entities that `affect` others are typically active agents (substances, procedures, conditions), and their descriptions often explicitly state this role.

**Confidence:** [High] — The definitions of substances, procedures, and diseases consistently describe their capacity to act upon or change biological systems, which strongly aligns with the `affects` relation.

**Verification Type:** [Semantic] — This requires interpreting the definition to understand the entity's role, as there isn't a single keyword that covers all cases.

**Verification Query:** Does the Tail's definition describe it as a substance, procedure, or condition that actively causes changes, interacts with, or has a biological function in an organism?

**Where to Look:** The Tail's entity definition.

**Accept if:** The definition contains phrases indicating an active role, such as "biologically active," "causes injury or harm," "active against," "signaling molecule," "fights infections," or describes it as a drug, poison, or procedure.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms, usually by chemical reaction or other activity on the molecular scale..." — Hard Negative contrast: The definition for `pathologic function` ("In mathematics, a pathological phenomenon is one whose properties are considered atypically bad or counterintuitive...") describes a mathematical concept, not a biologically active agent, making it an unlikely candidate to `affect` a biological process.

**Rationale:** The core meaning of `(Tail, affects, Head)` is that the Tail is an actor and the Head is the patient. This pattern directly verifies if the Tail's described nature is consistent with being an "actor" in a biological context. It is particularly effective at filtering out candidates that are abstract or from unrelated domains.

---

## 3. Structural Patterns

### Pattern 3.1: Specific Causal/Interaction Link

**Signal:** [Positive] — This is a positive signal because relations like `causes`, `complicates`, and `disrupts` are more specific types of the general `affects` relation.

**Confidence:** [High] — If the graph already states that the Tail causes, complicates, or disrupts the Head, it is almost certain that the Tail also affects the Head.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicitly defined edges in the graph.

**Verification Query:** Does the Tail have an outgoing `causes`, `complicates`, or `disrupts` edge to the Head?

**Where to Check:** Existing edges between the Tail and the Head. This can be found by checking the Head's `_inv` relations in the sample data (e.g., `causes_inv`, `complicates_inv`).

**Accept if:** An edge `(Tail, causes, Head)`, `(Tail, complicates, Head)`, or `(Tail, disrupts, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neuroreactive substance or biogenic amine` for head `experimental model of disease`): The sample data shows this candidate has existing relations `causes_inv` and `complicates_inv` with the Head. The `causes_inv` relation corresponds to the edge `(neuroreactive substance or biogenic amine, causes, experimental model of disease)`. — Hard Negative contrast: For the query `(mental process, affects_inv, ?)`, the hard negative `pathologic function` does not have a `causes`, `complicates`, or `disrupts` link to the `mental process` head, making it less likely.

**Rationale:** This pattern leverages semantic hierarchy. `causes`, `complicates`, and `disrupts` are hyponyms of `affects`. The presence of a more specific relationship is extremely strong evidence for the more general one. While this pattern also fires for some hard negatives, its precision is very high across the samples.

### Pattern 3.2: Shared `affects` Targets

**Signal:** [Positive] — This is a positive signal because if two entities (Tail and Head) both affect a common set of other entities, they are likely operating in the same biological context, which increases the chance they interact directly.

**Confidence:** [Low] — This pattern indicates correlation, not causation. It has high coverage and appears in most correct answers, but it also fires for nearly all hard negatives, giving it low discriminative power on its own.

**Verification Type:** [Deterministic] — This pattern checks for a specific graph structure (a V-shape) involving `affects` edges.

**Verification Query:** Do the Head and the Tail both have outgoing `affects` edges to at least one common entity?

**Where to Check:** The outgoing `affects` edges from both the Head and the Tail in their respective dictionary entries.

**Accept if:** There exists an entity `Z` such that the graph contains both `(Head, affects, Z)` and `(Tail, affects, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`steroid` for head `mental process`): The dictionary shows `steroid` has an edge `- affects -> \`\_\_disease or syndrome\`` and `mental process` also has an edge `- affects -> \`\_\_disease or syndrome\``. — Hard Negative contrast: For the same query, the hard negative `pathologic function` also shares `affects` targets like `disease or syndrome` with `mental process`. This demonstrates the pattern's low precision.

**Rationale:** This pattern identifies entities that are functionally related by co-occurrence. While not a strong primary signal for `affects`, its near-universal presence in correct answers makes it a useful confirmation or a weak signal when no other patterns fire. It establishes a baseline of relevance.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Avoids Tautological or Overly Broad Relations

**Signal:** [Negative] — This is a negative signal because a highly general or abstract category is not typically said to "affect" a more specific member of that category; their relationship is better described by `isa` or `part_of`.

**Confidence:** [Medium] — This pattern helps prune hard negatives that are ontologically too close or too general to the head, which is a common failure mode. However, it requires careful domain reasoning to apply correctly.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain perspective, would the statement 'Tail affects Head' be considered tautological, overly broad, or better described by a more specific structural relationship like `isa` or `process_of`?

**Where to Apply:** Apply this reasoning when the Tail appears to be a super-category or a defining component of the Head.

**Accept if:** The Tail is a broad category that encompasses the Head (e.g., Tail is `biologic function`, Head is `genetic function`), or if the relationship is so intrinsic that `affects` is an uninformative descriptor.

**Concrete Example:**
- For `[Negative]`: Principle: "A general category does not 'affect' a specific sub-category; their relationship is one of classification." — Hard Negative type: `biologic function` is a hard negative for the head `genetic function`. `genetic function` is a type of `biologic function`, so stating the former `affects` the latter is not a meaningful assertion in the way an external substance would. — Correct answer contrast: `hazardous or poisonous substance` is an external agent. Its effect on `genetic function` (e.g., as a mutagen) is a specific, non-tautological interaction.

**Rationale:** This pattern captures an important aspect of modeling: choosing the most precise and informative relation. The `affects` relation implies an interaction, which is often less meaningful between a category and its instance. This helps filter candidates that are "too close" to the head ontologically, a common characteristic of hard negatives in this dataset.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. The presence of a specific causal link is the best evidence. |
| 2    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply as a high-precision filter to prune candidates that are too broad or tautological. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when direct structural links are absent to verify the Tail is a plausible "actor". |
| 4    | 3.2        | [Positive] | [Low]      | [Deterministic]   | Use as a low-confidence confirmation or tie-breaker if other signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it relies on existing, high-precision structural information. If the graph already contains a more specific causal link (`causes`, `complicates`, `disrupts`), the more general `affects` relation is almost certainly true.
- **Pattern 4.1** is ranked second. As a negative pattern, it acts as a powerful filter. It addresses a key source of hard negatives: entities that are ontologically too close to the head. Pruning these candidates early is highly effective.
- **Pattern 2.1** is ranked third. It provides a robust semantic check on the nature of the Tail entity. It's crucial when direct structural links (Pattern 3.1) are missing and serves as a strong positive signal based on the entity's fundamental role.
- **Pattern 3.2** is ranked last because it has the lowest precision. While it indicates that the Head and Tail are in the same functional neighborhood, it does not strongly discriminate between correct answers and hard negatives. It is best used as a weak piece of supporting evidence.