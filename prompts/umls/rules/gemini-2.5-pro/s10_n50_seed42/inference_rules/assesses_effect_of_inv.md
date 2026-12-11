# Relation Analysis: `assesses_effect_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a substance, function, or condition whose effect is assessed by the Tail, which is a type of procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "procedure"

**Signal:** [Positive] — This indicates the Tail is a method or process, which aligns with the function of assessing an effect.

**Confidence:** [High] — In all sample cases, the correct answers (`diagnostic procedure`, `laboratory procedure`) contain this keyword, while none of the hard negatives do.

**Verification Type:** [Deterministic] — This is a simple substring match on the entity name.

**Verification Query:** Does the Tail's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: The name `gene or genome` does not contain the word "procedure".

**Rationale:** The relation `assesses_effect_of` connects a procedure (the original head) to a substance/function (the original tail). In this inverse relation, the Tail must be a procedure. The word "procedure" in the Tail's name is a very strong and direct signal of its entity type and function.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Assessor

**Signal:** [Positive] — This pattern verifies that the Tail candidate is structurally capable of performing assessments, as evidenced by it having outgoing `assesses_effect_of` edges to other entities in the graph.

**Confidence:** [High] — A candidate that assesses the effect of *anything* is a plausible candidate for assessing the effect of the Head. Correct answers consistently have this property, while hard negatives often do not.

**Verification Type:** [Deterministic] — This is a check for the existence of specific edge types connected to the Tail candidate.

**Verification Query:** Does the Tail have at least one outgoing `assesses_effect_of` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the type `assesses_effect_of ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- assesses_effect_of -> \`\_\_antibiotic\`` — Hard Negative contrast: The entity `gene or genome` has no outgoing `assesses_effect_of` edges in its neighbor list.

**Rationale:** The base relation `assesses_effect_of` originates from entities that are procedures. Therefore, any valid Tail for `assesses_effect_of_inv` must be an entity that has outgoing `assesses_effect_of` edges. This pattern directly confirms the Tail's functional role in the graph.

### Pattern 3.2: Co-occurring Measurement/Analysis Relations

**Signal:** [Positive] — The relations `measures` and `analyzes` are semantically very close to `assesses_effect_of`. If the Tail already measures or analyzes the Head, it is a very strong candidate for also assessing its effect.

**Confidence:** [High] — This pattern is observed in most of the correct samples. The presence of these parallel procedural relations between the Head and Tail is a strong indicator of a correct link.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges (`measures_inv`, `analyzes_inv`) between the Head and the Tail.

**Verification Query:** Does the Head have an outgoing `measures_inv` or `analyzes_inv` edge to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge `measures_inv -> Tail` or `analyzes_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): For the query with Head `chemical`, the Head's dictionary entry shows `- analyzes_inv -> \`\_\_diagnostic procedure\`` and `- measures_inv -> \`\_\_diagnostic procedure\``. — Hard Negative contrast: For the same query, the hard negative `gene or genome` has no incoming `analyzes_inv` or `measures_inv` edges from `chemical`.

**Rationale:** Assessing an effect often involves measuring or analyzing a substance or function. The existence of a `measures` or `analyzes` relationship between the same two entities strongly suggests that an `assesses_effect_of` relationship is also plausible.

### Pattern 3.3: Disqualifying `issue_in` Relation

**Signal:** [Negative] — The `issue_in` relation connects a topic to a discipline or field of study. This is a different type of relationship than a procedure assessing an effect.

**Confidence:** [High] — This pattern reliably identifies hard negatives that are occupations or disciplines, which are fundamentally different from procedures.

**Verification Type:** [Deterministic] — This checks for a specific edge type between the Head and Tail.

**Verification Query:** Does the Head have an outgoing `issue_in` edge to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge `issue_in -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`occupation or discipline`): For the query with Head `chemical`, the Head's dictionary entry shows `- issue_in -> \`\_\_occupation or discipline\``. — Correct answer contrast: For the same query, the correct answer `diagnostic procedure` does not have an incoming `issue_in` edge from `chemical`.

**Rationale:** If a chemical is an "issue in" a discipline, it means it's a topic of study or concern within that field. The discipline itself does not perform the assessment; a procedure *used within* that discipline does. This relation indicates the Tail is of the wrong entity type (a field, not a procedure).

### Pattern 3.4: Peer Entity Relationship

**Signal:** [Negative] — Relations like `isa_inv`, `interacts_with`, and `interacts_with_inv` indicate that the Head and Tail are peer entities (e.g., both are substances). A substance does not assess the effect of another substance; a procedure does.

**Confidence:** [High] — This pattern effectively disqualifies many hard negatives that are other chemicals or substances, which are semantically similar to the Head but are not procedures.

**Verification Type:** [Deterministic] — This checks for specific edge types (`isa_inv`, `interacts_with`, `interacts_with_inv`) between the Head and Tail.

**Verification Query:** Does the Head have an outgoing `isa_inv`, `interacts_with`, or `interacts_with_inv` edge to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge of type `isa_inv`, `interacts_with`, or `interacts_with_inv` pointing to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`inorganic chemical`): For the query with Head `chemical`, the Head's dictionary entry shows `- isa_inv -> \`\_\_inorganic chemical\``. — Correct answer contrast: For the same query, the correct answer `diagnostic procedure` has no such relationship with `chemical`.

**Rationale:** This pattern identifies candidates that are ontologically peers to the Head (e.g., a specific type of chemical when the head is `chemical`). Such entities are not procedures and thus cannot be the Tail for this relation. This is a strong signal of a type mismatch.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantics of the relation: a procedure assesses the effect of a substance or function.

**Confidence:** [Medium] — This is a reliable principle, but it requires semantic interpretation of the entity types, which can be less precise than direct structural or textual matches. It serves as a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head a substance, process, or function, and is the Tail a method, test, or procedure?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be classified as a substance, biological process, or function, AND the Tail can be classified as a procedure, test, or assay.

**Concrete Example:**
- For `[Positive]`: Principle: "Procedures are used to assess the effects of substances or biological functions." — Correct answer type: `diagnostic procedure` is a procedure, and `chemical` is a substance. This fits the principle. — Hard Negative contrast: `occupation or discipline` is a field of study, not a procedure. `gene or genome` is a biological component, not a procedure. These do not fit the required type for the Tail.

**Rationale:** This pattern captures the core ontological constraint of the relation. The entity performing the assessment (`Tail`) must be a procedural entity, and the entity being assessed (`Head`) must be something with an observable effect. This provides a robust semantic check when more explicit graph signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are peer entities.        |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify candidates that are disciplines/fields of study.       |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates whose names explicitly identify them as procedures. |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates with strong, parallel procedural relations.       |
| 5    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate has the general capability to be an assessor. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when deterministic signals are absent or ambiguous.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.4):** This negative pattern is ranked first because identifying a fundamental type mismatch (e.g., substance vs. procedure) is the most precise way to disqualify a candidate. An `isa_inv` or `interacts_with` link is a very strong signal of a peer relationship, not a procedural one.
- **Rank 2 (Pattern 3.3):** This negative pattern is also highly precise, correctly identifying the common error of confusing a field of study (`occupation or discipline`) with a procedure used within that field.
- **Rank 3 (Pattern 2.1):** The textual pattern is ranked third because it is a very simple, direct, and highly precise positive signal. If a candidate's name contains "procedure", it is very likely correct.
- **Rank 4 (Pattern 3.2):** The existence of `measures_inv` or `analyzes_inv` is extremely strong evidence, almost a direct proxy for the query relation. It is ranked just below the name pattern as it might have slightly less coverage.
- **Rank 5 (Pattern 3.1):** This pattern confirms a necessary condition (the Tail must be an assessor type). It is broader than the patterns above it but less specific, making it a good general check rather than a primary signal.
- **Rank 6 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the most abstract and requires semantic interpretation. It is a valuable fallback to enforce the relation's core meaning when more concrete signals are unavailable.