# Relation Analysis: `disrupts`

## 1. Basic Properties

**Core Meaning:** The Head entity (typically a substance or external factor) interferes with, alters, or stops the normal operation of the Tail entity (a biological process, function, or structure).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Biological Function or Process

**Signal:** [Positive] — Hormones are signaling molecules that regulate biological activities, so they are likely to disrupt biological functions or processes.

**Confidence:** [Medium] — This pattern covers many correct answers, but is not perfectly discriminative on its own, as some general function-like entities can be hard negatives.

**Verification Type:** [Deterministic] — This pattern relies on a simple keyword match in the entity's name.

**Verification Query:** Does the Tail entity's name contain the substring "function" or "process"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains "function" or "process".

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): "cell function" — Hard Negative contrast: The name `cell` does not contain "function" or "process".

**Rationale:** The names of biological processes and functions frequently end with "function" or "process". Since hormones act to regulate these activities, entities with these names are plausible targets for disruption. While this is a strong heuristic, it can have exceptions (e.g., `biologic function` is a hard negative), so it should be used with other signals.

### Pattern 2.2: Tail is a Complex or Component-Level Anatomical Structure

**Signal:** [Positive] — Hormones often target specific components within a larger system or complex structures rather than generic, undifferentiated biological units.

**Confidence:** [Medium] — This pattern helps distinguish between different levels of structural organization, which appears to be a discriminating factor in the sample data.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords that denote structural complexity or composition.

**Verification Query:** Does the Tail entity's name contain any of the following keywords: "structure", "component", "organ", or "genome"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell component`): "cell component" — Hard Negative contrast: The name `cell` does not contain "structure", "component", "organ", or "genome".

**Rationale:** This pattern discriminates between correct answers like `cell component` and hard negatives like `cell`. The presence of a type-specifier like "component" or "structure" suggests a specific part of a larger system, which is a more plausible target for disruption than a generic entity like `cell` or `tissue` in this context.

### Pattern 2.3: Tail is a Model or Abstract Concept

**Signal:** [Negative] — The `disrupts` relation implies a direct interaction with a real biological entity, not an abstract representation or experimental setup.

**Confidence:** [High] — The presence of terms like "model" or "space" is a strong indicator that the entity is not a direct biological target.

**Verification Type:** [Semantic] — Identifying an entity as a model or abstract concept may require interpreting its name or associated types.

**Verification Query:** Does the Tail entity's name or type indicate it is an experimental model, a spatial concept, or an abstract representation rather than a direct biological process or structure?

**Where to Look:** The Tail entity name and its `isa` relationships.

**Accept if:** The name contains "model", or keywords like "space" or "junction", or it has an `isa` relationship to `spatial concept`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`experimental model of disease`): The name contains the word "model". — Correct answer contrast: The name `cell function` does not refer to a model and represents a direct biological process.

**Rationale:** Hormones disrupt actual physiological functions or anatomical structures within an organism. They do not disrupt scientific models, abstract concepts, or physical locations like a "space". This pattern serves as a strong filter to exclude candidates that are not concrete biological targets.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing `affects` or `complicates` Relationship

**Signal:** [Positive] — The relations `affects` and `complicates` are semantically very similar to `disrupts`.

**Confidence:** [High] — If a hormone is already known to affect or complicate a process, it is highly probable that it also disrupts it.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does an edge `(Head, affects, Tail)` or `(Head, complicates, Tail)` already exist in the graph?

**Where to Check:** The Head entity's list of existing relations in the sample data.

**Accept if:** The Tail entity appears as a neighbor of the Head connected by an `affects` or `complicates` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): "Existing relations with Head: [affects, complicates]" — Hard Negative contrast: For the hard negative `tissue`, the sample data shows no existing relations with the head.

**Rationale:** Disruption can be considered a specific type of effect or complication. The presence of an existing `affects` or `complicates` edge is therefore strong evidence for the `disrupts` relation, representing a high-precision signal.

### Pattern 3.2: Tail is a Known Target of Disruption by Similar Substances

**Signal:** [Positive] — This indicates that the Tail entity is the correct *type* of entity to be a target for disruption.

**Confidence:** [High] — If a candidate is known to be disrupted by other substances, it is a very plausible target for the Head, which is also a substance.

**Verification Type:** [Semantic] — This pattern requires checking for `disrupts_inv` edges from entities that are semantically similar to the Head (`hormone`).

**Verification Query:** Does the Tail entity have incoming `disrupts_inv` edges from entities that are types of substances (e.g., `biologically active substance`, `pharmacologic substance`)?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains `disrupts_inv` edges from substance-like entities.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): `- disrupts_inv -> biologically active substance` — Hard Negative contrast: The dictionary entry for `experimental model of disease` shows no `disrupts_inv` edges.

**Rationale:** This pattern implements a form of one-hop path reasoning: `(Head) -> similar_to -> (Substance_Class) <-disrupts_inv- (Tail)`. If the Tail is known to be disrupted by a class of substances to which the Head belongs (e.g., `biologically active substance`), it strongly supports the inference. This confirms the Tail's ontological role as a "disruptable" entity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Biological Target

**Signal:** [Positive] — This pattern captures the core semantics of the `disrupts` relation as a fallback.

**Confidence:** [Low] — This is a general principle for cases where more specific signals are absent, and its application is less precise than KG-observable patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail entity a plausible target for disruption by a signaling molecule like a hormone?

**Where to Apply:** The entity name and definition, interpreted through the lens of basic biology.

**Accept if:** The Tail is a biological process (e.g., metabolism, development, signaling) or a functional biological structure (e.g., organ, membrane, pathway) whose activity can be interfered with.

**Concrete Example:**
- For `[Positive]`: Principle: "Hormones are signaling molecules that regulate or alter the function of biological processes and structures." — Correct answer type: "Entities like `embryonic structure` are canonical examples of structures whose development is regulated by hormones and thus can be disrupted." — Hard Negative contrast: "An entity like `body space or junction` is a location, not a process or functional structure. Hormones act *in* spaces but do not disrupt the space itself."

**Rationale:** This pattern enforces the fundamental type constraints of the `disrupts` relation. It ensures the Tail is a valid biological target (a process or structure) and not a location, abstract concept, or scientific tool. It is most useful as a final check or when other, more specific textual and structural patterns do not apply.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; strongest positive signal.                             |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply early as a high-precision filter to remove invalid candidate types.  |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Check if the candidate is the right *type* of entity to be disrupted.      |
| 4    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | Use to distinguish between levels of structural organization.              |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use to identify candidates that are biological functions or processes.       |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a general semantic fallback if other signals are absent/ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because `affects`/`complicates` are semantically very close to `disrupts`, making an existing edge the most reliable evidence.
- **Pattern 2.3** is ranked second as a high-precision negative filter. Eliminating impossible candidates (like models or abstract concepts) early is highly effective.
- **Pattern 3.2** is ranked third because it confirms the candidate's ontological role as a "disruptable" entity, which is a powerful structural signal, even if it doesn't perfectly separate all hard negatives on its own.
- **Patterns 2.2 and 2.1** are ranked next. They are useful textual heuristics that capture common naming conventions for targets but are less precise than the structural or strong negative patterns. Pattern 2.2 is slightly higher as it better distinguishes between `cell` and `cell component`.
- **Pattern 4.1** is ranked last as it is the most general and least precise pattern, relying on domain knowledge rather than concrete evidence from the graph. It is a useful fallback for otherwise ambiguous cases.