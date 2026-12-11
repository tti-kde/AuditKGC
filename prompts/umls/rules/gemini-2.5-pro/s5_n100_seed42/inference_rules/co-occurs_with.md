# Relation Analysis: `co-occurs_with`

## 1. Basic Properties

**Core Meaning:** The Head entity, a biological process, condition, or finding, is often observed at the same time as the Tail entity, another biological process, condition, or finding, without necessarily implying a direct causal relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Entity is not a Phenomenon/Process

**Signal:** [Negative] — This pattern identifies entity types that are fundamentally incompatible with the concept of a co-occurring biological phenomenon.

**Confidence:** [High] — The distinction between a process/condition and a physical object/substance is a core ontological division. Mismatches are almost always incorrect.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and type, as it's not a simple string match.

**Verification Query:** Does the Tail entity's name or definition identify it as a physical object, substance, spatial concept, or device?

**Where to Look:** The Tail entity's name and its `isa` relationships in the dictionary.

**Accept if:** The Tail entity is identified as a physical object (e.g., `drug delivery device`), a substance (e.g., `food`, `body substance`), or a location/space (e.g., `body space or junction`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`drug delivery device`): The name "device" indicates a manufactured object, not a biological phenomenon that co-occurs with a disease. The dictionary confirms `isa -> medical device`.
- Correct answer contrast: Correct answers like `experimental model of disease` or `pathologic function` are processes, conditions, or concepts, not physical objects or substances.

**Rationale:** The `co-occurs_with` relation in this biomedical context connects phenomena, processes, functions, and conditions. Physical objects, substances, and locations are of a different semantic type and do not "co-occur" in the same sense.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Pathological Link

**Signal:** [Positive] — The existence of a more specific pathological relationship is strong evidence for the general relationship of co-occurrence.

**Confidence:** [High] — If one condition complicates, results from, or is a manifestation of another, they must co-occur. This pattern formalizes that logic.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types in the graph.

**Verification Query:** Does an edge `(Head, R, Tail)` or `(Tail, R, Head)` exist, where R is one of {`complicates`, `result_of`, `affects`, `manifestation_of`, `associated_with`, `precedes`}?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** A direct edge with one of the specified pathological relation types exists between the Head and Tail in either direction.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): For the query `(neoplastic process, co-occurs_with, ?)`, the sample data shows existing relations. The dictionary for `neoplastic process` shows `affects -> \`\_\_cell or molecular dysfunction\``, `complicates -> \`\_\_cell or molecular dysfunction\``, and `manifestation_of -> \`\_\_cell or molecular dysfunction\``.
- Hard Negative contrast: For the hard negative `pathologic function`, the only direct link from `neoplastic process` is `isa -> \`\_\_pathologic function\``, which is not in the specified set of pathological relations.

**Rationale:** `co-occurs_with` acts as a general super-relation. If a more specific, well-defined pathological relationship (like causality, complication, or manifestation) is already known and encoded in the graph, the general condition of co-occurrence is implicitly met.

### Pattern 3.2: Functional Sub-Process

**Signal:** [Positive] — This pattern captures the idea that a high-level biological function co-occurs with the lower-level functions that constitute it.

**Confidence:** [High] — The `process_of` relation explicitly models this hierarchical functional dependency, making co-occurrence a certainty.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type.

**Verification Query:** Does an edge `(Head, process_of, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `process_of` edge to the Tail.

**Accept if:** The Head has an outgoing `process_of` edge to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): For the query `(organ or tissue function, co-occurs_with, ?)`, the dictionary for `cell function` shows `- process_of_inv -> \`\_\_organ or tissue function\``, which confirms the existence of the edge `(organ or tissue function, process_of, cell function)`.
- Hard Negative contrast: For the hard negative `physiologic function`, the link from `organ or tissue function` is `isa -> \`\_\_physiologic function\``, not `process_of`.

**Rationale:** In biology, functions at different scales are tightly linked. A function at the organ level is an emergent property of the functions of its constituent cells. The `process_of` relation captures this, so if `Head` is a process of `Tail`, they must occur together.

### Pattern 3.3: Sibling or Parent in ISA Hierarchy

**Signal:** [Negative] — This pattern disfavors candidates that are too closely related taxonomically to the head, as `co-occurs_with` implies two distinct phenomena.

**Confidence:** [Medium] — This is a strong heuristic for pruning, as it correctly identifies many hard negatives. However, it may have exceptions for very abstract classes (e.g., `finding`), so it is not high confidence.

**Verification Type:** [Deterministic] — This is a check for `isa` edges between entities.

**Verification Query:** Does an edge `(Head, isa, Tail)` exist, or do both Head and Tail share an immediate parent via an `isa` edge?

**Where to Check:** The `isa` and `isa_inv` edges for both the Head and Tail entities.

**Accept if:** `(Head, isa, Tail)` exists, OR there exists an entity `P` such that `(Head, isa, P)` and `(Tail, isa, P)` both exist.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): For the query `(neoplastic process, co-occurs_with, ?)`, the dictionary shows `neoplastic process`: `- isa -> \`\_\_pathologic function\``. This is a direct `(Head, isa, Tail)` link.
- Correct answer contrast: The correct answer `acquired abnormality` is not a parent, child, or sibling of `neoplastic process` in the `isa` hierarchy.

**Rationale:** `co-occurs_with` typically connects distinct conditions that are observed together. If one entity is simply a classification parent or sibling of another (e.g., "neoplastic process" *is a* "pathologic function"), they are not distinct phenomena in the same way. Using this relation would be redundant with the `isa` hierarchy.

### Pattern 3.4: Anti-Reflexivity

**Signal:** [Negative] — An entity cannot "co-occur" with itself.

**Confidence:** [High] — This is a logically certain rule. The relation is irreflexive.

**Verification Type:** [Deterministic] — This is a simple identity check.

**Verification Query:** Is the Head entity the same as the Tail entity?

**Where to Check:** The identifiers of the Head and Tail entities.

**Accept if:** The Head and Tail are the same entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): In Sample 2, `(disease or syndrome, co-occurs_with, disease or syndrome)` is a hard negative. The Head and Tail are identical.
- Correct answer contrast: In all sample cases, the correct Tail entity is always distinct from the Head entity.

**Rationale:** The concept of co-occurrence requires two distinct entities. A reflexive `co-occurs_with` link is nonsensical.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Cross-Scale Functional Relationship

**Signal:** [Positive] — This pattern applies the biological principle that macro-level functions are dependent on and co-occur with their micro-level constituent functions.

**Confidence:** [Medium] — This is a sound biological principle, but its application requires correctly identifying the hierarchical levels from entity names, which can be ambiguous. It serves as a good fallback when a direct `process_of` edge (Pattern 3.2) is missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head entity describe a function at one level of biological organization (e.g., tissue, organ, organism) and the Tail entity describe a function at a lower, constituent level (e.g., cell, molecule)?

**Where to Apply:** Entity names that appear to describe biological functions (often ending in "function").

**Accept if:** The Head and Tail are both biological functions, and the Head's level of organization (e.g., "organism", "organ") is generally understood to be higher than or dependent on the Tail's (e.g., "cell", "molecular").

**Concrete Example:**
- For `[Positive]`: Principle: "Biological functions at a higher level (e.g., organ function) are composed of and co-occur with functions at lower levels (e.g., cellular function)." — Correct answer type: `(organism function, co-occurs_with, molecular function)`. The function of a whole organism relies on and co-occurs with underlying molecular functions. — Hard Negative contrast: `(organism function, co-occurs_with, mental process)`. While related, a mental process is a specific type of organism function, not necessarily a lower-level constituent in the same way a molecular function is.

**Rationale:** This pattern provides a semantic fallback for Pattern 3.2 (`Functional Sub-Process`). Even if the KG is incomplete and lacks a `process_of` edge, the fundamental principle of biological organization allows us to infer that functions at different scales must co-occur.

### Pattern 4.2: Comorbidity of Distinct Pathologies

**Signal:** [Positive] — This pattern uses the medical concept of comorbidity, where a patient has multiple distinct but often related diseases or conditions at the same time.

**Confidence:** [Medium] — This is a core concept in medicine, but judging whether two conditions are "distinct but related" requires domain knowledge. It provides a semantic reason for why Pattern 3.1 works and Pattern 3.3 is a good heuristic.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail represent distinct, but clinically associated, categories of medical problems (e.g., a growth process vs. a structural abnormality, a dysfunction vs. an injury)?

**Where to Apply:** When both Head and Tail are types of diseases, abnormalities, or dysfunctions.

**Accept if:** The Head and Tail belong to different high-level pathological classes that are known to be comorbid.

**Concrete Example:**
- For `[Positive]`: Principle: "It is common for a patient to present with multiple, distinct but related, medical issues (comorbidities)." — Correct answer type: `(neoplastic process, co-occurs_with, injury or poisoning)`. A cancer process can weaken the body, making it susceptible to injury, or treatments for cancer can be considered a form of controlled poisoning. These are distinct pathological classes that frequently co-occur. — Hard Negative contrast: `(neoplastic process, co-occurs_with, pathologic function)`. A neoplastic process *is a type of* pathologic function; they are not two distinct comorbid conditions.

**Rationale:** This pattern captures the domain knowledge that `co-occurs_with` often links entities from different branches of a medical ontology. It provides a semantic explanation for why direct `isa` parents/siblings are often poor candidates (Pattern 3.3) while entities linked by `complicates` or `result_of` are good candidates (Pattern 3.1).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always, as a primary filter. An entity cannot co-occur with itself.        |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Always, as a primary filter to remove incompatible semantic types.         |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When checking candidates that are pathologies, abnormalities, or diseases.  |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | When checking candidates that are biological functions or processes.       |
| 5    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | To prune candidates that are taxonomically too close to the head.          |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback for Pattern 3.2 when `process_of` edges may be missing.      |
| 7    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a fallback for Pattern 3.1 when specific pathological links are missing. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (3.4, 2.1):** These are high-confidence negative filters based on logical certainty and core ontology. They are extremely precise and should be applied first to prune the candidate space effectively.
- **Rank 3-4 (3.1, 3.2):** These are high-confidence positive patterns based on direct structural evidence (`complicates`, `process_of`, etc.). They are the most reliable indicators of a correct answer when the necessary edges exist.
- **Rank 5 (3.3):** This negative structural pattern is ranked next because it is a powerful heuristic for pruning many hard negatives that are not caught by other rules. Its confidence is Medium due to potential exceptions, so it is ranked below the high-confidence patterns.
- **Rank 6-7 (4.1, 4.2):** The General Knowledge patterns are ranked last. They are semantic fallbacks for the structural patterns (3.2 and 3.1/3.3, respectively) and are intended to be used when direct structural evidence is sparse or absent. Their semantic nature makes them less precise than deterministic structural checks.