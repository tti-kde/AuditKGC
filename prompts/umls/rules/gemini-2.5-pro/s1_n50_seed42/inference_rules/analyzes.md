# Relation Analysis: `analyzes`

## 1. Basic Properties

**Core Meaning:** The Head, a `diagnostic procedure`, is a method used to examine or quantify the Tail, which is typically a biological substance or chemical (an analyte).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Diagnostic Tool/Aid

**Signal:** [Negative] — A procedure `uses` a tool; it does not `analyze` the tool itself.

**Confidence:** [High] — This is a clear semantic distinction. The object of analysis is the substance, not the equipment used for the analysis.

**Verification Type:** [Semantic] — This check requires interpreting the definition to identify terms related to tools or equipment.

**Verification Query:** Does the Tail's name or definition describe it as a tool, aid, reagent, or piece of equipment used for diagnosis?

**Where to Look:** The Tail's entity name and definition text.

**Accept if:** The Tail's definition contains keywords such as "tool", "aid", "reagent", "strip", "dipstick", or "indicator".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`indicator reagent or diagnostic aid`): "A urine test strip or dipstick is a basic diagnostic tool used to determine pathological changes in a patient’s urine in standard urinalysis." — Correct answer contrast: The definition for `body substance` refers to "body substances (blood, urine, feces, tears, etc.)", which are the subjects of analysis, not tools.

**Rationale:** This pattern identifies candidates that are part of the testing apparatus rather than the substance being tested. A diagnostic procedure is performed *on* an analyte *using* a tool. Therefore, if the candidate is a tool, it cannot be the object of the `analyzes` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Analyzed by a Laboratory Procedure

**Signal:** [Positive] — This suggests the Tail is a known analyte in a closely related procedural context.

**Confidence:** [Medium] — This pattern has good coverage for correct answers but also fires for some hard negatives, indicating it's a strong but not definitive signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the knowledge graph.

**Verification Query:** Does the Tail have an incoming `analyzes_inv` edge from the entity `laboratory procedure`?

**Where to Check:** The Tail's list of neighboring entities and relations.

**Accept if:** The graph contains an edge `(Tail, analyzes_inv, laboratory procedure)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): `- analyzes_inv -> \`laboratory procedure\`` — Hard Negative contrast: The entity dictionary for `neuroreactive substance or biogenic amine` does not list an incoming `analyzes_inv` edge from any source.

**Rationale:** The entity `laboratory procedure` is a specific type of `diagnostic procedure` (as evidenced by the `method_of_inv -> laboratory procedure` edge on `diagnostic procedure`). Therefore, if a substance is analyzed by a `laboratory procedure`, it is highly plausible that it is also analyzed by the more general `diagnostic procedure`. This pattern follows a chain of reasoning: `(diagnostic procedure, has_method, laboratory procedure)` and `(laboratory procedure, analyzes, Tail)` implies `(diagnostic procedure, analyzes, Tail)`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Measurable Analyte

**Signal:** [Positive] — This pattern captures the fundamental purpose of a diagnostic analysis, which is to measure a substance.

**Confidence:** [Medium] — This principle is central to the relation's meaning but requires domain knowledge to apply and can be less precise than KG-specific signals. It is excellent for confirming candidates and explaining other patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a substance or component (an analyte) that is typically measured in a biological sample for diagnostic purposes?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of general biomedical and clinical knowledge.

**Accept if:** The Tail represents a class of substances (e.g., proteins, lipids, hormones, chemicals) or a body fluid that is the subject of clinical analysis to determine its presence or concentration.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures are designed to measure analytes in biological samples to assess health status." — Correct answer type: Entities like `amino acid peptide or protein` are fundamental analytes measured in clinical chemistry to diagnose a wide range of conditions. — Hard Negative contrast: `indicator reagent or diagnostic aid` refers to the testing apparatus (e.g., a glucose test strip), not the analyte being measured (e.g., glucose).

**Rationale:** This pattern formalizes the core semantics of the `analyzes` relation in a medical context. A `diagnostic procedure` inherently targets an "analyte"—a substance whose properties are measured. This principle helps distinguish the subject of analysis from the tools used in the process, providing a robust semantic check when structural or simple textual signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to disqualify candidates that are tools, not substances. |
| 2    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply to find likely candidates based on a specific structural relationship. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or confirmation to ensure the candidate is a valid analyte. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-precision negative filter. Identifying a candidate as a "tool" is a strong disqualifier for being the object of `analyzes`, making it the most reliable rule for pruning incorrect answers.
- **Pattern 3.1 is ranked second** as it provides a strong, positive structural signal. While not perfectly precise (it can fire on some hard negatives), its presence is a significant indicator that the candidate is of the correct type and in the correct context. It is more concrete than the general knowledge pattern.
- **Pattern 4.1 is ranked third** because it relies on general domain knowledge, making it less deterministic and more of a semantic fallback. It's crucial for capturing the core meaning of the relation and provides a good sanity check, especially when the more specific patterns (2.1, 3.1) do not apply.