# Relation Analysis: `diagnoses`

## 1. Basic Properties

**Core Meaning:** The Head entity is a method, substance, or observation used to determine the presence of the Tail entity, which is typically a medical condition, dysfunction, or abnormality.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Malady or Condition

**Signal:** [Positive] — The object of a diagnosis is inherently a disease, disorder, abnormality, or other pathological condition.

**Confidence:** [High] — This pattern captures the fundamental semantics of the `diagnoses` relation's range.

**Verification Type:** [Semantic] — This requires interpreting the name and definition to determine if the entity represents a pathological state.

**Verification Query:** Does the Tail's name or definition describe it as a disease, syndrome, abnormality, dysfunction, injury, or pathological process?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The entity is described as a negative health condition (e.g., "disorder", "defect", "abnormality", "injury", "neoplasm", "dysfunction").

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): "A birth defect, also known as a congenital disorder, is a condition present at birth regardless of its cause." — Hard Negative contrast: The description for `professional or occupational group` ("Occupational therapy (OT) is the use of assessment and intervention...") describes a profession, not a diagnosable medical condition.

**Rationale:** The `diagnoses` relation specifically links a diagnostic method to a malady. Entities that do not represent a malady are invalid tails. This pattern filters for entities that belong to the correct semantic category.

### Pattern 2.2: Tail is a Procedure, Group, or Normal Function

**Signal:** [Negative] — Entities representing actions, groups of people, or normal biological processes are not conditions to be diagnosed.

**Confidence:** [High] — This provides a strong categorical exclusion for entity types that are semantically incompatible with being the target of a diagnosis.

**Verification Type:** [Semantic] — It requires understanding the entity's role from its description (e.g., is it a treatment, a profession, or a normal process?).

**Verification Query:** Does the Tail's name or definition identify it as a procedure, therapy, occupation, social group, or a normal, non-pathological biological function?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The entity is described as a procedure (e.g., "therapy", "procedure", "technology"), a group of people ("group", "profession"), or a normal function without qualifiers like "pathologic" or "dysfunction".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): "Apheresis ... is a medical technology in which the blood of a person is passed through an apparatus..." — Correct answer contrast: The description for `injury or poisoning` refers to ICD codes for diseases, clearly identifying it as a class of medical conditions.

**Rationale:** One does not "diagnose" a treatment, a profession, or a healthy process. This pattern reliably filters out candidates that confuse the target of diagnosis with other concepts in the medical domain.

---

## 3. Structural Patterns

### Pattern 3.1: Head is a Manifestation of Tail

**Signal:** [Positive] — If the Head is a symptom that is a known manifestation of the Tail condition, it is a strong indicator for diagnosis.

**Confidence:** [High] — This is a very precise and direct relationship. A symptom's purpose in a diagnostic context is to point to its underlying cause.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, manifestation_of, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head entity has a `manifestation_of` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): The `sign or symptom` entity dictionary entry shows the edge: `- manifestation_of -> \`\_\_congenital abnormality\`` — Hard Negative contrast: For the query `(sign or symptom, diagnoses, ?)`, the hard negative `therapeutic or preventive procedure` has no incoming `manifestation_of` edge from `sign or symptom`.

**Rationale:** This pattern applies when the Head is a `sign or symptom`. By definition, a symptom is a manifestation of a disease, making it a primary tool for diagnosis.

### Pattern 3.2: Head Measures Tail

**Signal:** [Positive] — If a procedure directly measures a condition or its markers, it is a diagnostic procedure for that condition.

**Confidence:** [High] — The `measures` relation is a very specific and unambiguous indicator of a diagnostic function.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, measures, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head entity has a `measures` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The `laboratory procedure` entity dictionary entry shows the edge: `- measures -> \`\_\_disease or syndrome\`` — Hard Negative contrast: For the query `(laboratory procedure, diagnoses, ?)`, the hard negative `professional or occupational group` has no incoming `measures` edge from `laboratory procedure`.

**Rationale:** This pattern is highly reliable for heads that are procedures (`laboratory procedure`, `diagnostic procedure`). A procedure that `measures` a condition is, by definition, a tool for its diagnosis or monitoring.

### Pattern 3.3: Head is Associated With Tail

**Signal:** [Positive] — A known association between a diagnostic tool/symptom and a condition is a strong prerequisite for a diagnostic relationship.

**Confidence:** [Medium] — The `associated_with` relation is less specific than `measures` or `manifestation_of`, but it consistently appears in correct answers and indicates a relevant link.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, associated_with, Tail)` exist in the knowledge graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head entity has an `associated_with` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental or behavioral dysfunction`): The `diagnostic procedure` entity dictionary entry shows the edge: `- associated_with -> \`\_\_mental or behavioral dysfunction\`` — Hard Negative contrast: For the query `(diagnostic procedure, diagnoses, ?)`, the hard negative `molecular function` has no incoming `associated_with` edge from `diagnostic procedure`.

**Rationale:** While `associated_with` is a general relation, in the medical context it often implies a clinically significant link. Its presence across multiple sample cases makes it a reliable, if not highly precise, positive signal.

### Pattern 3.4: Head (Substance) Interacts with Tail (Condition)

**Signal:** [Positive] — A substance's biological interaction with a condition is often exploited for diagnosis (e.g., a challenge test or observing a therapeutic response).

**Confidence:** [Medium] — This pattern correctly identifies diagnostic relationships for substances, but the interactions (`treats`, `causes`, etc.) are not exclusively diagnostic, hence medium confidence.

**Verification Type:** [Deterministic] — This pattern checks for the existence of several possible, observable edges.

**Verification Query:** Does an edge of type `treats`, `prevents`, `causes`, `affects`, or `complicates` exist from the Head to the Tail?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an edge of one of the specified types pointing to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): The `antibiotic` entity dictionary entry shows the edge: `- treats -> \`\_\_neoplastic process\`` — Hard Negative contrast: For the query `(pharmacologic substance, diagnoses, ?)`, the hard negative `professional or occupational group` has no such interaction edges from the head.

**Rationale:** This pattern is crucial for queries where the Head is a `pharmacologic substance` or `antibiotic`. The effect of a substance on a condition (whether it treats, causes, or affects it) provides the information necessary for a diagnosis.

### Pattern 3.5: Tail Treats Head

**Signal:** [Negative] — If the candidate Tail is a treatment for the Head (which is a symptom), it represents a reversed relationship and is not a valid diagnosis target.

**Confidence:** [High] — This indicates a clear role confusion. A treatment acts upon a symptom; a symptom does not diagnose a treatment.

**Verification Type:** [Deterministic] — This pattern checks for the inverse of an edge reported in the sample data.

**Verification Query:** Does an edge `(Tail, treats, Head)` exist in the knowledge graph?

**Where to Check:** The existing relations between the Head and the Tail candidate.

**Accept if:** The candidate Tail has a `treats` edge pointing to the Head (or equivalently, the Head has a `treats_inv` edge from the Tail).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): In Sample 1, for the query `(sign or symptom, diagnoses, ?)`, this candidate has "Existing relations with Head: [treats_inv]", which implies the edge `(therapeutic or preventive procedure, treats, sign or symptom)` exists. — Correct answer contrast: `anatomical abnormality` has relations `[associated_with, manifestation_of]` with the head, not a `treats` relationship.

**Rationale:** This is a powerful and precise exclusion rule. It correctly identifies and disqualifies candidates that are treatments for the head entity, preventing a common type of error.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Categorical Type Mismatch

**Signal:** [Negative] — This pattern uses domain knowledge to enforce the fundamental rule that diagnoses apply to pathological conditions, not other categories of entities.

**Confidence:** [High] — This is a basic ontological constraint for the medical domain. A violation is a strong negative signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From general medical or biological knowledge, is the Tail entity a process, tool, or social construct rather than a pathological condition, disease, or abnormality?

**Where to Apply:** The Tail candidate's name and definition, interpreted through the lens of medical ontology.

**Accept if:** The Tail is understood to be a non-pathological entity type, such as a profession, a social group, a piece of equipment, or a therapeutic intervention.

**Concrete Example:**
- For `[Negative]`: Principle: "Diagnosis applies to medical conditions, not to treatments, professions, or normal biological functions." — Hard Negative type: `professional or occupational group` is a socio-economic category, not a medical condition that can be diagnosed in a patient. — Correct answer contrast: `neoplastic process` is a well-defined category of pathological cell growth, a primary target for diagnosis.

**Rationale:** This pattern provides robustness when textual or structural signals are ambiguous. It uses high-level domain knowledge to enforce the semantic type constraints of the `diagnoses` relation, filtering out categorically invalid candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.5        | [Negative] | High       | Deterministic     | Always apply first to exclude clear role-reversal errors.                  |
| 2    | 2.2        | [Negative] | High       | Semantic          | Always apply to exclude categorically incorrect entity types (procedures, groups). |
| 3    | 3.2        | [Positive] | High       | Deterministic     | When Head is a procedure and a `measures` link exists.                     |
| 4    | 3.1        | [Positive] | High       | Deterministic     | When Head is a symptom and a `manifestation_of` link exists.               |
| 5    | 2.1        | [Positive] | High       | Semantic          | The core pattern; check if the Tail is a valid type of malady or condition.  |
| 6    | 3.4        | [Positive] | Medium     | Deterministic     | When Head is a substance and interacts with the Tail.                      |
| 7    | 3.3        | [Positive] | Medium     | Deterministic     | As a general positive signal when a structural `associated_with` link exists. |
| 8    | 4.1        | [Negative] | High       | Semantic          | As a robust check to confirm the Tail is a valid pathological category.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (3.5, 2.2):** High-precision negative patterns are ranked first to quickly prune the candidate space of definitively incorrect answers based on strong structural or semantic exclusion rules.
- **Rank 3-4 (3.2, 3.1):** These are the most precise positive structural patterns. `measures` and `manifestation_of` are less ambiguous than other relations and directly imply a diagnostic purpose.
- **Rank 5 (2.1):** This is the most fundamental positive pattern, establishing that the candidate belongs to the correct semantic class. It's essential but broad, so it follows the more precise structural rules.
- **Rank 6-7 (3.4, 3.3):** These are positive structural patterns with broader applicability but lower precision than `measures` or `manifestation_of`. They are good for capturing evidence but are ranked lower to avoid overriding stronger signals.
- **Rank 8 (4.1):** The General Knowledge pattern is ranked last as a final semantic check. It provides a safety net based on domain ontology when other signals might be sparse or misleading.