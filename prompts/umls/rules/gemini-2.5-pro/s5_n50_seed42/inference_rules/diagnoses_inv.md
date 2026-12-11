# Relation Analysis: `diagnoses_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a medical condition, disease, or abnormality that is diagnosed by the Tail, which is typically a procedure, tool, sign, or professional group.

---

## 2. Textual Patterns

### Pattern 2.1: Diagnostic Keywords

**Signal:** [Positive] — The presence of words related to diagnosis indicates the candidate's function aligns with the relation.

**Confidence:** [Medium] — While indicative, these terms can be used in broader contexts; however, they are consistently present in correct answers and less so in hard negatives focused on treatment.

**Verification Type:** [Semantic] — This pattern requires interpreting the definition for concepts related to diagnosis, not just literal keyword matching.

**Verification Query:** Does the Tail's name or definition contain words like "diagnosis," "diagnostic," "procedure," "symptom," "sign," "assessment," or "analysis"?

**Where to Look:** The entity name and description of the Tail candidate.

**Accept if:** The name or description contains one or more of the keywords indicating a diagnostic function.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: The definition for `antibiotic` focuses on being an "antimicrobial substance active against bacteria" and "fighting bacterial infections," which is therapeutic, not diagnostic.

**Rationale:** The names and descriptions of entities often explicitly state their primary function. Entities whose function is to diagnose will frequently use terminology related to diagnosis, assessment, or observation (signs/symptoms).

### Pattern 2.2: Treatment or Result Keywords

**Signal:** [Negative] — The presence of keywords indicating a therapeutic role or an outcome suggests the candidate is not primarily for diagnosis.

**Confidence:** [Medium] — An entity's role is not always exclusive, but these keywords strongly signal a primary function other than diagnosis, which is a reliable feature of many hard negatives.

**Verification Type:** [Semantic] — This pattern requires interpreting the definition for concepts related to treatment or results, which may be expressed in various ways.

**Verification Query:** Does the Tail's name or definition contain words like "treats," "therapeutic," "preventive," "result," or "delivery"?

**Where to Look:** The entity name and description of the Tail candidate.

**Accept if:** The name or description contains keywords indicating a therapeutic function or that it is an outcome/result.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The entity name itself contains "therapeutic" and "preventive." — Correct answer contrast: The name and definition of `laboratory procedure` focus on "procedure" and "analysis," not treatment or prevention.

**Rationale:** The `diagnoses` relation is distinct from `treats` or `prevents`. Hard negatives are often entities involved in the treatment of a condition or the results of a test, rather than the diagnostic process itself. This pattern captures this functional distinction.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `diagnoses` Edge

**Signal:** [Positive] — This is direct structural evidence for the inverse relationship.

**Confidence:** [High] — The existence of the `(Tail, diagnoses, Head)` edge is the definition of the `diagnoses_inv` relation. If this edge is present in the graph, the relationship is confirmed.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge.

**Verification Query:** Does the candidate Tail have a `diagnoses` edge pointing to the Head entity?

**Where to Check:** The neighbor list of the candidate Tail entity.

**Accept if:** An edge `diagnoses -> {Head}` exists for the candidate Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): `- diagnoses -> \`anatomical abnormality\`` — Hard Negative contrast: The neighbor list for `finding` (a hard negative for the same query) does not contain a `diagnoses -> \`anatomical abnormality\`` edge.

**Rationale:** This pattern checks for the explicit inverse relation in the graph. Its presence is the strongest possible confirmation, though it may not always be present due to graph sparsity or the edge being held out for evaluation.

### Pattern 3.2: `diagnoses` Edge to Hypernym

**Signal:** [Positive] — This pattern generalizes the diagnostic capability of the Tail to a superclass of the Head, which is a strong indicator.

**Confidence:** [High] — It is common in ontologies for relations to be stated at a class level. If a procedure diagnoses a general class of diseases, it can likely diagnose a specific instance of that class.

**Verification Type:** [Semantic] — This pattern involves a two-hop path and an understanding of the `isa` hierarchy.

**Verification Query:** Does the candidate Tail have a `diagnoses` edge to an entity `X`, where the Head has an `isa` edge to that same entity `X`?

**Where to Check:** The neighbor lists of the candidate Tail and the Head.

**Accept if:** The graph contains the paths `(Tail, diagnoses, X)` and `(Head, isa, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): `- diagnoses -> \`anatomical abnormality\`` — The head `congenital abnormality` has the edge `- isa -> \`anatomical abnormality\``. — Hard Negative contrast: For the same query, `research activity` has no outgoing `diagnoses` edges, so it cannot satisfy this pattern.

**Rationale:** This pattern captures hierarchical reasoning. A procedure that diagnoses `anatomical abnormality` (the general class) is a valid candidate for diagnosing `congenital abnormality` (a specific type). This is a crucial pattern for handling cases where the direct edge to the specific subclass is not explicitly stated.

### Pattern 3.3: Conflicting `treats` or `prevents` Edge

**Signal:** [Negative] — The presence of a direct therapeutic edge suggests a different primary function, making the candidate less likely to be the correct answer for a diagnostic query, especially compared to other candidates.

**Confidence:** [High] — In the context of distinguishing correct answers from hard negatives, if a candidate's primary documented relationship to the Head is therapeutic, it is a strong signal that it is not the intended answer for a `diagnoses_inv` query.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges.

**Verification Query:** Does the candidate Tail have a `treats` or `prevents` edge pointing to the Head entity?

**Where to Check:** The neighbor list of the candidate Tail entity.

**Accept if:** An edge `treats -> {Head}` or `prevents -> {Head}` exists for the candidate Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`antibiotic`): `- treats -> \`disease or syndrome\`` — Correct answer contrast: For the same query, `laboratory procedure` has `diagnoses` edges but no `treats` edge to `disease or syndrome`.

**Rationale:** This pattern identifies candidates whose primary role is therapeutic, not diagnostic. While a substance could theoretically be used for both, in this dataset, entities with explicit `treats` or `prevents` edges are consistently hard negatives for `diagnoses_inv`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Process vs. Outcome Distinction

**Signal:** [Positive] — This pattern leverages the domain knowledge that diagnosis is a process, distinct from its results.

**Confidence:** [Low] — This requires nuanced understanding of medical concepts and is best used as a tie-breaker when structural or textual signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Tail entity a process, tool, or observation used for diagnosis, rather than an outcome or result of such a process?

**Where to Apply:** The conceptual types of the Head and Tail. This is applied by considering the entity's name and definition in the context of medical workflows.

**Accept if:** The Tail represents a step in the diagnostic workflow (e.g., a procedure, a sign to be observed), not the conclusion of it (e.g., a test result).

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnosis is a process of inquiry, not the resulting data point." — Correct answer type: `laboratory procedure` is a process performed to gather information. — Hard Negative contrast: `laboratory or test result` is the data/outcome produced by a procedure. An expert would distinguish between the act of testing and the result itself.

**Rationale:** This pattern addresses a subtle but critical distinction that is often a source of hard negatives. Models may confuse entities that are closely related in the diagnostic workflow, such as a procedure and its result. This rule helps discriminate based on the entity's conceptual role in that workflow, providing a signal when simple co-occurrence is not enough.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; provides definitive positive evidence.                 |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply to filter candidates with a clear therapeutic role.           |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply when 3.1 fails; strong evidence via hierarchical reasoning.          |
| 4    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Good for filtering candidates based on textual cues for treatment/results. |
| 5    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use to find positive textual evidence for a diagnostic role.               |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback or tie-breaker for conceptually similar candidates.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Pattern 3.1** is ranked first because the presence of the direct inverse edge is the most precise and undeniable evidence.
-   **Pattern 3.3** is ranked second as a high-precision filter. An explicit `treats`/`prevents` edge is a strong signal of a different primary function and reliably identifies hard negatives.
-   **Pattern 3.2** is ranked third because it is a very strong structural signal that correctly generalizes via the ontology, only slightly less precise than a direct edge.
-   **Pattern 2.2** and **2.1** are ranked next. They rely on textual analysis, which is less precise than direct structural edges but still offers good signal. The negative pattern (2.2) is ranked slightly higher as keywords like "therapeutic" are strong disqualifiers.
-   **Pattern 4.1** is ranked last. It requires abstract domain reasoning and is most useful for resolving ambiguity between very similar candidates (e.g., `procedure` vs. `result`) when other patterns are not decisive.