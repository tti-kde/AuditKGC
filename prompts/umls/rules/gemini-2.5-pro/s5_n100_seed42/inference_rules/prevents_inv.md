# Relation Analysis: `prevents_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an intervention, substance, or procedure that prevents the Head entity, which is typically a negative health outcome, disease, or pathological process. This is the inverse of the `prevents` relation, meaning `(Tail, prevents, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Therapeutic or Preventive Agent

**Signal:** [Positive] — This pattern identifies candidates that are explicitly defined as medical interventions, which is the correct ontological category for an entity that prevents a disease or condition.

**Confidence:** [High] — An entity's definition as a therapeutic or medical agent is a strong indicator of its function.

**Verification Type:** [Semantic] — This requires interpreting the definition, as the exact wording can vary.

**Verification Query:** Does the Tail's name or definition contain keywords indicating it is a medical intervention, such as "therapeutic", "preventive", "medical", "drug", "medication", or "treatment"?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains terms that classify the entity as a medical intervention, drug, or device.

**Concrete Example:**
- For `[Positive]`: Correct answer (`medical device`): "A medical device is any device intended to be used for medical purposes." — Hard Negative contrast: The definition for `hazardous or poisonous substance` ("poisons are substances that cause death, injury or harm") lacks any indication of therapeutic or medical purpose.

**Rationale:** The `prevents` relation connects an agent of intervention to a condition. Entities defined as medical or therapeutic agents fit this role perfectly. This pattern effectively filters for candidates of the correct semantic type.

### Pattern 2.2: Tail is a Harmful Substance or Negative Outcome

**Signal:** [Negative] — This pattern identifies candidates that are explicitly defined as causing harm or being a negative state, which is the opposite of a preventive agent.

**Confidence:** [High] — An explicit definition of causing harm is a very strong disqualifier for a preventive role.

**Verification Type:** [Semantic] — This requires interpreting the definition to identify terms related to harm or negative outcomes.

**Verification Query:** Does the Tail's name or definition describe it as a poison, injury, hazard, or a substance that causes harm?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains terms like "poison", "injury", "harm", "hazardous", or "causes death".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "poisons are substances that cause death, injury or harm to organisms" — Correct answer contrast: The definition for `medical device` ("any device intended to be used for medical purposes") describes a beneficial purpose, not a harmful one.

**Rationale:** By definition, something that prevents a negative outcome should not itself be defined as a source of harm. This pattern provides a strong, high-precision signal to exclude candidates that are ontologically opposed to the `prevents` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Preventive Agent

**Signal:** [Positive] — If a candidate is already known to prevent other conditions, it is highly likely to be a preventive agent in general, making it a strong candidate.

**Confidence:** [High] — The presence of existing `prevents` edges is the most direct structural evidence that a candidate belongs to the class of preventive agents.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail entity have at least one outgoing `prevents` edge to any other entity in the knowledge graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains one or more lines starting with `prevents ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`medical device`): `- prevents -> \`cell or molecular dysfunction\`` — Hard Negative contrast: The neighbor list for `hazardous or poisonous substance` contains no outgoing `prevents` edges; its edges are primarily `causes`, `complicates`, and `disrupts`.

**Rationale:** This pattern leverages the graph structure to identify entities that have a demonstrated function of prevention. While the specific `(Tail, prevents, Head)` edge is held out, the presence of other `prevents` edges for the Tail is a powerful and reliable indicator.

### Pattern 3.2: Tail is a Known Therapeutic Agent

**Signal:** [Positive] — Entities that treat conditions are often also used to prevent them, and they belong to the same general class of medical interventions.

**Confidence:** [Medium] — While "treating" and "preventing" are not identical, an entity that treats diseases is a very plausible candidate for preventing them. The overlap is significant but not total.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail entity have at least one outgoing `treats` edge to any other entity in the knowledge graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains one or more lines starting with `treats ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): `- treats -> \`acquired abnormality\`` — Hard Negative contrast: The neighbor list for `receptor` contains no outgoing `treats` edges.

**Rationale:** The ability to treat a condition places an entity in the category of "medical intervention." This makes it a much more likely candidate for a `prevents` relation than an entity with no such therapeutic role, such as a biological component (`receptor`) or a harmful substance.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Mismatch

**Signal:** [Negative] — This pattern uses domain knowledge to exclude candidates that are themselves negative health outcomes, as a condition cannot be an agent that prevents another condition.

**Confidence:** [High] — This is a fundamental ontological distinction. An outcome or state cannot be the agent of prevention.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Tail entity a disease, syndrome, injury, or pathological process rather than an external intervention or agent?

**Where to Apply:** The Tail entity's name and definition, interpreted through the lens of general medical and ontological knowledge.

**Accept if:** The Tail is understood to be a type of malady, harm, or pathological state.

**Concrete Example:**
- For `[Negative]`: Principle: "Pathological conditions or outcomes do not act as preventive agents against other pathological conditions." — Hard Negative type: `injury or poisoning` is a negative health outcome, not an intervention. It is ontologically unsuited to be the agent in a `prevents` relationship. — Correct answer contrast: `therapeutic or preventive procedure` is by definition an action or intervention, not a pathological state.

**Rationale:** This pattern acts as a crucial fallback when textual or structural signals are sparse. It prevents logical errors by ensuring the Tail entity belongs to the correct category (agent/intervention) and not the category of the Head entity (condition/outcome).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply first to disqualify candidates explicitly defined as harmful.   |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Primary structural signal to identify known preventive agents.              |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Strong secondary structural signal to identify therapeutic agents.          |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Primary textual signal to identify candidates defined as interventions.     |
| 5    | 4.1        | [Negative] | [High]     | [Semantic]        | Fallback to exclude candidates that are ontologically unfit (e.g., outcomes). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2):** A negative pattern based on an explicit definition of harm (`poison`, `injury`) is the highest-precision signal for disqualification and should be checked first.
- **Rank 2 (Pattern 3.1):** The presence of existing `prevents` edges is the most direct and reliable piece of structural evidence. It is ranked above other positive signals due to its high precision.
- **Rank 3 (Pattern 3.2):** The `treats` relation is a slightly less direct but still very strong indicator that a candidate is a medical intervention. It is ranked just below the `prevents` check.
- **Rank 4 (Pattern 2.1):** Identifying a candidate as a therapeutic agent via its definition is a strong positive signal, but as it is semantic, it is ranked below the more deterministic structural patterns.
- **Rank 5 (Pattern 4.1):** The general knowledge pattern provides a fundamental ontological check. It is ranked last as it is intended as a robust fallback for cases where more direct textual or structural evidence within the KG is ambiguous or unavailable.