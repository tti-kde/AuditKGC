# Relation Analysis: `disrupts_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a biological structure or process that is disrupted by the Tail. This is the inverse of the `disrupts` relation, meaning `(Head, disrupts_inv, Tail)` is equivalent to `(Tail, disrupts, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Agent

**Signal:** [Positive] — This identifies candidates that fit the semantic role of an agent capable of causing disruption.

**Confidence:** [Medium] — This is a good heuristic based on entity names and definitions, but can be ambiguous and doesn't distinguish between plausible and known disruptors for a specific Head.

**Verification Type:** [Semantic] — It requires interpreting the meaning of the entity's name and description to see if it functions as an active agent.

**Verification Query:** Does the Tail's name or definition describe it as a substance, factor, or event that can actively cause a change in a biological entity?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name or definition contains keywords indicating agency, such as "substance", "factor", "poison", "injury", "antibiotic", "hormone", "vitamin", "enzyme", or describes a mechanism of action.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Hard Negative contrast: The definition for `anatomical abnormality` ("...a congenital heart defect...") describes a state or condition, not an active agent.

**Rationale:** The `disrupts` relation implies an action. The subject of this action (the Tail in `disrupts_inv`) must be an entity capable of acting as an agent. This pattern selects for candidates that match this semantic role.

### Pattern 2.2: Tail is a Resulting Condition or Abnormality

**Signal:** [Negative] — This pattern identifies candidates that are outcomes or states, which are semantically incompatible with the role of a disruptive agent.

**Confidence:** [High] — Entities named as abnormalities or dysfunctions are almost always the result of a process, not the cause, making this a reliable exclusion criterion.

**Verification Type:** [Semantic] — It requires interpreting the name and definition to identify if the entity represents a state or outcome.

**Verification Query:** Does the Tail's name or definition identify it as a resulting state, abnormality, dysfunction, or disorder?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name or definition contains keywords like "abnormality", "dysfunction", "disorder", "defect", or "syndrome".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`congenital abnormality`): "A birth defect, also known as a congenital disorder, is a condition present at birth..." — Correct answer contrast: The definition for `pharmacologic substance` describes a class of agents based on their "drug or medication action," not a resulting condition.

**Rationale:** An entity that is itself an abnormality or dysfunction is the *result* of a disruption, not the agent *causing* the disruption. This represents a fundamental category error for the agent role in this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Substance or Functional Chemical

**Signal:** [Positive] — This pattern uses the graph's explicit typing system to identify candidates that belong to the class of entities known to be disruptive agents.

**Confidence:** [Medium] — This is a strong positive signal with high coverage over correct answers, but it is not perfectly precise as some hard negatives (e.g., `body substance`) can also be typed as substances.

**Verification Type:** [Deterministic] — This is a direct check of `isa` edges present in the graph.

**Verification Query:** Does the Tail have an outgoing `isa` edge to `substance` or `chemical viewed functionally`?

**Where to Check:** The Tail's neighbor list for `isa` edges.

**Accept if:** The Tail's neighbor list contains an entry `- isa -> \`substance\`` or `- isa -> \`chemical viewed functionally\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- isa -> \`chemical viewed functionally\`` — Hard Negative contrast: `anatomical abnormality` has no `isa` edge to `substance` or `chemical viewed functionally`; its dictionary entry shows `isa -> entity`.

**Rationale:** In this knowledge graph, agents capable of disruption are consistently typed as a `substance` or `chemical viewed functionally`. This structural type constraint is a powerful and efficient way to identify plausible candidates.

### Pattern 3.2: Tail is an Incompatible Structural Type

**Signal:** [Negative] — This pattern uses the graph's typing system to exclude entire categories of entities that cannot be disruptive agents.

**Confidence:** [High] — This is a very reliable filter. If an entity is a structure, concept, or finished product, it is not the right type of entity to be a direct disruptive agent.

**Verification Type:** [Deterministic] — This is a direct check of `isa` edges present in the graph.

**Verification Query:** Does the Tail have an `isa` edge to `anatomical structure`, `conceptual entity`, or `manufactured object`?

**Where to Check:** The Tail's neighbor list for `isa` edges.

**Accept if:** The Tail's neighbor list contains an `isa` edge to `anatomical structure` (or its subtypes like `anatomical abnormality`), `conceptual entity` (or its subtypes like `spatial concept`), or `manufactured object`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): `- isa -> \`conceptual entity\`` — Correct answer contrast: `vitamin` is typed as a `substance`, not an anatomical, conceptual, or manufactured type.

**Rationale:** The agent of disruption must be an active substance or event. Anatomical structures, locations, abstract concepts, and manufactured objects do not fit this role. This pattern effectively prunes large parts of the search space.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Mechanism of Disruption

**Signal:** [Positive] — This pattern leverages domain knowledge to validate if a proposed relationship is biologically plausible.

**Confidence:** [Medium] — This is a powerful tool for resolving ambiguity between similarly-typed candidates, but it relies on external knowledge and can be subjective.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological or medical knowledge, is there a known or plausible mechanism by which the Tail entity could disrupt the Head entity?

**Where to Apply:** The names and definitions of the Head and Tail entities, evaluated against general principles of biology, toxicology, and pharmacology.

**Accept if:** The Tail is a known class of toxin, teratogen, metabolic inhibitor, or physical stressor, and the Head is a biological structure or process known to be vulnerable to such agents.

**Concrete Example:**
- For `[Positive]`: Principle: "Exogenous substances or physical trauma can interfere with biological structures and processes." — Correct answer type: For a query like `(embryonic structure, disrupts_inv, hormone)`, it is a core principle of teratology that exposure to certain hormones can disrupt normal embryonic development. — Hard Negative contrast: For `(tissue, disrupts_inv, body space or junction)`, a `body space` is a location, not an active agent. There is no plausible biological mechanism for a space to "disrupt" a tissue; this is a category error.

**Rationale:** This pattern moves beyond simple type-checking to assess the real-world validity of a candidate link. It is essential for distinguishing between candidates that are structurally similar but biologically implausible, and for correctly identifying valid disruptors like `injury or poisoning` that may not be typed as a `substance`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first to prune incompatible types. |
| 2    | 2.2        | [Negative]            | [High]     | [Semantic]        | Apply early to filter out resulting conditions. |
| 3    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | Primary filter to identify candidates of the correct type. |
| 4    | 2.1        | [Positive]            | [Medium]   | [Semantic]        | Broadens search for active agents beyond strict typing. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use for tie-breaking and validating plausibility. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 is ranked first** because it is a high-confidence, deterministic negative filter. Excluding entire categories of structurally incompatible candidates (`anatomical structure`, `conceptual entity`) is the most efficient first step.
- **Pattern 2.2 is ranked second** as another high-confidence negative filter. Excluding entities that are clearly "results" or "conditions" is a very reliable heuristic.
- **Pattern 3.1 is ranked third** as the primary positive structural signal. It identifies the main class of correct answers (`substance`, `chemical viewed functionally`) but is ranked below the negative filters because its precision is not perfect.
- **Pattern 2.1 is ranked fourth** as a semantic complement to 3.1. It provides positive evidence based on definitions, which can cover cases missed by strict structural typing (like `injury or poisoning`).
- **Pattern 4.1 is ranked last** as the domain knowledge fallback. It is crucial for resolving ambiguity among plausible candidates that pass the initial filters but is ranked lower because it requires reasoning outside the provided graph data, making it less precise and more costly to apply.