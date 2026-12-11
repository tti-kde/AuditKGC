# Relation Analysis: `disrupts_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a substance, agent, or event that disrupts, interferes with, or alters the Head, which is a biological structure, process, or function. This is the inverse of the `disrupts` relation, meaning `(Tail, disrupts, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Substance or Event

**Signal:** [Positive] — This pattern identifies candidates that belong to the correct semantic type (an agent) to be the actor in a `disrupts` relationship.

**Confidence:** [High] — The `disrupts` relation requires an active agent. Candidates that are substances or disruptive events inherently fit this role, while other types of entities do not.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to classify it as an active substance or event.

**Verification Query:** Does the Tail's name or definition identify it as a substance (e.g., chemical, drug, hormone, enzyme, vitamin) or a disruptive event (e.g., injury, poisoning)?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name or definition contains keywords like "substance", "drug", "hormone", "enzyme", "factor", "poison", "injury", "antibiotic", "vitamin", "receptor", "amine", or describes an entity with this function.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biologically active substance`): "A pharmacon or pharmakon (from Greek: (φάρμακον), adapted from pharmacos) is a biologically active substance." — Hard Negative contrast: `anatomical abnormality` is defined as a "congenital heart defect," which is a state or condition, not an active substance.

**Rationale:** The relation `(Tail, disrupts, Head)` requires the Tail to be an agent that can perform the action of disrupting. This pattern selects for candidates that are semantically typed as agents (substances, events) capable of this action.

### Pattern 2.2: Tail is Not a Biological State or Structure

**Signal:** [Negative] — This pattern identifies candidates that are states, conditions, or structures, which are typically the *results* or *locations* of disruption, not the agents of disruption.

**Confidence:** [High] — This is a strong exclusionary rule. A biological abnormality or anatomical part is ontologically distinct from an agent that would disrupt it.

**Verification Type:** [Semantic] — Requires interpreting the name and definition to determine if the candidate is a state, condition, or structural part.

**Verification Query:** Does the Tail's name or definition identify it as a disease, abnormality, dysfunction, or a static anatomical structure/component?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords like "abnormality", "dysfunction", "structure", "component", "organ", "tissue", "gene", or the definition describes a state, condition, or anatomical part.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): The name contains "abnormality" and the definition describes it as a "heart defect". — Correct answer contrast: `injury or poisoning` is an event, and `pharmacologic substance` is an active agent; neither are static structures or abnormalities in the same way.

**Rationale:** Many hard negatives are entities that are semantically "patients" or "results" in a biological context (e.g., a disease state, an abnormal structure). These are fundamentally different from the "agents" (the correct Tail entities) that cause disruption. This pattern filters out this common source of error.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `disrupts` Edges

**Signal:** [Positive] — This indicates the candidate is already known to be a "disruptor" in the knowledge graph, making it a very strong candidate for this role.

**Confidence:** [High] — The presence of an outgoing `disrupts` edge is the most direct structural evidence that the candidate can perform this action. This is a high-precision signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `disrupts` edge to any entity in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail contains at least one entry of the form `disrupts -> [Some Entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- disrupts -> \`\_\_body part organ or organ component\`` — Hard Negative contrast: The hard negative `anatomical abnormality` has no outgoing `disrupts` edges in its neighbor list.

**Rationale:** An entity that disrupts one thing is likely to disrupt others of a similar type. This pattern leverages the candidate's established role in the graph as a "disruptor" to infer its plausibility for the current query.

### Pattern 3.2: Tail has Outgoing `affects` or `complicates` Edges

**Signal:** [Positive] — The candidate is known to `affect` or `complicate` other entities, which are roles semantically similar to `disrupts`, indicating it is an active agent.

**Confidence:** [Medium] — This signal is broader than `disrupts` and thus has wider coverage, but it is less specific. While most disruptors also affect or complicate things, not everything that affects or complicates is a disruptor.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `affects` or `complicates` edge to any entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail contains at least one `affects ->` or `complicates ->` entry.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hormone`): `- affects -> \`\_\_cell function\`` — Hard Negative contrast: The hard negative `human caused phenomenon or process` has no outgoing `affects` or `complicates` edges; its primary relations are `result_of` and `result_of_inv`.

**Rationale:** The relations `affects` and `complicates` imply an active agent acting upon a target. This pattern serves as a useful proxy for identifying active agents when the more specific `disrupts` edge (Pattern 3.1) is not present.

### Pattern 3.3: Avoid `result_of` Link Between Head and Tail

**Signal:** [Negative] — An existing `result_of` link suggests the candidate is an outcome related to the Head's function, rather than an external agent disrupting it.

**Confidence:** [Medium] — This pattern effectively filters a common class of hard negatives (abnormalities that are results of processes), but it has exceptions (e.g., `injury or poisoning` can be both a result and a cause), so it is not perfectly precise.

**Verification Type:** [Deterministic] — This is a check for a specific relationship type between the Head and the Tail candidate.

**Verification Query:** Is there an existing `result_of` or `result_of_inv` edge between the Head and the Tail?

**Where to Check:** The neighbor lists of both the Head and Tail entities, or the "Existing relations with Head" field in the sample data.

**Accept if:** An edge of type `result_of` or `result_of_inv` exists in either direction between the Head and Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality` for head `genetic function`): The dictionary entry for `anatomical abnormality` shows `- result_of -> \`\_\_genetic function\``. — Correct answer contrast: The correct answer `antibiotic` does not have a `result_of` link to `genetic function` in the sample data; it has a `complicates_inv` link.

**Rationale:** Entities that are the `result_of` a biological process are consequences, not external disruptors of that process. This pattern helps distinguish causes from effects, a common point of confusion for models.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent vs. State/Structure Distinction

**Signal:** [Positive] — This pattern leverages fundamental domain ontology to confirm the candidate is an active agent, which is a prerequisite for being a disruptor.

**Confidence:** [High] — This ontological distinction is a core principle of causality in biology and medicine. An agent acts, while a state or structure is acted upon.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity an active agent (like a substance or event) rather than a passive state, condition, or anatomical structure?

**Where to Apply:** The Tail entity's name and definition, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Tail is understood in the biomedical domain to be an agent (e.g., a chemical, a physical force/injury, a biological factor) that can cause change in a system.

**Concrete Example:**
- For `[Positive]`: Principle: "In biology and medicine, active substances or events cause disruptions to processes and structures." — Correct answer type: `pharmacologic substance` is by definition an active agent designed to interact with biological systems. — Hard Negative contrast: `anatomical abnormality` is a state or condition, a description of a system's structure, not an agent that acts upon it. It is an effect, not a cause in this context.

**Rationale:** This pattern provides a robust fallback when textual keywords (Pattern 2.1/2.2) are missing or ambiguous. It applies a core domain principle: the `disrupts` relation requires an agent. This helps distinguish plausible candidates (agents) from implausible ones (states, structures, outcomes) even with sparse graph data.

### Pattern 4.2: Specific Agent vs. General Category/Product

**Signal:** [Negative] — This pattern disqualifies candidates that are broad categories or products when a more specific active ingredient is the true disrupting agent.

**Confidence:** [Medium] — This is a nuanced distinction that is not always applicable, but it is highly effective for certain types of hard negatives, such as formulated products.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity a general category or manufactured product, while a more specific ingredient or member of that category is the actual active agent?

**Where to Apply:** The Tail entity's name and definition, considering its place in a manufacturing or classification hierarchy.

**Accept if:** The Tail is a composite entity (like a `clinical drug` which has ingredients) or a very broad class, and a more specific entity is known to be the active component.

**Concrete Example:**
- For `[Negative]`: Principle: "Biological interactions are specific to molecules. A general product category is less likely to be the direct subject of a `disrupts` relation than its active ingredient." — Hard Negative type: `clinical drug` represents a formulated product. Its dictionary entry shows it has ingredients (`ingredient_of_inv`). The disruption is caused by the active ingredient, which is often a `pharmacologic substance`. — Correct answer contrast: `pharmacologic substance` represents the active agent itself, which is the correct level of specificity for the `disrupts` relation.

**Rationale:** The `disrupts` relation is most precise when applied to the specific causal agent. This pattern uses domain knowledge to identify candidates that are at the wrong level of abstraction (e.g., a product instead of its active ingredient), which are often plausible but incorrect "near-miss" predictions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first. Strongest positive structural signal.                  |
| 2    | 2.2        | [Negative]            | [High]     | [Semantic]        | Always apply. Strongest negative signal for filtering by semantic type.    |
| 3    | 2.1        | [Positive]            | [High]     | [Semantic]        | Always apply. Strongest positive signal for including by semantic type.    |
| 4    | 3.3        | [Negative]            | [Medium]   | [Deterministic]   | Apply to filter candidates that are likely consequences, not causes.       |
| 5    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | Apply as a fallback if 3.1 is not met. Broader but less precise signal.    |
| 6    | 4.1        | [Positive]            | [High]     | [Semantic]        | Apply when textual/structural signals are sparse or ambiguous.             |
| 7    | 4.2        | [Negative]            | [Medium]   | [Semantic]        | Apply for fine-grained filtering of products vs. active ingredients.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.1):** Having an existing `disrupts` edge is the most direct and reliable structural evidence of a candidate's capability, making it the highest precision pattern.
- **Rank 2 (P2.2):** Filtering by semantic type is fundamental. The negative rule to exclude states/structures is extremely effective at eliminating a large class of common, high-ranking hard negatives. It is more precise than the positive inclusion rule.
- **Rank 3 (P2.1):** The positive counterpart to P2.2, confirming the candidate is an agent. It's ranked just below the negative filter because it's easier to definitively exclude a type than to confirm one, as some "substance" hard negatives are near-misses.
- **Rank 4 (P3.3):** This structural heuristic (`result_of`) is a good way to distinguish cause from effect, a key challenge for this relation. It's ranked below the primary type checks because it has known counterexamples, making it less precise.
- **Rank 5 (P3.2):** This pattern (`affects`/`complicates`) is a good, broader proxy for being an active agent but is less specific to the `disrupts` role than P3.1, hence its lower rank.
- **Rank 6 (P4.1):** This GK pattern captures the core ontological distinction of agent vs. patient. It is ranked as a fallback for when more direct textual or structural signals are unavailable.
- **Rank 7 (P4.2):** This GK pattern addresses a subtle, specific type of error (product vs. ingredient). It is the most specialized and least broadly applicable pattern, making it the lowest priority.