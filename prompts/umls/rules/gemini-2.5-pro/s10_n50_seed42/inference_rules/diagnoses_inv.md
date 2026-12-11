# Relation Analysis: `diagnoses_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a procedure, sign, or substance used to diagnose the Head entity, which is a medical condition, disease, or abnormality.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Diagnostic Process or Observation

**Signal:** [Positive] — This pattern identifies entities whose stated purpose is diagnosis or observation, which aligns with the core meaning of the relation.

**Confidence:** [High] — Keywords like "procedure," "diagnosis," and "symptom" are strong, direct indicators of an entity's role in the diagnostic process.

**Verification Type:** [Semantic] — This requires interpreting the meaning of words like "procedure" or "symptom" in context, not just matching substrings.

**Verification Query:** Does the Tail's name or definition contain keywords like "procedure", "diagnosis", "sign", "symptom", "assessment", or "analysis"?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name or definition contains words indicating it is a process, observation, or method for diagnosis.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: `medical device` has a much broader definition ("...any device intended to be used for medical purposes.") that lacks these specific diagnostic keywords.

**Rationale:** The `diagnoses` relation connects a diagnostic tool/method to a condition. Entities whose names or definitions explicitly mention being a "procedure," "sign," or "symptom" are by definition part of this process.

### Pattern 2.2: Tail is a Result or Finding

**Signal:** [Negative] — This pattern identifies entities that are the *outcome* of a diagnostic process, not the process itself, which is a common point of confusion.

**Confidence:** [High] — The distinction between a process and its result is fundamental. An entity described as a "result" or "finding" is conceptually different from one that performs a diagnosis.

**Verification Type:** [Semantic] — This relies on understanding the semantic difference between a process (diagnosis) and its outcome (result).

**Verification Query:** Does the Tail's name or definition identify it as a "result" or "finding"?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name or definition contains the word "result" or "finding".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): The entity name explicitly contains "result". — Correct answer contrast: `laboratory procedure` is defined as a "procedure to perform rapid microscopic analysis," focusing on the action, not the outcome.

**Rationale:** The `diagnoses` relation requires the agent of diagnosis (the Tail) to be a process or tool. A "result" or "finding" is the data produced by such a process and is therefore an incorrect candidate. It may `indicate` a disease, but it does not `diagnose` it.

### Pattern 2.3: Tail is for Treatment or Prevention

**Signal:** [Negative] — This pattern disqualifies entities whose primary purpose is therapeutic or preventive, which is distinct from diagnosis.

**Confidence:** [High] — The medical concepts of diagnosis, treatment, and prevention are distinct. An entity explicitly for treatment or prevention is not used for diagnosis.

**Verification Type:** [Semantic] — This requires understanding the functional purpose described by words like "therapeutic" or "delivery."

**Verification Query:** Does the Tail's name or definition explicitly state its purpose is "treatment", "prevention", "therapeutic", or the "delivery" of a drug?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name or definition contains keywords like "treat", "therapeutic", "preventive", or "delivery".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The entity name explicitly contains "therapeutic or preventive". — Correct answer contrast: `diagnostic procedure` is defined as a "process of determining which disease or condition explains a person's symptoms," which is for identification, not treatment.

**Rationale:** The KG separates diagnostic relations (`diagnoses`) from therapeutic ones (`treats`, `prevents`). An entity whose purpose is explicitly stated as treatment or prevention is functionally unsuited for the `diagnoses` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `diagnoses` Edges

**Signal:** [Positive] — The presence of outgoing `diagnoses` edges is direct structural evidence that the Tail entity is capable of performing a diagnosis.

**Confidence:** [High] — This is a very strong structural indicator of the entity's function within the knowledge graph's ontology. If an entity diagnoses other things, it's a diagnostic entity.

**Verification Type:** [Deterministic] — This is a binary check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing edge with the relation type `diagnoses`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `diagnoses -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- diagnoses -> \`\_\_experimental model of disease\`` — Hard Negative contrast: The `finding` entity's neighbor list contains `associated_with`, `evaluation_of`, `manifestation_of`, etc., but no outgoing `diagnoses` edges.

**Rationale:** In the context of `(Head, diagnoses_inv, ?Tail)`, we are looking for a `Tail` such that `(Tail, diagnoses, Head)` is true. An entity that has existing `(Tail, diagnoses, OtherEntity)` edges is structurally proven to be the correct type of entity to be the subject of a `diagnoses` triple.

### Pattern 3.2: Tail `indicates` a Condition

**Signal:** [Negative] — The `indicates` relation is used by results or findings, which are outcomes of a diagnostic process, not the process itself.

**Confidence:** [Medium] — This is a strong negative signal, but its confidence is medium because its absence is not a positive signal. It reliably identifies "result" type entities, which are consistently hard negatives.

**Verification Type:** [Deterministic] — This is a binary check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing edge with the relation type `indicates`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `indicates -> ...`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): `- indicates -> \`\_\_acquired abnormality\`` — Correct answer contrast: The `laboratory procedure` entity has no outgoing `indicates` edges in its neighbor list.

**Rationale:** The graph uses `indicates` for entities like `laboratory or test result` to link them to conditions. This structurally separates them from entities like `laboratory procedure` which use the `diagnoses` relation. The presence of an outgoing `indicates` edge is a strong clue that the entity is a "result," making it an incorrect candidate for `diagnoses_inv`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Diagnostic Naming Conventions

**Signal:** [Positive] — This pattern leverages common medical terminology to identify likely diagnostic entities even when explicit definitions or structural links are sparse.

**Confidence:** [Medium] — While often correct, naming conventions can be ambiguous or misleading. This pattern is best used as a secondary signal or for candidate generation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name follow a common naming convention for diagnostic tools or procedures in medicine?

**Where to Apply:** The Tail entity name.

**Accept if:** The Tail's name contains substrings that are standard in medical diagnostics, such as "scan", "test", "assay", "scope", "-graphy", "-metry", or "procedure".

**Concrete Example:**
- For `[Positive]`: Principle: "In medicine, diagnostic methods are often named with suffixes or keywords that describe the technique." — Correct answer type: "An entity named `PET Scan` or `Blood Assay` would be a strong candidate. The correct answers `diagnostic procedure` and `laboratory procedure` fit this pattern." — Hard Negative contrast: "An entity named `Stent` or `Pacemaker` (types of `medical device`) would not fit this pattern, as these names denote therapeutic implants, not diagnostic tests."

**Rationale:** This pattern captures domain-specific naming conventions that are not always explicitly defined in the entity description. It provides a valuable heuristic when other signals are absent, allowing inference based on the typical structure of medical terms.

### Pattern 4.2: Therapeutic vs. Diagnostic Purpose

**Signal:** [Negative] — This pattern uses domain knowledge to distinguish between interventions that identify a problem (diagnostic) and those that fix it (therapeutic).

**Confidence:** [Medium] — This requires external domain knowledge about the entity's function, which may not always be obvious from its name alone, but is a powerful discriminator when applicable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the primary purpose of the Tail entity therapeutic or preventive, rather than diagnostic?

**Where to Apply:** The Tail entity name and definition, interpreted with general medical knowledge.

**Accept if:** The Tail is generally known as a treatment, cure, or preventive measure, not a tool for identifying a condition.

**Concrete Example:**
- For `[Negative]`: Principle: "Medical interventions are broadly categorized as diagnostic, therapeutic, or preventive; the `diagnoses` relation is specific to the first category." — Hard Negative type: "`drug delivery device` is inherently for treatment. A `vaccine` would be for prevention. A `chemotherapy regimen` would be for treatment. These are not used to identify a disease, but to act on it." — Correct answer contrast: "A `biopsy` (a `laboratory procedure`) is used to identify cancer, not primarily to treat it in that context."

**Rationale:** This pattern formalizes the distinction captured in Pattern 2.3 but applies it more broadly using domain knowledge, not just keyword matching. It helps exclude candidates like `drug delivery device` or `medical device` (e.g., a pacemaker) whose purpose is clearly not diagnostic, even if the words "treat" or "prevent" are absent from their immediate description.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | To confirm a candidate is structurally capable of diagnosis.               |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | To disqualify candidates that are outcomes/results, not processes.         |
| 3    | 2.3        | [Negative] | [High]     | [Semantic]        | To disqualify candidates whose purpose is explicitly treatment/prevention. |
| 4    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | To structurally disqualify candidates that function as results/indicators. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | To identify candidates whose description aligns with a diagnostic role.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback to identify candidates by common medical naming conventions. |
| 7    | 4.2        | [Negative] | [Medium]   | [Semantic]        | As a fallback to disqualify candidates based on their known medical purpose. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.1):** This is the most precise pattern. A direct, deterministic structural check for the `diagnoses` capability is the strongest possible positive evidence.
- **Ranks 2 & 3 (P2.2, P2.3):** These are high-precision negative textual patterns that identify fundamental conceptual mismatches (process vs. result, diagnosis vs. treatment). They are extremely reliable for disqualifying incorrect candidates.
- **Rank 4 (P3.2):** This is the structural counterpart to P2.2. It's a reliable negative signal but ranked slightly lower than the textual patterns because the graph's use of `indicates` might be less comprehensive than explicit textual descriptions.
- **Rank 5 (P2.1):** This is the primary positive textual pattern. It has high confidence but is ranked below the top negative patterns because "procedure" can sometimes be ambiguous, whereas "result" or "therapeutic" are clearer disqualifiers.
- **Ranks 6 & 7 (P4.1, P4.2):** These general knowledge patterns are ranked last as they are fallbacks. They rely on external knowledge or naming heuristics, making them less precise than direct evidence from the graph's text and structure. They are crucial when other signals are absent.