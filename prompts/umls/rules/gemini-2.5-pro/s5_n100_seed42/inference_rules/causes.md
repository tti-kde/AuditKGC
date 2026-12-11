# Relation Analysis: `causes`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a substance, organism, or material, can bring about or induce the Tail entity, which is a pathological condition, disease, or abnormality.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Tail Entity Name

**Signal:** [Positive] — The name of the Tail entity directly describes a negative health outcome, which is the expected result of a `causes` relation.

**Confidence:** [High] — The names of diseases, abnormalities, and dysfunctions are highly standardized and reliably indicate a pathological state.

**Verification Type:** [Semantic] — This requires recognizing terms related to pathology, which is an interpretive act beyond simple string matching.

**Verification Query:** Does the Tail's name contain keywords indicating a pathological state, such as "disease", "syndrome", "abnormality", "dysfunction", "poisoning", "injury", or "process" (in a medical context)?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name includes a term that denotes a disease, disorder, or other pathological condition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The name itself, "[disease or syndrome]", explicitly denotes a pathological state. — Hard Negative contrast: The name `laboratory procedure` refers to an action or method, not a pathological state.

**Rationale:** The `causes` relation in this biomedical context almost always links a causal agent to a negative health outcome. The names of these outcomes are highly informative and consistently contain keywords that identify them as pathological conditions.

### Pattern 2.2: Procedural or Functional Tail Entity Name

**Signal:** [Negative] — The name indicates the Tail is a procedure, test, or normal function, which is something that acts upon or observes the world, rather than being a state caused by an agent.

**Confidence:** [High] — Entities named "procedure," "function," or "test" are fundamentally different from pathological states and are extremely unlikely to be the *result* of a causal agent in this context.

**Verification Type:** [Semantic] — Identifying a name as "procedural" requires understanding the meaning of words like "procedure" or "function".

**Verification Query:** Does the Tail's name contain keywords indicating it is a procedure, test, or normal function, such as "procedure", "function", "test", or "effect of"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name includes a term that denotes a procedure, test, or normal physiological function.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The name "[laboratory procedure]" clearly identifies it as a procedure, not a condition. — Correct answer contrast: The name `injury or poisoning` describes a state of harm, not a procedure performed.

**Rationale:** Procedures and normal functions are not pathological outcomes. An agent might *be used in* a procedure or *affect* a function, but it does not *cause* the procedure or function itself to exist as a resulting state. This pattern provides a strong signal to disqualify such candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `affects` Relation

**Signal:** [Positive] — The existence of an `(Head, affects, Tail)` edge is a strong indicator of a causal link, as "affecting" is a direct precursor or a concurrent process to "causing" a condition.

**Confidence:** [High] — This is a direct, observable relationship in the graph that is semantically very close to `causes`. Its presence is strong evidence.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge type between two nodes.

**Verification Query:** Does an `affects` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains an entry `affects -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome` for query `lipid`): `lipid` has the neighbor `affects -> disease or syndrome`. — Hard Negative contrast: For the query `(lipid, causes, ?)`, the hard negative `acquired abnormality` is not listed as a neighbor of `lipid` via the `affects` relation.

**Rationale:** In this domain, if a substance or agent `affects` a pathological process, it is often directly involved in causing or exacerbating it. This pattern captures a direct and highly relevant structural clue.

### Pattern 3.2: Disqualifying Procedural Inverse Relation

**Signal:** [Negative] — If the Tail candidate is a procedure that measures, analyzes, or assesses the Head, it is functionally upstream of the Head, not a downstream effect.

**Confidence:** [High] — This indicates a clear reversal of the expected causal flow. A procedure is used to study a substance; the substance does not cause the procedure.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicitly defined inverse edges.

**Verification Query:** Does an edge of type `analyzes`, `measures`, or `assesses_effect_of` exist from the Tail candidate to the Head?

**Where to Check:** The Head entity's neighbor list for inverse relations like `analyzes_inv`, `measures_inv`, or `assesses_effect_of_inv`.

**Accept if:** The Head's neighbor list contains an entry like `analyzes_inv -> Tail`, `measures_inv -> Tail`, or `assesses_effect_of_inv -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure` for query `eicosanoid`): The `eicosanoid` entity has the neighbor `analyzes_inv -> laboratory procedure`, which means the edge `(laboratory procedure, analyzes, eicosanoid)` exists. — Correct answer contrast: For the same query, the correct answer `pathologic function` does not have an `analyzes`, `measures`, or `assesses_effect_of` relationship with `eicosanoid`.

**Rationale:** This pattern identifies candidates that are tools or methods for studying the head entity. Such a relationship is mutually exclusive with the head entity causing the candidate, making this a powerful and precise negative filter.

### Pattern 3.3: Shared Intermediary via `interacts_with` and `causes_inv`

**Signal:** [Positive] — This pattern suggests a plausible biological mechanism: the Head `interacts_with` an intermediate biological entity (like an enzyme) which is known to be a cause of the Tail condition.

**Confidence:** [Medium] — This represents a 2-hop path that is a common motif for biological causation. It is a good signal but less direct than a 1-hop `affects` edge, so confidence is medium.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure in the graph.

**Verification Query:** Does the Head have an `interacts_with` edge to an entity `M` that the Tail candidate has a `causes_inv` edge to?

**Where to Check:** The neighbor lists of both the Head and the Tail candidate.

**Accept if:** There exists a common neighbor `M` such that `(Head, interacts_with, M)` and `(Tail, causes_inv, M)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality` for query `lipid`): `lipid` has the neighbor `interacts_with -> enzyme`. `anatomical abnormality` has the neighbor `causes_inv -> enzyme`. The shared intermediary is `enzyme`. — Hard Negative contrast: The hard negative `environmental effect of humans` has no `causes_inv` neighbors, so this pattern cannot fire.

**Rationale:** This pattern uncovers indirect causal chains that are common in biology. While not as certain as a direct `affects` link, it provides strong evidence by outlining a potential mechanism of action, effectively discriminating against candidates for which no such mechanism is encoded in the graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-to-Pathology Type Matching

**Signal:** [Positive] — This pattern leverages the fundamental understanding that the `causes` relation in a medical context connects an active agent to a passive, pathological outcome.

**Confidence:** [Medium] — This is a strong conceptual model for the relation, but it relies on correctly classifying entities, which can be ambiguous. It serves as a powerful heuristic when more specific signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head entity an agent (e.g., substance, organism, material) and is the Tail entity a pathological condition (e.g., disease, disorder, abnormality)?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of general biomedical ontology.

**Accept if:** The Head can be classified as a causal agent and the Tail can be classified as a pathological condition or outcome.

**Concrete Example:**
- For `[Positive]`: Principle: "External agents or internal substances can induce pathological states." — Correct answer type: For `(virus, causes, disease or syndrome)`, a `virus` is a biological agent and a `disease or syndrome` is a pathological state. This fits the principle. — Hard Negative contrast: For `(virus, causes, organism function)`, an `organism function` is a normal physiological process, not a pathological state. This violates the expected type for the Tail.

**Rationale:** This pattern captures the core ontological constraint of the `causes` relation in this domain. It is essential for cases where specific textual or structural clues are missing. It helps distinguish plausible candidates (pathologies) from implausible ones (normal functions, procedures, objects) based on their fundamental types.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively rule out procedural candidates.         |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence candidates with direct `affects` links.      |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to filter out candidates whose names indicate they are not states.   |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use to find evidence of indirect causal pathways via shared intermediaries. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Use to identify all candidates that are semantically plausible outcomes.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general check or when other signals are absent/ambiguous.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **1. Pattern 3.2 (Negative - Procedural Inverse Relation):** Ranked first due to its extremely high precision. It identifies a mutually exclusive relationship (`measures`/`analyzes`) and acts as a near-perfect filter to remove a common type of hard negative.
- **2. Pattern 3.1 (Positive - `affects` edge):** Ranked second. It is a deterministic, high-confidence positive signal. The semantic overlap between `affects` and `causes` is very strong in this domain.
- **3. Pattern 2.2 (Negative - Procedural/Functional Name):** Ranked third. This is the semantic counterpart to Pattern 3.2. It is highly effective at filtering out non-state entities, though slightly less precise than the deterministic structural pattern.
- **4. Pattern 3.3 (Positive - Shared Intermediary):** Ranked fourth. This pattern is powerful for discovering plausible causal chains but is ranked below direct `affects` edges because a 2-hop path is inherently less certain than a 1-hop path.
- **5. Pattern 2.1 (Positive - Pathological Name):** Ranked fifth. This pattern has high recall for identifying plausible candidates but lower precision than the patterns above. Many entities can be pathological, so this is more of a necessary condition than a sufficient one.
- **6. Pattern 4.1 (Positive - Agent-to-Pathology Type):** Ranked last. This is the most general principle. It's the foundation for reasoning about the relation but is less specific than the KG-observable signals. It's best used as a fallback or a final sanity check.