# Relation Analysis: `analyzes`

## 1. Basic Properties

**Core Meaning:** The Head entity, a procedure, is used to study, identify, or quantify the Tail entity, which is typically a substance or chemical.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Tool or Reagent

**Signal:** [Negative] — A tool or reagent is used *by* a procedure to perform analysis, it is not the subject *of* the analysis itself.

**Confidence:** [High] — This represents a fundamental semantic distinction between the method and the subject, which is a reliable disqualifier.

**Verification Type:** [Semantic] — This requires interpreting the role of the Tail entity from its name or description.

**Verification Query:** Does the Tail's name or definition indicate it is a tool, aid, or reagent used in a diagnostic or laboratory context?

**Where to Look:** The Tail's name and definition.

**Accept if:** The name or definition contains keywords such as "tool", "aid", "reagent", "dipstick", or "strip".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`indicator reagent or diagnostic aid`): "Name contains 'reagent' and 'diagnostic aid'; definition mentions 'diagnostic tool' and 'urine test strip'." — Correct answer contrast: The definition for `chemical` ("A chemical substance is a form of matter...") describes a subject of study, not a tool for study.

**Rationale:** The `analyzes` relation requires the Tail to be the object of investigation. Entities that are described as tools, aids, or reagents are part of the procedural apparatus, not the substance being analyzed. This pattern correctly excludes such entities.

---

## 3. Structural Patterns

### Pattern 3.1: Explicit Inverse Relation Exists

**Signal:** [Positive] — The presence of a direct, pre-existing `analyzes_inv` edge is the strongest possible evidence for the relation.

**Confidence:** [High] — This is a deterministic check for direct evidence in the graph.

**Verification Type:** [Deterministic] — The pattern checks for the literal existence of a specific edge type between the Tail and the Head.

**Verification Query:** Does the Tail have an `analyzes_inv` edge pointing to the Head?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `analyzes_inv -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): `- analyzes_inv -> \`laboratory procedure\`` — Hard Negative contrast: For the query `(laboratory procedure, analyzes, ?)`, the hard negative `carbohydrate` does not have an `analyzes_inv` edge to `laboratory procedure` in its dictionary entry; it has `measures_inv` and `assesses_effect_of_inv` instead.

**Rationale:** The existence of the explicit inverse edge `(Tail, analyzes_inv, Head)` is direct confirmation of the `(Head, analyzes, Tail)` relationship. This pattern is highly precise and reliable when the edge is present in the observable graph.

### Pattern 3.2: Transitive Path via Procedure Hierarchy

**Signal:** [Positive] — This pattern generalizes the analysis from a specific procedure to a more general one it belongs to.

**Confidence:** [High] — This follows a common and logical inference pattern in ontologies where properties are inherited up a hierarchy.

**Verification Type:** [Semantic] — This pattern involves reasoning over a two-hop path, which is a semantic structural inference.

**Verification Query:** Does the Tail have an `analyzes_inv` edge to an intermediate procedure, which in turn has a `method_of` edge to the Head?

**Where to Check:** The Tail's neighbors for an `analyzes_inv` edge, and then that intermediate entity's neighbors for a `method_of` edge to the Head (or an `method_of_inv` from the Head).

**Accept if:** An entity `H_intermediate` exists such that `(Tail, analyzes_inv, H_intermediate)` and `(H_intermediate, method_of, Head)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance` for head `diagnostic procedure`): The entity `body substance` has the edge `- analyzes_inv -> \`laboratory procedure\``. The head `diagnostic procedure` has the edge `- method_of_inv -> \`laboratory procedure\``, which is equivalent to `(laboratory procedure, method_of, diagnostic procedure)`. This completes the path. — Hard Negative contrast: The hard negative `pharmacologic substance` has no `analyzes_inv` edge, so the path cannot be initiated.

**Rationale:** If a substance (Tail) is analyzed by a specific `laboratory procedure`, and that procedure is a `method_of` a broader `diagnostic procedure` (Head), it is logical to infer that the diagnostic procedure also (indirectly) analyzes the substance.

### Pattern 3.3: Competing `diagnoses` Relation

**Signal:** [Negative] — The `diagnoses` relation is more appropriate for conditions or diseases, making `analyzes` (for substances) unlikely.

**Confidence:** [Medium] — This relies on the assumption that `diagnoses` and `analyzes` are mutually exclusive for a given procedure-entity pair, which generally holds in this domain but may have exceptions.

**Verification Type:** [Deterministic] — This is a direct check for an existing edge of a different type.

**Verification Query:** Does the Head have an existing `diagnoses` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `diagnoses -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`, a hypothetical but valid negative based on the Head's neighbors): The dictionary for `diagnostic procedure` shows the edge `- diagnoses -> \`disease or syndrome\``. — Correct answer contrast: None of the correct answers for `analyzes`, such as `chemical` or `body substance`, have a `diagnoses` edge from `diagnostic procedure`.

**Rationale:** In the biomedical domain, procedures typically `diagnose` diseases/conditions and `analyze` substances/chemicals. The presence of a `diagnoses` relation strongly suggests the Tail is a condition, making the `analyzes` relation inappropriate.

### Pattern 3.4: Co-occurring Measurement Relation

**Signal:** [Positive] — The `analyzes` relation is a specific form of measurement, so the presence of a general measurement relation is a weak supporting signal.

**Confidence:** [Low] — This pattern has very low precision, as it fires for most correct answers and most hard negatives. It is a necessary but insufficient condition.

**Verification Type:** [Deterministic] — The pattern checks for the literal existence of specific edges.

**Verification Query:** Does the Head have an existing `measures` or `assesses_effect_of` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list or the "Existing relations with Head" field in the sample data.

**Accept if:** The Head has a `measures` or `assesses_effect_of` relation with the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`chemical`): For the query with head `diagnostic procedure`, the sample data shows `Existing relations with Head: [measures, assesses_effect_of]`. — Hard Negative contrast: The hard negative `pharmacologic substance` also has an existing `assesses_effect_of` relation with the head, demonstrating the low discriminative power of this pattern.

**Rationale:** `analyzes` is semantically a sub-relation of `measures` or `assesses_effect_of`. While not discriminative, the presence of these general relations can serve as a weak confirmatory signal when more precise patterns are absent.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Scope of Analysis (Diagnostic vs. General)

**Signal:** [Positive] — This pattern uses domain knowledge to match the type of substance (Tail) with the typical scope of the procedure (Head).

**Confidence:** [Medium] — This relies on interpreting the scope of a procedure, which is generally consistent but can have fuzzy boundaries.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a type of substance typically measured as part of the specific procedure type described by the Head?

**Where to Apply:** Consider the Head's name (e.g., "diagnostic" vs. "laboratory") and the Tail's type (e.g., endogenous molecule, drug, toxin) to assess if the analysis is plausible within the procedure's typical scope.

**Accept if:** The Tail is a substance relevant to the Head's scope. For a `diagnostic procedure`, this typically means endogenous substances or disease markers. For a general `laboratory procedure`, this can also include exogenous substances like toxins or environmental chemicals.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures primarily analyze endogenous substances or disease markers, while general laboratory procedures can also be used for toxicology to analyze exogenous substances like poisons." — Correct answer type: `(laboratory procedure, analyzes, hazardous or poisonous substance)` is a correct relation because toxicology is a common application of laboratory procedures. — Hard Negative contrast: `(diagnostic procedure, analyzes, hazardous or poisonous substance)` is a hard negative because "diagnostic procedure" usually implies identifying a disease process via its markers, a narrower scope than general toxicology.

**Rationale:** This pattern captures the domain-specific distinction between different types of procedures that is not always explicit in the graph structure. A "diagnostic" procedure has a more constrained set of typical analytes than a generic "laboratory" procedure, and this knowledge helps discriminate between plausible and implausible candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest positive signal.                 |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to disqualify candidates that are tools.  |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply when Pattern 3.1 fails, to find hierarchical inferences.             |
| 4    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to filter out candidates that are conditions, not substances.        |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to resolve ambiguity between different procedure types.  |
| 6    | 3.4        | [Positive] | [Low]      | [Deterministic]   | Use only as a weak confirmation if no other signals are present.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it checks for direct, explicit evidence (`analyzes_inv`) and is the most precise positive signal.
- **Pattern 2.1** is ranked second as a high-precision negative filter. Eliminating clear non-answers (tools/reagents) early is highly effective.
- **Pattern 3.2** is ranked third as it provides a highly reliable, logical inference path that covers cases (like generalization up a hierarchy) missed by direct edge checks.
- **Pattern 3.3** is another valuable negative filter based on a strong ontological distinction (`diagnoses` vs. `analyzes`), making it more precise than the remaining positive patterns.
- **Pattern 4.1** is ranked next as a semantic fallback. It requires domain reasoning to resolve ambiguities that structural patterns alone cannot, such as the different scopes of `diagnostic` vs. `laboratory` procedures.
- **Pattern 3.4** is ranked last because it has the lowest precision. It fires on both correct answers and hard negatives, making it useful only as a weak, low-confidence signal when all other patterns fail to provide clarity.