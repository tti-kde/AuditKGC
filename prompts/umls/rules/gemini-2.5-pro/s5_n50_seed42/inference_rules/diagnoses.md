# Relation Analysis: `diagnoses`

## 1. Basic Properties

**Core Meaning:** The Head entity (a procedure, substance, sign, or symptom) is used to identify or determine the presence of the Tail entity (a condition, disease, or abnormality).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Diagnosable Condition

**Signal:** [Positive] — The `diagnoses` relation requires its object (the Tail) to be a state, condition, or process that can be identified.

**Confidence:** [High] — This is a fundamental semantic constraint of the relation; a diagnosis must be of a condition.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition to see if it describes a medical condition, not just matching keywords.

**Verification Query:** Does the Tail's name or definition describe it as a disease, disorder, abnormality, dysfunction, injury, or pathological process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords like "abnormality", "dysfunction", "process", "injury", "disease", "syndrome", or the definition describes a pathological or abnormal state.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): "Ebstein's anomaly is a congenital heart defect in which the septal and posterior leaflets of the tricuspid valve are displaced towards the apex of the right ventricle of the heart." — Hard Negative contrast: The definition for `therapeutic or preventive procedure` ("Apheresis ... is a medical technology...") describes a technology/action, not a condition to be diagnosed.

**Rationale:** This pattern establishes the correct semantic type for the Tail entity. Things that are not conditions (e.g., procedures, substances, organizations) are not diagnosed, but rather used for diagnosis.

### Pattern 2.2: Tail is Not a Diagnostic Tool or Procedure

**Signal:** [Negative] — This pattern identifies candidates that are semantically invalid tails because they are tools or actions, not conditions.

**Confidence:** [High] — This is a strong exclusion criterion. A procedure is used *for* diagnosis; it is not the diagnosis itself.

**Verification Type:** [Semantic] — While some keywords are deterministic, understanding the role from the definition is a semantic task.

**Verification Query:** Does the Tail's name or definition describe it as a procedure, tool, substance, or method used in a medical context?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords like "procedure", "antibiotic", "substance", "group", or the definition describes a method, technology, or intervention.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The name contains "procedure" and the definition describes it as a "medical technology". — Correct answer contrast: The name `injury or poisoning` does not contain these keywords, and its definition refers to ICD codes for conditions, not procedures.

**Rationale:** This pattern disqualifies candidates that have the semantic role of a `Head` (a tool or method) rather than a `Tail` (a condition). It effectively prevents the model from creating loops like `(procedure_A, diagnoses, procedure_B)`.

---

## 3. Structural Patterns

### Pattern 3.1: Head is a Manifestation of the Tail

**Signal:** [Positive] — If a sign or symptom (Head) is a known manifestation of a condition (Tail), then observing the Head is a primary way to diagnose the Tail.

**Confidence:** [High] — This structural link provides a direct, logical basis for the diagnostic relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, manifestation_of, Tail)` exist in the graph?

**Where to Check:** The list of existing relations between the Head and the candidate Tail.

**Accept if:** The edge `(Head, manifestation_of, Tail)` is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): For the query `(sign or symptom, diagnoses, ?)`, Sample 1 shows that `anatomical abnormality` has an existing relation `manifestation_of` from the head. — Hard Negative contrast: The hard negative `therapeutic or preventive procedure` for the same query has an existing relation `treats_inv`, not `manifestation_of`.

**Rationale:** This pattern is highly reliable for queries where the Head is a `sign or symptom`. The `manifestation_of` relation is a strong precursor to `diagnoses`.

### Pattern 3.2: Head Measures or is Associated with the Tail

**Signal:** [Positive] — A procedure (Head) that measures or is associated with a condition (Tail) is a strong candidate for being a diagnostic tool for that condition.

**Confidence:** [High] — The `measures` relation is a very explicit link, while `associated_with` is a strong indicator that the two entities are related in a clinically relevant way.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges in the graph.

**Verification Query:** Does an edge `(Head, measures, Tail)` OR `(Head, associated_with, Tail)` exist in the graph?

**Where to Check:** The list of existing relations between the Head and the candidate Tail.

**Accept if:** At least one of the specified edges is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query `(laboratory procedure, diagnoses, ?)`, Sample 2 shows that `disease or syndrome` has existing relations `[measures, associated_with, affects, result_of_inv]` from the head. — Hard Negative contrast: The hard negative `professional or occupational group` for the same query only has `performs_inv`, lacking the `measures` or `associated_with` signal.

**Rationale:** This pattern is effective for queries where the Head is a `diagnostic procedure` or `laboratory procedure`. These procedures are defined by what they measure or analyze.

### Pattern 3.3: Tail is Diagnosed by Other Means

**Signal:** [Positive] — If a condition is already known to be diagnosed by other entities in the graph, it establishes it as a "diagnosable" entity type, making it a more plausible candidate.

**Confidence:** [Medium] — This is a good heuristic for plausibility but doesn't guarantee the specific `(Head, Tail)` pair is correct. It helps filter out entities that are not typically subject to diagnosis.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges connected to the Tail.

**Verification Query:** Does the Tail have any incoming `diagnoses_inv` edges?

**Where to Check:** The neighbor list of the candidate Tail entity.

**Accept if:** The Tail's neighbor list contains one or more `diagnoses_inv -> [any entity]` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The entity dictionary for `disease or syndrome` shows `- diagnoses_inv -> laboratory procedure`, `- diagnoses_inv -> pharmacologic substance`, and `- diagnoses_inv -> professional or occupational group`. — Hard Negative contrast: The entity dictionary for `genetic function` (a hard negative in Sample 2) shows no `diagnoses_inv` edges.

**Rationale:** This pattern uses the global graph structure to infer the "type" of the Tail candidate. If other entities diagnose it, it's likely a diagnosable condition, increasing its likelihood as a correct answer.

### Pattern 3.4: Tail is a Treatment for the Head

**Signal:** [Negative] — If a candidate Tail is a procedure that `treats` the Head (which is often a symptom), then the relationship is one of treatment, not diagnosis. The procedural flow is reversed.

**Confidence:** [High] — This identifies a conflicting and mutually exclusive relationship. Diagnosis precedes treatment; a treatment for a symptom cannot be what the symptom is diagnosing.

**Verification Type:** [Deterministic] — This pattern checks for a specific inverse edge between the Head and Tail.

**Verification Query:** Does an edge `(Tail, treats, Head)` exist in the graph?

**Where to Check:** The list of existing relations between the Head and the candidate Tail (specifically looking for `treats_inv`).

**Accept if:** The edge `(Head, treats_inv, Tail)` is present.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): For the query `(sign or symptom, diagnoses, ?)`, Sample 1 shows this candidate has an "Existing relations with Head: [treats_inv]". This means the edge `(therapeutic or preventive procedure, treats, sign or symptom)` exists. — Correct answer contrast: No correct answers for this query have a `treats_inv` relation from the Head.

**Rationale:** This is a powerful negative pattern that leverages the semantic opposition between diagnosis and treatment to prune incorrect candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Role-Based Plausibility Check

**Signal:** [Positive] — This pattern serves as a basic sanity check based on the fundamental roles of diagnosis.

**Confidence:** [Medium] — This is a good fallback when structural signals are missing, but it is less precise than specific graph patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Head entity a type of tool, procedure, or observation, and is the Tail entity a type of medical condition, disease, or abnormal state?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general medical and biological knowledge.

**Accept if:** The Head can be understood as a means of investigation and the Tail as a state/condition to be investigated.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic processes link methods or observations to the conditions they identify." — Correct answer type: A hypothetical `(CT Scan, diagnoses, Brain Tumor)` is valid because a CT scan is an imaging method used to identify the condition of a brain tumor. — Hard Negative contrast: A hypothetical `(CT Scan, diagnoses, Chemotherapy)` would be invalid because chemotherapy is a treatment, not a condition to be identified by a scan.

**Rationale:** This pattern captures the core semantics of the `diagnoses` relation. It is most useful when new entities are introduced that lack rich structural connections, forcing reliance on first principles.

### Pattern 4.2: Specificity and Type Compatibility

**Signal:** [Positive] — This pattern refines the selection among plausible conditions by checking if the diagnostic method is appropriate for the specific nature of the condition.

**Confidence:** [Low] — This requires deep domain knowledge and is difficult to automate, but it is crucial for resolving ambiguity between candidates that all seem plausible at a high level.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on domain knowledge, is the Head entity a plausible tool for identifying the specific *type* of condition represented by the Tail?

**Where to Apply:** Entity names and definitions, reasoning about the underlying medical or biological principles that connect the Head and Tail.

**Accept if:** The Head's mechanism is compatible with detecting the Tail's nature (e.g., imaging for structural issues, substance tests for metabolic issues, genetic tests for genetic conditions).

**Concrete Example:**
- For `[Positive]`: Principle: "The method of diagnosis must match the nature of the condition." — Correct answer type: `(Antibiotic, diagnoses, Bacterial Infection)` is plausible because an antibiotic's effect (or lack thereof) can be used to infer the presence of bacteria. — Hard Negative contrast: `(Antibiotic, diagnoses, Injury or Poisoning)` is not plausible. An antibiotic cannot diagnose a physical injury; the mechanism and condition type are mismatched. This explains why `injury or poisoning` is a hard negative for the `antibiotic` query in Sample 4.

**Rationale:** This pattern addresses cases where broad textual and structural signals are insufficient. It explains why a general `disease or syndrome` might be a hard negative for a very specific diagnostic tool like an `antibiotic`, as the tool is only effective for a specific subclass of diseases (bacterial ones).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal      | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ----------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative]  | [High]     | [Deterministic]   | To prune candidates that are treatments for the Head, not diagnoses.       |
| 2    | 3.1        | [Positive]  | [High]     | [Deterministic]   | When the Head is a `sign or symptom`, to find the condition it manifests.   |
| 3    | 3.2        | [Positive]  | [High]     | [Deterministic]   | When the Head is a procedure, to find conditions it measures or tracks.    |
| 4    | 2.2        | [Negative]  | [High]     | [Semantic]        | To prune candidates that are tools/procedures, not diagnosable conditions. |
| 5    | 2.1        | [Positive]  | [High]     | [Semantic]        | To ensure the candidate is a semantically valid condition.                 |
| 6    | 3.3        | [Positive]  | [Medium]   | [Deterministic]   | To increase confidence in a candidate if it's known to be diagnosed by anything. |
| 7    | 4.1        | [Positive]  | [Medium]   | [Semantic]        | As a fallback check on semantic roles when structural signals are sparse.  |
| 8    | 4.2        | [Positive]  | [Low]      | [Semantic]        | To resolve ambiguity between plausible conditions using domain knowledge.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.4):** A high-precision negative structural pattern is the most powerful filter, immediately removing semantically inconsistent candidates.
- **Rank 2-3 (3.1, 3.2):** These are high-precision positive structural patterns that capture the most direct evidence for a diagnostic link (`manifestation_of`, `measures`).
- **Rank 4-5 (2.2, 2.1):** These textual patterns enforce the fundamental semantic types of the Tail. They are highly reliable but less specific than the direct structural links. The negative pattern is ranked slightly higher as it's a stronger filter.
- **Rank 6 (3.3):** This structural pattern is a heuristic. It increases confidence but is less direct evidence than a specific link between the Head and Tail.
- **Rank 7-8 (4.1, 4.2):** General knowledge patterns are ranked last. They are essential for handling ambiguity and sparse data but are less precise and harder to automate than KG-observable signals. Pattern 4.2 is last as it requires the most nuanced domain expertise.