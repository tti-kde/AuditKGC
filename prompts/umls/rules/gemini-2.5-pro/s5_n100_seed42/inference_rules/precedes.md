# Relation Analysis: `precedes`

## 1. Basic Properties

**Core Meaning:** The Head is a biological process, function, or condition that occurs temporally before, and often leads to, the Tail process, function, or condition.

---

## 2. Textual Patterns

### Pattern 2.1: Process or Function Entity Type

**Signal:** [Positive] — This relation connects dynamic processes or functions, so candidates representing static states or objects are less likely to be correct.

**Confidence:** [Medium] — While the naming convention is a strong hint (e.g., "function", "process", "dysfunction"), some entities that are processes may not be explicitly named as such, and the distinction can be semantic.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine if it represents a dynamic process versus a static state.

**Verification Query:** Does the Tail's name or description characterize it as a dynamic process, function, or dysfunction, rather than a static state or object?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The entity name contains keywords like "function", "process", "dysfunction", or its description defines it as a mechanism, pattern, or series of events.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The name "syndrome" and description "Restless legs syndrome (RLS) is generally a long term disorder that causes a strong urge to move one's legs" describe an ongoing condition with dynamic components, i.e., a process. — Hard Negative contrast: `anatomical abnormality`'s description "Ebstein's anomaly is a congenital heart defect in which the septal and posterior leaflets of the tricuspid valve are displaced" describes a static structural state, not a process.

**Rationale:** The `precedes` relation in this biomedical context links events in a causal or temporal sequence. These events are typically functions, dysfunctions, or processes. Static anatomical features or classifications are less likely to be part of such a dynamic sequence.

---

## 3. Structural Patterns

### Pattern 3.1: `occurs_in` Path

**Signal:** [Positive] — If a dysfunction (Head) is known to occur within the context of a disease (Tail), it is a strong indicator that the dysfunction precedes the full manifestation of the disease.

**Confidence:** [High] — The `occurs_in` relation implies a containment or component relationship that aligns with the causal/temporal nature of `precedes`.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Head have an `occurs_in` edge to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The graph contains the edge `(Head, occurs_in, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): In the neighbors of `cell or molecular dysfunction` (Head), we find: `- occurs_in -> \`disease or syndrome\`` — Hard Negative contrast: For the hard negative `experimental model of disease`, the `cell or molecular dysfunction` entity dictionary shows no `occurs_in` edge to it.

**Rationale:** This pattern captures a specific type of part-whole relationship where the part is a process. For a process to be part of a larger syndrome or disease, it must logically precede or be concurrent with it.

### Pattern 3.2: `isa` Path

**Signal:** [Positive] — If the Head entity is a specific type of the Tail entity, it often represents a more specific or initial stage that precedes the broader category.

**Confidence:** [High] — This hierarchical relationship is a strong structural correlate of precedence in this ontology, where a specific dysfunction is classified under a more general one that it helps constitute.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Head have an `isa` edge to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The graph contains the edge `(Head, isa, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): In the neighbors of `mental or behavioral dysfunction` (Head), we find: `- isa -> \`disease or syndrome\`` — Hard Negative contrast: For the hard negative `congenital abnormality`, the `mental or behavioral dysfunction` entity dictionary shows no `isa` edge to it.

**Rationale:** The `isa` link indicates that the Head is a subtype of the Tail. In this context, the specific manifestation (Head) can be seen as a precursor or component that precedes the full scope of the general category (Tail).

### Pattern 3.3: Inverse `process_of` Path

**Signal:** [Positive] — If the Tail is a process of the Head, it means the Head is a broader context or function that must exist for the Tail process to occur. Therefore, the Head precedes the Tail.

**Confidence:** [High] — This is a definitional relationship. A process cannot happen without the thing it is a process of being active or present first.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Tail have a `process_of` edge to the Head?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The graph contains the edge `(Tail, process_of, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): In the neighbors of `cell function` (Tail), we find: `- process_of -> \`physiologic function\`` (Head of query in Sample 3). — Hard Negative contrast: For the hard negative `therapeutic or preventive procedure` (Sample 3), its entity dictionary shows no `process_of -> physiologic function` edge.

**Rationale:** The `(B, process_of, A)` relationship implies that B is a sub-process or constituent process of A. Logically, the overarching function A must be initiated or active before its sub-process B can occur, making `(A, precedes, B)` a valid inference.

### Pattern 3.4: Reflexive Edge Disqualification

**Signal:** [Negative] — A process or event cannot precede itself.

**Confidence:** [High] — This is a fundamental, logical constraint for any precedence relation. Its violation is a definitive disqualifier.

**Verification Type:** [Deterministic] — This is a simple identity check.

**Verification Query:** Is the Head entity identical to the Tail entity?

**Where to Check:** The Head and Tail entity identifiers.

**Accept if:** The Head and Tail are the same entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physiologic function`): For the query `(physiologic function, precedes, ?)`, the candidate `physiologic function` is identical to the head. — Correct answer contrast: The correct answer `organism function` is a different entity from the head `physiologic function`.

**Rationale:** The `precedes` relation is irreflexive by definition. Any candidate that is identical to the head entity must be incorrect.

### Pattern 3.5: Symmetric `precedes` Link

**Signal:** [Positive] — The presence of a `precedes` link in the opposite direction suggests the two entities are closely linked in a process cycle or feedback loop, making it more likely they can precede each other depending on context.

**Confidence:** [Medium] — This pattern is counter-intuitive for a strict `precedes` relation but is empirically supported by the sample data, where cycles like `(A, precedes, B)` and `(B, precedes, A)` exist for correct answers. This suggests `precedes` in this KG may mean "is a potential precursor to".

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the graph contain an edge from the Tail to the Head with the `precedes` relation?

**Where to Check:** The Head's neighbor list for a `precedes_inv` edge to the Tail.

**Accept if:** The graph contains the edge `(Head, precedes_inv, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): In the neighbors of `cell or molecular dysfunction` (Head), we find: `- precedes_inv -> \`disease or syndrome\`` — Hard Negative contrast: For the hard negative `experimental model of disease`, the `cell or molecular dysfunction` entity dictionary shows no `precedes_inv` edge to it.

**Rationale:** While logically strange, the data shows that entities that can precede each other are often found in pairs. The existence of the inverse link is a strong empirical signal in this dataset that the two concepts are tightly coupled in a temporal/causal chain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Progression

**Signal:** [Positive] — Biological and pathological processes often follow a hierarchical progression from a lower level of organization to a higher one.

**Confidence:** [High] — This is a fundamental principle of pathophysiology. Molecular or cellular changes precede tissue, organ, and systemic (organism-level) manifestations or diseases.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, does the Head represent a process at a more fundamental level of organization (e.g., molecular, cellular) than the process represented by the Tail (e.g., tissue, organ, syndrome)?

**Where to Apply:** The semantic types of the Head and Tail entities, interpreted through the lens of biological organization.

**Accept if:** The Head is at a lower/smaller scale than the Tail (e.g., genetic -> cellular, cellular -> tissue, dysfunction -> disease).

**Concrete Example:**
- For `[Positive]`: Principle: "Pathophysiology progresses from lower-level dysfunctions to higher-level syndromes." — Correct answer type: For a Head like `cell or molecular dysfunction`, a valid Tail is a higher-level outcome like `disease or syndrome`. — Hard Negative contrast: An `injury or poisoning` is typically an external trigger, not an internal hierarchical progression from a cellular dysfunction, so it would not fit this pattern.

**Rationale:** This pattern captures the core domain logic of the `precedes` relation in this knowledge graph. When direct structural links are absent, this principle provides a robust semantic fallback for identifying plausible temporal/causal relationships between biological processes.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify reflexive candidates.                     |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Head `occurs_in` the Tail.                                        |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When the Head is an `isa` subtype of the Tail.                             |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | When the Tail is a `process_of` the Head.                                  |
| 5    | 3.5        | [Positive] | [Medium]   | [Deterministic]   | When a `precedes` link exists in the opposite direction.                   |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | When structural signals are sparse; check for hierarchical progression.    |
| 7    | 2.1        | [Positive] | [Medium]   | [Semantic]        | As a general filter; check if the candidate is a process/function type.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.4** is ranked first because it is a logically absolute, high-precision negative filter (irreflexivity).
- **Patterns 3.1, 3.2, and 3.3** are ranked next as they represent high-precision, deterministic structural evidence based on strong semantic relationships (`occurs_in`, `isa`, `process_of`) that directly imply precedence.
- **Pattern 3.5** is ranked below the other structural patterns because, while empirically strong in this dataset, its logic is less fundamental than the others and relies on an observed property of the data (cycles) that is counter-intuitive for "precedes".
- **Pattern 4.1** is the primary semantic rule. It is ranked below the deterministic structural patterns because it requires interpretation, but it is ranked high among semantic rules because it captures the core domain principle of the relation.
- **Pattern 2.1** is ranked last because it is a general typing rule for a single entity (the Tail), making it less precise for predicting a specific relationship between two entities compared to the other patterns which consider both Head and Tail. It is a useful heuristic but has the lowest discriminative power.