# Relation Analysis: `assesses_effect_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a substance, entity, or phenomenon whose effect is assessed by the Tail, which is typically a procedure or method. This is the inverse of `assesses_effect_of`, meaning the underlying relationship is `(Tail, assesses_effect_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — This is a positive signal because the entity performing an assessment is, by definition, a procedure or method.

**Confidence:** [High] — The names of both correct answers contain this keyword, while none of the hard negatives do, making it a highly discriminative signal.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of a specific substring in the entity's name.

**Verification Query:** Does the Tail's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "procedure" — Hard Negative contrast: The name `nucleic acid nucleoside or nucleotide` does not contain the word "procedure".

**Rationale:** The `assesses_effect_of` relation connects a procedure (the subject) to a substance or phenomenon (the object). In the inverse relation `assesses_effect_of_inv`, the Tail must therefore be a procedure. The presence of the word "procedure" in the Tail's name is a strong indicator of this correct entity type.

### Pattern 2.2: Tail is a Substance or Chemical

**Signal:** [Negative] — This is a negative signal because a substance cannot assess the effect of another substance in the context of this relation; an action or procedure is required.

**Confidence:** [High] — This pattern correctly identifies and excludes the majority of hard negatives, which are substances, while not firing on the correct answers, which are procedures.

**Verification Type:** [Semantic] — This requires interpreting the entity's name or description to classify it as a substance or chemical.

**Verification Query:** Does the Tail's name or description indicate it is a chemical, substance, compound, element, or biological molecule?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail's name or description contains keywords such as "chemical", "substance", "compound", "element", "ion", "isotope", "acid", "nucleotide", or similar terms denoting a substance.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`inorganic chemical`): "chemical" — Correct answer contrast: The name `diagnostic procedure` and its description refer to a process, not a substance.

**Rationale:** The Tail in an `assesses_effect_of_inv` relation must be the actor performing the assessment (a procedure). If the Tail candidate is itself a substance or chemical, it cannot fulfill this role, making it an invalid candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence with `measures_inv` or `analyzes_inv`

**Signal:** [Positive] — This is a positive signal because procedures that assess a chemical's effect are often the same ones that measure or analyze it.

**Confidence:** [High] — Both correct answers have these parallel edges to the Head, while none of the hard negatives do, making this an extremely precise and reliable signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does an edge of type `measures_inv` or `analyzes_inv` exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges in the entity dictionary.

**Accept if:** An edge `(Head, measures_inv, Tail)` or `(Head, analyzes_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): The Head `chemical viewed structurally` has the edges `- measures_inv -> \`diagnostic procedure\`` and `- analyzes_inv -> \`diagnostic procedure\``. — Hard Negative contrast: For the hard negative `nucleic acid nucleoside or nucleotide`, the entity dictionary for `chemical viewed structurally` shows existing relations are `interacts_with` and `isa_inv`, but not `measures_inv` or `analyzes_inv`.

**Rationale:** The relations `assesses_effect_of`, `measures`, and `analyzes` are semantically related actions often performed by the same types of procedures on the same types of substances. The presence of `measures_inv` or `analyzes_inv` as parallel edges strongly suggests that `assesses_effect_of_inv` is also a valid relation.

### Pattern 3.2: Tail has Outgoing `assesses_effect_of` Edges

**Signal:** [Positive] — This is a positive signal because it confirms the Tail candidate is of the correct functional type to be the source of an assessment relation.

**Confidence:** [High] — Both correct answers have numerous outgoing `assesses_effect_of` edges, confirming their role as assessors. None of the hard negatives have this property.

**Verification Type:** [Deterministic] — This pattern checks for the existence of at least one outgoing edge of a specific type from the candidate entity.

**Verification Query:** Does the Tail have any outgoing edges of type `assesses_effect_of`?

**Where to Check:** The Tail candidate's list of neighbors in the entity dictionary.

**Accept if:** The Tail's neighbor list contains one or more outgoing edges of the type `assesses_effect_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): `- assesses_effect_of -> \`chemical\`` (and 30 others). — Hard Negative contrast: The entity dictionary for `nucleic acid nucleoside or nucleotide` shows no outgoing `assesses_effect_of` edges; it only has incoming ones (listed as `assesses_effect_of_inv`).

**Rationale:** The query `(Head, assesses_effect_of_inv, Tail)` corresponds to the base fact `(Tail, assesses_effect_of, Head)`. Therefore, any valid Tail must be an entity capable of being the source of an `assesses_effect_of` relation. Checking for the existence of such edges from the candidate confirms it belongs to the correct class of entities (procedures that assess things).

### Pattern 3.3: Tail Shares a Substance Hypernym with the Head

**Signal:** [Negative] — This is a negative signal because the relation connects a procedure to a substance; if both Head and Tail are substances of the same type, the relation is illogical.

**Confidence:** [High] — This pattern correctly excludes most hard negatives, which are substances like the head, and does not fire on the correct answers, which are procedures.

**Verification Type:** [Deterministic] — This pattern checks for a specific structural configuration of `isa` edges.

**Verification Query:** Does the Tail have an `isa` edge to a common hypernym (e.g., `chemical`, `substance`) that the Head also has an `isa` edge to?

**Where to Check:** The `isa` outgoing edges of both the Head and the Tail candidate.

**Accept if:** The Head and Tail share a common hypernym that identifies them both as substances (e.g., `chemical`, `substance`, `physical object`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organophosphorus compound`): It has an edge `- isa -> \`chemical\``. The Head `chemical viewed structurally` also has an edge `- isa -> \`chemical\``. — Correct answer contrast: The entity `diagnostic procedure` does not have an `isa` edge to `chemical`; its hypernyms relate to activities.

**Rationale:** This pattern structurally enforces the semantic constraint that the assessor (Tail) and the assessed (Head) must be of different fundamental types. If both entities are classified under the same substance-related hypernym, the candidate is highly likely to be incorrect.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Mismatch

**Signal:** [Positive] — This is a positive signal because it favors candidates that adhere to the fundamental semantic structure of an assessment relation (action on an object).

**Confidence:** [Medium] — This is a strong ontological principle, but its application relies on interpreting entity names and descriptions, which is less precise than direct structural or textual matches. It serves as a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head a substance/object and is the Tail an action/procedure/method?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Head entity represents a physical or chemical entity (e.g., a compound, element, protein) and the Tail entity represents a process, procedure, or method used for analysis or diagnosis.

**Concrete Example:**
- For `[Positive]`: Principle: "Assessment relations connect an action (the assessor) to an object (the assessed)." — Correct answer type: A `diagnostic procedure` is an action/process, making it a suitable type to assess something. — Hard Negative contrast: An `inorganic chemical` is an object/substance. A substance cannot 'assess' another substance in this context; it can only interact with it.

**Rationale:** This pattern captures the core semantics of the 'assesses' verb. The entity performing the assessment (the Tail in `assesses_effect_of_inv`) must be an activity or process, while the entity being assessed (the Head) is the object of that action. This provides a crucial sanity check when more specific textual or structural signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. Strongest signal if `measures_inv`/`analyzes_inv` exist. |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1 is absent. Checks if the candidate is the right functional type. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Strong positive signal based on a keyword in the candidate's name.         |
| 4    | 2.2        | [Negative] | [High]     | [Semantic]        | Strong negative filter to disqualify candidates that are substances.         |
| 5    | 3.3        | [Negative] | [High]     | [Deterministic]   | A structural version of 2.2; disqualify if Head/Tail share substance type. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback when other signals are weak; checks for conceptual type mismatch.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1)** is ranked first because it identifies a direct, highly correlated structural feature (`measures_inv`/`analyzes_inv` edges) that is both extremely precise and deterministic.
- **Rank 2 (Pattern 3.2)** is next as it provides strong, deterministic evidence about the candidate's functional role in the graph, which is a direct consequence of the relation's meaning.
- **Rank 3 (Pattern 2.1)** uses a high-precision textual keyword ("procedure") that is a reliable indicator of the correct entity type. It's ranked below the structural patterns as it's slightly less general (a procedure could be named without the keyword).
- **Ranks 4 & 5 (Patterns 2.2 & 3.3)** are powerful negative filters that work in tandem to exclude a large class of incorrect candidates (substances). They are ranked after the primary positive signals.
- **Rank 6 (Pattern 4.1)** is last because it is the most general and requires semantic interpretation. It's a valuable fallback to ensure the fundamental logic of the relation holds when other, more concrete signals are not present.