# Relation Analysis: `analyzes_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a substance, material, or component) is analyzed by the Tail entity (a procedure or activity).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — This is a fundamental type constraint; the `analyzes` relation's subject (and thus `analyzes_inv`'s tail) must be a procedure or activity.

**Confidence:** [High] — All correct answers are procedures, and most hard negatives are other entity types (substances, conditions, etc.).

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to determine if it represents a process or procedure.

**Verification Query:** Does the Tail's name or definition indicate it is a type of procedure, process, or activity of analysis?

**Where to Look:** The Tail candidate's name and definition text.

**Accept if:** The name contains "procedure" or the definition describes a process of analysis, diagnosis, or measurement.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: The definition for `body substance` ("Body substance isolation is a practice of isolating all body substances...") describes a substance, not a procedure for analyzing something else.

**Rationale:** The base relation `analyzes` connects a procedure to the thing being analyzed. Therefore, its inverse, `analyzes_inv`, must have a procedure as its tail. This pattern enforces that essential type constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurring Procedural Relations

**Signal:** [Positive] — The presence of other procedural relations strongly suggests an analytical relationship.

**Confidence:** [High] — `measures` and `assesses_effect_of` are specific types of analysis. Their presence is a strong indicator that the more general `analyzes` relation also holds.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edges in the graph.

**Verification Query:** Does an edge `(Tail, measures, Head)` or `(Tail, assesses_effect_of, Head)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for incoming edges of type `measures_inv` or `assesses_effect_of_inv` from the Tail candidate.

**Accept if:** The Head has an incoming edge of type `measures_inv` or `assesses_effect_of_inv` from the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): In Sample 2, for the query `(biomedical or dental material, analyzes_inv, ?)`, the correct answer `diagnostic procedure` has an existing relation `assesses_effect_of_inv` with the head. — Hard Negative contrast: In the same sample, the hard negative `professional or occupational group` has no such existing relations with the head `biomedical or dental material`.

**Rationale:** The relations `measures` and `assesses_effect_of` are semantically close to `analyzes`. A procedure that measures a substance or assesses its effect is performing a type of analysis on it. This pattern leverages this strong co-occurrence.

### Pattern 3.2: Candidate is Not a Causal Agent

**Signal:** [Negative] — This pattern identifies and excludes candidates that are substances or conditions rather than procedures.

**Confidence:** [Medium] — In this biomedical ontology, procedures are actions, not direct causes of pathologies. While "causes" can be used broadly, its presence on a candidate makes it highly unlikely to be a procedure.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type.

**Verification Query:** Does the Tail candidate have an outgoing `causes` edge to any entity?

**Where to Check:** The neighbor list of the Tail candidate.

**Accept if:** The Tail candidate has one or more outgoing edges of type `causes`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`clinical drug`): `- causes -> cell or molecular dysfunction` — Correct answer contrast: The correct answers `diagnostic procedure` and `laboratory procedure` do not have outgoing `causes` edges in their dictionary entries.

**Rationale:** Entities that are Tail candidates for `analyzes_inv` should be procedures. Procedures are activities; they don't typically `cause` diseases or dysfunctions in this context. Substances, drugs, and conditions do. A candidate with an outgoing `causes` edge is likely the wrong entity type.

### Pattern 3.3: Candidate is Not a Manifestation

**Signal:** [Negative] — This pattern identifies and excludes candidates that are symptoms or signs, which are observations, not procedures.

**Confidence:** [High] — The `manifestation_of` relation is specific to symptoms and conditions, which are ontologically distinct from procedures. This is a very reliable exclusion signal.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type.

**Verification Query:** Does the Tail candidate have an outgoing `manifestation_of` edge to any entity?

**Where to Check:** The neighbor list of the Tail candidate.

**Accept if:** The Tail candidate has one or more outgoing edges of type `manifestation_of`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`sign or symptom`): `- manifestation_of -> acquired abnormality` — Correct answer contrast: The correct answers `diagnostic procedure` and `laboratory procedure` do not have outgoing `manifestation_of` edges in their dictionary entries.

**Rationale:** The `manifestation_of` relation connects a symptom or sign to an underlying condition. Procedures are actions, not symptoms. A candidate with this relation is almost certainly the wrong type of entity for the tail of `analyzes_inv`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Clinical vs. Foundational Analysis

**Signal:** [Positive] — This pattern helps to disambiguate between different types of procedures based on the nature of the entity being analyzed.

**Confidence:** [Medium] — This distinction is semantic and relies on interpreting the scope of the Head entity. While it holds for the ambiguous samples, there may be borderline cases.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Head entity primarily a clinical/medical concept or a foundational chemical/physical concept?

**Where to Apply:** The Head entity's name and definition.

**Accept if:** If the Head is a clinical/medical entity (e.g., related to disease, treatment, or in-vivo biological function), this pattern supports `diagnostic procedure`. If the Head is a foundational chemical/physical entity (e.g., defined by its chemical structure), this pattern supports `laboratory procedure`.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures are typically used to analyze entities with direct clinical relevance, while laboratory procedures are more general and often used for foundational chemical or substance analysis." — Correct answer type: For the query `(biomedical or dental material, analyzes_inv, ?)`, the head is explicitly a medical material, aligning with the purpose of a `diagnostic procedure`. — Hard Negative contrast: For a query like `(element ion or isotope, analyzes_inv, ?)`, the head is a basic chemical entity, making `laboratory procedure` a better fit than the more clinically-focused `diagnostic procedure`.

**Rationale:** This pattern captures the domain-specific distinction between the scopes of `diagnostic procedure` and `laboratory procedure`. `diagnostic procedure` implies a goal of diagnosing a condition, making it relevant for medical materials or biological molecules like hormones. `laboratory procedure` is a broader term for analysis, which is more fitting for general chemicals or substances where a specific diagnosis is not the immediate goal.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to exclude candidates that are symptoms.                |
| 2    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to exclude candidates that are causal agents (e.g., drugs, substances). |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to ensure remaining candidates are procedures by type.               |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | Use as strong positive evidence for candidates that passed the filters.    |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker between `diagnostic procedure` and `laboratory procedure`. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.3):** This is the most precise filter. A candidate with a `manifestation_of` edge is definitively a symptom, not a procedure. Its deterministic nature and high precision make it the top priority for exclusion.
- **Rank 2 (Pattern 3.2):** This is another strong, deterministic exclusion rule. While slightly less precise than 3.3, identifying a candidate as a `causal` agent is a powerful signal that it is not a procedure in this ontology.
- **Rank 3 (Pattern 2.1):** After applying the sharpest structural filters, this broader semantic pattern ensures all remaining candidates are, by definition, procedures. It acts as a crucial type-checking backstop.
- **Rank 4 (Pattern 3.1):** Once the candidate pool is filtered to valid procedure types, this pattern provides strong positive evidence. The presence of co-occurring procedural relations like `measures` is a powerful confirmation.
- **Rank 5 (Pattern 4.1):** This pattern is ranked last because it is the most interpretive and serves a specific, final purpose: to resolve ambiguity between highly similar, valid candidates (`diagnostic procedure` vs. `laboratory procedure`). It should only be used after all other signals have been considered.