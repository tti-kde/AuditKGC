# Relation Analysis: `diagnoses_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a method, finding, agent, or substance used to diagnose the Head, which is a medical condition, abnormality, or injury.

---

## 2. Textual Patterns

### Pattern 2.1: Diagnostic Method Naming

**Signal:** [Positive] — The name itself indicates the entity is a procedure, which is a primary way diagnoses are made.

**Confidence:** [High] — The term "procedure" is a strong and unambiguous indicator of a process or action, which aligns with the act of diagnosis.

**Verification Type:** [Deterministic] — This is a simple keyword match on the entity name.

**Verification Query:** Does the Tail's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): "laboratory procedure" — Hard Negative contrast: The name of the hard negative `finding` does not contain "procedure".

**Rationale:** Entities named as procedures are, by definition, actions or series of actions. In a medical context, a primary purpose for a procedure is diagnosis. This pattern reliably identifies candidates that are explicitly defined as procedural methods.

### Pattern 2.2: Assessing Agent or Process

**Signal:** [Positive] — The entity's description explicitly mentions "assessment" or "determining" a condition, which is the definition of diagnosis.

**Confidence:** [High] — An entity described as being used for assessment is a strong candidate for making a diagnosis.

**Verification Type:** [Semantic] — This pattern requires interpreting the definition to find concepts related to assessment, not just keyword matching.

**Verification Query:** Does the Tail's definition contain phrases like "assessment", "process of determining", or "explains a person's symptoms"?

**Where to Look:** The Tail entity description.

**Accept if:** The Tail's description includes phrases indicating a process of evaluation or determination of a condition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: The description for `medical device` ("A medical device is any device intended to be used for medical purposes.") does not mention assessment or determination.

**Rationale:** This pattern directly matches the core meaning of diagnosis. If an entity's purpose is described as "assessment" or "determining a condition," it is by definition a diagnostic tool or process.

### Pattern 2.3: Primarily Therapeutic Entity

**Signal:** [Negative] — The entity is explicitly defined for treatment or prevention, making it less likely to be used for diagnosis, which is a separate logical step in medicine.

**Confidence:** [Medium] — While some treatments can have diagnostic value, an explicit focus on therapy or prevention in the name or description is a strong signal against a primary diagnostic role.

**Verification Type:** [Semantic] — This requires understanding the described purpose of the entity.

**Verification Query:** Does the Tail's name or description indicate its primary purpose is treatment, prevention, or fighting infections?

**Where to Look:** The Tail entity name and description.

**Accept if:** The name contains "therapeutic" or "preventive", or the description contains phrases like "fighting bacterial infections" or "transporting a pharmaceutical compound".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`antibiotic`): "An antibiotic is a type of antimicrobial substance active against bacteria and is the most important type of antibacterial agent for fighting bacterial infections." — Correct answer contrast: The description for `pharmacologic substance` is much broader ("study of drug or medication action") and not exclusively focused on treatment.

**Rationale:** The knowledge graph distinguishes between diagnostic, therapeutic, and preventive actions. Entities whose primary stated purpose is treatment (like `antibiotic`) or prevention (`therapeutic or preventive procedure`) are often incorrect candidates for the `diagnoses` relation, even if they are medically related to the condition.

---

## 3. Structural Patterns

### Pattern 3.1: General Diagnostic Capability

**Signal:** [Positive] — The candidate has demonstrated capability to diagnose *something* in the knowledge graph, making it a plausible agent for diagnosing the current Head.

**Confidence:** [High] — If an entity type has no outgoing `diagnoses` edges, it is extremely unlikely to be a correct answer for `diagnoses_inv`. This is a powerful prerequisite.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the Tail's neighborhood.

**Verification Query:** Does the Tail have at least one outgoing `diagnoses` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more entries of the form `diagnoses -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): `- diagnoses -> \`acquired abnormality\`` — Hard Negative contrast: The hard negative `finding` has no outgoing `diagnoses` edges listed in its Entity Dictionary entry.

**Rationale:** This pattern acts as a strong filter. The `diagnoses` relation is specific, and entities that can perform this action are likely to be of a certain type (procedures, findings, professional groups). If a candidate has never been observed to diagnose anything, it's a poor choice.

### Pattern 3.2: Manifestation vs. Diagnosis Distinction

**Signal:** [Negative] — The knowledge graph appears to treat "manifestation" and "diagnosis" as separate, mutually exclusive relationships. A symptom can be a manifestation of a disease, but the *act* of diagnosis is performed by a procedure or professional.

**Confidence:** [High] — This pattern consistently explains why entities like `sign or symptom` and `finding` are hard negatives for broad disease categories, as they are considered manifestations of the disease rather than the diagnostic process itself.

**Verification Type:** [Deterministic] — This is a direct check for an existing edge between the Head and Tail.

**Verification Query:** Does the Tail have an incoming `manifestation_of` edge from the Head?

**Where to Check:** The Tail's neighbor list for an incoming edge from the Head, or the Head's neighbor list for an outgoing edge to the Tail.

**Accept if:** An edge `(Head, manifestation_of, Tail)` exists in the graph. This can be seen as `manifestation_of -> Tail` in the Head's entry or `manifestation_of_inv -> Head` in the Tail's entry.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): In the query for `disease or syndrome`, `sign or symptom` is a hard negative. Its dictionary entry shows `- manifestation_of -> \`disease or syndrome\``, indicating it is a manifestation, not the diagnosis. — Correct answer contrast: The correct answer `laboratory procedure` is not a manifestation of `disease or syndrome`.

**Rationale:** This pattern captures a key ontological distinction in the graph. While a symptom is crucial input for a diagnosis in the real world, the graph models it as a `manifestation_of` the disease. The `diagnoses` relation is reserved for the agent or process that interprets these manifestations.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tool-Problem Type Matching

**Signal:** [Positive] — This pattern enforces the fundamental semantics of the relation: a diagnostic tool/process is applied to a medical problem.

**Confidence:** [Low] — This is a very general pattern that provides a basic sanity check. It has high coverage but low precision, as many hard negatives also satisfy this condition. It is most useful for filtering out categorically incorrect candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Tail a type of tool, process, or finding, and is the Head a type of medical problem or condition?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Tail can be classified as a diagnostic tool/method/finding (e.g., a procedure, a test result, a professional group) and the Head can be classified as a medical condition (e.g., a disease, injury, abnormality).

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic methods are applied to identify medical conditions." — Correct answer type: A `laboratory procedure` (a method) is a valid type of entity to diagnose a `congenital abnormality` (a condition). — Hard Negative contrast: A `fully formed anatomical structure` is a body part, not a diagnostic tool or process, and thus would be an invalid candidate to diagnose an `injury or poisoning`.

**Rationale:** This pattern captures the essential, high-level semantic types involved in the `diagnoses_inv` relation. It serves as a baseline requirement, ensuring that candidates are of a plausible category, which is especially useful when more specific textual or structural signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | As a primary filter; candidates lacking general diagnostic ability are poor. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are manifestations, not diagnoses.           |
| 3    | 2.3        | [Negative] | [Medium]   | [Semantic]        | To disqualify candidates whose primary purpose is therapy or prevention.    |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | To identify strong candidates that are explicitly named as procedures.     |
| 5    | 2.2        | [Positive] | [High]     | [Semantic]        | To identify strong candidates described as performing assessment.          |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a general semantic sanity check or a fallback pattern.                  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic prerequisite. If a candidate entity type is never used for diagnosis in the graph, it's almost certainly incorrect.
- **Pattern 3.2** is ranked second as it is a high-confidence negative rule that resolves a very common and difficult ambiguity between manifestations (e.g., symptoms) and the diagnostic process itself.
- **Pattern 2.3** is ranked third to filter out another common class of hard negatives: entities focused on treatment or prevention, which the KG separates from diagnosis.
- **Patterns 2.1 and 2.2** are high-confidence positive signals that identify ideal candidates based on their names and definitions. They are ranked below the negative filters because it's often more effective to first eliminate what is definitely wrong.
- **Pattern 4.1** is ranked last. It is a useful semantic backstop that ensures type-level consistency but lacks the precision of the other patterns, as it often fires for both correct answers and hard negatives.