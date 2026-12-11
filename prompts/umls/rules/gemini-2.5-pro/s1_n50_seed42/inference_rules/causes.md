# Relation Analysis: `causes`

## 1. Basic Properties

**Core Meaning:** The Head entity (a substance, process, or phenomenon) is a direct cause of the Tail entity (a resulting condition, disease, or dysfunction).

---

## 2. Textual Patterns

### Pattern 2.1: Exclusion of Non-Biological Outcomes by Name

**Signal:** [Negative] — This pattern identifies candidates that belong to semantic types (procedures, large-scale phenomena) that are not plausible direct effects of a chemical substance.

**Confidence:** [High] — The naming conventions for these entity types are consistent and their exclusion is based on a fundamental semantic mismatch with the `causes` relation in a biomedical context.

**Verification Type:** [Deterministic] — This pattern relies on a simple, direct keyword match in the entity name.

**Verification Query:** Does the Tail's name contain the substring "procedure", "human caused", or "effect of humans"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified substrings.

**Concrete Example:**
- Hard Negative (`laboratory procedure`): The name contains "procedure".
- Hard Negative (`human caused phenomenon or process`): The name contains "human caused".
- Hard Negative (`environmental effect of humans`): The name contains "effect of humans".
- Correct answer contrast: The names of correct answers like `disease or syndrome` or `anatomical abnormality` do not contain these exclusionary keywords.

**Rationale:** In this biomedical context, the `causes` relation links a substance to a biological or pathological outcome. Analytical procedures, and large-scale phenomena attributed to human activity, are not this type of outcome. This pattern effectively filters out candidates from incompatible domains.

---

## 3. Structural Patterns

### Pattern 3.1: Mutually Exclusive Analytical Relationship

**Signal:** [Negative] — The existence of an analytical or measurement relationship precludes a causal one in this direction.

**Confidence:** [High] — This indicates a specific functional role for the Tail (as a tool for analysis) that is mutually exclusive with it being an effect of the Head.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head entity have a `measures_inv` or `analyzes_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** An edge of type `measures_inv` or `analyzes_inv` exists from the Head to the Tail.

**Concrete Example:**
- Hard Negative (`laboratory procedure`): The Head `element ion or isotope` has the edge `- measures_inv -> \`laboratory procedure\``.
- Correct answer contrast: Correct answers like `disease or syndrome` are pathological states, not procedures that measure substances. No such edge exists for any correct answer.

**Rationale:** If a procedure (Tail) is used to measure or analyze a substance (Head), then the substance cannot `cause` the procedure. The `measures` relationship implies a diagnostic or research context, which is functionally different from a causal, etiological one.

### Pattern 3.2: Tail Type Compatibility

**Signal:** [Positive] — This pattern verifies that the candidate Tail belongs to a class of entities that are known to be effects of causes.

**Confidence:** [High] — If an entity type is never an effect in the knowledge graph, it's highly unlikely to be a correct answer. This is a strong indicator of semantic compatibility.

**Verification Type:** [Semantic] — It checks for the presence of `causes_inv` edges from a general class of entities (substances), not a specific one.

**Verification Query:** Does the Tail have one or more `causes_inv` edges pointing to entities that are types of substances or chemicals (e.g., `substance`, `chemical`, `pharmacologic substance`)?

**Where to Check:** The Tail entity's neighbor list for `causes_inv` edges.

**Accept if:** The Tail's neighbors include `causes_inv` edges to substance-like entities.

**Concrete Example:**
- Correct answer (`disease or syndrome`): `- causes_inv -> \`pharmacologic substance\``
- Hard Negative contrast: The entity `environmental effect of humans` has no `causes_inv` neighbors at all in the provided dictionary, indicating it is not modeled as an "effect" in this manner.

**Rationale:** This pattern leverages the graph's existing causal structure. A plausible candidate for an effect should be of a type that is already represented as an effect elsewhere in the graph. This effectively filters out entities that are not modeled as causable outcomes, such as `environmental effect of humans` or `laboratory procedure`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Clinical Outcome vs. Biological Process

**Signal:** [Positive] — This pattern favors high-level, clinically significant outcomes over intermediate biological mechanisms.

**Confidence:** [Medium] — This relies on a semantic distinction that requires domain knowledge and reflects a common but not universal modeling choice in biomedical knowledge graphs.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and general biomedical knowledge, does the Tail represent a diagnosable clinical condition or a high-level abnormality, as opposed to an underlying biological process or cellular-level mechanism?

**Where to Apply:** The entity name and definition, interpreted with general biomedical domain knowledge.

**Accept if:** The Tail represents a high-level, diagnosable condition (e.g., a disease, syndrome, or abnormality) rather than a lower-level process.

**Concrete Example:**
- Principle: "Causal links in biomedical KGs often connect a trigger to a final, clinically-relevant diagnosis."
- Correct answer type: Entities like `disease or syndrome`, `congenital abnormality`, and `injury or poisoning` represent macroscopic, diagnosable health states that are considered clinical endpoints.
- Hard Negative contrast: Entities like `neoplastic process` and `cell or molecular dysfunction` describe the underlying biological mechanisms that *lead* to a disease. For example, a substance may induce `cell or molecular dysfunction`, which is a `pathologic function` that manifests as a `disease or syndrome`. This pattern prefers the final manifestation over the intermediate mechanism.

**Rationale:** This pattern addresses the ambiguity between closely related concepts. In many biomedical ontologies, a distinction is made between a low-level biological process (e.g., `neoplastic process`) and the high-level clinical condition it produces (e.g., cancer, a `disease or syndrome`). This pattern captures the heuristic that `causes` relations often link to the higher-level, more clinically significant entity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are analytical tools for the Head.           |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates from incompatible semantic types by name.         |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | To confirm the candidate is a semantically valid "effect" type.            |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To distinguish between high-level outcomes and intermediate mechanisms.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, structural rule that identifies a mutually exclusive functional relationship. Its firing is a definitive disqualification.
- **Pattern 2.1 is ranked second** as another high-precision, deterministic exclusion rule. It is slightly less fundamental than 3.1 as it relies on naming conventions rather than graph-defined functional roles, but it is extremely effective at removing broad categories of incorrect answers.
- **Pattern 3.2 is ranked third.** It is a powerful positive filter that ensures the candidate is of the correct semantic type ("causable thing"). It is ranked below the negative filters because its main strength is in broad category validation, not fine-grained distinction between similar candidates.
- **Pattern 4.1 is ranked last** because it is the most subjective and requires domain knowledge. It is essential for resolving ambiguity between the most difficult candidates (e.g., `neoplastic process` vs. `disease or syndrome`) but is less precise and more interpretive than the other patterns. It should be used as a final tie-breaker when structural and textual signals are insufficient.