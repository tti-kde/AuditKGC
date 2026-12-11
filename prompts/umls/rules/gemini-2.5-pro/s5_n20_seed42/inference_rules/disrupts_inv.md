# Relation Analysis: `disrupts_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is disrupted by the Tail entity. This is the inverse of the `disrupts` relation, meaning the Tail is an agent or substance that causes a disruption in the Head, which is a biological structure, process, or function.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Agent or Substance

**Signal:** [Positive] — This pattern identifies candidates that are semantically capable of performing the "disrupt" action.

**Confidence:** [High] — The names and descriptions of substances or agents are typically explicit about their active nature, making this a reliable indicator.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine if it represents an active agent, not just matching keywords.

**Verification Query:** Does the Tail's name or description identify it as a substance, factor, or agent known to be biologically active or capable of causing harm/change?

**Where to Look:** The Tail entity's name and description. Look for keywords like "substance", "active", "drug", "poison", "factor", "hormone", "enzyme", "antibiotic", "vitamin", or descriptions of action.

**Accept if:** The Tail is described as an active agent or substance.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Hard Negative contrast: `body space or junction` is described as a "multiprotein junctional complex," a static structure, not an active substance.

**Rationale:** The `disrupts` relation implies an action. Therefore, the subject of this action (the Tail in `disrupts_inv`) must be an entity capable of acting, typically a substance or a process. Entities that are static structures or states are not plausible candidates.

### Pattern 2.2: Tail is a Static Structure or State of Being

**Signal:** [Negative] — This pattern identifies candidates that are semantically incapable of being the agent of disruption, as they represent states, conditions, or static parts.

**Confidence:** [High] — Entities named as "abnormality," "structure," or "space" are fundamentally different from active agents and can be reliably excluded.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to classify it as a static condition or structure.

**Verification Query:** Does the Tail's name or description identify it as a static anatomical part, a condition, a defect, or an abnormality?

**Where to Look:** The Tail entity's name and description. Look for keywords like "abnormality", "defect", "structure", "space", "junction", or descriptions of a state rather than an action.

**Accept if:** The Tail is described as a static structure, condition, or state.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): "Ebstein's anomaly is a congenital heart defect..." — Correct answer contrast: `vitamin` is described as an "organic molecule" and "essential micronutrient," an active substance involved in metabolism.

**Rationale:** An entity that is itself a state, condition, or static structure (e.g., a defect, a body part) is the *result* or *location* of processes, not the active agent of disruption in this context. This provides a strong basis for exclusion.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `disrupts` Edges

**Signal:** [Positive] — The existence of outgoing `disrupts` edges indicates the candidate is a known agent of disruption in the knowledge graph.

**Confidence:** [High] — This is the most direct structural evidence that a candidate can perform the `disrupts` action. All correct answers in the samples exhibit this property.

**Verification Type:** [Deterministic] — The check involves a simple lookup for a specific edge type in the candidate's adjacency list.

**Verification Query:** Does the Tail entity have one or more outgoing `disrupts` edges in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail contains at least one entry of the form `- disrupts -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- disrupts -> \`\_\_cell function\`` — Hard Negative contrast: The `anatomical abnormality` entity's neighbor list has no outgoing `disrupts` edges; its top relations are `causes_inv`, `affects`, `result_of`, etc.

**Rationale:** If an entity is already known to disrupt other entities in the graph, it is a highly plausible candidate for disrupting the current Head. This pattern leverages the existing knowledge of the candidate's functional role.

### Pattern 3.2: Tail is a Known Target of Disruption

**Signal:** [Negative] — An entity that is a known target of disruption (i.e., has incoming `disrupts` edges) is less likely to be an agent of disruption itself.

**Confidence:** [Medium] — While an entity could theoretically be both a disruptor and be disrupted, in this dataset, entities are more clearly separated into agents vs. targets. This serves as a strong negative heuristic.

**Verification Type:** [Deterministic] — This is a direct check for the presence of the `disrupts_inv` relation in the candidate's neighbor list.

**Verification Query:** Does the Tail entity have one or more `disrupts_inv` edges in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail contains at least one entry of the form `- disrupts_inv -> ...`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`embryonic structure`): `- disrupts_inv -> \`\_\_antibiotic\`` — Correct answer contrast: The `antibiotic` entity's neighbor list does not contain any `disrupts_inv` edges; it has outgoing `disrupts` edges instead.

**Rationale:** This pattern identifies entities that are established in the graph as *targets* of disruption. Such entities are typically biological structures or functions, not the active agents that disrupt them, making them poor candidates for the Tail role.

### Pattern 3.3: Tail is a Consequence of Other Processes

**Signal:** [Negative] — The presence of incoming edges like `causes_inv` or `result_of` suggests the candidate is an effect or outcome, not a causal agent.

**Confidence:** [Medium] — This is a strong indicator that the entity is a passive result rather than an active cause, but the interpretation of these relations can be broad.

**Verification Type:** [Semantic] — While checking for the edge is deterministic, the conclusion relies on the semantic meaning of relations like `result_of`.

**Verification Query:** Does the Tail entity have `causes_inv` or `result_of` as one of its top incoming relations?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail contains entries like `- causes_inv -> ...` or `- result_of -> ...`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`congenital abnormality`): `- result_of -> \`\_\_disease or syndrome\`` — Correct answer contrast: The `hormone` entity's neighbor list shows it as a cause (outgoing `disrupts`, `causes`) rather than a result.

**Rationale:** Entities that are primarily defined as the results or consequences of other processes or diseases are semantically inconsistent with the role of a primary disrupting agent. This structural footprint is a strong negative signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Agent of Biological Change

**Signal:** [Positive] — This pattern applies domain knowledge to classify the Tail as a plausible agent of disruption, even when KG signals are sparse.

**Confidence:** [Medium] — This relies on general domain knowledge which is powerful but less precise than direct evidence from the graph. It's a crucial fallback for poorly described or disconnected entities.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological and pharmacological knowledge, is the Tail entity a type of substance (e.g., drug, toxin, nutrient) or event (e.g., injury) known to cause physiological or structural changes in a biological system?

**Where to Apply:** The Tail entity's name and type. This pattern invokes external knowledge about biological categories.

**Accept if:** The Tail can be classified as an exogenous or endogenous substance with biological activity, or a pathological event.

**Concrete Example:**
- For `[Positive]`: Principle: "Active chemical substances or physical events are the primary agents that disrupt biological systems." — Correct answer type: `vitamin` is a known class of essential micronutrients that can cause disruptions in deficiency or excess. — Hard Negative contrast: `anatomical abnormality` is a state of being (a structural defect), not an active agent that causes disruption. It is a result of disruption, not the cause itself.

**Rationale:** This pattern captures the fundamental ontological distinction between agents and patients/targets in a biological context. It provides a robust prior for what constitutes a valid Tail for `disrupts_inv`, which is essential when textual or structural data is incomplete or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A candidate with `disrupts` edges is highly likely.    |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply as a strong filter. Excludes static structures and states.           |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply as a strong structural filter. Excludes known targets of disruption. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | The primary positive signal when 3.1 is absent. Identifies active agents.  |
| 5    | 3.3        | [Negative] | [Medium]   | [Semantic]        | A secondary structural filter to exclude entities that are outcomes.       |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback using domain knowledge when KG signals are sparse or conflicting. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most direct, high-precision, and deterministic structural evidence that a candidate can perform the required action.
- **Pattern 2.2** is ranked second as a powerful and high-confidence negative filter based on the semantic type of the candidate, which is often obvious from its name or description.
- **Pattern 3.2** is ranked third. It is another strong, deterministic negative filter based on a clear structural role (`disrupts_inv`) that is antithetical to the required agent role.
- **Pattern 2.1** is the primary positive semantic pattern. It's ranked below the top filters because identifying a negative constraint is often more decisive than finding supporting positive evidence.
- **Pattern 3.3** is a useful but more general negative structural pattern than 3.2, so it is ranked lower.
- **Pattern 4.1** is ranked last as it relies on general knowledge outside the KG, making it the appropriate fallback when direct evidence is insufficient.