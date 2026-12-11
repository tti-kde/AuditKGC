# Relation Analysis: `affects`

## 1. Basic Properties

**Core Meaning:** The Head, typically a substance, agent, or event, has an influence on the Tail, which is typically a biological process, function, or condition.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Organism Type

**Signal:** [Negative] — The `affects` relation in this biomedical context connects a substance to a specific process or function, not to a broad class of organisms as a whole.

**Confidence:** [High] — This pattern reliably identifies candidates that are ontologically different from the correct answers, which are all abstract processes or functions.

**Verification Type:** [Semantic] — This requires recognizing from the entity name or definition that it refers to a type of living organism.

**Verification Query:** Does the Tail entity's name or definition identify it as a type of organism or a broad classification of living things?

**Where to Look:** The Tail entity's name and the first sentence of its definition.

**Accept if:** The name is a common term for a biological taxon (e.g., 'organism', 'animal', 'fish', 'invertebrate') or the definition describes it as a class of living things.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`fish`): "Fish are gill-bearing aquatic craniate animals that lack limbs with digits." — Correct answer contrast: The name `cell function` refers to a process, and its definition confirms this: "Cell biology... is a branch of biology that studies the structure and function of the cell...".

**Rationale:** In this knowledge graph, substances like `vitamin` are linked to the specific functions, dysfunctions, or diseases they influence. Linking them directly to a high-level organism type like `fish` or `organism` is less precise and appears to be avoided in favor of linking to the specific process within that organism.

---

## 3. Structural Patterns

### Pattern 3.1: Semantic Subsumption by Co-occurring Relation

**Signal:** [Positive] — The presence of a more specific causal or disruptive relation between the Head and Tail strongly implies that the general `affects` relation also holds.

**Confidence:** [High] — Relations like `causes`, `disrupts`, and `complicates` are semantically subtypes of `affects`. This is a very reliable indicator, even if it doesn't filter out all hard negatives.

**Verification Type:** [Deterministic] — This pattern relies on a direct check for the existence of specific, observable edges in the graph.

**Verification Query:** Does the Head have an existing edge to the Tail with the relation `causes`, `disrupts`, `complicates`, or `produces_inv`?

**Where to Check:** The Head entity's list of outgoing edges in the Entity Dictionary.

**Accept if:** An edge `(Head, r, Tail)` exists where `r` is one of `causes`, `disrupts`, `complicates`, or `produces_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): `- disrupts -> cell function` — Hard Negative contrast: For the hard negative `organism`, no such edge exists from `vitamin`. The `vitamin` entity's neighbor list for `causes`, `disrupts`, `complicates`, and `produces_inv` does not contain `organism`.

**Rationale:** This pattern formalizes the hierarchical relationship between general and specific relations. If a vitamin is known to `cause` a disease or `disrupt` a function, it is by definition `affecting` it. This pattern has high recall across all correct samples and correctly filters several hard negatives. The hard negatives it fails to filter are semantically very close to the correct answers, suggesting they may be valid but unobserved facts.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Process/Function vs. Concrete Entity

**Signal:** [Positive] — A substance like a vitamin acts upon biological processes, functions, or conditions, which are abstract concepts, rather than on concrete physical entities directly.

**Confidence:** [Medium] — This is a strong ontological heuristic for biomedical relations, but its application requires interpreting the nature of the Tail entity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, does the Tail entity represent an abstract process, function, or condition, as opposed to a concrete physical object or organism?

**Where to Apply:** The conceptual type of the Tail entity, as inferred from its name and definition.

**Accept if:** The Tail represents an abstract biological concept (e.g., metabolism, a disease, a cellular process) rather than a concrete living entity or a class of them (e.g., a human, a fish, an animal).

**Concrete Example:**
- For `[Positive]`: Principle: "Chemical substances like vitamins act upon biological pathways, functions, and states of health." — Correct answer type: `disease or syndrome` is an abstract condition or state. — Hard Negative contrast: `fish` is a class of concrete organisms. A vitamin affects processes *within* a fish, so the more precise relation is to the process, not the organism as a whole.

**Rationale:** This pattern captures the fundamental ontological distinction between processes and the entities that undergo them. In scientific contexts, relations like `affects` are most precisely used to link an agent (the Head) to the process it modifies (the Tail). This helps distinguish correct "function" or "disease" candidates from incorrect "organism" candidates, providing a domain-grounded reason for the observation in Pattern 2.1.

### Pattern 4.2: Scope Mismatch

**Signal:** [Negative] — The Tail entity represents a category that is too broad or contains concepts clearly outside the biological scope of the Head's influence.

**Confidence:** [Medium] — This requires domain knowledge to assess the scope of the Tail category. It is effective for pruning overly general candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail entity represent a category that includes non-biological or physical processes that are outside the scope of a vitamin's influence?

**Where to Apply:** The conceptual category represented by the Tail entity, as understood from its name and definition.

**Accept if:** The Tail's category (e.g., `natural phenomenon or process`) includes phenomena that are not biological and could not be influenced by a micronutrient.

**Concrete Example:**
- For `[Negative]`: Principle: "A vitamin is a micronutrient that acts within a specific biological context; it does not affect general physical or meteorological phenomena." — Hard Negative type: `natural phenomenon or process` is a category whose definition includes "Weather, fog, thunder, tornadoes," which are outside the scope of a vitamin's action. — Correct answer contrast: `cell function` is a category entirely within the biological scope where a vitamin acts.

**Rationale:** This pattern uses domain knowledge to enforce semantic compatibility between the Head and Tail. It acts as a filter against candidates that are ontologically too general or mismatched, even if they share some textual or structural similarities with valid candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply first to disqualify candidates that are organism types, which are ontologically incorrect.          |
| 2    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply to disqualify candidates representing categories that are too broad or outside the Head's domain.   |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The primary positive signal. Apply to find candidates that are already linked by a more specific relation. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | A general heuristic to confirm the Tail is a process/function, useful when other signals are ambiguous.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a high-precision negative filter based on a clear ontological distinction observed in the data (process vs. organism). Removing these invalid candidates early is most efficient.
- **Pattern 4.2** is ranked second as another high-precision negative filter, using domain knowledge to prune candidates that are logically out of scope.
- **Pattern 3.1** is ranked third. It is the strongest positive pattern with the highest coverage of correct answers. While its precision isn't perfect, its high recall and strong semantic grounding make it the core engine for identifying likely candidates after initial filtering.
- **Pattern 4.1** is ranked last. It provides the general principle behind why Pattern 2.1 works but is less specific. It serves as a good fallback or confirmatory signal to ensure the candidate is of the correct abstract type (a process/function).