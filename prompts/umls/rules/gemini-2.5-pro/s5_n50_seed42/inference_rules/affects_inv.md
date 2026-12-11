# Relation Analysis: `affects_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent, substance, process, or condition that has a modifying influence on the Head entity, which is typically a biological function, process, organism, or condition. This is the inverse of the `affects` relation, so `(Head, affects_inv, Tail)` is equivalent to `(Tail, affects, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an External Agent or Substance

**Signal:** [Positive] — This pattern identifies candidates that are external agents (like chemicals or drugs), which are a common cause of effects on biological systems.

**Confidence:** [Medium] — This pattern covers a large class of correct answers (substances), but it does not cover cases where one biological process affects another, and some substances can be hard negatives in specific contexts.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition to determine its fundamental type.

**Verification Query:** Does the Tail's name or definition describe it as a substance, chemical, compound, drug, or material?

**Where to Look:** The Tail's entity name and its full definition text.

**Accept if:** The name or definition contains keywords indicating it is a substance, such as "substance", "chemical", "compound", "drug", "medication", "material", "poison", "antibiotic", "pharmacologic", "hormone", "vitamin", "lipid", "protein", or "carbohydrate".

**Concrete Example:**
- For `[Positive]`: Correct answer (`steroid`): "A steroid is a biologically active organic **compound** with four rings arranged in a specific molecular configuration." — Hard Negative contrast: `pathologic function` (hard negative for the `mental process` query) is defined as a "phenomenon", not a substance, so the pattern does not fire.

**Rationale:** The `affects` relation often connects an active agent (the Tail) to a passive subject (the Head). Identifying the Tail as a substance is a strong indicator that it can act as such an agent, especially when the Head is a biological function or process.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Process or Part of an Organism Head

**Signal:** [Positive] — This pattern identifies functions or abnormalities that are intrinsically linked to an organism, making it highly likely they affect the organism as a whole.

**Confidence:** [High] — When the Head is an organism, its constituent processes or documented abnormalities are almost certain to affect it. This is a very reliable signal in its specific context.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, well-defined edges in the graph.

**Verification Query:** If the Head is an organism, does the Tail have a `process_of` or `part_of` edge pointing to the Head?

**Where to Check:** The Tail's outgoing edges, but only when the Head entity is an organism (e.g., `archaeon`, `human`, `animal`).

**Accept if:** The Head is an organism AND an edge `(Tail, process_of, Head)` or `(Tail, part_of, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biologic function`): For the query `(archaeon, affects_inv, ?)`, the `archaeon` dictionary shows `- process_of_inv -> \`biologic function\``, which corresponds to the edge `(biologic function, process_of, archaeon)`. — Hard Negative contrast: `molecular function` (hard negative for the `archaeon` query) has no `process_of` or `part_of` relationship with `archaeon` in the provided data, so the pattern does not fire.

**Rationale:** This pattern captures a form of compositional reasoning. If a function is a "process of" an organism, or an abnormality is a "part of" it, then by definition, that function or abnormality affects the organism. This is particularly effective for disambiguating candidates for organism-type heads.

### Pattern 3.2: Tail is a Hypernym of the Head

**Signal:** [Negative] — This pattern identifies cases where the Tail is a direct superclass of the Head, which is an ontologically invalid `affects` relationship.

**Confidence:** [High] — An entity cannot be "affected by" its own category. This represents a fundamental modeling constraint and is a very reliable signal for disqualifying a candidate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isa` edge.

**Verification Query:** Does the Head have an outgoing `isa` edge to the Tail?

**Where to Check:** The Head's outgoing edges.

**Accept if:** The edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): For the query `(experimental model of disease, affects_inv, ?)`, the `experimental model of disease` dictionary shows `- isa_inv -> \`pathologic function\``, which corresponds to the edge `(experimental model of disease, isa, pathologic function)`. — Correct answer contrast: `mental or behavioral dysfunction` (a correct answer for the same query) is not a hypernym of `experimental model of disease`, so no `(experimental model of disease, isa, mental or behavioral dysfunction)` edge exists and the pattern does not fire.

**Rationale:** This pattern enforces a hierarchical consistency rule. If entity A `isa` entity B, then B is a broader category that contains A. It is nonsensical for A to be affected by its own container category B. This is a powerful and precise rule for eliminating candidates that are too general.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Head Type Constrains Plausible Tail Types

**Signal:** [Positive] — This pattern leverages domain knowledge that the type of entity being affected (the Head) constrains what can plausibly affect it (the Tail).

**Confidence:** [High] — This is a core principle of biomedical reasoning that explains significant variance in the sample data, such as why substances are correct tails for function heads but not for organism heads.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's general type (Organism vs. Function/Process), does the Tail's general type fit the expected causal pattern?

**Where to Apply:** First, classify the Head by its name/definition as either an "Organism" (e.g., `archaeon`, `human`) or a "Function/Process/Condition" (e.g., `mental process`, `genetic function`). Then, classify the Tail similarly.

**Accept if:**
- (A) The Head is an "Organism" AND the Tail is a "Function/Process/Condition" (e.g., `neoplastic process`, `genetic function`).
- OR
- (B) The Head is a "Function/Process/Condition" AND the Tail is a "Substance" (e.g., `steroid`, `antibiotic`) OR another "Function/Process/Condition".

**Concrete Example:**
- For `[Positive]`: Principle: "The type of agent that 'affects' an entity depends on the nature of that entity; whole organisms are typically affected by internal processes or conditions, while processes can be affected by external substances." — Correct answer type: For the Head `archaeon` (an Organism), the correct answer `acquired abnormality` (a Condition) fits rule (A). — Hard Negative contrast: For the same Head `archaeon`, the hard negative `steroid` (a Substance) does not fit rule (A), correctly identifying it as an unlikely candidate in this context.

**Rationale:** This pattern captures a fundamental distinction in causality within the biomedical domain. Whole organisms are complex systems affected by internal functions, processes, and abnormalities. In contrast, individual functions and processes are more granular and are often directly affected by external agents like chemicals or by other interacting processes. This rule provides critical context that structural signals alone may miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first; a strong signal to disqualify candidates that are superclasses of the head.           |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply as a primary filter to check if the Head-Tail type combination is plausible for this relation.      |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a high-precision positive signal specifically when the Head is an organism.                      |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general signal to favor candidates that are substances, especially when the Head is a process. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-confidence, deterministic negative pattern based on a clear ontological principle (`isa` hierarchy). It is the most precise way to prune incorrect candidates.
- **Pattern 4.1** is ranked second because it provides essential context based on the Head's type, explaining major variations across different queries. It acts as a powerful high-level filter that correctly segments the problem space (e.g., organism heads vs. function heads).
- **Pattern 3.1** is ranked third. It is a very precise, deterministic positive pattern, but its application is limited to a specific context (organism heads), making it less broadly applicable than Pattern 4.1.
- **Pattern 2.1** is ranked last. It captures a common case (substances affecting processes) but is less precise than the others. It serves as a useful heuristic when more specific structural or contextual patterns do not apply.