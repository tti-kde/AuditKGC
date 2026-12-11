# Relation Analysis: `indicates`

## 1. Basic Properties

**Core Meaning:** The Head entity is a sign, symptom, or measurable marker that suggests the presence of the Tail entity, which is typically a disease, pathological process, or pathogenic organism.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Indicatable Condition

**Signal:** [Positive] — This pattern identifies candidates that are structurally defined as conditions that can be indicated by markers.

**Confidence:** [High] — The presence of an `indicates_inv` edge is a direct and explicit structural confirmation that the candidate entity fits the semantic role of a Tail for the `indicates` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge type in the graph, which is a binary condition.

**Verification Query:** Does the Tail have an outgoing `indicates_inv` edge to any other entity?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains at least one edge of the type `indicates_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): `- indicates_inv -> \`laboratory or test result\`` — Hard Negative contrast: The dictionary entry for `bacterium` shows no `indicates_inv` edges.

**Rationale:** In this knowledge graph, entities that are diseases or pathological conditions are often linked to their potential markers (like `laboratory or test result`) via the `indicates_inv` relation. The Head entity, `immunologic factor`, is a type of marker. Therefore, if a candidate Tail has this structural property, it is highly likely to be a valid condition that can be indicated. This pattern effectively identifies the "pathology" class of correct answers.

### Pattern 3.2: Tail is a Pathogenic Agent

**Signal:** [Positive] — This pattern identifies candidates that are organisms known to cause disease, making them plausible targets for an immunological indicator.

**Confidence:** [High] — The `causes` relation pointing to a disease entity is a strong signal of pathogenicity. An immunologic factor is a primary way the body responds to and thus indicates the presence of a pathogenic agent.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge (`causes`) pointing to a node of a specific type (`disease or syndrome`, `pathologic function`, etc.), which is a binary check.

**Verification Query:** Does the Tail have an outgoing `causes` edge to an entity that is a type of disease or pathology (e.g., `disease or syndrome`, `pathologic function`)?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains an edge like `causes -> \`disease or syndrome\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`bacterium`): `- causes -> \`disease or syndrome\`` — Hard Negative contrast: The dictionary entry for `alga` does not list any outgoing `causes` edges.

**Rationale:** This pattern is complementary to 3.1. While 3.1 identifies disease states, this pattern identifies the pathogenic organisms that cause them. An `immunologic factor` can indicate either the disease itself or the presence of the causative agent. This pattern effectively identifies the "organism" class of correct answers and filters out non-pathogenic organisms like `plant` and `alga`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Pathological Condition or Pathogen

**Signal:** [Positive] — This pattern uses domain knowledge to validate that the candidate is semantically appropriate for the `indicates` relation in a medical context.

**Confidence:** [Medium] — This principle is generally reliable but requires interpretation. Some entities might be borderline (e.g., `injury or poisoning`), and the distinction between a condition and its external cause can be subtle.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and biological knowledge, is the Tail entity a type of internal disease/dysfunction or a class of microorganisms known to be pathogenic to humans?

**Where to Apply:** The name and definition of the Tail entity.

**Accept if:** The Tail can be classified as an intrinsic pathological process (like a syndrome or dysfunction) or a pathogenic agent (like a virus or bacterium), as opposed to an external event or a non-pathogenic organism.

**Concrete Example:**
- For `[Positive]`: Principle: "In medicine, a biological marker indicates an underlying disease process or a pathogenic infection." — Correct answer type: `disease or syndrome` is an intrinsic disease process, and `virus` is a pathogenic agent. — Hard Negative contrast: `injury or poisoning` describes an external event or etiology, not the resulting internal pathology itself. `plant` is a kingdom of organisms not generally considered pathogenic to humans.

**Rationale:** This pattern provides a semantic check that complements the structural patterns. Structural signals can sometimes be ambiguous or fail to distinguish between closely related concepts (e.g., an external cause like `injury` vs. an internal condition like `disease`). This general knowledge rule helps enforce the core meaning of the `indicates` relation, ensuring the Tail is a valid medical condition or pathogen, which is what a biological marker like an `immunologic factor` would point to.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | To identify candidates that are structurally defined as indicatable conditions.  |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | To identify candidates that are pathogenic agents causing diseases.          |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a semantic check, especially for candidates lacking clear structural signals. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it checks for the `indicates_inv` relation, which is the most direct and explicit structural evidence that a candidate is of the correct semantic type to be a tail for `indicates`. Its precision is very high for the class of "pathology" answers.
- **Pattern 3.2 is ranked second** as it provides highly reliable, complementary evidence for a different class of answers ("pathogens"). It uses the strong `causes -> disease` structural motif, which is a precise indicator of pathogenicity relevant to the query.
- **Pattern 4.1 is ranked last** because it relies on general domain knowledge rather than explicit graph structure. It serves as a crucial semantic fallback to filter out candidates that may be structurally similar but semantically incorrect (e.g., `injury` vs. `disease`, or non-pathogenic organisms), making it an excellent tool for refining the candidate list generated by the higher-ranked structural patterns.