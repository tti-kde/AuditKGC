# Relation Analysis: `affects`

## 1. Basic Properties

**Core Meaning:** The Head entity has a direct or indirect influence on the state, function, or existence of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Function, Process, or Dysfunction

**Signal:** [Positive] — This indicates the Tail is the type of biological or pathological process that is typically influenced by medical or biological agents.

**Confidence:** [Medium] — This pattern has high coverage across many correct answers, but some hard negatives also match, making it a good but not definitive signal.

**Verification Type:** [Semantic] — This requires interpreting the entity name to see if it represents a function, process, or state of dysfunction.

**Verification Query:** Does the Tail entity's name contain keywords like "function", "process", "dysfunction", or "syndrome"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains words such as "function", "process", "dysfunction", or "syndrome".

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): "cell function" — Hard Negative contrast: For the query `(hormone, affects, ?)`, the hard negative `laboratory or test result` does not contain these keywords.

**Rationale:** The `affects` relation in this knowledge graph frequently describes how an agent (like a drug, disease, or procedure) influences a biological or pathological process. Entity names explicitly containing these keywords are strong indicators of being a valid target for this relation.

### Pattern 2.2: Social Group Exclusion

**Signal:** [Negative] — This pattern identifies entities that are social constructs, which are outside the typical biological/medical scope of the `affects` relation in this dataset.

**Confidence:** [High] — The `affects` relation consistently targets biological entities, functions, or conditions, not social groupings.

**Verification Type:** [Deterministic] — This is a simple keyword check in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`patient or disabled group`): "patient or disabled group" — Correct answer contrast: For the query `(therapeutic or preventive procedure, affects, ?)`, the correct answer `organ or tissue function` does not contain the word "group".

**Rationale:** The `affects` relation in this context is biomedical. Social constructs like "group", "age group", or "patient or disabled group" are not the direct targets of a biological or procedural effect; rather, they are populations in which an effect might be observed. The relation `occurs_in` is more appropriate for them.

### Pattern 2.3: Informational Entity Exclusion

**Signal:** [Negative] — This pattern excludes entities that represent abstract information or measurements, which are outcomes or representations of effects, not the entities being directly affected.

**Confidence:** [High] — The `affects` relation describes influence on physical or biological systems, not on abstract data entities.

**Verification Type:** [Semantic] — Requires understanding that the entity represents data or a result, not a biological entity.

**Verification Query:** Does the Tail entity represent an abstract concept or a measurement result, such as "test result"?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail entity is an abstract or informational concept like "laboratory or test result".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): "laboratory or test result" — Correct answer contrast: For the query `(hormone, affects, ?)`, the correct answer `cell function` is a biological process, not an informational artifact.

**Rationale:** A `hormone` or `procedure` affects a `cell function`, which might then be measured, producing a `laboratory or test result`. The result is an indicator of the effect, not the target of the effect itself. This pattern correctly identifies this semantic distinction.

### Pattern 2.4: Tail is an Organism

**Signal:** [Positive] — This captures cases where a condition, substance, or process has an effect on a whole organism or a class of organisms.

**Confidence:** [Low] — While many correct answers are organisms, many hard negatives are as well. This signal is often necessary but not sufficient, and works best when the Head is a disease or abnormality.

**Verification Type:** [Semantic] — Requires recognizing the entity name as a type of life form (e.g., animal, plant, bacterium, virus).

**Verification Query:** Does the Tail entity represent a type of organism?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail entity is a type of organism.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile`): "reptile" — Hard Negative contrast: For the query `(acquired abnormality, affects, ?)`, the hard negative `human` is also an organism, demonstrating that this signal is not perfectly discriminative on its own but identifies a valid class of Tail entities.

**Rationale:** Diseases, abnormalities, and environmental processes frequently affect specific classes of organisms. This pattern captures this broad category of relationships, though it lacks the precision to be a primary signal without other context.

---

## 3. Structural Patterns

### Pattern 3.1: Causal Proxy Relation

**Signal:** [Positive] — This indicates that a more specific causal relationship already exists in the graph, which strongly implies the general `affects` relationship.

**Confidence:** [High] — `affects` is a hypernym for relations like `causes`, `disrupts`, `treats`, etc. The presence of a more specific causal link is strong, direct evidence.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge exist from the Head to the Tail with a relation type from the set {`causes`, `disrupts`, `treats`, `prevents`, `complicates`}?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, R, Tail)` exists, where `R` is one of `causes`, `disrupts`, `treats`, `prevents`, or `complicates`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): For query `(hormone, affects, ?)`, the Head `hormone` has the edge `- disrupts -> \`cell function\``. — Hard Negative contrast: The hard negative `biologic function` for the same query does not have a direct `causes`, `disrupts`, etc. edge from `hormone`.

**Rationale:** The `affects` relation is a general statement of influence. Relations like `causes`, `disrupts`, and `treats` are specific types of influence. If a specific influence is known, the general one can be reliably inferred.

### Pattern 3.2: Inverse Agency

**Signal:** [Negative] — This pattern detects a reversed causal flow, where the Tail entity is the agent acting upon the Head, which contradicts the `(Head, affects, Tail)` direction.

**Confidence:** [High] — If the Tail `performs` or `uses` the Head, it is the agent, not the patient. This is a strong disqualifier for the `affects` relation.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge pointing from the Tail to the Head.

**Verification Query:** Does an edge exist from the Tail to the Head with a relation type from the set {`performs`, `uses`}?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, R, Head)` exists, where `R` is one of `performs` or `uses`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`patient or disabled group`): For query `(therapeutic or preventive procedure, affects, ?)`, the Head is `therapeutic or preventive procedure`. The hard negative `patient or disabled group` has the edge `- performs -> \`therapeutic or preventive procedure\``. — Correct answer contrast: The correct answer `organ or tissue function` does not have a `performs` or `uses` edge pointing to `therapeutic or preventive procedure`.

**Rationale:** The `affects` relation implies `Head -> Tail` causality. If the graph states that `Tail -> Head` (e.g., a group `performs` a procedure), then the `affects` relationship in the `Head -> Tail` direction is semantically incorrect.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Patient Plausibility

**Signal:** [Positive] — This provides a semantic fallback to ensure the direction of influence is plausible based on the types of entities involved.

**Confidence:** [Low] — This is a subjective, high-level check and should only be used when more concrete signals are absent. Its main value is in filtering out semantically nonsensical pairings.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head an active agent (e.g., a substance, procedure, condition) and the Tail a passive recipient (e.g., a biological function, organism, process) of the action?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of general biomedical domain knowledge.

**Accept if:** The Head entity can be categorized as an agent of change, and the Tail entity can be categorized as a biological system or process that can be changed.

**Concrete Example:**
- For `[Positive]`: Principle: "Active agents affect passive biological entities." — Correct answer type: `(hormone, affects, cell function)` fits this principle; a substance (agent) affects a biological function (patient). — Hard Negative contrast: The hard negative `(therapeutic or preventive procedure, affects, group)` is less plausible under this principle because a "group" is a social construct, not a biological "patient" that is directly affected in the same way a cell function is.

**Rationale:** This pattern captures the fundamental semantics of the `affects` relation in this domain. It serves as a sanity check when textual and structural signals are ambiguous, ensuring that the inferred relationship aligns with the expected causal flow where an agent acts upon a patient.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first; strong, deterministic disqualifier for causal direction. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply; strong, deterministic evidence from specific causal relations. |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Disqualify candidates that are social constructs, not biological targets.    |
| 4    | 2.3        | [Negative] | [High]     | [Semantic]        | Disqualify candidates that are abstract/informational results, not targets.  |
| 5    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Prioritize candidates that are explicitly named as functions or processes.   |
| 6    | 2.4        | [Positive] | [Low]      | [Semantic]        | Consider candidates that are organisms, especially if the Head is a condition. |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | Fallback for ambiguous cases; check for basic agent-patient plausibility.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.2):** This is the highest-precision pattern. It's a deterministic structural check that identifies a clear semantic contradiction (reversed causality).
- **Rank 2 (3.1):** This is the strongest positive pattern. It's a deterministic structural check that confirms the `affects` relationship by finding a more specific, existing causal link.
- **Rank 3 (2.2) & 4 (2.3):** These are high-confidence negative textual patterns that filter out entire categories of semantically invalid candidates (social groups, informational entities) that are not the target of biomedical effects.
- **Rank 5 (2.1):** This is the best positive textual pattern. It has broad coverage and identifies the most common type of tail (functions/processes), but is ranked lower than the negative/deterministic rules because it can have false positives.
- **Rank 6 (2.4):** This positive textual pattern has good coverage for another class of tails (organisms) but is less precise than 2.1, with more hard negatives matching the pattern.
- **Rank 7 (4.1):** This general knowledge pattern is ranked last as it is the most abstract and least precise. It serves as a final semantic sanity check when all other signals are weak or absent.