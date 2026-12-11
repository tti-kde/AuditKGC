# Relation Analysis: `analyzes`

## 1. Basic Properties

**Core Meaning:** The Head, a type of procedure, is used to study, identify, or characterize the Tail, which is typically a substance, chemical, or biological entity.

---

## 2. Textual Patterns

N/A

**Rationale:** The names and descriptions of both correct answers and hard negatives are semantically very similar. They are all types of chemicals, substances, or biological components. There are no consistent keywords, morphological patterns, or other textual signals that reliably distinguish correct from incorrect candidates across the provided samples. The core distinction appears to be structural or based on domain knowledge rather than textual content.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence with `measures` or `assesses_effect_of`

**Signal:** [Positive] — A procedure that `measures` or `assesses_effect_of` a substance is very likely to be a procedure that `analyzes` it, as these actions are conceptually related components of analysis.

**Confidence:** [High] — This pattern has very high coverage, applying to nearly all correct answers across both sample cases. While it also fires on some hard negatives, its absence is a strong negative indicator.

**Verification Type:** [Deterministic] — This pattern relies on checking for the explicit existence of specific edges in the graph.

**Verification Query:** Does an edge `(Head, measures, Tail)` or `(Head, assesses_effect_of, Tail)` exist in the graph?

**Where to Check:** The "Existing relations with Head" field in the sample data, or the Head entity's neighbor list in the graph.

**Accept if:** The list of existing relations between the Head and the Tail candidate contains either `measures` or `assesses_effect_of`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`chemical` for query `(diagnostic procedure, analyzes, ?)`): "Existing relations with Head: [measures, assesses_effect_of]" — Hard Negative contrast: For query `(laboratory procedure, analyzes, ?)`, the hard negative `biomedical or dental material` has no existing relations listed, so the pattern does not fire.

**Rationale:** The relations `measures` and `assesses_effect_of` represent specific types of analysis. Their presence strongly implies that the more general `analyzes` relation also holds. This pattern effectively identifies candidates that are already known to be subjects of the Head procedure in a closely related context.

### Pattern 3.2: Tail is an Analyte Type

**Signal:** [Positive] — A candidate is more likely to be correct if it is of a type that is known to be analyzed by other procedures in the knowledge graph.

**Confidence:** [Low] — This is a weak filter that primarily confirms the candidate is of the correct semantic type ("analyzable substance"). It does not discriminate well between the specific Head-Tail pairing, as many hard negatives also pass this test.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type on the candidate entity.

**Verification Query:** Does the Tail have an outgoing `analyzes_inv` edge to any entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one `analyzes_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`chemical`): `- analyzes_inv -> \`laboratory procedure\`` — Hard Negative contrast: The hard negative `neuroreactive substance or biogenic amine` (for query 1) has no `analyzes_inv` edge listed in its dictionary entry.

**Rationale:** This pattern identifies entities that are established as "analytes" elsewhere in the graph. While not a strong signal for a specific query, it helps to filter out candidates that are not of the right type to be a tail for the `analyzes` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Endogenous/Metabolic Substance for Diagnostic Procedures

**Signal:** [Positive] — When the Head is a general `diagnostic procedure`, substances that are internal to the body or part of core metabolism are more likely analytes than external substances like poisons or materials.

**Confidence:** [Medium] — This rule is based on the typical purpose of medical diagnosis. It reliably explains why some substances are correct for `diagnostic procedure` but not others, but there can be exceptions for specialized diagnostic tests (e.g., toxicology).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head entity is a `diagnostic procedure`, does the Tail entity represent a substance that is typically found inside the body (endogenous) or is a key part of its metabolic processes?

**Where to Apply:** Apply this reasoning when the Head is `diagnostic procedure` or a similar general diagnostic entity. Evaluate the Tail based on biological and medical domain knowledge.

**Accept if:** The Tail is a substance like a hormone, enzyme, protein, carbohydrate, lipid, or body fluid component, rather than an industrial chemical, poison, or external material.

**Concrete Example:**
- For `[Positive]`: Principle: "General diagnostic procedures focus on the body's internal state." — Correct answer type: `carbohydrate` is a correct answer for `(diagnostic procedure, analyzes, ?)`. This aligns with the principle, as glucose (a carbohydrate) is a fundamental diagnostic marker. — Hard Negative contrast: `hazardous or poisonous substance` is a hard negative for `(diagnostic procedure, analyzes, ?)`. This aligns with the principle, as analyzing for external poisons is a specialized toxicological task, not a routine diagnostic one.

**Rationale:** This pattern captures the differing scopes of `diagnostic procedure` versus other procedures like `laboratory procedure`. A diagnostic procedure's primary goal is to assess a patient's health by looking at internal markers. This domain-specific constraint helps to disambiguate candidates that may be structurally similar but contextually inappropriate.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always. Check if Head `measures` or `assesses_effect_of` the Tail.         |
| 2    | 4.1        | [Positive] | [Medium]   | [Semantic]        | When Head is a `diagnostic procedure` and structural signals are ambiguous. |
| 3    | 3.2        | [Positive] | [Low]      | [Deterministic]   | As a general type filter or low-confidence fallback.                       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is the most direct and reliable structural evidence available. The co-occurrence of `measures` or `assesses_effect_of` has the highest coverage of correct answers and provides a strong, deterministic signal.
- **Pattern 4.1 is ranked second** because it provides crucial domain context that structural patterns alone cannot capture. It is highly effective at resolving ambiguities for the `diagnostic procedure` head, which is a key entity in the samples. It is ranked below 3.1 because it is less general and requires semantic interpretation.
- **Pattern 3.2 is ranked last** because it is a low-precision filter. While it correctly identifies the general type of a valid tail, it does little to distinguish correct answers from the provided hard negatives, many of which also satisfy this condition. It serves as a basic sanity check rather than a primary discriminator.