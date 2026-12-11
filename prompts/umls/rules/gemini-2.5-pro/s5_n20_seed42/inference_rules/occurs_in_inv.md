# Relation Analysis: `occurs_in_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity, which is typically a disease, process, or condition, is known to happen within the context of the Head entity, which is often a population group or another medical condition.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Normal Function

**Signal:** [Negative] — This signal identifies candidates that are normal functions or processes, which are semantically incompatible with the `occurs_in` relation that typically describes pathological or abnormal events.

**Confidence:** [High] — The distinction between a normal function and a pathological condition is fundamental in the biomedical domain and a reliable reason for exclusion.

**Verification Type:** [Semantic] — This requires interpreting entity names to distinguish between normal processes (e.g., "physiologic function") and pathological ones (e.g., "pathologic function").

**Verification Query:** Does the Tail's name or definition indicate it is a normal or neutral biological, physiological, or mental function or process?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains keywords like "function" or "process" without a pathological qualifier (e.g., "dys-", "patho-", "ab-").

**Concrete Example:**
- Hard Negative (`biologic function`): "biologic function" — The name itself indicates a normal, non-pathological process.
- Correct answer contrast: The name of the correct answer `pathologic function` contains the explicit qualifier "pathologic", distinguishing it from a normal function.

**Rationale:** The `occurs_in` relation in this knowledge graph is consistently used to link abnormal or pathological conditions to their context. Normal functions, while they do "occur", are described by other relations and are out of scope for this one.

### Pattern 2.2: Tail is a Pathological Condition

**Signal:** [Positive] — This pattern identifies candidates that are diseases, disorders, abnormalities, or other pathological conditions, which are the expected type for this relation.

**Confidence:** [High] — The vast majority of correct answers are explicitly pathological or abnormal conditions, making this a very reliable positive signal.

**Verification Type:** [Semantic] — It requires interpreting the meaning of words like "abnormality", "dysfunction", and "disease" as indicators of a pathological state.

**Verification Query:** Does the Tail's name or definition indicate it is a disease, disorder, abnormality, injury, or pathological process?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains keywords such as "abnormality", "dysfunction", "disease", "syndrome", "injury", "poisoning", "neoplastic", or "pathologic".

**Concrete Example:**
- Correct answer (`acquired abnormality`): "acquired abnormality" — The name explicitly contains the keyword "abnormality".
- Hard Negative contrast: The name of the hard negative `biologic function` lacks any pathological keywords and instead suggests a normal process.

**Rationale:** The `occurs_in_inv` relation connects a context (Head) to a condition that happens within it (Tail). In this biomedical context, the conditions are overwhelmingly pathological. This pattern directly checks for that semantic type.

---

## 3. Structural Patterns

### Pattern 3.1: Exclude Isa Hierarchy

**Signal:** [Negative] — This pattern prevents the inference of an `occurs_in` relationship between an entity and its direct parent or child in a taxonomic (`isa`) hierarchy.

**Confidence:** [High] — `isa` and `occurs_in` represent fundamentally different types of relationships (taxonomic vs. contextual/contingent). Their co-occurrence between the same two entities is semantically incoherent.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Does an `isa` edge exist between the Head and the Tail candidate in either direction?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** An edge `(Head, isa, Tail)` or `(Tail, isa, Head)` is found.

**Concrete Example:**
- Hard Negative (`group`): For the query `(family group, occurs_in_inv, ?)`, the entity dictionary for `family group` shows: `- isa -> \`group\``. This is an `(Head, isa, Tail)` link.
- Correct answer contrast: For the same query, correct answers like `congenital abnormality` do not have any `isa` relationship with the head `family group`.

**Rationale:** A condition "occurs in" a population; a specific group does not "occur in" its general category. This pattern uses the `isa` link to detect and exclude such nonsensical taxonomic assertions.

### Pattern 3.2: Proxy Relation `diagnoses`

**Signal:** [Positive] — The existence of a `(Head, diagnoses, Tail)` edge is a strong indicator that the Tail condition is relevant to the Head group.

**Confidence:** [Medium] — While not a direct entailment, if a professional group diagnoses a condition, it strongly implies the condition "occurs" in the population they are associated with. Its confidence is medium because it's a proxy, not a direct proof.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, diagnoses, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains the entry `diagnoses -> Tail`.

**Concrete Example:**
- Correct answer (`neoplastic process`): For the query `(professional or occupational group, occurs_in_inv, ?)`, the entity dictionary for `professional or occupational group` shows: `- diagnoses -> \`neoplastic process\``.
- Hard Negative contrast: For the same query, the hard negative `acquired abnormality` is not listed as being diagnosed by `professional or occupational group` in the provided data.

**Rationale:** The `diagnoses` relation provides a concrete, structural link between a professional group and a specific pathology. This serves as a strong, domain-specific proxy for the more general `occurs_in` relationship.

### Pattern 3.3: Tail has `occurs_in` edges

**Signal:** [Positive] — This pattern verifies that a candidate entity is of the correct "structural type" to be a Tail for this relation.

**Confidence:** [Medium] — A candidate having existing `occurs_in` edges shows it can participate in this type of relation, which is a good heuristic. However, it doesn't guarantee this specific instance is correct.

**Verification Type:** [Deterministic] — This is a direct check of the Tail's neighbor list for a specific edge type.

**Verification Query:** Does the Tail candidate have any outgoing `occurs_in` edges to other entities in the graph?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one `occurs_in -> Z` edge, where Z is any entity.

**Concrete Example:**
- Correct answer (`congenital abnormality`): The entity dictionary for `congenital abnormality` shows several outgoing `occurs_in` edges, such as: `- occurs_in -> \`age group\``.
- Hard Negative contrast: The entity dictionary for the hard negative `biologic function` does not list any outgoing `occurs_in` edges.

**Rationale:** Entities that represent conditions or processes are structurally characterized by having `occurs_in` relationships. A candidate lacking this structural feature is less likely to be a valid condition that can "occur in" the Head entity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: General Type Compatibility

**Signal:** [Positive] — This pattern uses domain knowledge to confirm that the Head and Tail are of compatible semantic types for this relation.

**Confidence:** [High] — This captures the core meaning of the relation, which is a very reliable principle, though its application requires domain understanding.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a type of pathological process or condition, and is the Head a type of population, location, or broader medical context where that condition could plausibly occur?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general biomedical domain knowledge.

**Accept if:** The Tail represents a pathological or abnormal state/process, and the Head represents a valid context (e.g., a demographic group, a physiological system, another co-morbid condition) for that state/process.

**Concrete Example:**
- Principle: "Pathological conditions occur in specific populations or contexts."
- Correct answer type: A `Tail` like `injury or poisoning` is a known class of medical conditions. A `Head` like `age group` is a standard demographic context. It is a core principle of epidemiology that the incidence of injuries can be analyzed across age groups.
- Hard Negative contrast: A `Tail` like `physiologic function` represents a normal process. While it occurs in a context, the `occurs_in` relation in this KG is reserved for pathologies. A normal function occurring in a population group would be described by a different relationship type.

**Rationale:** This pattern formalizes the fundamental domain understanding of the relation: that pathological events happen in specific contexts. It serves as a powerful semantic check, especially when more direct textual or structural signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out semantically invalid `isa` relationships. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply to filter candidates that are normal functions, not pathologies.     |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When Head is a professional group, check for this high-precision proxy.    |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | Core positive signal: check if the candidate is a pathological condition.  |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Check if the candidate is of the right structural type (has `occurs_in` edges). |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | Fallback check for general semantic compatibility of Head/Tail types.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is a highly precise, deterministic negative filter. An `isa` relationship is a definitive exclusion, so it should be checked first to quickly eliminate a class of incorrect candidates.
- **Rank 2 (Pattern 2.1):** This is a strong semantic negative filter. Identifying a candidate as a normal function is a reliable way to disqualify it, complementing the structural `isa` check.
- **Rank 3 (Pattern 3.2):** This is a very specific, high-precision positive pattern. Although its coverage is limited to certain Head types, when it fires, it provides strong evidence. It is ranked above more general patterns due to its precision.
- **Rank 4 (Pattern 2.2):** This is the primary positive textual pattern, identifying the correct semantic type for the Tail. It has broad coverage and high confidence.
- **Rank 5 (Pattern 3.3):** This structural pattern serves as a good heuristic or confirmation. It checks if a candidate is "structurally plausible" but is less direct than the patterns above it.
- **Rank 6 (Pattern 4.1):** This general knowledge pattern is the ultimate fallback, relying on domain understanding when more concrete signals are unavailable. It is ranked last because it is the least automatable and most subjective, intended to guide reasoning when other patterns fail.