# Relation Analysis: `analyzes`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a procedure or activity, is used to study or determine the properties of the Tail entity, which is typically a substance or chemical.

---

## 2. Textual Patterns

### Pattern 2.1: Head is a Procedure

**Signal:** [Positive] — The relation `analyzes` describes an action, so the Head entity must be an action, process, or procedure capable of performing analysis.

**Confidence:** [High] — This is a fundamental type constraint on the Head entity for this relation.

**Verification Type:** [Semantic] — This requires interpreting the entity's name or description to identify it as a procedural concept.

**Verification Query:** Does the Head entity's name or definition indicate it is a procedure, process, diagnosis, or analysis activity?

**Where to Look:** The Head entity's name and description.

**Accept if:** The Head's name contains terms like "procedure", "diagnosis", "analysis", or its description defines it as a process or method.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis ... is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: N/A, as this is a head-side pattern and both sample queries have a valid procedural head entity.

**Rationale:** The `analyzes` relation requires an actor (the Head) that can perform an action. Entities that are not procedures or activities (e.g., substances, objects, concepts) cannot be the Head of this relation. This pattern enforces this basic semantic typing.

---

## 3. Structural Patterns

### Pattern 3.1: Head Lacks Measurement/Assessment Link to Tail

**Signal:** [Negative] — The pattern firing is evidence against the candidate because analysis, measurement, and assessment are closely related activities in this domain, and a complete lack of these links suggests the candidate is unrelated.

**Confidence:** [High] — While not universal, the absence of any `measures` or `assesses_effect_of` link is a strong negative indicator in the sample data, successfully identifying a hard negative.

**Verification Type:** [Deterministic] — This pattern checks for the absence of specific, explicitly defined edges in the graph.

**Verification Query:** Is there NO `measures` edge AND NO `assesses_effect_of` edge from the Head to the Tail?

**Where to Check:** The direct outgoing edges from the Head entity.

**Accept if:** The Head entity's neighbor list does not contain `measures -> Tail` and does not contain `assesses_effect_of -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biomedical or dental material`): The `laboratory procedure` entity dictionary entry has no `measures` or `assesses_effect_of` edge pointing to `biomedical or dental material`. — Correct answer contrast: For the correct answer `hazardous or poisonous substance` in the same query, the `laboratory procedure` entity has the edge `- measures -> \`hazardous or poisonous substance\``, so the pattern does not fire.

**Rationale:** In the context of biomedical procedures, `analyzes` strongly co-occurs with `measures` and `assesses_effect_of`. If a procedure has no recorded measurement or assessment relationship with a substance, it is significantly less likely that it analyzes that substance. This pattern captures an exclusion rule based on the absence of these expected corroborating relationships.

### Pattern 3.2: Tail is an "Analyzable" Substance Type

**Signal:** [Positive] — The pattern firing is evidence for the candidate because it shows the candidate substance is of a type that is known to be analyzed within the knowledge graph.

**Confidence:** [High] — This pattern is extremely effective, perfectly separating correct answers from hard negatives in one sample case and performing very well in the other.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type on the candidate entity.

**Verification Query:** Does the Tail have an outgoing `analyzes_inv` edge to any other entity?

**Where to Check:** The neighbors of the Tail candidate.

**Accept if:** The Tail entity's neighbor list contains at least one `analyzes_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`chemical`): The `chemical` entity has the edge `- analyzes_inv -> \`laboratory procedure\``. — Hard Negative contrast: For the hard negative `carbohydrate` (in the `laboratory procedure` query), its entity dictionary entry shows no `analyzes_inv` edges, so the pattern does not fire.

**Rationale:** This pattern identifies candidates that are established as "analyzable" elsewhere in the graph. The fact that a substance is analyzed by *any* procedure makes it a much stronger candidate for being analyzed by the specific procedure in the query. Conversely, the absence of any `analyzes_inv` edge is a powerful negative indicator, correctly filtering all hard negatives in Sample 2.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Endogenous or Fundamental Substance

**Signal:** [Positive] — This pattern favors substances that are intrinsic components of a biological system or fundamental chemical classes, which are common targets for diagnostic analysis.

**Confidence:** [Medium] — This is a useful heuristic for distinguishing between substance types when structural signals are ambiguous, but it is a generalization that may have exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity an endogenous substance (produced by the body), a fundamental biomolecule class, or a basic chemical, as opposed to an externally administered agent defined by its function (like a drug or poison)?

**Where to Apply:** The Tail entity's name and definition, interpreted with general biomedical knowledge.

**Accept if:** The Tail is a class like `amino acid`, `lipid`, `hormone`, or `body substance`, which are intrinsic to biological systems, rather than a class like `pharmacologic substance` or `hazardous or poisonous substance`, which are defined as external agents.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures primarily analyze the body's own components to assess its state." — Correct answer type: `hormone` is an endogenous signaling molecule whose level is a key diagnostic marker. — Hard Negative contrast: `pharmacologic substance` is an exogenous agent administered to the body. While its levels can be measured, the KG may prefer relations like `assesses_effect_of` or `uses` over `analyzes` for such agents in a diagnostic context.

**Rationale:** This pattern captures a subtle domain-specific distinction. For `diagnostic procedure`, the goal is to understand the patient's state. Analyzing endogenous substances (`hormone`, `enzyme`) is a direct way to do this. Analyzing exogenous substances (`pharmacologic substance`) is often framed differently, e.g., as assessing the effect of a treatment. This helps explain why some plausible substances are hard negatives for `diagnostic procedure` but may be valid targets for a more general `laboratory procedure`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | Positive | High       | Deterministic     | Always apply. The presence of an `analyzes_inv` edge on the Tail is the strongest positive signal.        |
| 2    | 3.1        | Negative | High       | Deterministic     | Apply as a high-precision filter. If a candidate has no `measures` or `assesses_effect_of` link, demote it. |
| 3    | 4.1        | Positive | Medium     | Semantic          | Use as a tie-breaker when structural signals are ambiguous, especially for the `diagnostic procedure` head. |
| 4    | 2.1        | Positive | High       | Semantic          | Apply as a basic sanity check on the Head entity type. Not discriminative in the given samples.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a highly precise and high-coverage positive structural signal, perfectly discriminating candidates in one sample and performing very well in the other.
- **Pattern 3.1** is ranked second. It is a high-precision negative rule that can reliably disqualify candidates that lack expected corroborating edges. Its negative signal is strong when it fires.
- **Pattern 4.1** is ranked third as it provides a semantic fallback based on domain knowledge. It is crucial for resolving ambiguities left by the structural patterns (e.g., why `pharmacologic substance` is a hard negative for `diagnostic procedure`), but as a general principle, it is less certain than direct structural evidence.
- **Pattern 2.1** is ranked last because it is a basic type constraint that is satisfied by all relevant queries. While fundamental to the relation's meaning, it offers no discriminative power on the provided samples and serves only as a background check.