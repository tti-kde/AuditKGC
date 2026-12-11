# Relation Analysis: `affects`

## 1. Basic Properties

**Core Meaning:** The Head entity (typically a substance, activity, or biological process) produces a change in or has an influence on the Tail entity (typically an organism, another biological process/function, or a pathological state).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Social Group

**Signal:** [Negative] — The `affects` relation in this biomedical KG describes physiological or biological interactions, not sociological ones.

**Confidence:** [High] — The samples consistently show `affects` used for biological contexts. Social constructs like `group` are related via other relations like `performs` or `occurs_in`.

**Verification Type:** [Semantic] — This requires identifying the entity type from its name or description, which is an act of interpretation.

**Verification Query:** Does the Tail entity's name or description identify it as a social, demographic, or professional group?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail entity name contains keywords like "group", "family", "population", "society", or its description defines it as a collective of individuals rather than a biological process or organism.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): The entity name is "group". For the query `(health care activity, affects, ?)`, this candidate is inappropriate as a health care activity affects biological functions or diseases, not a social group in this KG's semantics. — Correct answer contrast: `molecular function` is a biological process, which is a valid target for a health care activity to affect.

**Rationale:** This pattern enforces a strong domain-specific type constraint. The `affects` relation is used for biomedical cause-and-effect. Social groups are outside this semantic scope, and their presence as candidates is usually an error resulting from structural proximity through other relations (e.g., a group `performs` an activity).

---

## 3. Structural Patterns

### Pattern 3.1: Role Reversal via `performs`

**Signal:** [Negative] — If the Tail is an agent that `performs` the Head activity, it is not the object being `affect`ed.

**Confidence:** [High] — This indicates a clear role reversal. The agent of an action is not simultaneously the patient of that same action in this manner.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Tail have an outgoing `performs` edge to the Head?

**Where to Check:** The Tail entity's neighbor list for an outgoing `performs` edge, or the Head's neighbor list for an incoming `performs_inv` edge.

**Accept if:** An edge `(Tail, performs, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): For the query `(health care activity, affects, ?)`, the entity `health care activity` has a neighbor `- performs_inv -> \`\_\_group\``, which is equivalent to `group` having the edge `performs -> health care activity`. — Correct answer contrast: `pathologic function` does not perform `health care activity`.

**Rationale:** This pattern identifies a logical contradiction. If a `group` performs a `health care activity`, the group is the actor and the activity is the action. The `affects` relation requires the Head to be the actor and the Tail to be the object. This structural pattern reliably detects this role mismatch.

### Pattern 3.2: Existing Inverse Relation

**Signal:** [Negative] — If the inverse relation `(Tail, affects, Head)` is already known to be true, the forward relation is unlikely to also be true, as `affects` is largely asymmetric.

**Confidence:** [High] — The existence of a directed causal link from Tail to Head is strong evidence against a simultaneous causal link from Head to Tail, especially when dealing with hierarchical biological functions.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific, existing edge in the graph.

**Verification Query:** Does the Head's neighbor list contain an `affects_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head has an edge of the form `affects_inv -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): In Sample 5 for the query `(organ or tissue function, affects, ?)`, the hard negative `cell function` has an existing relation `affects_inv` from the head, as shown in the sample data. This means `(cell function, affects, organ or tissue function)` is a known fact. — Correct answer contrast: For the correct answer `bacterium`, there is no existing `(bacterium, affects, organ or tissue function)` edge, so `organ or tissue function` has no `affects_inv -> bacterium` neighbor.

**Rationale:** The `affects` relation is directional. In biological systems, influence is often hierarchical or one-way (e.g., cellular processes affect tissue processes). If `Tail -> affects -> Head` is explicitly modeled, inferring `Head -> affects -> Tail` is likely incorrect and would create a confusing symmetric loop where an asymmetric relationship is intended.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Causal Pathway

**Signal:** [Positive] — This pattern captures the core semantic meaning of the `affects` relation in a biomedical context.

**Confidence:** [Medium] — This is a broad, general rule. While it correctly describes the nature of the relationship, it is less precise than the negative patterns and serves as a good general heuristic when more specific signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biomedical perspective, is it plausible that the Head (a substance, activity, or process) could influence the Tail (an organism, function, or state)?

**Where to Apply:** The semantic categories of the Head and Tail entities, as determined by their names and descriptions.

**Accept if:** The Head is an agent of change (e.g., chemical, drug, activity, process) and the Tail is a biological entity that can be changed (e.g., organism, cell function, disease state, physiological process).

**Concrete Example:**
- For `[Positive]`: Principle: "Chemical substances can alter biological functions." — Correct answer type: For the query `(chemical, affects, ?)`, a candidate like `molecular function` is highly plausible because chemical reactions are the basis of molecular-level biological activity. — Hard Negative contrast: A candidate like `health care related organization` would be implausible, as a chemical substance does not directly affect an organization in a biological sense.

**Rationale:** This pattern provides a fundamental check for semantic coherence. When specific textual or structural signals are sparse, falling back on this core understanding of the domain (e.g., substances affect processes, activities affect states) allows for robust generalization. It's the primary positive signal when negative filters have not fired.

### Pattern 4.2: Hierarchical Relationship Exclusion

**Signal:** [Negative] — The `affects` relation is for causal interactions, not for defining compositional or abstraction hierarchies which are handled by relations like `part_of` or `isa`.

**Confidence:** [Medium] — This requires domain knowledge to identify the hierarchical relationship, which can be subtle, but it is crucial for distinguishing between closely related concepts.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on domain knowledge, is the Tail a more fundamental component or lower-level process from which the Head emerges (or vice-versa)?

**Where to Apply:** The ontological relationship between the Head and Tail concepts.

**Accept if:** The relationship between Head and Tail is compositional (e.g., `cell function` is a component of `organ function`) or taxonomic (e.g., `behavior` is a superclass of `social behavior`), rather than a causal interaction between distinct entities.

**Concrete Example:**
- For `[Negative]`: Principle: "`affects` does not model part-whole or is-a hierarchies." — Hard Negative type: For `(organ or tissue function, affects, ?)`, the candidate `cell function` is a hard negative. Organ function emerges from the collective action of cell functions. The relationship is compositional, and the primary causal direction is from part to whole (`cell function` affects `organ or tissue function`), which is the inverse of the query. — Correct answer contrast: For the same query, `bacterium` is a valid answer. A bacterium is a distinct organism, and its viability can be `affect`ed by the host's tissue function (e.g., immune response). This is an interaction, not a hierarchical relationship.

**Rationale:** This pattern prevents the model from making category errors. In a well-structured KG, different relations have distinct jobs. This rule reserves `affects` for causal influence and prevents it from being misused to describe structural composition, which is the role of relations like `part_of` and `process_of`. This is critical for precision when candidates are semantically very close to the head.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | Negative | High       | Deterministic     | Always check first. If the inverse relation exists, the candidate is almost certainly incorrect.           |
| 2    | 3.1        | Negative | High       | Deterministic     | Always check. If the Tail performs the Head, it's a role reversal and the candidate is incorrect.         |
| 3    | 2.1        | Negative | High       | Semantic          | Apply to filter out candidates that are social constructs and not biological entities/processes.          |
| 4    | 4.2        | Negative | Medium     | Semantic          | Apply to distinguish `affects` from hierarchical relations (`part_of`, `isa`) between closely related concepts. |
| 5    | 4.1        | Positive | Medium     | Semantic          | Apply as the default positive reason for candidates that have not been eliminated by negative patterns.   |

**Application order:** Apply patterns top-down. The high-precision negative patterns (3.2, 3.1, 2.1, 4.2) should be used first to prune the set of candidates. Any candidate that triggers one of these is very likely incorrect. The remaining candidates can then be evaluated using the positive general knowledge pattern (4.1), which assesses general plausibility.

**Priority rationale:**

-   **Pattern 3.2 (Existing Inverse Relation)** is ranked first because it is a deterministic, high-confidence rule that points to a direct contradiction in a directional relationship.
-   **Pattern 3.1 (Role Reversal via `performs`)** is ranked second. It is also a deterministic, high-confidence rule that identifies a logical contradiction in the roles of agent and patient.
-   **Pattern 2.1 (Tail is a Social Group)** is ranked third. It is a high-confidence semantic filter that enforces a critical domain constraint (biomedical vs. sociological), effectively removing a common class of false positives.
-   **Pattern 4.2 (Hierarchical Relationship Exclusion)** is ranked fourth. It is a crucial semantic rule for achieving precision by preventing confusion between causal `affects` and structural `part_of`/`isa` relations, a common failure mode with semantically close candidates.
-   **Pattern 4.1 (Plausible Causal Pathway)** is ranked last. As the primary positive signal, it is the most general and has the broadest coverage, but the lowest precision. It serves as the foundational "common sense" check for candidates that survive the more precise negative filters.