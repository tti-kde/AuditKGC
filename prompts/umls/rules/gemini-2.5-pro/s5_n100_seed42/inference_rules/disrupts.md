# Relation Analysis: `disrupts`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a substance or agent, interferes with or alters the normal operation of the Tail entity, which is a biological process, function, or anatomical structure.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Tail Name

**Signal:** [Negative] — The `disrupts` relation targets normal functions/structures; the result of the disruption is a pathology, but the pathology itself is not the target of disruption.

**Confidence:** [High] — The presence of terms for disease, dysfunction, or abnormality in the tail entity's name is a very strong indicator that it is an outcome, not a target of disruption.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords, which is a binary check.

**Verification Query:** Does the Tail entity's name contain any of the following keywords: "disease", "syndrome", "abnormality", "dysfunction", "pathologic", or "neoplastic"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`mental or behavioral dysfunction`): "mental or behavioral **dysfunction**" — Correct answer contrast: The name `cell function` does not contain any of the negative keywords.

**Rationale:** This pattern reliably identifies entities that are outcomes of pathological processes rather than the normal biological functions or structures that are the targets of the `disrupts` relation. A substance *causes* a disease by disrupting a function; it does not typically disrupt the disease itself.

### Pattern 2.2: Biological Process or Structure Name

**Signal:** [Positive] — The `disrupts` relation's target (Tail) is consistently a biological process or an anatomical structure.

**Confidence:** [Medium] — While a strong indicator, some terms can be ambiguous, and this pattern works best when combined with the negative filter (Pattern 2.1) to exclude pathological variants.

**Verification Type:** [Semantic] — This pattern requires interpreting the entity name as representing a process or structure, which is a semantic task.

**Verification Query:** Does the Tail entity's name contain keywords indicative of a biological function or anatomical structure, such as "function", "process", "cell", "tissue", "organ", "gene", "genome", or "structure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one or more of the specified keywords and does not contain negative keywords from Pattern 2.1.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): "cell **function**" — Hard Negative contrast: The name `disease or syndrome` lacks these positive keywords and contains negative keywords.

**Rationale:** The names of valid tail entities for `disrupts` consistently refer to components of a biological system (structures) or their operations (functions/processes). This pattern captures the valid semantic type for the tail entity based on common naming conventions in the domain.

---

## 3. Structural Patterns

### Pattern 3.1: Pathological Tail Type

**Signal:** [Negative] — This pattern structurally identifies the Tail candidate as a pathology, making it an outcome of disruption rather than the target.

**Confidence:** [High] — The `isa` relation is a formal ontological classification. If an entity is explicitly typed as a pathology, it is extremely unlikely to be the target of a `disrupts` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific `isa` edges in the graph.

**Verification Query:** Does the Tail candidate have an `isa` edge pointing to `pathologic function`, `disease or syndrome`, or `anatomical abnormality`?

**Where to Check:** The Tail candidate's `isa` outgoing edges.

**Accept if:** The Tail candidate has one or more of the specified `isa` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): `- isa -> \`pathologic function\`` — Correct answer contrast: The entity `cell` has `- isa -> \`anatomical structure\``, which is not a pathological type.

**Rationale:** This pattern formalizes the core distinction between a normal process and a pathological outcome using the graph's own typology. It is more robust than text-based patterns as it relies on explicit semantic classification within the knowledge graph.

### Pattern 3.2: Known Disruptable Entity

**Signal:** [Positive] — The presence of an incoming `disrupts_inv` edge indicates that the knowledge graph already contains information that this type of entity can be disrupted.

**Confidence:** [High] — This is direct evidence from the graph that the candidate entity is of the correct type to be a tail for the `disrupts` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type connected to the candidate.

**Verification Query:** Does the Tail candidate have any incoming edges of the type `disrupts_inv`?

**Where to Check:** The Tail candidate's incoming edges (listed as `disrupts_inv` in its neighbor list).

**Accept if:** The Tail candidate's neighbor list contains at least one `disrupts_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): `- disrupts_inv -> \`antibiotic\`` — Hard Negative contrast: The entity `disease or syndrome` has no `disrupts_inv` edges in its neighbor list.

**Rationale:** This pattern leverages the existing structure of the graph. If an entity is already known to be disrupted by other agents, it is highly probable that it can be disrupted by the head entity in the query, assuming type constraints are met. This indicates the candidate is of a "disruptable" class.

---

## 4. General Knowledge Patterns

### Pattern 4.1: System vs. State Principle

**Signal:** [Positive] — This pattern applies the domain principle that disruptive agents act on dynamic systems, not on the static states that result from their disruption.

**Confidence:** [Medium] — This requires domain knowledge to apply correctly but is a powerful general principle for resolving ambiguity when structural or textual signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biomedical perspective, does the Tail entity represent a dynamic biological system/process or a static pathological state/outcome?

**Where to Apply:** The semantic meaning of the Tail entity, as understood by a domain expert.

**Accept if:** The Tail entity is determined to be a biological system, a component of a system, or a dynamic process, rather than a named disease, disorder, or abnormality.

**Concrete Example:**
- For `[Positive]`: Principle: "Disruptive agents target functional systems, not static pathological outcomes." — Correct answer type: `genetic function` is a dynamic biological process that can be interfered with. — Hard Negative contrast: `congenital abnormality` is a static condition or outcome; one would say an agent *causes* it (by disrupting development), not that it *disrupts* the abnormality itself.

**Rationale:** This pattern provides a robust fallback when graph data is incomplete. An expert can classify an entity as a process or a state even if it lacks specific `isa` links or keyword-rich names. It captures the fundamental semantics of the `disrupts` relation: an action upon a functioning system.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively exclude pathological entities.            |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find strong positive candidates already known to be "disruptable". |
| 3    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply as a textual fallback for 3.1 if `isa` links are missing.            |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Apply to identify likely candidates based on naming conventions.           |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when other signals are absent or ambiguous.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is the most precise and reliable negative filter. Structural typing (`isa`) is more authoritative than name-based inference. Excluding invalid candidates early is highly efficient.
- **Rank 2 (Pattern 3.2):** This is the most precise positive pattern, providing direct structural evidence that a candidate is of the correct "disruptable" type. It is ranked below the primary negative filter as a matter of strategy (prune first, then confirm).
- **Rank 3 (Pattern 2.1):** This is the textual equivalent of the top-ranked structural pattern. It is highly effective but ranked lower because it relies on string matching, which is slightly less robust than formal `isa` links.
- **Rank 4 (Pattern 2.2):** This is a broader positive pattern that identifies the correct class of entities by name. It has good coverage but is less precise than direct structural evidence (3.2), so it is ranked lower.
- **Rank 5 (Pattern 4.1):** This general knowledge pattern is ranked last as it is the least automated and serves as a final check or tie-breaker when more direct, observable evidence from the graph is inconclusive.