# Relation Analysis: `affects`

## 1. Basic Properties

**Core Meaning:** The Head entity (a substance, process, function, or activity) has a direct influence on or causes a change in the Tail entity (typically a biological/behavioral process, function, or state).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Function, Process, or Dysfunction

**Signal:** [Positive] — This pattern identifies candidates that belong to the typical semantic class of entities that are "affected" in a biomedical context.

**Confidence:** [High] — The vast majority of correct tails are explicitly named as functions, processes, diseases, or dysfunctions.

**Verification Type:** [Semantic] — This relies on recognizing keywords related to biological processes and states, which requires interpretation beyond exact string matching.

**Verification Query:** Does the Tail entity's name contain keywords like "function", "process", "dysfunction", "disease", "syndrome", or "abnormality"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name includes a word indicating it is a biological or behavioral process, function, state, or their impairment.

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): "The name contains the keyword 'function'." — Hard Negative contrast: The name of the hard negative `patient or disabled group` does not contain any of these keywords; it describes a population, not a process or function.

**Rationale:** The `affects` relation in this knowledge graph predominantly connects causes to their effects on biological and behavioral systems. The names of these effects very frequently include type-specifying keywords, making this a reliable, high-coverage signal.

### Pattern 2.2: Tail is a Social Group

**Signal:** [Negative] — This pattern identifies candidates that are populations or social constructs, which are not the direct target of the `affects` relation in this biomedical context.

**Confidence:** [High] — Entities representing groups of people are consistently incorrect tails, as activities are performed *on* them, but do not `affect` them in the same way they affect a biological process.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, unambiguous keywords.

**Verification Query:** Does the Tail entity's name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`patient or disabled group`): "The name contains the word 'group'." — Correct answer contrast: The name of the correct answer `pathologic function` does not contain the word "group".

**Rationale:** The `affects` relation models influence on processes and functions. While a `health care activity` might be targeted at a `patient or disabled group`, the direct effect is on a biological function or disease process within individuals in that group. This pattern correctly identifies this semantic mismatch.

### Pattern 2.3: Tail is a Measurement or Result

**Signal:** [Negative] — This pattern disqualifies candidates that represent the observation or measurement of an effect, rather than the effect itself.

**Confidence:** [High] — An effect is a state or process, whereas a test result is a measurement of that state. The `affects` relation points to the former, not the latter.

**Verification Type:** [Semantic] — This pattern identifies keywords related to observation and measurement.

**Verification Query:** Does the Tail entity's name contain keywords like "result", "test", or "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name suggests it is a form of measurement, observation, or attribute.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): "The name contains the keywords 'test result'." — Correct answer contrast: The name of the correct answer `cell or molecular dysfunction` describes a state, not a measurement of a state.

**Rationale:** A `biologically active substance` affects a `cell function`; a `laboratory or test result` might *indicate* this effect, but it is not the effect itself. This pattern correctly separates the phenomenon from its measurement.

---

## 3. Structural Patterns

### Pattern 3.1: Specific Causal/Associative Path Exists

**Signal:** [Positive] — The existence of a more specific causal or associative relation is a very strong indicator that the more general `affects` relation also holds.

**Confidence:** [High] — `affects` acts as a super-relation for more granular relations like `causes`, `complicates`, `disrupts`, and `associated_with`. If one of these is present, `affects` is almost always implied.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edges in the graph.

**Verification Query:** Does an edge with a relation type from the set {`causes`, `complicates`, `disrupts`, `associated_with`} exist from the Head to the Tail?

**Where to Check:** The Head entity's outgoing edges in the Entity Dictionary.

**Accept if:** An edge `(Head, r, Tail)` exists, where `r` is one of `causes`, `complicates`, `disrupts`, or `associated_with`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): For the query `(chemical, affects, ?)`, the `chemical` entity dictionary shows the edge: `- causes -> \`cell or molecular dysfunction\`` — Hard Negative contrast: For the same query, the hard negative `genetic function` does not have a corresponding `causes` (or similar) edge from `chemical` in the provided dictionary.

**Rationale:** This pattern leverages the ontology's structure, where specific relations are nested under broader ones. The presence of a specific causal link is a direct, machine-readable confirmation of a more general influence.

### Pattern 3.2: Tail is a Common "Effect" Hub

**Signal:** [Positive] — This pattern identifies candidates that are structurally positioned as common endpoints for `affects` relations, which is characteristic of true tails for this relation.

**Confidence:** [Medium] — While many correct tails are hubs, so are some hard negatives if they are also plausible effects. However, this pattern is excellent for filtering out candidates that are never or rarely affected, such as social groups or measurements.

**Verification Type:** [Deterministic] — This pattern relies on a quantitative count of a specific edge type from the graph.

**Verification Query:** Does the Tail candidate have a large number of incoming `affects_inv` edges?

**Where to Check:** The Tail candidate's "Top relations" in its Entity Dictionary entry.

**Accept if:** The count for the `affects_inv` relation is high (e.g., > 10).

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): Its dictionary entry shows `Top relations: affects_inv(42)`. — Hard Negative contrast: The hard negative `patient or disabled group` has a much lower count: `Top relations: affects_inv(2)`.

**Rationale:** Entities that represent fundamental biological processes, functions, and diseases are affected by many different things. This is reflected in the graph structure as a high in-degree for the `affects_inv` relation. This structural signature helps distinguish plausible effects from entities that are not typically influenced in this manner.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Compatibility

**Signal:** [Positive] — This pattern enforces the core semantic model of the relation: an active agent/stimulus influences a passive biological/behavioral target.

**Confidence:** [Medium] — This requires a general understanding of the entity types, but it's a powerful way to reject pairs that are syntactically plausible but semantically nonsensical for this specific relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an agent, substance, or process capable of exerting influence, and is the Tail a biological or behavioral process, function, or state that can be influenced?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be classified as an "actor" (e.g., substance, activity, process) and the Tail can be classified as a "target" (e.g., biological function, disease state, behavior).

**Concrete Example:**
- For `[Positive]`: Principle: "The `affects` relation connects an agent/stimulus to a biological or behavioral process/function/state it influences." — Correct answer type: `(biologically active substance, affects, cell function)` fits this principle perfectly. A substance is an agent, and cell function is a biological process. — Hard Negative contrast: `(health care activity, affects, patient or disabled group)` violates this principle. A `patient or disabled group` is a population, not a biological process. The activity is *applied to* the group to affect some underlying process *within* its members; the relation is misplaced.

**Rationale:** This pattern provides a sanity check that goes beyond keyword matching or simple structural paths. It ensures the fundamental roles of "actor" and "target" are respected, which is crucial for a broadly defined relation like `affects`. It helps filter out cases where other relations like `treats` or `occurs_in` would be more appropriate.

### Pattern 4.2: Hierarchical Function Violation

**Signal:** [Negative] — This pattern uses domain knowledge about biological organization to identify incorrect causal directionality between functions at different levels.

**Confidence:** [High] — This is a precise rule for disambiguating between closely related biological functions where one is a prerequisite for the other. It is highly reliable when applicable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a more fundamental or lower-level biological function that the Head function is built upon (e.g., cellular vs. organ level)?

**Where to Apply:** The names of the Head and Tail, when both are biological functions.

**Accept if:** The Tail represents a function at a lower level of biological organization than the Head (e.g., Tail is `cell function`, Head is `organ or tissue function`).

**Concrete Example:**
- For `[Negative]`: Principle: "In a biological hierarchy, a higher-level function is an emergent property of its constituent lower-level functions; it doesn't typically 'affect' them in this direction." — Hard Negative type: The pair `(organ or tissue function, affects, cell function)` is a hard negative in Sample 5. `Organ or tissue function` is built upon and requires `cell function`. The influence flows from cell to tissue, not the other way around in this context. — Correct answer contrast: The pair `(organ or tissue function, affects, physiologic function)` is correct. These are either peers or `organ or tissue function` is a component of a broader `physiologic function`, so there is no hierarchical violation.

**Rationale:** This pattern captures a key principle of systems biology. While feedback loops exist, the primary flow of functional dependency is from lower levels of organization to higher ones. A higher-level function doesn't "affect" its own foundation. This rule is critical for distinguishing between correct and incorrect candidates when both are plausible-sounding biological functions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | High       | Deterministic     | Always; strongest positive signal. |
| 2    | 2.2        | [Negative]            | High       | Deterministic     | Always; high-precision exclusion for social groups. |
| 3    | 2.3        | [Negative]            | High       | Semantic          | Always; high-precision exclusion for measurements. |
| 4    | 4.2        | [Negative]            | High       | Semantic          | When Head and Tail are both biological functions. |
| 5    | 2.1        | [Positive]            | High       | Semantic          | Always; broad-coverage signal for plausible tails. |
| 6    | 3.2        | [Positive]            | Medium     | Deterministic     | To filter out candidates that are not common "effects". |
| 7    | 4.1        | [Positive]            | Medium     | Semantic          | As a general semantic sanity check. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** The most precise signal is an existing, more specific causal path in the graph. It's direct, observable evidence.
- **Ranks 2 & 3 (2.2, 2.3):** These are high-precision, deterministic (or near-deterministic) negative filters that cleanly remove entire classes of incorrect candidates based on semantic type mismatches identifiable from names.
- **Rank 4 (4.2):** This is a highly precise domain-knowledge rule. When it applies (i.e., comparing functions in a hierarchy), it is very effective at resolving ambiguity between otherwise similar candidates. Its precision earns it a high rank.
- **Rank 5 (2.1):** This is the most powerful positive textual pattern for identifying the correct *type* of tail. It has high coverage but lower precision than the negative filters, as many hard negatives are also of the correct type.
- **Rank 6 (3.2):** This structural pattern serves a similar purpose to 2.1, identifying plausible "effect" entities. It's ranked lower because its discriminative power can be weak when comparing multiple plausible effects.
- **Rank 7 (4.1):** This is the most general principle. It's essential for understanding the relation but is the least specific pattern for automated application. It serves as a final check or a fallback when all other signals are absent.