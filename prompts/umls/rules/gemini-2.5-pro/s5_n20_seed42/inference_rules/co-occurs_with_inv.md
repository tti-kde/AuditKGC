# Relation Analysis: `co-occurs_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a condition, process, or finding that is known to statistically co-occur with the Head entity. This is the inverse of `co-occurs_with`, meaning if `(Head, co-occurs_with_inv, Tail)` is true, then the triple `(Tail, co-occurs_with, Head)` exists in the graph.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Category Match in Entity Names

**Signal:** [Positive] — This is a positive signal because entities that co-occur tend to belong to the same high-level semantic category (e.g., two diseases, two biological functions).

**Confidence:** [Medium] — This is a strong heuristic, but it relies on keywords and can miss synonyms or unusually named entities. It is less reliable than direct structural evidence.

**Verification Type:** [Semantic] — This pattern requires interpreting entity names to classify them into broad semantic categories, which is not a simple string match.

**Verification Query:** Does the Head's name contain a keyword from a semantic category (e.g., "Pathology") that is also present in the Tail's name?

**Where to Look:** The entity names of the Head and the Tail candidate.
- **Pathology Keywords:** `abnormality`, `dysfunction`, `disease`, `syndrome`, `neoplastic`, `injury`, `poisoning`, `pathologic`.
- **Function Keywords:** `function`, `process`, `phenomenon`.

**Accept if:** The Head and Tail names both contain keywords from the same category (either both Pathology or both Function). An entity with both types of keywords (e.g., `pathologic function`) is classified as Pathology.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): The Head `acquired abnormality` contains the keyword "abnormality" (Pathology). The Tail `congenital abnormality` also contains "abnormality" (Pathology). — Hard Negative contrast: The Hard Negative `physiologic function` contains the keyword "function" (Function), which does not match the Head's category.

**Rationale:** The `co-occurs_with` relation typically connects concepts at a similar ontological level. Pathologies are documented to co-occur with other pathologies (comorbidities), and biological functions are studied in conjunction with other functions. A mismatch in category is a negative indicator.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualify if Forward Edge Exists

**Signal:** [Negative] — The existence of the forward edge `(Head, co-occurs_with, Tail)` is strong evidence against the inverse relation being true, as it implies the graph curators made a deliberate directional choice.

**Confidence:** [High] — In the provided samples, every time this condition is met for a hard negative, it correctly disqualifies it. This suggests the `co-occurs_with` relation in this KG is not treated as symmetric.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, co-occurs_with, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing neighbors.

**Accept if:** The Head entity has an outgoing `co-occurs_with` edge to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): The dictionary for the Head `acquired abnormality` shows the disqualifying edge: "- co-occurs_with -> `anatomical abnormality`" — Correct answer contrast: For the correct answer `congenital abnormality`, the dictionary of `acquired abnormality` does not show an outgoing `co-occurs_with` edge to it.

**Rationale:** The dataset treats `co-occurs_with` as a directed relation. If `A -> B` is asserted, the inverse `B -> A` (which is what `co-occurs_with_inv` on `A` queries for) is implicitly considered not asserted unless explicitly added. This pattern captures this modeling assumption.

### Pattern 3.2: Shared `co-occurs_with` Neighbor

**Signal:** [Positive] — If the Head and Tail both co-occur with a common intermediate entity, they are likely part of a cluster of related, co-occurring concepts.

**Confidence:** [High] — This pattern represents a transitive-like property (`Head -> Z <- Tail`) and is a strong indicator of relation in graphs. It successfully identifies correct answers while not firing for many hard negatives.

**Verification Type:** [Deterministic] — This pattern involves checking for the existence of two specific edges in the graph.

**Verification Query:** Do the Head and the Tail candidate both have an outgoing `co-occurs_with` edge to a common third entity?

**Where to Check:** The outgoing `co-occurs_with` neighbors of both the Head and the Tail candidate.

**Accept if:** There exists an entity `Z` such that both `(Head, co-occurs_with, Z)` and `(Tail, co-occurs_with, Z)` are present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): For the query `(acquired abnormality, co-occurs_with_inv, congenital abnormality)`, a shared neighbor `anatomical abnormality` exists.
  - Head `acquired abnormality` has edge: `- co-occurs_with -> \`anatomical abnormality\``
  - Tail `congenital abnormality` has edge: `- co-occurs_with -> \`anatomical abnormality\``
— Hard Negative contrast: For the hard negative `injury or poisoning`, its dictionary entry does not show an outgoing `co-occurs_with` edge to `anatomical abnormality`, so the pattern does not fire.

**Rationale:** This pattern suggests that the Head and Tail belong to the same "co-morbidity" or "co-function" group, making it highly plausible that they also co-occur directly with each other.

### Pattern 3.3: Hyponymy Relationship

**Signal:** [Positive] — For abstract Head concepts, entities that "co-occur" with them are often their specific subtypes.

**Confidence:** [High] — When it applies, this `isa` relationship is a very strong signal, as seen in Sample 1. However, its applicability is limited to queries with abstract Head entities.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, isa, Tail)` exist in the graph?

**Where to Check:** The `Existing relations with Head` field in the sample data, or the Head's outgoing neighbors for an `isa` edge to the Tail.

**Accept if:** The Head has an `isa` relationship to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): For the query `(finding, co-occurs_with_inv, sign or symptom)`, the sample data shows `Existing relations with Head: [isa_inv]`. This corresponds to the edge `(finding, isa, sign or symptom)`. — Hard Negative contrast: For the hard negative `mental process`, the sample data shows `Existing relations with Head: [evaluation_of, manifestation_of]`, but no `isa` link.

**Rationale:** This pattern captures a specific modeling choice where a general category (Head) is linked to its specific instances (Tails) via `co-occurs_with_inv`, likely because any instance of the Tail is by definition also an instance of the Head's broader context.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Consistency

**Signal:** [Positive] — This signal is positive because co-occurrence is a relationship between entities of a similar nature; a disease co-occurs with another disease, not typically with a normal biological function.

**Confidence:** [Medium] — This principle is broadly true in biomedical ontologies but serves as a fallback when more precise structural or textual signals are absent. It requires interpretation of what constitutes a "pathology" versus a "function".

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, do the Head and Tail entities belong to the same high-level ontological category (e.g., both are pathologies, or both are biological functions)?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Head and Tail can both be classified as pathologies/conditions, or both can be classified as functions/processes.

**Concrete Example:**
- For `[Positive]`: Principle: "In medicine, conditions, diseases, and abnormalities are often comorbid, meaning they co-occur." — Correct answer type: For a Head like `acquired abnormality` (a pathology), a correct Tail like `disease or syndrome` (also a pathology) is a consistent pairing. — Hard Negative contrast: A typical Hard Negative like `physiologic function` represents a normal process, which is ontologically distinct from a pathology, making their co-occurrence less likely unless specified otherwise.

**Rationale:** This pattern provides a semantic check that complements structural analysis. It helps filter out candidates that are structurally close but semantically incongruous. It is especially useful when the graph is sparse or entity names are not standardized.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates with a disqualifying forward edge.  |
| 2    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply when the Head is an abstract category; check for an `isa` link.      |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find positive evidence via a 2-hop `co-occurs_with` path.         |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use as a primary signal if structural patterns yield no result.            |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or confirmation when other signals are weak or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative filter that reflects a core modeling assumption of the KG. It is the most efficient way to eliminate incorrect candidates.
- **Pattern 3.3** is ranked second due to its high precision. Although its coverage is low (specific to abstract heads), an `isa` link is an extremely strong positive signal when present.
- **Pattern 3.2** is ranked third. It is a powerful and relatively common positive structural pattern that indicates membership in a co-occurring cluster. It is more general than 3.3 but slightly less direct.
- **Pattern 2.1** is ranked fourth. This textual pattern is a useful heuristic but is less reliable than direct structural evidence, as it depends on naming conventions.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it is the most abstract and serves as the ultimate fallback when more concrete, graph-internal signals are unavailable.