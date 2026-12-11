# Relation Analysis: `treats_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a medical condition, symptom, or patient group) is treated by the Tail entity (a substance, device, procedure, or professional group).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Intervention, not a Function

**Signal:** [Positive] — This pattern identifies candidates that are external interventions (treatments) and filters out candidates that are internal biological processes or functions, which are often confused by embedding models due to semantic proximity.

**Confidence:** [High] — Correct answers are consistently described as interventions (substances, devices, procedures), while many high-scoring hard negatives are described as biological functions or processes.

**Verification Type:** [Semantic] — This requires interpreting the name and definition to classify the entity's role as either an external intervention or an internal process.

**Verification Query:** Based on its name and definition, does the Tail entity represent a medical intervention (like a substance, device, or procedure) rather than a biological function or abstract process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name or definition describes it as a substance, device, procedure, or professional group that performs an action to treat, prevent, or manage a condition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): "An antibiotic is a type of antimicrobial substance active against bacteria and is the most important type of antibacterial agent for fighting bacterial infections." — Hard Negative contrast: `physiologic function` is defined as "the scientific study of the functions and mechanisms which work within a living system," which is a process or field of study, not an intervention.

**Rationale:** The `treats` relation connects an intervention to a problem. This pattern formalizes that semantic constraint. Entities that are biological functions or processes are part of the system being treated, they are not the treatment itself. This provides a strong thematic filter.

### Pattern 2.2: Disqualify Non-Professional Groups

**Signal:** [Negative] — This pattern disqualifies group entities that are not defined by a professional or medical role, which are common hard negatives when the head is a patient group.

**Confidence:** [High] — In the context of the `treats` relation, the "treater" must be a formal medical agent. Social, demographic, or familial groups do not fit this role, making this a reliable exclusion criterion.

**Verification Type:** [Semantic] — Requires understanding the nature of the group described in the name and definition.

**Verification Query:** Does the Tail's name or definition identify it as a social, demographic, or familial group rather than a professional or occupational group that provides medical care?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name includes terms like "family," "age," or "population," or its definition describes a group based on kinship or demographics without mentioning a professional, medical, or therapeutic role.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`family group`): The name "family group" and its minimal definition clearly denote a social unit, not a medical provider. — Correct answer contrast: `professional or occupational group` is defined via "Occupational therapy (OT) is the use of assessment and intervention...", which explicitly states a therapeutic function.

**Rationale:** This pattern refines the concept of a "treater" for group entities. While a family may provide care, the `treats` relation in a biomedical KG implies a formal, professional capacity. This pattern correctly distinguishes professional providers from other types of groups.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Treatment

**Signal:** [Positive] — The presence of an outgoing `treats` edge from the Tail to any entity is strong evidence that the Tail is a type of treatment.

**Confidence:** [High] — If an entity is known to treat at least one condition, it belongs to the class of entities (treatments) that can be valid tails for this relation. This is a highly reliable indicator.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail entity have at least one outgoing `treats` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge starting with `treats ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- treats -> \`\_\_disease or syndrome\`` — Hard Negative contrast: The entity `physiologic function` has no outgoing `treats` edges in its neighbor list.

**Rationale:** This pattern leverages existing facts in the graph to establish the candidate's functional role. An entity that already has the `treats` relation is a very strong candidate for having that same relation with other compatible entities. This pattern has high precision but does not cover all candidate types (e.g., professional groups).

### Pattern 3.2: Tail is a Professional Group

**Signal:** [Positive] — This pattern identifies candidates that are professional groups by checking for characteristic actions like diagnosing or practicing a discipline, which are roles that treat patients.

**Confidence:** [High] — The relations `diagnoses` and `practices` are specific to professional entities in a medical context. This is a precise structural signature for the `professional or occupational group` answer type.

**Verification Type:** [Deterministic] — This involves checking for the presence of specific edge types in the candidate's neighbor list.

**Verification Query:** Does the Tail entity have at least one outgoing `diagnoses` or `practices` edge?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge starting with `diagnoses ->` or `practices ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional or occupational group`): `- diagnoses -> \`\_\_disease or syndrome\`` — Hard Negative contrast: The entity `family group` has no outgoing `diagnoses` or `practices` edges in its neighbor list.

**Rationale:** This pattern provides a specific structural identifier for professional groups, which can act as "treaters". It complements Pattern 3.1, which identifies substances and procedures, thereby providing coverage for a different class of correct answers.

### Pattern 3.3: Disqualify if Tail is Part of the Head's Biological Mechanism

**Signal:** [Negative] — This pattern disqualifies candidates that are part of the biological process or manifestation of the Head condition, as these describe the problem, not the solution.

**Confidence:** [High] — Relations like `process_of`, `manifestation_of`, and `result_of` define the underlying biology of a condition. An entity linked by such a relation is definitionally not an external treatment. This is a powerful and precise exclusion rule.

**Verification Type:** [Deterministic] — This is a direct check for specific edge types between the Head and Tail.

**Verification Query:** Is there a direct edge between the Head and the Tail of any of the following types (in either direction): `process_of`, `manifestation_of`, `result_of`, or `evaluation_of`?

**Where to Check:** The neighbor lists of both the Head and the Tail entity.

**Accept if:** An edge of type `process_of`, `process_of_inv`, `manifestation_of`, `manifestation_of_inv`, `result_of`, `result_of_inv`, `evaluation_of`, or `evaluation_of_inv` exists between the Head and Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): In the context of Head=`disease or syndrome`, the `genetic function` entity has the edge `- process_of -> \`\_\_disease or syndrome\``. — Correct answer contrast: `antibiotic` has no such "mechanism" edges connecting it to `disease or syndrome`.

**Rationale:** This pattern is highly effective at filtering out semantically close but incorrect candidates, such as biological functions that are highly related to a disease but are not treatments. It addresses the common failure mode where embedding-based models select candidates from the same biological pathway as the Head entity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Intervention Type

**Signal:** [Positive] — This pattern uses domain knowledge to assess whether the Tail represents a plausible type of intervention for the Head.

**Confidence:** [Medium] — This relies on general medical knowledge, which is reliable but less precise than direct structural evidence from the KG. It is most useful for resolving ambiguity or handling cases with sparse structural information.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From general medical knowledge, is the Tail a plausible type of intervention for the condition or group described by the Head?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general medical and social knowledge.

**Accept if:** The Tail represents a class of intervention known to be effective for, or a professional group known to care for, the class of condition or patient group represented by the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Professional groups provide formal medical care to patient groups." — Correct answer type: For a Head like `patient or disabled group`, a Tail like `professional or occupational group` is a plausible "treater" because that is its societal and medical function. — Hard Negative contrast: A `family group` is a social unit, not a designated provider of formal medical treatment, even though they provide informal care. The `treats` relation implies a formal medical context.

**Rationale:** This pattern captures real-world logic that may not be fully encoded in the graph structure. It helps explain why a `professional or occupational group` treats a `patient or disabled group`, while a `family group` does not, even when their local graph structures might be similar. It serves as a valuable fallback when structural and textual patterns are insufficient.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that are part of the problem's biology. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | To identify candidates that are known substances, devices, or procedures.      |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | To identify candidates that are professional groups providing care.          |
| 4    | 2.2        | [Negative] | [High]     | [Semantic]        | To disqualify non-professional groups based on their name/definition.      |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | To identify intervention-type entities from text when structural signals are missing. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback to resolve ambiguity using domain knowledge.                 |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **1. Pattern 3.3** is ranked first because it is a high-precision, deterministic negative pattern. It effectively removes a large class of confusing hard negatives (biologically related functions) and significantly cleans the candidate pool.
- **2. Pattern 3.1** and **3. Pattern 3.2** are ranked next. They are high-precision, positive structural patterns that together cover the two main categories of correct answers: direct interventions (`treats` edge) and professional providers (`diagnoses`/`practices` edges). They are the most reliable way to confirm a candidate.
- **4. Pattern 2.2** is a precise negative textual pattern that targets a specific class of hard negatives (non-professional groups). It's ranked high because of its precision in the cases where it applies.
- **5. Pattern 2.1** is a broader positive textual pattern. It serves as a robust fallback for Pattern 3.1/3.2 if a candidate is a valid treatment but lacks the specific structural edges in the graph.
- **6. Pattern 4.1** is ranked last as it relies on general knowledge. It is the least precise but provides a crucial semantic check to resolve ambiguities that purely data-driven patterns cannot, such as distinguishing between professional and social groups that have similar graph structures.