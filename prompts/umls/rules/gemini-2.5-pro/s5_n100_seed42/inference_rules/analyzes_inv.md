# Relation Analysis: `analyzes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a substance that is analyzed by the Tail, which is an analytical or diagnostic procedure. This is the inverse of the `analyzes` relation, meaning if `(Tail, analyzes, Head)` is true, then `(Head, analyzes_inv, Tail)` is also true.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "procedure"

**Signal:** [Positive] — This is a strong positive signal because the correct Tail entity type is a procedure, and this is often explicitly in the name.

**Confidence:** [High] — The term "procedure" is a reliable and unambiguous indicator of the correct entity type for this relation.

**Verification Type:** [Deterministic] — This is a simple, literal substring match in the entity's name.

**Verification Query:** Does the Tail's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic **procedure**" — Hard Negative contrast: The name of the hard negative `clinical drug` does not contain "procedure".

**Rationale:** The `analyzes` relation connects a procedure to a substance it analyzes. Consequently, the tail of the `analyzes_inv` relation must be a procedure. This pattern directly identifies candidates of the correct type using a clear naming convention.

### Pattern 2.2: Tail Definition Describes an Analytical Activity

**Signal:** [Positive] — An entity that analyzes substances should have a definition reflecting this function.

**Confidence:** [High] — This is a core aspect of the entity's function. It is more robust than simple name matching and can identify correctly typed entities that don't follow a strict naming convention.

**Verification Type:** [Semantic] — This requires interpreting the definition to identify concepts related to analysis, diagnosis, or measurement.

**Verification Query:** Does the Tail's definition describe an activity of analysis, diagnosis, measurement, or examination of a specimen or substance?

**Where to Look:** The Tail entity definition.

**Accept if:** The definition contains keywords like "analysis", "diagnosis", "procedure", "determine", "measure", or "specimen".

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): "The frozen section procedure is a pathological laboratory procedure to perform rapid microscopic **analysis** of a **specimen**." — Hard Negative contrast: The definition for `neoplastic process` ("A neoplasm is a type of abnormal and excessive growth...") describes a biological process, not an analytical one.

**Rationale:** The function of an entity is often described in its definition. For a candidate to be a valid tail for `analyzes_inv`, its defined purpose should involve analysis or measurement, which this pattern verifies.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Procedural Entity Type

**Signal:** [Positive] — This pattern identifies candidates that are the correct semantic type (a procedure) by checking for co-occurring procedural relations.

**Confidence:** [High] — The presence of other procedural relations like `measures` or `assesses_effect_of` is a very strong indicator that the entity is a procedure capable of analysis.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types connected to the Tail candidate.

**Verification Query:** Does the Tail have an outgoing edge with the relation `measures` or `assesses_effect_of`?

**Where to Check:** The Tail's outgoing edges in the graph.

**Accept if:** The Tail has at least one outgoing edge of type `measures` or `assesses_effect_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- measures -> \`\_\_steroid\`` — Hard Negative contrast: The hard negative `clinical drug` has no outgoing `measures` or `assesses_effect_of` edges. Its dictionary entry shows: `- causes -> \`\_\_cell or molecular dysfunction\``, `- isa -> \`\_\_entity\``, etc.

**Rationale:** The relations `analyzes`, `measures`, and `assesses_effect_of` are functionally related and often apply to the same types of entities (procedures). A candidate that performs measuring is very likely to be a procedure, making it a plausible candidate for performing analysis as well.

### Pattern 3.2: Path through `measures`

**Signal:** [Positive] — The relation `measures` is a specific type of `analyzes`. If this path exists, the `analyzes` relation is highly probable.

**Confidence:** [High] — This is a very strong, specific signal. Measuring a substance is a form of analyzing it.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable two-hop path in the graph.

**Verification Query:** Does the Tail have an outgoing `measures` edge to the Head?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** An edge `(Tail, measures, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure` for query head `steroid`): `- measures -> \`\_\_steroid\`` — Hard Negative contrast: For the query `(steroid, analyzes_inv, ?)`, the hard negative `tissue` has no outgoing `measures` edge to `steroid`. Its dictionary entry shows relations like `- part_of -> \`\_\_organism\`` and `- location_of -> \`\_\_neoplastic process\``.

**Rationale:** The `measures` relation is semantically a subset of the `analyzes` relation. If a procedure is known to measure a substance, it is a very strong indicator that it also analyzes that substance. This pattern leverages a known, closely related fact to infer the target relation.

### Pattern 3.3: Path through `assesses_effect_of`

**Signal:** [Positive] — Assessing the effect of a substance is a form of analysis. The existence of this path is a strong indicator for the `analyzes` relation.

**Confidence:** [High] — Similar to `measures`, `assesses_effect_of` is a functionally related procedure that implies analysis.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable two-hop path in the graph.

**Verification Query:** Does the Tail have an outgoing `assesses_effect_of` edge to the Head?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** An edge `(Tail, assesses_effect_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure` for query head `steroid`): `- assesses_effect_of -> \`\_\_receptor\`` (from dictionary) and the sample data shows `(steroid, assesses_effect_of_inv, laboratory procedure)`, which confirms the edge `(laboratory procedure, assesses_effect_of, steroid)` exists. — Hard Negative contrast: For the query `(steroid, analyzes_inv, ?)`, the hard negative `clinical drug` has no outgoing `assesses_effect_of` edge to `steroid`.

**Rationale:** A procedure that assesses the effect of a substance must, by definition, involve some form of analysis of that substance or its biological impact. This makes it a strong proxy for the `analyzes` relation.

### Pattern 3.4: Disqualifying Tail Relations

**Signal:** [Negative] — This pattern identifies candidates that are of the wrong semantic type (e.g., substances, conditions, body parts) by looking for characteristic, non-procedural relations.

**Confidence:** [Medium] — This is a useful heuristic for filtering many incorrect candidates, but it's possible for a procedure to also have some of these relations (e.g., causing a side effect), so it's not perfectly precise.

**Verification Type:** [Deterministic] — This is a direct check for the presence of specific disqualifying edge types.

**Verification Query:** Does the Tail have an outgoing edge with any of the following relations: `causes`, `part_of`, `ingredient_of`, `manifestation_of`, or `consists_of`?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** The Tail has at least one outgoing edge with a relation from the set: {`causes`, `part_of`, `ingredient_of`, `manifestation_of`, `consists_of`}.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`clinical drug`): `- causes -> \`\_\_neoplastic process\`` — Correct answer contrast: The entity `diagnostic procedure` has no outgoing edges of type `causes`, `part_of`, `ingredient_of`, `manifestation_of`, or `consists_of`.

**Rationale:** Entities that are primarily defined by causing conditions, being parts of other things, or being ingredients are fundamentally different from procedures that perform analysis. The presence of these relations is a strong indicator that the candidate is the wrong semantic type to be analyzing a substance.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is Analytical, not Therapeutic

**Signal:** [Positive] — This pattern uses domain knowledge to ensure the candidate procedure has the correct purpose (analysis) for this relation.

**Confidence:** [Medium] — This is a sound principle, but distinguishing can sometimes be complex (e.g., theranostics), and it relies on interpreting names/definitions which may be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity an analytical or diagnostic activity, rather than a therapeutic or treatment activity?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Tail's purpose is understood to be for gathering information (diagnosis, measurement, testing) rather than for treating a condition (therapy, surgery, cure).

**Concrete Example:**
- For `[Positive]`: Principle: "The `analyzes` relation connects an information-gathering action to a substance, not a treatment action." — Correct answer type: "Entities like `diagnostic procedure` or `laboratory procedure` are fundamentally for information gathering." — Hard Negative contrast: "A hypothetical candidate like `chemotherapy` or `surgical procedure` would be a poor fit, as their primary purpose is therapeutic intervention, not analysis of a substance in this context."

**Rationale:** The `analyzes` relation is specific to diagnostic or analytical activities. General knowledge provides a crucial filter to distinguish these from other types of procedures (e.g., therapeutic, preventative) that might also be found in the knowledge graph but are inappropriate for this specific relation. This is useful when other signals are absent or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always; highest precision signal linking the specific Head and Tail.       |
| 2    | 3.3        | [Positive] | [High]     | [Deterministic]   | Always; another highest precision signal linking the specific Head and Tail. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When 3.2/3.3 fail; strong, deterministic check on Tail's type via name.    |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | When 3.2/3.3 fail; strong, structural check on Tail's semantic type.       |
| 5    | 2.2        | [Positive] | [High]     | [Semantic]        | As a semantic complement to 2.1/3.1 to confirm Tail's function.            |
| 6    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | To filter out candidates that are clearly the wrong semantic type.         |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback or for resolving ambiguity between different procedure types. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (3.2, 3.3):** These path-based patterns are ranked highest because they use existing, highly correlated relations (`measures`, `assesses_effect_of`) to confirm the specific `(Head, Tail)` pair. This is the most precise form of evidence.
- **Rank 3-4 (2.1, 3.1):** These patterns are ranked next. They are highly reliable, deterministic checks for the *semantic type* of the Tail candidate. They confirm the candidate is a "procedure" either by its name (2.1) or its structural role in the graph (3.1), which is a prerequisite for this relation.
- **Rank 5 (2.2):** This semantic pattern serves as a powerful confirmation or alternative to the deterministic type checks, providing broader coverage for entities that may not follow strict naming or structural conventions.
- **Rank 6 (3.4):** This negative pattern is a useful filter to prune obviously incorrect candidates. It is ranked lower than the positive signals because its goal is to reduce the search space rather than identify the correct answer, and negative heuristics can sometimes be brittle.
- **Rank 7 (4.1):** The General Knowledge pattern is ranked last as it is the broadest and requires reasoning beyond the KG's explicit structure. It is a valuable fallback for ambiguous cases not resolved by more direct evidence.