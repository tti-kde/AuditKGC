# Relation Analysis: `uses`

## 1. Basic Properties

**Core Meaning:** The Head entity (an activity, procedure, or group) employs or makes use of the Tail entity (a substance, device, or concept) as a tool, resource, or method to achieve a goal.

---

## 2. Textual Patterns

### Pattern 2.1: Inherently Harmful Substance

**Signal:** [Negative] — An entity whose primary function is beneficial (like a procedure) is unlikely to "use" something defined as inherently harmful or poisonous.

**Confidence:** [High] — The names "hazardous" and "poisonous" are strong, unambiguous indicators of a substance's nature, making it an unsuitable tool for most standard procedures.

**Verification Type:** [Deterministic] — This pattern relies on a direct keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "hazardous" or "poisonous"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains "hazardous" or "poisonous".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "hazardous or poisonous substance" — Correct answer contrast: The name `medical device` does not contain these keywords and implies a beneficial or neutral purpose.

**Rationale:** The `uses` relation implies a purposeful application. A procedure or group typically uses tools to achieve a constructive goal. An entity explicitly named as a hazard is fundamentally misaligned with this purpose, making it a very unlikely candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Known User Confirmation

**Signal:** [Positive] — This pattern confirms that the Head entity is a known user of the Tail entity based on existing inverse relations in the graph.

**Confidence:** [High] — The presence of a `(Tail, uses_inv, Head)` edge is a direct, pre-existing confirmation of the relationship, making it a highly reliable signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail entity have an incoming `uses_inv` edge originating from the Head entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbor list contains an entry `- uses_inv -> \`\_\_Head_entity\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- uses_inv -> \`\_\_therapeutic or preventive procedure\`` — Hard Negative contrast: The hard negative `clinical drug` (for the same query `(therapeutic or preventive procedure, uses, ?)`), does not have a `uses_inv` edge from `therapeutic or preventive procedure` in its neighbor list.

**Rationale:** This pattern leverages the fact that if `(Head, uses, Tail)` is a true fact, its inverse `(Tail, uses_inv, Head)` may already exist in the knowledge graph. Finding this inverse edge is the strongest possible structural evidence. This is particularly effective for confirming correct answers like `(therapeutic or preventive procedure, uses, antibiotic)`.

### Pattern 3.2: Analyte/Measurement Target Exclusion

**Signal:** [Negative] — This pattern identifies candidates that are the *subject* of the Head's action (e.g., something being measured) rather than a tool being *used*.

**Confidence:** [High] — The relations `measures` and `analyzes` have a distinct meaning from `uses`. If a procedure measures a substance, it is treating it as an analyte, not a tool. This is a strong semantic exclusion.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of other specific relations between the Head and Tail.

**Verification Query:** Does an edge of type `measures` or `analyzes` exist from the Head entity to the Tail entity?

**Where to Check:** The existing relations between the Head and the candidate Tail, as listed in the sample case data.

**Accept if:** An existing relation `(Head, measures, Tail)` or `(Head, analyzes, Tail)` is present.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`amino acid peptide or protein`): For the query `(diagnostic procedure, uses, ?)`, the sample case shows `Existing relations with Head: [analyzes, assesses_effect_of]`. — Correct answer contrast: For the correct answer `medical device` in the same query, no such `analyzes` or `measures` relation is listed.

**Rationale:** A diagnostic procedure might `measure` the level of an amino acid or `analyze` it, but it does not `use` the amino acid as a tool in the same way it `uses` an MRI machine. This pattern correctly distinguishes the object of an action from the instrument of an action.

### Pattern 3.3: Group-Produces-Tool Heuristic

**Signal:** [Positive] — For Heads that are social or demographic groups, this pattern observes that things they "produce" are often also things they "use".

**Confidence:** [Medium] — This pattern is a strong heuristic for `group` entities, as seen in the `population group` and `family group` samples, but it is not perfect and has observed counterexamples (e.g., `medical device` for `family group`).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a `produces` edge between the Head and Tail.

**Verification Query:** Does an edge of type `produces` exist from the Head entity to the Tail entity?

**Where to Check:** The existing relations between the Head and the candidate Tail, as listed in the sample case data.

**Accept if:** An existing relation `(Head, produces, Tail)` is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research device`): For the query `(population group, uses, ?)`, the sample case shows `Existing relations with Head: [produces]`. — Hard Negative contrast: For the hard negative `medical device` in the same query, the sample case shows no existing relations, so the `produces` link is absent.

**Rationale:** In the context of this knowledge graph, the `produces` relation for groups seems to indicate a strong association, such as being the subject of research that produces data, or the target demographic for a product. This association often co-occurs with the `uses` relation, making it a useful, though imperfect, positive signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Functional Purpose Mismatch

**Signal:** [Negative] — This pattern provides evidence against a candidate when its primary purpose is fundamentally misaligned with the Head entity's purpose.

**Confidence:** [Medium] — This requires reasoning about the typical functions of entities, which is not always explicit in the KG. However, for clear cases like diagnosis vs. treatment, it is a reliable negative signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical or research knowledge, is the primary function of the Tail entity incompatible with the primary function of the Head entity?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of common-sense or domain-specific workflows (e.g., clinical practice).

**Accept if:** The Tail's function is known to be part of a different, often subsequent, process than the Head's function (e.g., Tail is for treatment, Head is for diagnosis).

**Concrete Example:**
- For `[Negative]`: Principle: "Diagnosis precedes treatment." — Hard Negative type: `drug delivery device` is a tool for treatment. When the Head is `diagnostic procedure`, its purpose is diagnosis. Using a treatment tool for diagnosis is a functional mismatch. — Correct answer contrast: `medical device` is a valid tool because many medical devices (e.g., stethoscopes, imaging machines) are specifically designed for diagnosis.

**Rationale:** The `uses` relation implies a logical, functional relationship. A diagnostic procedure uses diagnostic tools. A therapeutic procedure uses therapeutic tools. When a candidate tool's purpose is clearly out of sync with the procedure's goal (e.g., using a treatment device for diagnosis), the `uses` relationship is unlikely to hold. This pattern captures real-world constraints not always explicit in the graph structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | High       | Deterministic     | Always check first for this direct confirmation.                           |
| 2    | 3.2        | [Negative] | High       | Deterministic     | Always apply to filter out candidates that are subjects, not tools.        |
| 3    | 2.1        | [Negative] | High       | Deterministic     | Apply as a high-precision filter to disqualify inherently harmful entities. |
| 4    | 4.1        | [Negative] | Medium     | Semantic          | Use to resolve ambiguity, especially when structural signals are sparse.   |
| 5    | 3.3        | [Positive] | Medium     | Deterministic     | Apply as a positive heuristic when the Head is a `group` entity.           |

**Application order:** Apply patterns top-down. The high-confidence deterministic patterns (3.1, 3.2, 2.1) should be given the most weight. Pattern 3.1 is the strongest positive evidence, while 3.2 and 2.1 are strong negative filters. Pattern 4.1 provides a semantic check to catch mismatches the structural patterns miss. Pattern 3.3 is a lower-confidence heuristic applied specifically to group-type heads.

**Priority rationale:**

- **Pattern 3.1 (Known User)** is ranked first because it is the most precise, using a direct inverse edge as confirmation. It is the strongest possible evidence short of observing the query edge itself.
- **Pattern 3.2 (Analyte/Measurement Target Exclusion)** is ranked second. It is a high-precision negative filter based on a clear, mutually exclusive semantic distinction captured by explicit graph edges.
- **Pattern 2.1 (Inherently Harmful Substance)** is ranked third. It is also a high-precision negative filter, but it relies on a simple name-based heuristic, making it slightly less fundamental than the graph-based semantic exclusion of 3.2.
- **Pattern 4.1 (Functional Purpose Mismatch)** is ranked fourth. As a semantic pattern, it is less precise than the deterministic checks above it, but it is crucial for resolving cases where the graph structure is ambiguous, by introducing real-world functional knowledge.
- **Pattern 3.3 (Group-Produces-Tool Heuristic)** is ranked last because it is a heuristic with known exceptions. While useful for generating candidates for a specific Head type (`group`), its lower reliability places it below the more universally applicable and higher-precision patterns.