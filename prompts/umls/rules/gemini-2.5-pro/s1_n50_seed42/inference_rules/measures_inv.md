# Relation Analysis: `measures_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a phenomenon, state, or substance that is measured or quantified by the Tail, which is a procedure, technique, or activity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Analytical Procedure or Activity

**Signal:** [Positive] — This indicates the candidate has the correct functional role of a measurement method.

**Confidence:** [High] — All correct answers are types of procedures, techniques, or activities designed for analysis, diagnosis, or research.

**Verification Type:** [Semantic] — This requires interpreting the purpose of the entity from its name or definition, not just keyword matching.

**Verification Query:** Does the Tail's name or definition indicate it is a procedure, technique, or activity used for diagnosis, research, or analysis?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name contains keywords like "procedure", "technique", "activity", "diagnostic", "research", or the description defines a process of measurement, analysis, or diagnosis.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: `therapeutic or preventive procedure` is a procedure, but its purpose is treatment, not diagnosis. `disease or syndrome` is a condition to be measured, not a method of measurement.

**Rationale:** The `measures_inv` relation connects a measurable concept (Head) to a method of measurement (Tail). This pattern identifies candidates that are explicitly described as methods of measurement, analysis, or diagnosis, which is the core semantic role of the Tail.

### Pattern 2.2: Tail is a Condition, State, or Dysfunction

**Signal:** [Negative] — This indicates a fundamental type mismatch; the candidate is a measurable entity, not a measuring one.

**Confidence:** [High] — An entity that is itself a condition or dysfunction (like the Head) is what gets measured, and therefore cannot be the procedure that performs the measurement.

**Verification Type:** [Semantic] — This relies on understanding the ontological category of the entity from its name and description.

**Verification Query:** Does the Tail's name or definition describe it as a disease, syndrome, dysfunction, or biological state?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name contains keywords like "disease", "syndrome", "dysfunction", "disorder", or the description defines it as a pathological or physiological state.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): "Restless legs syndrome (RLS) is generally a long term disorder that causes a strong urge to move one's legs." — Correct answer contrast: `laboratory procedure` is described as a "pathological laboratory procedure to perform rapid microscopic analysis," which is an action, not a disorder.

**Rationale:** This pattern disqualifies candidates that belong to the same ontological category as the Head (things to be measured). This prevents role confusion and is a highly reliable negative signal.

### Pattern 2.3: Tail is a Therapeutic or Preventive Procedure

**Signal:** [Negative] — This distinguishes between procedures that measure (correct) and procedures that treat (incorrect).

**Confidence:** [High] — The purpose of a therapeutic procedure is to alter a state, while the purpose of a measurement procedure is to observe it. These are distinct and often mutually exclusive functions in a medical context.

**Verification Type:** [Semantic] — This requires interpreting the stated goal of the procedure from its name or definition.

**Verification Query:** Does the Tail's name or definition indicate its primary purpose is treatment or prevention?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name contains keywords like "therapeutic" or "preventive", or the description focuses on treating, preventing, or curing a condition.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The name itself contains "therapeutic or preventive". — Correct answer contrast: `diagnostic procedure` has "diagnostic" in its name, and its description is about "determining which disease or condition," not treating it.

**Rationale:** While both diagnostic and therapeutic entities can be "procedures," their goals are different. The `measures` relation is about observation, not intervention. This pattern correctly excludes candidates focused on intervention.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate has Outgoing `measures` Edges

**Signal:** [Positive] — This provides direct structural evidence that the candidate entity performs the function of measuring things.

**Confidence:** [High] — The presence of outgoing `measures` edges is the defining structural characteristic of a Tail in a `measures_inv` relationship.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail candidate have at least one outgoing `measures` edge to any entity?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The neighbor list for the Tail candidate contains at least one entry of the form `- measures ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- measures -> \`cell or molecular dysfunction\`` — Hard Negative contrast: The neighbor list for `therapeutic or preventive procedure` contains no `- measures ->` edges.

**Rationale:** This pattern confirms that the candidate is a source node for the `measures` relation, which is precisely the role it needs to fill for the `measures_inv` query to be correct. Its absence in hard negatives is a strong discriminating signal.

### Pattern 3.2: Candidate has Incoming `measures` Edges

**Signal:** [Negative] — This indicates the candidate plays the opposite role in the relationship; it is an entity that gets measured, not one that measures.

**Confidence:** [High] — An entity with incoming `measures` edges is structurally positioned as a Head, making it unsuitable as a Tail for the same relation type.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a `measures_inv` edge.

**Verification Query:** Does the Tail candidate have any `measures_inv` edges pointing to it?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The neighbor list for the Tail candidate contains at least one entry of the form `- measures_inv ->`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): `- measures_inv -> \`diagnostic procedure\`` — Correct answer contrast: The neighbor list for `diagnostic procedure` contains no `- measures_inv ->` edges.

**Rationale:** This pattern identifies candidates that are objects of measurement. This is the inverse of the required role, making it a powerful and reliable disqualifier.

### Pattern 3.3: Candidate has Therapeutic Edges

**Signal:** [Negative] — This structurally identifies candidates whose primary function is intervention (`treats`, `prevents`), which is contrary to the observational nature of `measures`.

**Confidence:** [High] — The presence of `treats` or `prevents` edges indicates a therapeutic role, which is functionally distinct from a diagnostic or measurement role.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types in the graph.

**Verification Query:** Does the Tail candidate have any outgoing `treats` or `prevents` edges?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The neighbor list for the Tail candidate contains at least one entry of the form `- treats ->` or `- prevents ->`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): `- treats -> \`disease or syndrome\`` — Correct answer contrast: The neighbor list for `diagnostic procedure` contains no `- treats ->` or `- prevents ->` edges.

**Rationale:** This pattern provides a structural basis for the functional distinction between measurement and treatment. It reliably filters out procedure-like entities that have the wrong purpose.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Role Mismatch

**Signal:** [Negative] — This leverages domain knowledge to disqualify candidates that are objects of study rather than methods of study.

**Confidence:** [High] — The distinction between a phenomenon and the method to measure it is a fundamental concept in science and medicine.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail candidate an entity type that is typically measured (e.g., a disease, substance, biological state), rather than an entity type that performs measurement?

**Where to Apply:** The Tail entity's name and definition, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Tail represents a physical entity, a biological state, a substance, a disease, or a dysfunction. These are objects of measurement, not methods.

**Concrete Example:**
- For `[Negative]`: Principle: "In medicine, a distinction is made between a pathological condition and the diagnostic procedure used to identify it." — Hard Negative type: Entities like `disease or syndrome` represent the condition itself. These are the subjects of investigation. — Correct answer contrast: Genuine answers like `diagnostic procedure` represent the actions or methods used to investigate a condition.

**Rationale:** This pattern provides a robust fallback when structural or textual signals are sparse or missing. It enforces the fundamental semantic constraint that the thing being measured (Head) and the thing doing the measuring (Tail) must belong to different ontological categories.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; strong positive evidence of the correct functional role. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; strong evidence of the inverse functional role.              |
| 3    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply; strong evidence of a conflicting functional role (treatment). |
| 4    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply when structural signals are absent; strong semantic disqualifier.    |
| 5    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply when structural signals are absent; strong semantic disqualifier.    |
| 6    | 2.1        | [Positive] | [High]     | [Semantic]        | Good positive signal, confirms role when structural evidence is ambiguous. |
| 7    | 4.1        | [Negative] | [High]     | [Semantic]        | Fallback for enforcing core semantics when other signals are unavailable.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (Structural):** The deterministic structural patterns (3.1, 3.2, 3.3) are ranked highest due to their high precision and reliance on explicit graph structure. Pattern 3.1 is the top positive signal, directly confirming the candidate's role. Patterns 3.2 and 3.3 are powerful negative signals that identify candidates playing the wrong structural role (being measured) or a conflicting one (treating).
- **Rank 4-6 (Textual):** The semantic textual patterns (2.2, 2.3, 2.1) are ranked next. They mirror the logic of the structural patterns but rely on interpreting names and descriptions, which is slightly less precise than checking graph edges. They are crucial when the graph is sparse.
- **Rank 7 (General Knowledge):** The General Knowledge pattern (4.1) is ranked last. It captures the most fundamental semantic principle but is the least constrained. It serves as a final check to ensure ontological consistency when more direct evidence is unavailable.