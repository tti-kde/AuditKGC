# Relation Analysis: `diagnoses`

## 1. Basic Properties

**Core Meaning:** The Head entity (a procedure, substance, sign, or professional) is used as a means to identify or classify the Tail entity (a disease, abnormality, or pathological condition).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological Condition

**Signal:** [Positive] — This pattern confirms the Tail entity is of the correct semantic type to be diagnosed.

**Confidence:** [High] — The `diagnoses` relation fundamentally requires the Tail to be a disease, disorder, or other pathological state.

**Verification Type:** [Semantic] — This pattern relies on interpreting the definition to identify keywords related to pathology.

**Verification Query:** Does the Tail's description contain keywords indicating it is a disease, disorder, abnormality, or pathological condition (e.g., "disease", "syndrome", "disorder", "defect", "abnormality", "neoplasm", "pathological", "injury", "growth")?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains one or more of the listed keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): "Restless legs syndrome (RLS) is generally a long term **disorder** that causes a strong urge to move one's legs." — Hard Negative contrast: The description for the hard negative `antibiotic` (from Sample 6) identifies it as an "antimicrobial substance", not a condition to be diagnosed.

**Rationale:** This pattern establishes the basic semantic requirement for an entity to be the object of a diagnosis. Entities that are not described as some form of ailment or pathological condition are not plausible candidates.

### Pattern 2.2: Tail is Not a Procedure, Substance, or Group

**Signal:** [Negative] — This pattern identifies and excludes candidates that are ontologically the wrong type, as they represent the means of an action rather than a state to be diagnosed.

**Confidence:** [High] — Procedures, substances, and groups are typically agents or tools in a medical context, not the conditions they are used to diagnose.

**Verification Type:** [Semantic] — This pattern requires interpreting the Tail's description to determine its fundamental type.

**Verification Query:** Does the Tail's description identify it as a procedure, therapy, substance, technology, or professional group?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords like "procedure", "therapy", "substance", "technology", "apparatus", "group", "occupation", or "antibiotic".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): "Apheresis (ἀφαίρεσις (aphairesis, "a taking away")) is a medical **technology** in which the blood of a person is passed through an **apparatus**..." — Correct answer contrast: The description for the correct answer `neoplastic process` identifies it as a "type of abnormal and excessive **growth**", which is a condition, not a procedure or tool.

**Rationale:** This pattern provides a strong negative filter by leveraging the fundamental distinction between actions/tools and states/conditions. If a candidate is described as a tool or action, it cannot be the target of a `diagnoses` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Structurally Diagnosable

**Signal:** [Positive] — The presence of this edge indicates that the graph already contains evidence of the candidate being a diagnosable entity.

**Confidence:** [High] — The `diagnoses_inv` edge is a direct and explicit structural marker that an entity is the target of a diagnosis, making it a highly reliable signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does the Tail have at least one outgoing `diagnoses_inv` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- diagnoses_inv -> ...` exists for the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): `- diagnoses_inv -> \`\_\_diagnostic procedure\`` — Hard Negative contrast: The hard negative `molecular function` (from Sample 2) has no `diagnoses_inv` edges in its neighbor list, indicating it is not typically a target for diagnosis in this graph.

**Rationale:** This pattern leverages existing graph structure. If an entity is already known to be diagnosed by something, it confirms its role as a "diagnosable condition," making it a much more plausible candidate for being diagnosed by the current Head.

### Pattern 3.2: Tail is Not a Treatment or Preventive Agent

**Signal:** [Negative] — This pattern disqualifies candidates that are structurally defined as interventions, which are ontologically distinct from the conditions they are used on.

**Confidence:** [High] — An entity that acts to `treat` or `prevent` a condition is an intervention, not a condition itself. This provides a clear, structural basis for exclusion.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific outgoing edges, which is a non-ambiguous structural feature.

**Verification Query:** Does the Tail have an outgoing `treats` or `prevents` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- treats -> ...` or `- prevents -> ...` exists for the Tail entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`antibiotic`): `- treats -> \`\_\_disease or syndrome\`` — Correct answer contrast: The correct answer `anatomical abnormality` has no outgoing `treats` or `prevents` edges; it is a condition that is treated, not an agent that treats.

**Rationale:** This pattern uses graph structure to identify the functional role of a candidate. Entities with outgoing `treats` or `prevents` edges are agents of intervention. The target of a diagnosis is a passive condition, not an active agent. This provides a highly precise negative filter.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Mismatch

**Signal:** [Negative] — This pattern leverages the core domain understanding of "diagnosis" to exclude candidates that are fundamentally the wrong type of concept.

**Confidence:** [High] — The distinction between a diagnostic means and a pathological condition is a fundamental principle in medicine and is unlikely to be violated.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and ontological knowledge, is the Tail entity a type of procedure, treatment, or tool, rather than a diagnosable condition, disease, or abnormality?

**Where to Apply:** The name and definition of the Tail entity, interpreted through the lens of general medical domain knowledge.

**Accept if:** The Tail entity represents an action, intervention, or tool (e.g., a surgery, a drug class, a laboratory test), not a state of an organism (e.g., a disease, a syndrome, an injury).

**Concrete Example:**
- For `[Negative]`: Principle: "The `diagnoses` relation connects a diagnostic means to a pathological end; the two concepts must belong to these distinct ontological classes." — Hard Negative type: An entity like `therapeutic or preventive procedure` represents an action or intervention performed on a patient. One does not diagnose a procedure; one performs it. — Correct answer contrast: An entity like `injury or poisoning` represents a pathological state of an organism, which is the quintessential target of a diagnostic process.

**Rationale:** This pattern serves as a robust fallback when textual descriptions or structural edges are sparse or missing. It enforces the fundamental logic of the `diagnoses` relation: one diagnoses a *condition*, not the *tool* or *procedure* used for diagnosis or treatment.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are structurally treatments. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to disqualify candidates described as procedures, substances, or tools. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate is a structurally "diagnosable" entity.     |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to confirm the candidate is semantically a pathological condition.     |
| 5    | 4.1        | [Negative] | [High]     | [Semantic]        | Fallback to exclude candidates of the wrong ontological type.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** This is the most precise pattern. A structural edge like `treats` is an unambiguous, hard-coded indicator of a candidate's functional role as an intervention, making it an excellent disqualifier.
- **Rank 2 (Pattern 2.2):** This is the textual equivalent of the top pattern. It is also a high-precision negative filter but relies on parsing natural language, which is slightly less certain than a discrete graph edge, hence ranked second.
- **Rank 3 (Pattern 3.1):** This is the strongest positive pattern. The presence of a `diagnoses_inv` edge is direct structural evidence that the candidate is of the correct type, making it a powerful signal for inclusion.
- **Rank 4 (Pattern 2.1):** This positive textual pattern confirms the candidate's semantic type. It is highly effective but ranked below its structural counterpart (3.1) as it relies on keyword matching, which can be less precise than a specific relation edge.
- **Rank 5 (Pattern 4.1):** This general knowledge pattern encapsulates the same logic as the negative filters but applies it as a domain principle. It is ranked last as it should be used when the more direct, data-driven signals from patterns 2.2 and 3.2 are unavailable.