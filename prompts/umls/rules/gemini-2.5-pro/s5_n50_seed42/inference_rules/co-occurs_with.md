# Relation Analysis: `co-occurs_with`

## 1. Basic Properties

**Core Meaning:** The Head entity, a biological process or condition, is often observed at the same time as or in conjunction with the Tail entity, which is another biological process or condition.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Biological Domain Exclusion

**Signal:** [Negative] — This is a strong exclusion criterion, as co-occurrence in this knowledge graph is specific to the medical/biological domain.

**Confidence:** [High] — Descriptions containing keywords from entirely different domains (like mathematics or meteorology) are a reliable indicator that the candidate is incorrect.

**Verification Type:** [Semantic] — This requires interpreting the keywords to understand if they refer to a non-biological context.

**Verification Query:** Does the Tail's name or definition contain keywords strongly associated with non-biological domains?

**Where to Look:** The Tail's entity description.

**Accept if:** The description contains words indicating a non-biological context (e.g., "mathematics", "weather", "tornadoes").

**Concrete Example:**
- Hard Negative (`pathologic function`): "In mathematics, a pathological phenomenon is one whose properties are considered atypically bad or counterintuitive; the opposite is well-behaved." — Correct answer contrast: Correct answers like `cell or molecular dysfunction` have descriptions rooted in biology ("White blood cells (also called leukocytes or leucocytes and abbreviated as WBCs) are the cells of the immune system...").

**Rationale:** The `co-occurs_with` relation in this graph connects biological or medical phenomena. Entities whose primary definition lies in an unrelated domain like mathematics or meteorology are not plausible candidates.

### Pattern 2.2: Phenomenon/Process/Function Type

**Signal:** [Positive] — This pattern identifies candidates that belong to the correct high-level semantic category for this relation.

**Confidence:** [Medium] — This pattern is good for initial filtering as it captures the correct entity 'type', but it is not very discriminative as many hard negatives also pass this test. It mainly serves to exclude categorically different entities like locations or substances.

**Verification Type:** [Deterministic] — The check is a straightforward keyword search in the entity name.

**Verification Query:** Does the Tail's name contain keywords indicating it is a phenomenon, process, function, or condition?

**Where to Look:** The Tail's entity name.

**Accept if:** The name contains one of the following substrings: "function", "process", "dysfunction", "abnormality", "disease", "syndrome", "finding", "symptom", "poisoning".

**Concrete Example:**
- Correct answer (`cell or molecular dysfunction`): "cell or molecular dysfunction" — Hard Negative contrast: The hard negative `body space or junction` from Sample 4 does not contain any of these keywords and represents a physical location, not a co-occurring phenomenon.

**Rationale:** The `co-occurs_with` relation connects entities that are phenomena (events, states, processes). This pattern uses common naming conventions to identify candidates of this type, filtering out entities representing static objects, locations, or substances.

---

## 3. Structural Patterns

### Pattern 3.1: Self-Reference

**Signal:** [Negative] — A condition co-occurring with itself is a trivial, uninformative fact that should be excluded.

**Confidence:** [High] — This is a simple and effective rule to filter out useless reflexive relationships.

**Verification Type:** [Deterministic] — This is a direct string comparison of the Head and Tail entity names.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Check:** The names of the Head and Tail entities.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- Hard Negative (`disease or syndrome`): In Sample 2, for the query `(disease or syndrome, co-occurs_with, ?)`, the candidate `disease or syndrome` is a hard negative. — Correct answer contrast: All correct answers for the same query, such as `experimental model of disease`, are distinct from the head entity.

**Rationale:** In knowledge graph completion, the goal is to find new, non-obvious relationships. A reflexive `co-occurs_with` link is uninformative, and the sample data shows it being treated as a hard negative.

### Pattern 3.2: ISA Relationship (Direct)

**Signal:** [Positive] — If the Head is a specific type of the Tail, they are ontologically linked, and their co-occurrence is highly plausible (e.g., a specific disease co-occurs with the general category of disease).

**Confidence:** [High] — The `isa` relationship represents a fundamental ontological sub-classing that provides a strong semantic basis for co-occurrence.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Head have an `isa` edge pointing to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- Correct answer (`pathologic function`): For the query `(disease or syndrome, co-occurs_with, ?)`, `pathologic function` is a correct answer. The `disease or syndrome` dictionary entry shows: `- isa -> pathologic function`. — Hard Negative contrast: For the same query, the hard negative `injury or poisoning` has no `isa` relationship from `disease or syndrome`.

**Rationale:** This pattern captures cases where a specific instance or subtype co-occurs with its more general category. This is a very strong and direct form of semantic relationship.

### Pattern 3.3: ISA Relationship (Inverse)

**Signal:** [Positive] — If the Tail is a specific type of the Head, they are ontologically linked, and their co-occurrence is highly plausible (e.g., a general disease co-occurs with its specific subtypes).

**Confidence:** [High] — Similar to the direct `isa` link, this inverse relationship is a strong indicator of a close semantic bond that implies co-occurrence.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Tail have an `isa` edge pointing to the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, isa, Head)` exists.

**Concrete Example:**
- Correct answer (`mental or behavioral dysfunction`): For the query `(disease or syndrome, co-occurs_with, ?)`, `mental or behavioral dysfunction` is a correct answer. The `mental or behavioral dysfunction` dictionary entry shows: `- isa -> disease or syndrome`. — Hard Negative contrast: For the same query, the hard negative `food` has no `isa` relationship to `disease or syndrome`.

**Rationale:** This pattern captures cases where a general category co-occurs with one of its specific instances or subtypes. This is a common and reliable inference pattern in ontologies.

### Pattern 3.4: Shared Hypernym

**Signal:** [Positive] — If the Head and Tail are sibling concepts under a common parent in the `isa` hierarchy, they are closely related and likely to co-occur.

**Confidence:** [Medium] — This is a strong signal of semantic similarity, but less direct than a parent-child `isa` link. It's a good indicator but may have lower precision than direct hierarchical links.

**Verification Type:** [Deterministic] — This involves checking for a specific shared neighbor via `isa` edges.

**Verification Query:** Do the Head and Tail share a common neighbor via an outgoing `isa` edge?

**Where to Check:** The outgoing `isa` edges for both the Head and the Tail.

**Accept if:** There exists an entity `X` such that both `(Head, isa, X)` and `(Tail, isa, X)` exist.

**Concrete Example:**
- Correct answer (`experimental model of disease`): For the query `(neoplastic process, co-occurs_with, ?)`, `experimental model of disease` is a correct answer. The dictionaries show `- isa -> pathologic function` for `neoplastic process` and `- isa -> pathologic function` for `experimental model of disease`. — Hard Negative contrast: The hard negative `anatomical abnormality` does not share an `isa` parent with `neoplastic process`.

**Rationale:** Entities that are siblings in an ontology (i.e., different types of the same general thing) are often studied together or are relevant in similar contexts, making co-occurrence likely.

### Pattern 3.5: Process Of

**Signal:** [Positive] — A `process_of` link indicates a direct functional or mechanistic relationship, which is a very strong reason for two phenomena to co-occur.

**Confidence:** [High] — This relationship implies a much tighter coupling than general co-occurrence, making it a highly precise predictor.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does the Head have a `process_of` edge pointing to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, process_of, Tail)` exists.

**Concrete Example:**
- Correct answer (`cell function`): For the query `(organ or tissue function, co-occurs_with, ?)`, `cell function` is the correct answer. The `organ or tissue function` dictionary entry shows: `- process_of -> cell function`. — Hard Negative contrast: For the same query, the hard negative `physiologic function` is not a target of a `process_of` edge from the head.

**Rationale:** If one biological process is part of another, they will, by definition, occur together. This captures a causal or compositional link that implies co-occurrence.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Compatibility

**Signal:** [Positive] — This pattern enforces a fundamental domain constraint that co-occurrence happens between entities of a similar ontological type (phenomena, processes, conditions).

**Confidence:** [Medium] — This is a powerful heuristic for eliminating entire classes of invalid candidates (like locations or objects), but it is not very discriminative between two validly-typed candidates. Its strength is in broad filtering.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and biological knowledge, can both the Head and the Tail be classified as types of processes, functions, conditions, or findings, rather than physical objects, substances, or locations?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biomedical ontology.

**Accept if:** Both entities represent dynamic phenomena (e.g., diseases, symptoms, biological functions) rather than static entities.

**Concrete Example:**
- Principle: "In medicine, co-morbidity is a relationship between two or more conditions, not between a condition and a physical location." — Correct answer type: `(disease or syndrome, co-occurs_with, mental or behavioral dysfunction)` is a valid pairing because both are conditions. — Hard Negative contrast: A pairing like `(disease or syndrome, co-occurs_with, body space or junction)` is semantically invalid. A disease is `located_in` a body space; it does not `co-occur_with` it. This is demonstrated by the hard negative `body space or junction` in Sample 4.

**Rationale:** This pattern captures the core semantic constraints on the `co-occurs_with` relation. It provides a principled way to filter out candidates from incompatible semantic categories, which is crucial when more specific structural or textual signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out trivial self-loops.                       |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply early to filter candidates from clearly incorrect domains.           |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When a direct `isa` (Head -> Tail) link exists.                            |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | When a direct `isa` (Tail -> Head) link exists.                            |
| 5    | 3.5        | [Positive] | [High]     | [Deterministic]   | When a direct `process_of` link exists.                                    |
| 6    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | When Head and Tail are siblings in the `isa` hierarchy.                      |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general filter, especially when specific structural links are absent. |
| 8    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | As a keyword-based proxy for Pattern 4.1 if definitions are unavailable.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (3.1, 2.1):** These are high-confidence negative filters that can quickly and reliably prune invalid candidates. They are ranked first for efficiency.
- **Rank 3-5 (3.2, 3.3, 3.5):** These positive patterns are based on direct, highly informative structural links (`isa`, `process_of`). They indicate a strong semantic relationship and are the most precise predictors of a correct answer.
- **Rank 6 (3.4):** The shared hypernym pattern is also a strong structural signal, but slightly less direct than a parent-child link, so it is ranked just below the direct link patterns.
- **Rank 7 (4.1):** This general knowledge pattern enforces broad semantic consistency. It is ranked lower because it is less precise than specific structural links but provides a crucial fallback to ensure candidates are of the correct ontological type.
- **Rank 8 (2.2):** This textual pattern is a keyword-based approximation of the general knowledge pattern 4.1. It is ranked last because it is more brittle and less robust than reasoning about semantic types, but can be useful as a final check or when other information is sparse.