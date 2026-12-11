# Relation Analysis: `uses`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a procedure or activity, employs or makes use of the Tail entity, which is a substance or object, to achieve its intended purpose.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Medical/Research Tool

**Signal:** [Positive] — A diagnostic procedure is expected to use tools, substances, or devices designed for medical or research applications.

**Confidence:** [High] — The names and definitions of correct answers consistently describe them as tools, drugs, or devices, which aligns with the function of a diagnostic procedure.

**Verification Type:** [Semantic] — This requires interpreting the entity's purpose from its name or definition, not just keyword matching.

**Verification Query:** Does the Tail's name or definition indicate it is a substance, drug, or device intended for medical, diagnostic, or research use?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name contains terms like "drug", "device", "antibiotic", "substance", or the definition describes a purpose related to medical or research applications.

**Concrete Example:**
- For `[Positive]`: Correct answer (`medical device`): "A medical device is any device intended to be used for medical purposes." — Hard Negative contrast: The definition for `food` is "any substance consumed to provide nutritional support for an organism," which describes a biological need, not a procedural tool.

**Rationale:** This pattern identifies candidates whose fundamental purpose is to be used as an instrument or reagent in a process, which is the core of the `uses` relation for a procedure. It effectively separates tools from biological components or substances with other primary functions.

### Pattern 2.2: Tail is Inherently Harmful

**Signal:** [Negative] — A diagnostic procedure's goal is to gather information, not to cause harm, so it would not typically "use" a substance defined by its toxicity.

**Confidence:** [High] — Using a poisonous or hazardous substance is antithetical to the purpose of most diagnostic procedures, making this a strong exclusionary rule.

**Verification Type:** [Semantic] — This requires understanding the connotation of terms like "poisonous" or "hazardous" in the definition.

**Verification Query:** Does the Tail's name or definition explicitly describe it as poisonous, hazardous, or primarily intended to cause harm?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name or definition contains terms like "poison", "hazardous", "toxic", or describes the substance's primary effect as causing injury or death.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Correct answer contrast: The definition for `antibiotic` describes it as a substance "for fighting bacterial infections," which is a therapeutic, not a harmful, purpose.

**Rationale:** This pattern provides a strong negative signal by identifying candidates whose defining characteristic (toxicity) is fundamentally incompatible with the goals of a standard diagnostic procedure. While a procedure might *detect* a poison, it does not *use* it as a tool.

---

## 3. Structural Patterns

### Pattern 3.1: Subject of Measurement or Analysis

**Signal:** [Negative] — If a procedure measures or analyzes a substance, that substance is the subject of the investigation, not a tool used in the procedure.

**Confidence:** [High] — The relations `measures` and `analyzes` describe a different and mutually exclusive role for the Tail entity compared to `uses`. This is a very reliable structural distinction.

**Verification Type:** [Deterministic] — The existence of a specific edge in the graph is a binary, observable fact.

**Verification Query:** Does an edge `(Head, measures, Tail)` or `(Head, analyzes, Tail)` exist in the graph?

**Where to Check:** The direct outgoing edges from the Head entity to the candidate Tail entity.

**Accept if:** An edge with the relation `measures` or `analyzes` connects the Head to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`amino acid peptide or protein`): The sample data notes "Existing relations with Head: [analyzes, assesses_effect_of]". This shows a direct `(diagnostic procedure, analyzes, amino acid peptide or protein)` link. — Correct answer contrast: The sample data for the correct answer `medical device` lists no existing relations from the Head, meaning no such `measures` or `analyzes` edge exists.

**Rationale:** This pattern leverages the semantic precision of the knowledge graph's schema. The graph explicitly distinguishes between using a tool (`uses`), measuring a value (`measures`), and analyzing a substance (`analyzes`). If the latter two relationships exist, the `uses` relationship is highly unlikely.

### Pattern 3.2: Tail is Used by a Procedure or Activity

**Signal:** [Positive] — If an entity is known to be used by other procedures or activities, it is more likely to be a candidate for being used by the current procedure.

**Confidence:** [Medium] — This is a good heuristic for identifying "usable" things, but it's not perfectly precise, as some hard negatives (like `food`) also have this property.

**Verification Type:** [Semantic] — This requires recognizing that the neighbor of `uses_inv` (e.g., `therapeutic or preventive procedure`) is a type of procedure or activity.

**Verification Query:** Does the Tail have an outgoing `uses_inv` edge to an entity that represents a procedure, activity, or a professional group that performs activities?

**Where to Check:** The outgoing `uses_inv` edges from the candidate Tail entity.

**Accept if:** The Tail has a `uses_inv` edge pointing to an entity like `therapeutic or preventive procedure`, `research activity`, or `professional or occupational group`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research device`): `- uses_inv -> \`research activity\`` — Hard Negative contrast: The entity dictionary entry for `hazardous or poisonous substance` does not list any outgoing `uses_inv` edges, indicating it is not typically categorized as being "used" in this graph.

**Rationale:** This pattern identifies candidates that are established as "tools" or "reagents" elsewhere in the graph. The presence of a `uses_inv` edge to a procedural entity is structural evidence of the candidate's role as a usable object, making it a plausible candidate for the current query.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Secondary or Ancillary Object

**Signal:** [Negative] — The `uses` relation typically connects a procedure to its primary functional components, not to secondary, supporting items like containers or delivery systems.

**Confidence:** [Medium] — This requires domain knowledge to distinguish primary from secondary roles, which can be subjective but is crucial for resolving near-miss candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain perspective, is the Tail a primary tool or substance for a procedure, or is it typically a secondary or supporting object like a container or delivery system for another primary tool?

**Where to Apply:** Apply this reasoning when a candidate appears plausible based on textual or structural cues but its functional role is ambiguous. Consider the chain of use.

**Accept if:** The Tail's primary function is to contain, transport, or deliver another entity that is the more direct object of the `uses` relation.

**Concrete Example:**
- For `[Negative]`: Principle: "A procedure uses its primary active tool, not the tool's packaging or delivery mechanism." — Hard Negative type: A `drug delivery device` is a system for transporting or administering a `clinical drug`. The procedure `uses` the active drug, making the delivery device a secondary, ancillary component in the causal chain. — Correct answer contrast: A `medical device` like an MRI scanner or a `pharmacologic substance` like a contrast agent are primary tools/reagents directly used by the procedure.

**Rationale:** This pattern refines the `uses` relation by considering functional dependency. It helps prune candidates that are one step removed from the primary action, such as `drug delivery device`. While a procedure might involve a delivery device, the most salient `uses` relationship is with the active substance being delivered or the primary device performing the diagnosis.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively rule out subjects of measurement.        |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to rule out candidates that are inherently harmful or toxic.         |
| 3    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply to rule out ancillary/supporting objects like containers.            |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to find strong positive evidence that the candidate is a tool/reagent. |
| 5    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use as a final confirmation that the candidate is a "usable" entity.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-confidence negative signal based on a clear semantic distinction encoded in the graph structure. It is the most precise and reliable filter.
- **Pattern 2.2** is ranked second. It is another high-confidence negative pattern based on a strong, common-sense exclusion principle (procedures don't use poisons).
- **Pattern 4.1** is ranked third. This negative pattern requires more domain reasoning but is crucial for eliminating near-misses like `drug delivery device` that pass simpler checks. Its ability to handle these subtle distinctions makes it highly valuable.
- **Pattern 2.1** is the highest-ranked positive pattern. It effectively captures the core idea of what a procedure `uses` (tools, drugs, devices) and has high confidence.
- **Pattern 3.2** is ranked last. While it is a useful positive signal, it is less precise than Pattern 2.1 and has known false positives among the hard negatives. It serves as a good final check or a weak signal when others are absent.