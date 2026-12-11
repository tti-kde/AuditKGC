# Relation Analysis: `indicates_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a condition, process, or state that is indicated by the Tail entity, which is typically an observable finding or measurement. This is the inverse of `indicates`, so if `(Tail, indicates, Head)` is true, then `(Head, indicates_inv, Tail)` is also true.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Finding, Test, or Factor

**Signal:** [Positive] — The name of the Tail entity explicitly describes its role as a type of finding, measurement, or contributing factor, which aligns with the function of an indicator.

**Confidence:** [High] — These keywords are strongly correlated with the concept of an indicator in a biomedical context and are consistently absent in the hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific substrings in the entity name.

**Verification Query:** Does the Tail's name contain the substring "result", "test", or "factor"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains one of the specified substrings.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or test **result**" — Hard Negative contrast: The name `enzyme` does not contain "result", "test", or "factor".
- For `[Positive]`: Correct answer (`immunologic factor`): "immunologic **factor**" — Hard Negative contrast: The name `hormone` does not contain "result", "test", or "factor".

**Rationale:** In the biomedical domain, entities whose names include "test", "result", or "factor" are fundamentally related to observation, measurement, and evidence. This pattern captures the essential nature of an indicator, which is to provide evidence for another condition.

### Pattern 2.2: Tail is an Active Substance

**Signal:** [Negative] — The Tail is described as a substance with a direct biological function (e.g., catalyst, signaling molecule), making it a causal agent or component rather than an indicator or observation.

**Confidence:** [Medium] — This is a strong heuristic, but it's possible for the level of an active substance to be used as an indicator. However, the entity itself is the agent, not the measurement, which is a key distinction.

**Verification Type:** [Semantic] — It requires interpreting the definition to understand the entity's biological role.

**Verification Query:** Does the Tail's definition describe it as a "catalyst", "signaling molecule", or "micronutrient"?

**Where to Look:** The Tail entity's definition.

**Accept if:** The definition contains phrases that describe a direct, active biological role.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`enzyme`): "Enzymes are macromolecular biological **catalysts** that accelerate chemical reactions." — Correct answer contrast: The definition for `laboratory or test result` describes it as a "blood test... used to screen for syphilis," which is an observational procedure, not an active substance.
- For `[Negative]`: Hard Negative (`hormone`): "A hormone... is any member of a class of **signaling molecules**..." — Correct answer contrast: The definition for `laboratory or test result` does not describe it as a signaling molecule.

**Rationale:** This pattern distinguishes between entities that are observations (indicators) and entities that are actors within a biological system. While the level of an active substance can be measured (which would be a `laboratory or test result`), the substance itself is part of the mechanism, not the evidence of the mechanism's state.

### Pattern 2.3: Tail is an Organism or Abstract Activity

**Signal:** [Negative] — The Tail belongs to a semantic category (like a whole organism or a human social activity) that is incompatible with the role of a biomedical indicator.

**Confidence:** [High] — It is ontologically incorrect for a whole organism like a fish or an abstract concept like an educational activity to be a direct indicator of a specific biological condition in this context.

**Verification Type:** [Semantic] — This requires recognizing the high-level category of the Tail entity from its name or definition.

**Verification Query:** Does the Tail's name or definition identify it as a type of organism or a non-biomedical human activity?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The entity is clearly an organism (e.g., `fish`, `archaeon`) or a social/governmental activity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`fish`): "Fish are gill-bearing aquatic craniate animals..." — Correct answer contrast: `laboratory or test result` is a concept related to medical findings, not an animal.
- For `[Negative]`: Hard Negative (`educational activity`): "Kyiv Islamic Cultural Centre... mosque and cultural organization..." — Correct answer contrast: `immunologic factor` is a component of a biological system, not a social activity.

**Rationale:** This pattern provides a strong filter to eliminate candidates that are categorically incorrect. The `indicates` relation in this KG is constrained to the biomedical domain, and entities from other domains like zoology or sociology are invalid tails.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Indicator

**Signal:** [Positive] — The Tail entity is already established in the graph as an indicator for other conditions, demonstrating it is the correct type of entity to serve this role.

**Confidence:** [High] — An entity that has outgoing `indicates` edges is, by definition, an indicator. This is a very reliable signal about the entity's fundamental role in the knowledge graph's ontology.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `indicates` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list for the Tail entity contains at least one edge of the form `indicates -> [Some Entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): `- indicates -> acquired abnormality` — Hard Negative contrast: The neighbor list for `enzyme` does not contain any outgoing `indicates` edges.
- For `[Positive]`: Correct answer (`immunologic factor`): `- indicates -> bacterium` — Hard Negative contrast: The neighbor list for `receptor` does not contain any outgoing `indicates` edges.

**Rationale:** This pattern leverages the existing graph structure to validate a candidate's type. If the graph already encodes that an entity `X` can indicate something, it is highly probable that `X` can also indicate other related conditions. This pattern was 100% effective in identifying correct answers and rejecting hard negatives in the samples.

### Pattern 3.2: Tail is a Manifestation or Evaluation of the Head

**Signal:** [Positive] — The graph already contains a direct path stating that the Tail is a manifestation, evaluation, or measurement of the Head, which is semantically very close to indication.

**Confidence:** [High] — Relations like `manifestation_of` and `evaluation_of` are conceptually adjacent to `indicates`. If a test result is an evaluation of a disease, it is almost certainly an indicator for it.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge between the Tail and the Head.

**Verification Query:** Does the Tail have an outgoing `manifestation_of`, `evaluation_of`, `measurement_of`, or `associated_with` edge pointing to the Head?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** An edge `(Tail, R, Head)` exists, where `R` is one of `manifestation_of`, `evaluation_of`, `measurement_of`, or `associated_with`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): `- evaluation_of -> disease or syndrome` (when Head is `disease or syndrome`). — Hard Negative contrast: The `enzyme` entity does not have an `evaluation_of` edge to `disease or syndrome`; its relations are `causes`, `complicates`, etc.

**Rationale:** This pattern identifies pre-existing semantic paths that strongly imply the `indicates` relationship. It's a highly precise rule that leverages relational compositionality, where `(Tail, evaluation_of, Head)` strongly suggests `(Tail, indicates, Head)`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Observation, Head is an Inferred Condition

**Signal:** [Positive] — This pattern captures the core epistemological function of indication in science and medicine: using observable phenomena to infer the existence of latent, non-obvious states.

**Confidence:** [Medium] — This principle is sound but requires domain knowledge to apply, making it less deterministic than structural or keyword-based patterns. It serves as a valuable fallback when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity a type of observable finding or measurement, and is the Head entity a type of underlying condition or process that would be inferred from such a finding?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biomedical practice.

**Accept if:** The Tail represents an observable concept (e.g., a test result, a sign, a symptom, a measured factor) and the Head represents a latent state (e.g., a disease, dysfunction, or biological process).

**Concrete Example:**
- For `[Positive]`: Principle: "Indicators are observable phenomena that point to underlying, non-obvious conditions." — Correct answer type: A `laboratory or test result` is by definition an observation used to infer a patient's state. An `immunologic factor` (like an antibody titer) is a measurable quantity used to diagnose infections or autoimmune diseases. — Hard Negative contrast: An `enzyme` or `hormone` is a functional component within a biological system. While their levels can be measured (which would be a `laboratory or test result`), the substances themselves are actors in a process, not observations of it.

**Rationale:** This pattern formalizes the fundamental semantics of "indication" in a biomedical context. It provides a robust reasoning framework that explains why entities like `laboratory or test result` are valid indicators while functional components like `enzyme` are not. It is especially useful for novel entities where explicit structural or textual cues may be missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always check first. A direct `manifestation_of` or `evaluation_of` path is the strongest signal. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | If 3.2 fails, check if the Tail is a known indicator type in the graph.      |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | If structural signals are absent, check for highly reliable keywords in the Tail's name. |
| 4    | 2.3        | [Negative] | [High]     | [Semantic]        | Use as a high-confidence filter to prune categorically incorrect candidates (e.g., organisms, activities). |
| 5    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Use to filter out candidates that are functional substances rather than observations. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when other patterns are inconclusive to reason from first principles. |

**Application order:** Apply patterns top-down. The highest-ranked patterns (3.2, 3.1) are extremely precise and rely on concrete graph structure. If they fire, the candidate is very likely correct. The textual patterns (2.1, 2.3, 2.2) are next, providing strong evidence from entity names and definitions. The negative patterns (2.3, 2.2) are excellent for filtering out invalid candidates early. The General Knowledge pattern (4.1) is ranked last as it is the most abstract and should be used to resolve ambiguity or handle cases with sparse KG information.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it checks for a direct, highly correlated semantic path between the specific Head and Tail, making it the most precise signal.
- **Pattern 3.1** is second because it validates the *type* of the Tail entity using its established role elsewhere in the graph. It's slightly less specific than 3.2 but has broader coverage across different indicator types.
- **Pattern 2.1** is third, using deterministic textual cues. It's highly reliable but ranked below structural patterns as names can sometimes be less formal than graph relations.
- **Patterns 2.3 and 2.2** are negative filters. 2.3 is ranked higher as it prunes ontologically distant and obviously incorrect candidates. 2.2 performs a more subtle semantic distinction and is ranked below.
- **Pattern 4.1** is last because it relies on general domain reasoning, which is less precise and more interpretive than direct evidence from the graph structure or entity text. It's the foundational principle that underpins the other patterns and serves as a final check.