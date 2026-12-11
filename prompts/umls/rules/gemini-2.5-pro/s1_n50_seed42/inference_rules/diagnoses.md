# Relation Analysis: `diagnoses`

## 1. Basic Properties

**Core Meaning:** The Head is a procedure, tool, or method used to identify or confirm the presence of the Tail, which is a disease, abnormality, or other pathological condition.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Medical Condition

**Signal:** [Positive] — The `diagnoses` relation connects a procedure to a condition being diagnosed, so the Tail should be a medical condition.

**Confidence:** [Medium] — This is a strong semantic constraint, but keywords can be ambiguous and don't cover all cases. It's a good general indicator.

**Verification Type:** [Semantic] — This requires interpreting the entity name and definition to see if it represents a pathological state.

**Verification Query:** Does the Tail's name or definition describe it as a disease, syndrome, abnormality, injury, or pathological process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name or definition contains keywords like "disease", "syndrome", "abnormality", "disorder", "injury", "poisoning", "neoplasm", or "pathologic".

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): "Restless legs syndrome (RLS) is generally a long term disorder..." — Hard Negative contrast: The definition for `genetic function` ("A fitness function is a particular type of objective function...") does not describe a medical condition.

**Rationale:** The target of a diagnosis is inherently a medical condition, abnormality, or injury. Entity names and definitions that reflect this are strong positive evidence.

### Pattern 2.2: Tail is Not an Action or Group

**Signal:** [Negative] — The Tail of `diagnoses` must be a condition, so entities representing actions, procedures, or groups of people are incorrect.

**Confidence:** [High] — This is a strong, deterministic exclusion rule based on entity type, which can be reliably inferred from keywords in the name.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, disqualifying keywords in the entity name.

**Verification Query:** Does the Tail's name contain keywords such as "procedure", "therapy", "group", or "activity"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains "procedure", "therapy", "group", or "activity".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): "The name contains the word 'procedure'." — Correct answer contrast: The name `disease or syndrome` does not contain any of the disqualifying keywords.

**Rationale:** One does not diagnose a procedure, a therapy, or a group of people. The presence of these keywords indicates a fundamental type mismatch for the Tail of the `diagnoses` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Condition, Not an Action

**Signal:** [Negative] — The Tail of `diagnoses` is a passive condition. An entity that actively `treats` or `performs` something is an agent or action, not a diagnosable condition.

**Confidence:** [High] — The `treats` and `performs` relations are strong indicators of an entity's role in the graph, and this role is incompatible with being a diagnosable condition.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific outgoing edges from the Tail candidate.

**Verification Query:** Does the Tail have an outgoing `treats` or `performs` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail has at least one outgoing edge with the relation type `treats` or `performs`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): `- treats -> \`acquired abnormality\`` — Correct answer contrast: The entity `disease or syndrome` has no outgoing `treats` or `performs` edges in its neighbor list.

**Rationale:** This pattern reliably identifies and excludes candidates that are treatments or actors, which are semantically incorrect tails for the `diagnoses` relation.

### Pattern 3.2: Diagnosable by General Procedure

**Signal:** [Positive] — The Head `laboratory procedure` is a `method_of` a `diagnostic procedure`. Therefore, a good candidate Tail is likely something that is known to be diagnosed by a `diagnostic procedure`.

**Confidence:** [High] — This pattern leverages a specific and relevant structural path (`(Head) -> method_of -> (Hypernym) -> diagnoses -> (Tail)`), making it a precise positive signal.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an incoming `diagnoses_inv` edge from the entity `diagnostic procedure`?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains the entry `diagnoses_inv -> diagnostic procedure`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`injury or poisoning`): `- diagnoses_inv -> \`diagnostic procedure\`` — Hard Negative contrast: The entity `cell or molecular dysfunction` has `diagnoses_inv` edges, but none from `diagnostic procedure`.

**Rationale:** This two-hop path provides strong evidence. It confirms that the candidate is not just diagnosable in general, but is diagnosable by a class of procedures that includes the Head entity.

### Pattern 3.3: Tail is Generally Diagnosable

**Signal:** [Positive] — A candidate is more plausible if it is known to be the target of a diagnosis, even if the source is not a procedure.

**Confidence:** [Low] — This is a broad, low-precision signal. While it helps filter out completely irrelevant entities, it doesn't distinguish well between correct answers and plausible hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the existence of any edge of a specific type.

**Verification Query:** Does the Tail have any incoming `diagnoses_inv` edge?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains at least one `diagnoses_inv` edge from any source.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): `- diagnoses_inv -> \`sign or symptom\`` — Hard Negative contrast: The entity `genetic function` has no `diagnoses_inv` edges in its neighbor list.

**Rationale:** This pattern acts as a basic sanity check. If an entity is never diagnosed by anything in the graph, it's unlikely to be the correct answer for a `diagnoses` query. It is useful for pruning but not for fine-grained selection.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Level of Abstraction

**Signal:** [Positive] — A `laboratory procedure` contributes to the diagnosis of a high-level clinical condition, which is distinct from the lower-level biological findings it measures.

**Confidence:** [Medium] — This principle is central to medical reasoning but can be subtle and requires domain knowledge to apply correctly. It is crucial for distinguishing between closely related concepts.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Tail entity a high-level clinical condition (like a disease, syndrome, or abnormality) rather than a lower-level biological mechanism or finding (like a dysfunction)?

**Where to Apply:** The semantic type of the Tail entity.

**Accept if:** The Tail represents a formal clinical diagnosis rather than an underlying mechanism or finding.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic labels are applied to holistic, recognized conditions, which are themselves composed of or characterized by underlying dysfunctions." — Correct answer type: `neoplastic process` is a high-level pathological process that constitutes a formal diagnosis. — Hard Negative contrast: `cell or molecular dysfunction` represents a lower-level finding that is measured to *inform* a diagnosis, but is not typically the final diagnostic label itself.

**Rationale:** This pattern captures the implicit hierarchy in medical terminology. A lab procedure `measures` a dysfunction, and that measurement is used to `diagnose` a disease. The `diagnoses` relation in this KG shortcuts this to `(procedure, diagnoses, disease)`. This pattern correctly identifies that entities like `...dysfunction` are at the wrong level of this hierarchy to be the Tail.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to exclude candidates that are actions or treatments.    |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to exclude candidates based on disqualifying name keywords. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates with a strong, specific structural link to the Head. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to resolve ambiguity between high-level conditions and low-level findings. |
| 5    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general semantic check for whether the candidate is a condition.   |
| 6    | 3.3        | [Positive] | [Low]      | [Deterministic]   | Use as a final, low-confidence check to confirm the candidate is diagnosable. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.1, 2.2):** These are high-confidence, deterministic negative patterns. They are ranked first because they are extremely precise and can quickly eliminate entire classes of incorrect candidates (e.g., procedures, actors) with minimal chance of error.
- **Rank 3 (3.2):** This is the most precise positive pattern, leveraging a specific and highly relevant 2-hop path in the graph. Its structural specificity makes it more reliable than general semantic patterns.
- **Rank 4 (4.1):** This general knowledge pattern is ranked next because it addresses the most difficult distinction in the sample data (condition vs. dysfunction) that the more deterministic patterns cannot resolve. It is essential for high-quality predictions but is ranked below deterministic signals due to its semantic nature.
- **Rank 5 (2.1):** This textual pattern is a good general heuristic but is less precise than the structural path in 3.2 and the specific domain reasoning in 4.1. It provides broad semantic evidence.
- **Rank 6 (3.3):** This is the broadest and least discriminating positive pattern. It serves as a weak sanity check and is ranked last because it has low precision and is likely to fire on both correct answers and hard negatives.