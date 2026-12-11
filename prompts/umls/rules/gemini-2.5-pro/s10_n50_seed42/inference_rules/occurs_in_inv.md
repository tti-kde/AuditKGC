# Relation Analysis: `occurs_in_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity represents a process, condition, or event that happens within the context (e.g., location, population group, biological system, or time frame) specified by the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Group Context for Abnormalities

**Signal:** [Positive] — This pattern is positive because pathological conditions, diseases, and abnormalities are phenomena that are epidemiologically tracked and studied as they occur within populations or specific groups.

**Confidence:** [High] — The samples consistently show that when the Head is a 'group', the correct Tails are types of abnormalities or diseases, not normal functions.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity names.

**Verification Query:** Does the Head entity's name contain the word "group" and does the Tail entity's name contain any of the words: "abnormality", "dysfunction", "disease", "syndrome", "process", "poisoning", or "injury"?

**Where to Look:** Head and Tail entity names.

**Accept if:** The Head's name contains "group" AND the Tail's name contains one of the specified keywords indicating a pathological condition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`acquired abnormality` for query `(group, occurs_in_inv, ?)`): Head `group` contains "group". Tail `acquired abnormality` contains "abnormality". — Hard Negative contrast: For `physiologic function`, the Tail name contains "function" but none of the specified pathological keywords.

**Rationale:** This pattern captures the common ontological pairing of a population/group with the diseases or abnormalities that affect it. Normal biological functions are typically properties of individual organisms, not abstract groups.

### Pattern 2.2: Temporal Context for Functions

**Signal:** [Positive] — This pattern is positive because biological functions and processes are phenomena that inherently unfold over time.

**Confidence:** [Medium] — This pattern is highly effective for the `temporal concept` head but is specific to it. It correctly identifies functions/processes as valid tails and excludes diseases/dysfunctions.

**Verification Type:** [Deterministic] — This pattern checks for the specific head entity name and keywords in the tail entity name.

**Verification Query:** Is the Head entity named `temporal concept` and does the Tail's name contain "function" or "process" while not containing "dysfunction"?

**Where to Look:** Head and Tail entity names.

**Accept if:** The Head's name is "temporal concept" AND (the Tail's name contains "function" OR "process") AND the Tail's name does not contain "dysfunction".

**Concrete Example:**
- For `[Positive]`: Correct answer (`physiologic function` for query `(temporal concept, occurs_in_inv, ?)`): Head is `temporal concept`. Tail `physiologic function` contains "function" and not "dysfunction". — Hard Negative contrast: For `disease or syndrome`, the Tail name does not contain "function" or "process". For `cell or molecular dysfunction`, the name contains the disqualifying word "dysfunction".

**Rationale:** This pattern identifies that when the context is time, the related entities are processes or functions that occur within that time, rather than static conditions or populations.

### Pattern 2.3: Mismatch of Group Context and Normal Function

**Signal:** [Negative] — This pattern is negative because a normal biological function is a property of an organism, not an abstract group, making the `occurs_in` relationship semantically implausible.

**Confidence:** [High] — This is a reliable exclusionary rule. In all samples where the Head is a group, normal functions are consistently hard negatives.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity names.

**Verification Query:** Does the Head entity's name contain "group" and does the Tail entity's name contain "function" or "process" but not "dysfunction" or "pathologic"?

**Where to Look:** Head and Tail entity names.

**Accept if:** The Head's name contains "group" AND the Tail's name contains "function" or "process" while not containing keywords that indicate a pathology.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physiologic function` for query `(group, occurs_in_inv, ?)`): Head `group` contains "group". Tail `physiologic function` contains "function" and not "dysfunction". — Correct answer contrast: For `acquired abnormality`, the Tail name contains "abnormality" and does not trigger this negative pattern.

**Rationale:** This pattern formalizes the ontological mismatch between a collective entity (group) and a property of an individual organism (physiologic function). It serves as a strong negative filter.

---

## 3. Structural Patterns

### Pattern 3.1: `associated_with` Path from Head to Tail

**Signal:** [Positive] — This pattern is positive because the `associated_with` relation is a strong semantic proxy for `occurs_in` in this domain; if a condition is associated with a group, it very likely occurs in that group.

**Confidence:** [High] — In Sample 4, this single pattern perfectly identifies all 10 correct answers and excludes all 5 hard negatives, demonstrating extremely high precision.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head have an `associated_with` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `associated_with -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function` for query `(population group, occurs_in_inv, ?)`): The entity dictionary for `population group` shows the neighbor: `- associated_with -> pathologic function`. — Hard Negative contrast: The entity dictionary for `population group` does not show an `associated_with` edge to the hard negative `molecular function`.

**Rationale:** The `associated_with` relation captures a strong correlation between a group/context and a phenomenon. This correlation is often the basis for stating that the phenomenon `occurs_in` that context.

### Pattern 3.2: `diagnoses` Path from Head to Tail

**Signal:** [Positive] — This pattern is positive because if a professional group (e.g., doctors) diagnoses a condition, it implies that this condition is relevant to their practice and occurs in the populations they serve.

**Confidence:** [Medium] — This pattern is highly predictive when the Head is a `professional or occupational group`, identifying several correct answers. Its confidence is medium because it also fires on one hard negative in the sample, indicating it's a strong but not perfect signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type.

**Verification Query:** Does the Head have a `diagnoses` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `diagnoses -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process` for query `(professional or occupational group, occurs_in_inv, ?)`): The entity dictionary for `professional or occupational group` shows the neighbor: `- diagnoses -> neoplastic process`. — Hard Negative contrast: The entity dictionary for `professional or occupational group` does not show a `diagnoses` edge to the hard negative `acquired abnormality`.

**Rationale:** The act of diagnosis by a professional group establishes a direct, practical link between that group (Head) and a specific medical condition (Tail), which strongly implies the `occurs_in` relationship.

### Pattern 3.3: Exclude `isa` Subsumption

**Signal:** [Negative] — This pattern is negative because `isa` defines a taxonomic hierarchy, which is mutually exclusive with the contextual containment relationship of `occurs_in`.

**Confidence:** [High] — This is a powerful and precise exclusionary rule based on fundamental ontological principles. An entity cannot "occur in" its own superclass.

**Verification Type:** [Deterministic] — This pattern checks for a specific `isa` or `isa_inv` edge between the Head and Tail.

**Verification Query:** Does an `isa` or `isa_inv` edge exist between the Head and the Tail?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The Head's neighbor list contains `isa -> Tail` OR the Tail's neighbor list contains `isa -> Head`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group` for query `(family group, occurs_in_inv, ?)`): The entity dictionary for `group` shows the neighbor `- isa_inv -> family group`, which corresponds to the triple `(family group, isa, group)` or `(Head, isa, Tail)`. — Correct answer contrast: For the correct answer `disease or syndrome`, no `isa` relationship exists with `family group`.

**Rationale:** This pattern prevents confusion between subsumption (`isa`) and containment (`occurs_in`). By explicitly checking for and rejecting `isa` relationships, it filters out categorically incorrect candidates.

### Pattern 3.4: High Jaccard Similarity of Neighbors

**Signal:** [Positive] — This pattern is positive because entities that are semantically close, such as a phenomenon and its context, tend to be embedded in similar parts of the graph and share many neighbors.

**Confidence:** [Medium] — High neighbor overlap is a strong indicator, but the exact threshold for "high" can be heuristic. It provides a good signal when more specific path-based patterns are absent but is less precise than them.

**Verification Type:** [Semantic] — Determining a "high" threshold for Jaccard similarity requires interpretation and is not a binary structural feature.

**Verification Query:** Is the Jaccard similarity of the neighbor sets of the Head and the Tail above a high threshold (e.g., 0.80)?

**Where to Check:** The neighbor lists of the Head and Tail, as summarized in the sample case's "Common Neighbor Overlap (Jaccard)" field.

**Accept if:** The Jaccard similarity score is significantly higher for correct answers than for hard negatives.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction` for query `(disease or syndrome, occurs_in_inv, ?)`): The Jaccard similarity is 0.867. — Hard Negative contrast: For the hard negative `mental process`, the Jaccard similarity is 0.690, which is substantially lower.

**Rationale:** This pattern leverages the overall graph topology. A high degree of shared neighbors suggests that the Head and Tail are involved in many of the same biological or social processes, making an `occurs_in` relationship more likely.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Phenomenon-Context Type Compatibility

**Signal:** [Positive] — This pattern is positive because it enforces the fundamental semantic constraint that the Tail must be a phenomenon type that can logically exist within the context type of the Head.

**Confidence:** [Medium] — This is a powerful reasoning principle but relies on external domain knowledge and interpretation of entity types, making it less deterministic than direct structural or textual evidence. It serves as a valuable fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical and ontological knowledge, is the Tail a type of phenomenon (e.g., disease, function) that can plausibly occur within the context provided by the Head (e.g., a population, a biological system)?

**Where to Apply:** Entity names and descriptions, interpreted through the lens of domain knowledge.

**Accept if:** The ontological category of the Tail is compatible with the ontological category of the Head as its context. For example, a pathological condition occurs in a population; a physiological function occurs in an organism.

**Concrete Example:**
- For `[Positive]`: Principle: "Pathological conditions are phenomena studied within populations, whereas normal physiological functions are properties of individual organisms." — Correct answer type: A query like `(population group, occurs_in_inv, disease or syndrome)` represents a valid pairing because diseases are defined and tracked by their occurrence in populations. — Hard Negative contrast: A pairing like `(population group, occurs_in_inv, physiologic function)` is implausible. While individuals in the group have functions, the function itself is not a property that "occurs in" the group as a collective entity.

**Rationale:** This pattern captures the core logic of the `occurs_in` relation at an abstract, ontological level. It is essential for cases where simple keyword matching is insufficient or misleading and where direct structural paths do not exist.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out taxonomically related candidates.         |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head is a group/population and has `associated_with` edges.           |
| 3    | 2.3        | [Negative] | [High]     | [Deterministic]   | When Head is a group, to filter out candidates that are normal functions.   |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When Head is a `professional or occupational group`.                       |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | When Head is a group, to find candidates that are abnormalities/diseases.  |
| 6    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | When Head is `temporal concept`, to find function/process candidates.      |
| 7    | 3.4        | [Positive] | [Medium]   | [Semantic]        | As a general structural signal when specific path patterns are not found.  |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when textual and structural signals are weak or ambiguous.   |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.3, 2.3) are powerful filters and should be applied first. High-confidence positive structural patterns (3.1) should follow. The remaining patterns address more specific cases or provide more general, lower-precision evidence. The General Knowledge pattern (4.1) is the ultimate fallback for semantic plausibility checks.

**Priority rationale:**

- **Rank 1 (P3.3):** This is a highly precise, deterministic negative filter based on a fundamental ontological distinction. It removes a common source of error.
- **Rank 2 (P3.1):** This structural path is an extremely strong positive predictor where it applies, as `associated_with` is a very close semantic neighbor to `occurs_in`.
- **Rank 3 (P2.3):** This is a highly precise negative textual rule that correctly identifies a common failure mode (confusing properties of individuals with properties of groups).
- **Rank 4 (P3.2):** A precise structural path for a specific but important Head type. Less general than P3.1 but very strong when applicable.
- **Rank 5 (P2.1):** The positive counterpart to P2.3. It has high confidence and broad applicability for group-based queries.
- **Rank 6 (P2.2):** A precise textual rule for a specific Head type (`temporal concept`), making it a specialized but important pattern.
- **Rank 7 (P3.4):** A good general-purpose structural signal, but as a threshold-based semantic pattern, it is less precise than deterministic path-based rules.
- **Rank 8 (P4.1):** This General Knowledge pattern is ranked last as it is the most abstract and requires external knowledge, serving as a final check for semantic coherence when other signals are inconclusive.