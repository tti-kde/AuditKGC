# Relation Analysis: `prevents_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a medical intervention (e.g., a substance, procedure, or device) that prevents the Head, which is an undesirable medical condition or pathological process. This is the inverse of the `prevents` relation, meaning `(Tail, prevents, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Medical Intervention

**Signal:** [Positive] — This is the core semantic of a preventing agent; it must be an intervention like a drug, device, or procedure.

**Confidence:** [High] — Correct answers consistently fall into the category of medical interventions.

**Verification Type:** [Semantic] — This requires interpreting the entity's role (e.g., as a drug, device, or procedure) from its name or description, not just matching a single keyword.

**Verification Query:** Does the Tail's name or definition describe it as a pharmacologic substance, medical device, or a therapeutic/preventive procedure?

**Where to Look:** The Tail's name and definition.

**Accept if:** The name or definition contains keywords like "pharmacologic", "antibiotic", "drug", "device", "therapeutic", or "preventive procedure", or otherwise describes an entity used for medical treatment or prevention.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): "The name itself contains 'preventive' and 'therapeutic', clearly identifying it as a medical intervention." — Hard Negative contrast: `hazardous or poisonous substance` is described as causing "death, injury or harm", the opposite of a helpful intervention.

**Rationale:** The `prevents` relation connects an intervention to a condition. Therefore, the Tail in a `prevents_inv` query must be an entity capable of acting as an intervention. This pattern identifies candidates that match this fundamental type constraint.

### Pattern 2.2: Tail is a Pathological Condition

**Signal:** [Negative] — An entity that is itself a disease, injury, or dysfunction is unlikely to be the agent that prevents another one.

**Confidence:** [High] — Pathological conditions are outcomes to be prevented, not the agents of prevention. This is a reliable exclusion criterion.

**Verification Type:** [Semantic] — Identifying a "pathological condition" requires understanding the meaning of terms like "injury," "disease," or "dysfunction."

**Verification Query:** Does the Tail's name or definition identify it as a disease, disorder, injury, poisoning, or other pathological condition?

**Where to Look:** The Tail's name and definition.

**Accept if:** The name or definition contains keywords like "injury", "poisoning", "disease", "syndrome", "dysfunction", "neoplasm", or "pathologic".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`injury or poisoning`): "The name 'injury or poisoning' explicitly identifies the entity as a pathological condition, making it an unsuitable candidate for a preventing agent." — Correct answer contrast: `medical device` is defined as a tool "intended to be used for medical purposes," not a condition itself.

**Rationale:** This pattern acts as a strong filter. The `prevents` relation has a clear directionality from an intervention to a problem. If a candidate is itself a problem, it is on the wrong side of the relation and should be excluded.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrent `treats` Relation

**Signal:** [Positive] — An entity that treats a condition is often also capable of preventing it, indicating a strong semantic overlap.

**Confidence:** [High] — The `treats` and `prevents` relations are frequently coupled in medical contexts. The presence of a `treats` edge is a strong indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head have a `treats_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list for an incoming `treats` edge from the Tail (which appears as a `treats_inv` edge from the Head's perspective).

**Accept if:** An edge `(Head, treats_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): In Sample 1, for Head `cell or molecular dysfunction`, `pharmacologic substance` is a correct answer and has an existing `treats_inv` relation. This corresponds to the edge `- treats -> \`cell or molecular dysfunction\`` in the `pharmacologic substance` dictionary entry. — Hard Negative contrast: In Sample 1, the hard negative `hazardous or poisonous substance` does not have a `treats_inv` relation with the head, and its dictionary entry shows no outgoing `treats` edge to `cell or molecular dysfunction`.

**Rationale:** In medicine, the same intervention can often be used both to treat an existing condition and to prevent a future one. This strong correlation makes the existence of a `(Tail, treats, Head)` edge a powerful positive signal for the `(Tail, prevents, Head)` relation.

### Pattern 3.2: Known Preventive Agent

**Signal:** [Positive] — An entity that is already known to prevent other conditions is a plausible candidate for preventing the current Head condition.

**Confidence:** [High] — This indicates the candidate belongs to the class of "preventive agents," making it a highly relevant candidate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of any outgoing `prevents` edge from the candidate Tail.

**Verification Query:** Does the Tail have any outgoing `prevents` edges to any other entity?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one outgoing `prevents` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`drug delivery device`): The dictionary entry for `drug delivery device` shows several outgoing `prevents` edges, such as `- prevents -> \`experimental model of disease\``. — Hard Negative contrast: The dictionary entry for the hard negative `hazardous or poisonous substance` (from Sample 1, 2, 3, etc.) shows no outgoing `prevents` edges, indicating it is not known as a preventive agent in this graph.

**Rationale:** This pattern identifies candidates that have already been established as having a preventive function. While it doesn't guarantee they prevent the *specific* Head entity, it dramatically narrows the field to relevant entity types, providing a strong contrast with entities that have no such function (e.g., poisons, biological parts).

---

## 4. General Knowledge Patterns

### Pattern 4.1: External Intervention vs. Internal Component

**Signal:** [Positive] — This pattern favors candidates that are external interventions over those that are endogenous components or basic nutrients.

**Confidence:** [Medium] — While generally true, the line can blur (e.g., vitamins for deficiency diseases). It serves as a good heuristic when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and biological knowledge, is the Tail an external intervention (e.g., a manufactured drug, a medical device, a defined procedure) rather than a fundamental biological component or a standard nutrient?

**Where to Apply:** The Tail's name and definition, interpreted with domain knowledge about medicine and biology.

**Accept if:** The Tail is an entity that is administered to or applied to a biological system for a specific therapeutic or preventive purpose, rather than being an intrinsic part of that system or a basic requirement for its normal function.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical prevention typically involves an external action or agent applied to a system." — Correct answer type: `medical device` is a manufactured object applied externally or implanted. `pharmacologic substance` is a compound administered to the system. — Hard Negative contrast: `receptor` is an endogenous part of a cell's machinery; it is not an external intervention. `vitamin` is an essential nutrient, and while its absence causes disease, it's not typically classified as a preventive "intervention" in the same way as a drug.

**Rationale:** This pattern captures a key aspect of the medical concept of "prevention." It helps distinguish between active, targeted interventions (correct answers) and passive, intrinsic biological components or nutrients (common hard negatives like `receptor` or `vitamin`), which are not "agents" of prevention in the same way. It is useful when textual or structural signals are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | High       | Semantic          | Always apply first to filter out candidates that are themselves pathologies. |
| 2    | 3.2        | [Positive] | High       | Deterministic     | Apply to check if the candidate is a known preventive agent.               |
| 3    | 3.1        | [Positive] | High       | Deterministic     | Apply to check for the closely related `treats` relation.                  |
| 4    | 2.1        | [Positive] | High       | Semantic          | Apply to confirm the candidate is a medical intervention by type.          |
| 5    | 4.1        | [Positive] | Medium     | Semantic          | Use as a fallback to distinguish interventions from natural components.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2):** This is a high-precision negative filter. Eliminating candidates that are themselves problems is a very reliable first step that significantly reduces the search space.
- **Rank 2 (Pattern 3.2):** This structural pattern is highly precise. An entity that is already known to `prevent` other things is an extremely strong candidate, and this signal cleanly separates interventions from non-interventions in the sample data.
- **Rank 3 (Pattern 3.1):** The co-occurrence with `treats` is another powerful structural signal. It's ranked slightly below 3.2 because an agent might treat a condition without being used preventively, but the overlap is still very strong.
- **Rank 4 (Pattern 2.1):** This semantic check on the candidate's type is fundamental but broader than the structural patterns. It's ranked lower because structural evidence of function (`prevents` or `treats`) is more specific than a general type classification.
- **Rank 5 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the most abstract and serves as a final check when more concrete textual and structural signals are insufficient or ambiguous.