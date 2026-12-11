# Relation Analysis: `evaluation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an evaluation, assessment, or measurement of the Head. This means the Head is the subject being evaluated, and the Tail is the concept representing the evaluation itself (e.g., a finding, a test result, or a qualitative assessment).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Function, Process, or Condition

**Signal:** [Negative] — This pattern identifies candidates that are peers of the Head, rather than evaluations of it.

**Confidence:** [High] — This is a very strong and reliable signal for disqualifying the most common type of hard negatives.

**Verification Type:** [Semantic] — It requires interpreting the meaning of the entity's name and definition to classify it as a function, process, or condition.

**Verification Query:** Does the Tail's name or definition indicate it is a function, process, behavior, dysfunction, disease, or syndrome?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "function", "process", "behavior", "dysfunction", "syndrome", "disease", or its definition describes a biological, mental, or social process or state.

**Concrete Example:**
- Hard Negative (`pathologic function`): "pathologic function" — The name itself indicates it is a function, which is a subject of evaluation, not an evaluation itself.
- Correct answer contrast: The name of the correct answer `finding` does not describe a function or process; it describes an observation or result.

**Rationale:** An entity that is itself a function, process, or condition is typically the *subject* of an evaluation, not the evaluation itself. Therefore, if the Tail candidate fits this description, it is highly unlikely to be the correct answer for `evaluation_of_inv`.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `evaluation_of` Edges

**Signal:** [Positive] — This is direct structural evidence that the candidate entity is used to evaluate other entities.

**Confidence:** [High] — The presence of outgoing `evaluation_of` edges is a near-definitive marker for an "evaluation" type entity.

**Verification Type:** [Deterministic] — This is a direct check of the candidate's neighbor list for a specific edge type.

**Verification Query:** Does the Tail have any outgoing `evaluation_of` edges in its neighbor list?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the form `evaluation_of -> [some entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding`): `- evaluation_of -> biologic function` — Hard Negative contrast: The dictionary entry for `individual behavior` shows no outgoing `evaluation_of` edges.

**Rationale:** By definition, the relation `(Tail, evaluation_of, Head)` must hold. Therefore, a correct Tail entity must be the source of `evaluation_of` edges. Candidates lacking such edges are structurally inconsistent with the relation's meaning.

### Pattern 3.2: Tail Evaluates a Hypernym or Related Type of the Head

**Signal:** [Positive] — This pattern verifies that the Tail's evaluation capabilities are applicable to the Head's general type.

**Confidence:** [Medium] — This is a powerful refinement for Pattern 3.1, but it relies on the completeness of `isa` hierarchies in the graph.

**Verification Type:** [Semantic] — It requires comparing the target of the Tail's `evaluation_of` edge with the Head's type, which may involve traversing `isa` links.

**Verification Query:** Does the Tail have an outgoing `evaluation_of` edge to an entity `X`, where `X` is a known hypernym (superclass) of the Head?

**Where to Check:** The Tail's `evaluation_of` neighbors and the Head's `isa` neighbors.

**Accept if:** The Tail has an edge `evaluation_of -> X` and the Head has an edge `isa -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`finding` for head `mental process`): `finding` has `- evaluation_of -> biologic function`, and the `mental process` entity has `- isa -> biologic function`. The types are compatible. — Hard Negative contrast: For the query (`social behavior`, `evaluation_of_inv`, `finding`), `finding` evaluates `biologic function`, but `social behavior` is not a `biologic function` (it `isa -> behavior`), so the types are incompatible.

**Rationale:** An evaluation (Tail) is valid for a subject (Head) only if that evaluation is designed for the general category to which the subject belongs. This pattern checks for this type-compatibility using the graph structure, providing a more nuanced signal than simply checking for the existence of an `evaluation_of` edge.

### Pattern 3.3: Disqualify Functional Peer Relationships

**Signal:** [Negative] — The presence of a functional or hierarchical relationship indicates the Tail is a peer of the Head, not a meta-level evaluation.

**Confidence:** [Medium] — This is a precise negative signal when it fires, but its coverage depends on which relationships already exist in the graph.

**Verification Type:** [Deterministic] — It involves checking for the existence of specific edge types between the Head and the Tail.

**Verification Query:** Does an edge already exist between the Head and the Tail with a relation type from the set {`process_of`, `result_of`, `affects`, `isa`, `co-occurs_with`, `precedes`} or their inverses?

**Where to Check:** The "Existing relations with Head" field in the sample cases, or the Head's full neighbor list.

**Accept if:** An edge with one of the specified relation types exists between the Head and the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome` for head `mental process`): The sample data shows existing relations `[result_of, process_of, affects, ...]`. The presence of `result_of`, `process_of`, or `affects` fires this negative pattern. — Correct answer contrast: For the correct answer `finding`, the only existing relation is `manifestation_of_inv`, which is not in the disqualifying set.

**Rationale:** If the Tail is already related to the Head as a peer process, a cause/effect, or through a direct class hierarchy, it occupies a different role in the ontology. Such entities describe the domain itself, whereas `evaluation_of` describes meta-knowledge about the domain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Mismatch

**Signal:** [Negative] — This pattern fires if the Head and Tail belong to the same fundamental category, which is inconsistent with an evaluation relationship.

**Confidence:** [Medium] — This provides a robust fallback when textual or structural signals are sparse, by reasoning about the real-world nature of the entities.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity of the same fundamental ontological category as the Head entity (e.g., both are biological processes, both are human activities)?

**Where to Apply:** Entity names and definitions, reasoning about their real-world meaning.

**Accept if:** The Head and Tail belong to the same general class of real-world concepts, such as 'biological function', 'disease', 'human activity', etc.

**Concrete Example:**
- For `[Negative]`: Principle: "An evaluation is a meta-concept about a subject; it cannot be the same type of thing as the subject." — Hard Negative type: For a query where the Head is `cell function` (a biological function), a candidate like `pathologic function` (another biological function) creates a category match, which is a negative signal. — Correct answer contrast: A candidate like `laboratory or test result` is an 'observation' or 'datum', which is a different ontological category from a 'biological function'.

**Rationale:** This pattern captures the core meaning that an evaluation is conceptually distinct from the thing being evaluated. It serves as a general principle to disqualify candidates that are peers of the head, especially when specific structural links (Pattern 3.3) or textual keywords (Pattern 2.1) are absent.

### Pattern 4.2: Domain Compatibility of Evaluation

**Signal:** [Positive] — This pattern helps select the most appropriate type of evaluation for a given subject domain.

**Confidence:** [Medium] — This is useful for tie-breaking between multiple plausible evaluation-type candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the type of evaluation represented by the Tail appropriate for the domain of the Head (e.g., social science vs. natural science)?

**Where to Apply:** Entity names and definitions, reasoning about their domains.

**Accept if:** The evaluation type (Tail) matches the subject domain (Head). Specifically, if the Head is a social/behavioral activity, the Tail should be a conceptual/qualitative assessment. If the Head is a biological/medical phenomenon, the Tail should be an empirical finding, symptom, or test result.

**Concrete Example:**
- For `[Positive]`: Principle: "The method of evaluation must be appropriate to the subject matter." — Correct answer type: For Head `social behavior`, the Tail `qualitative concept` is appropriate because social sciences use qualitative methods. For Head `cell function`, the Tail `laboratory or test result` is appropriate because cell biology uses lab tests. — Hard Negative contrast: For Head `social behavior`, a Tail like `laboratory or test result` is generally inappropriate. For Head `cell function`, `qualitative concept` is generally too abstract.

**Rationale:** This pattern refines the search by ensuring the specific *kind* of evaluation is semantically compatible with the specific *kind* of subject. It is particularly useful for resolving ambiguity when multiple valid-looking evaluation-type entities are candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to prune candidates that are functions/processes.       |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Primary filter to identify valid "evaluation" type entities.               |
| 3    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to prune candidates with existing functional peer relationships.      |
| 4    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Apply to check type-compatibility between the evaluation and the subject.  |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Use to tie-break between different valid evaluation types (e.g., qualitative vs. lab result). |
| 6    | 4.1        | [Negative] | [Medium]   | [Semantic]        | General fallback to check for ontological peer relationships.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a highly precise negative filter that eliminates the most common and difficult hard negatives (semantic peers) based on their identity.
- **Pattern 3.1** is ranked second as a high-confidence, deterministic positive filter. It quickly identifies all plausible candidates based on the core structural definition of the relation.
- **Pattern 3.3** is ranked third. It's another precise negative filter, using existing graph structure to disqualify peers, complementing Pattern 2.1.
- **Pattern 3.2** is ranked fourth because it provides crucial nuance. After identifying potential evaluation-type entities, it checks if they are applicable to the Head's specific category, enabling fine-grained discrimination.
- **Pattern 4.2** and **4.1** are ranked last as they rely on general domain knowledge. They are essential fallbacks for resolving ambiguity (4.2) or when structural/textual signals are weak (4.1), but KG-observable evidence is preferred.