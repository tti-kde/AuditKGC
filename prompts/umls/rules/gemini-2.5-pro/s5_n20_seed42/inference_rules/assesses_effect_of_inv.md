# Relation Analysis: `assesses_effect_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a procedure or technique that assesses the effect of the Head entity. The Head is a substance, function, or condition whose effect is being measured or evaluated.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — This is a strong positive signal because the entities that perform assessments are, by definition, procedures or techniques.

**Confidence:** [High] — In all sample cases, the correct answers (`diagnostic procedure`, `laboratory procedure`) contain the word "procedure", while none of the hard negatives do.

**Verification Type:** [Deterministic] — This is a simple, unambiguous substring match on the entity name.

**Verification Query:** Does the Tail entity's name contain the word "procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: The name `biomedical occupation or discipline` does not contain the word "procedure".

**Rationale:** The relation `assesses_effect_of` is defined with procedures as the source. Consequently, for the inverse relation `assesses_effect_of_inv`, the Tail must be a procedure. The entity naming convention in this knowledge graph consistently uses the word "procedure" for such entities, making this a reliable textual signal.

### Pattern 2.2: Tail is a Result

**Signal:** [Negative] — This is a strong negative signal because a "result" is the outcome of an assessment, not the assessment itself.

**Confidence:** [High] — This pattern correctly identifies a common type of semantically related but incorrect entity. The distinction between a procedure and its result is fundamental.

**Verification Type:** [Deterministic] — This is a simple, unambiguous substring match on the entity name.

**Verification Query:** Does the Tail entity's name contain the word "result"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "result".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): "laboratory or test result" — Correct answer contrast: The name `laboratory procedure` does not contain the word "result".

**Rationale:** The relation `assesses_effect_of_inv` points to the entity *performing* the assessment (a procedure), not the *outcome* of that assessment (a result). An entity name containing "result" is therefore a strong indicator that it is not the correct type of entity for this relation's tail.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Source of `assesses_effect_of`

**Signal:** [Positive] — This indicates the Tail is the correct type of entity to be the source of an `assesses_effect_of` relation, which is the definitional requirement for the inverse.

**Confidence:** [High] — All correct answers are entities that perform assessments, and thus have outgoing `assesses_effect_of` edges. Most hard negatives are not procedure-like entities and lack this structural property.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type originating from the candidate Tail.

**Verification Query:** Does the Tail have at least one outgoing `assesses_effect_of` edge to any entity?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail has one or more outgoing edges of type `assesses_effect_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- assesses_effect_of -> \`\_\_pharmacologic substance\`` — Hard Negative contrast: The entity `biomedical occupation or discipline` has no outgoing `assesses_effect_of` edges listed in its dictionary entry.

**Rationale:** The query `(Head, assesses_effect_of_inv, Tail)` is equivalent to `(Tail, assesses_effect_of, Head)`. Therefore, any valid Tail entity must be an entity capable of being the source of an `assesses_effect_of` relation. The presence of any such outgoing edge from the Tail is strong evidence it is of the correct structural type.

### Pattern 3.2: Semantic Type Match of Assessed Entities

**Signal:** [Positive] — This pattern ensures the candidate procedure is known to assess the same *kind* of entity as the Head.

**Confidence:** [High] — This is a high-precision pattern that discriminates between multiple plausible procedure-like candidates by checking for domain-specific applicability.

**Verification Type:** [Semantic] — This requires comparing the semantic type of the Head with the semantic types of the Tail's neighbors, which goes beyond a literal string match.

**Verification Query:** Does the Tail have an outgoing `assesses_effect_of` edge to an entity that is semantically similar to the Head?

**Where to Check:** The Head entity's name and the names of entities connected to the Tail via outgoing `assesses_effect_of` edges.

**Accept if:** At least one entity `E`, for which `(Tail, assesses_effect_of, E)` exists, shares a key semantic type word (e.g., "function", "substance", "chemical") with the Head entity.

**Concrete Example:**
- For `[Positive]`: In the query `(organism function, assesses_effect_of_inv, ?)`, the correct answer is `laboratory procedure`.
  Correct answer (`laboratory procedure`): `- assesses_effect_of -> \`\_\_biologic function\`` — The head `organism function` and the neighbor `biologic function` both relate to "function".
  Hard Negative contrast: The hard negative `diagnostic procedure` has neighbors like `- assesses_effect_of -> \`\_\_pharmacologic substance\``, which is a "substance" and does not match the semantic type of the "function" head.

**Rationale:** A procedure is a valid candidate to assess the effect of a Head entity if it is already known to assess other entities of the same semantic type (e.g., functions, substances). This pattern captures this crucial domain-specific applicability and can distinguish between correct and incorrect procedures when both are plausible candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain of Applicability

**Signal:** [Positive] — This signal is positive because it uses domain knowledge to confirm that the Tail procedure is appropriate for the Head entity's domain.

**Confidence:** [Medium] — This is a useful reasoning principle but relies on external domain knowledge that may not always be clear-cut, making it less certain than direct structural evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a type of procedure that is used to assess entities of the Head's type?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of biomedical domain knowledge.

**Accept if:** General knowledge suggests a plausible connection. For example, if the Head is a general biological function, the Tail should be a type of laboratory test known for functional assays.

**Concrete Example:**
- For `[Positive]`: Principle: "Scientific procedures are specialized; those for assessing general biological functions are often distinct from those for diagnosing specific diseases or identifying chemical substances." — Correct answer type: For a Head like `organism function`, a `laboratory procedure` is a plausible tool, as labs routinely run a wide variety of functional assays. — Hard Negative contrast: For the same Head, a `diagnostic procedure` is less likely to be the direct assessor. Diagnostic procedures are typically used to determine the cause of *dysfunction* (a disease), which is a more specific context than assessing a general `organism function`.

**Rationale:** This pattern captures the implicit domain knowledge that different procedures have different scopes of application. It serves as a fallback or supplement to structural patterns (like 3.2) when explicit graph links are sparse or absent. It helps distinguish between plausible candidates by considering the specific semantic context provided by the Head.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; confirms the candidate is structurally capable of this relation.   |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; confirms the candidate's name matches the expected entity type.    |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | To discriminate between candidates that pass initial checks (e.g., two procedures). |
| 4    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always; to definitively exclude candidates that are "results" not "procedures". |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | When structural evidence (3.2) is sparse or ambiguous.                     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it verifies the most fundamental structural requirement: the candidate must be of a type that can be the source of an `assesses_effect_of` relation. It is a highly precise, deterministic filter.
- **Pattern 2.1** is ranked second. It is a textual proxy for the same type-checking as 3.1 and is extremely effective in this KG due to a consistent naming convention. It's ranked just below the direct structural evidence.
- **Pattern 3.2** is ranked third because it is the key high-precision discriminator. After basic type-checking filters the pool of candidates to valid procedures, this pattern uses semantic matching to select the *correct* procedure based on its known targets, resolving ambiguity between plausible options.
- **Pattern 2.2** is ranked fourth. It is a high-confidence negative pattern that cleanly removes a common type of incorrect candidate (`... result`). It is ranked lower because it is a specific exclusion rule rather than a general positive signal.
- **Pattern 4.1** is ranked last as it is the most abstract and relies on general domain knowledge. It functions as a semantic fallback for Pattern 3.2, applying the same logic but without requiring explicit graph edges. It is used when structural signals are insufficient.