# Relation Analysis: `result_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a state, condition, or outcome that is a consequence of the Tail entity, which is typically a process, function, activity, or event.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Process or Function

**Signal:** [Positive] — The Tail of a `result_of` relation is the cause, which is typically a dynamic process, function, or activity.

**Confidence:** [Medium] — This pattern has high coverage across correct answers, but some entities that fit this pattern can also be hard negatives, indicating it's a strong but not definitive signal.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name.

**Verification Query:** Does the Tail's name contain any of the following substrings: "function", "process", "procedure", "activity", "behavior", or "effect"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the listed keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): The name "organ or tissue function" contains the keyword "function". — Hard Negative contrast: The name `acquired abnormality` (Hard Negative for query `(biologic function, result_of, ?)`) does not contain any of the keywords.

**Rationale:** The `result_of` relation connects a cause (Tail) to an effect (Head). In this biomedical context, causes are overwhelmingly processes, functions, or activities. Entity names often explicitly state this type, making it a reliable, high-coverage signal.

### Pattern 2.2: Tail is a Static Object or Abstract Concept

**Signal:** [Negative] — The cause of a biological result is a process or event, not a static object, substance, or abstract concept.

**Confidence:** [High] — This pattern reliably identifies entity types that are inappropriate as causes in this ontology. If a candidate matches, it is very likely incorrect.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords that denote entity types incompatible with being a causal process.

**Verification Query:** Does the Tail's name contain any of the following substrings: "device", "antibiotic", "sequence", or "concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the listed keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`medical device`): The name "medical device" contains the disqualifying keyword "device". — Correct answer contrast: The name `behavior` (a correct answer for the same query `(injury or poisoning, result_of, ?)`) does not contain any of the disqualifying keywords.

**Rationale:** This pattern acts as a strong negative filter. Entities like medical devices, antibiotics, nucleotide sequences, or abstract concepts are not themselves the dynamic processes that lead to results in this knowledge graph's schema. While they can be involved in causal chains (e.g., using a device causes an injury), the entity `medical device` itself represents a static object, not the action of using it.

### Pattern 2.3: Function-Function Hierarchy

**Signal:** [Positive] — This pattern identifies a common paradigm where a specific biological function is the result of a broader, higher-level function.

**Confidence:** [Medium] — When it applies, this signal is reliable. However, it only covers a subset of cases where both Head and Tail are explicitly named as functions.

**Verification Type:** [Deterministic] — This is a simple substring match on both the Head and Tail entity names.

**Verification Query:** Does the Head's name contain the substring "function" AND does the Tail's name also contain the substring "function"?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** Both the Head and Tail names contain the substring "function".

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): The Head `biologic function` and the Tail `organ or tissue function` both contain the keyword "function". — Hard Negative contrast: The name `congenital abnormality` (Hard Negative for the same query) does not contain "function".

**Rationale:** The data shows many valid `result_of` relationships exist between different levels of biological functions (e.g., molecular, cellular, tissue, organism). This pattern captures these hierarchical dependencies, where one function is described as an outcome of another.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Action or Procedure

**Signal:** [Positive] — This pattern identifies candidates that are explicit actions or procedures, which are a common type of cause for a `result_of` relation.

**Confidence:** [High] — Entities representing procedures or activities have a distinct structural profile. If a candidate exhibits this profile, it is a strong candidate for being a cause (Tail).

**Verification Type:** [Semantic] — The pattern checks for the presence of any edge from a set of "action" relations, which requires semantic interpretation of the edge types.

**Verification Query:** Does the Tail have any outgoing edges with relation types such as `treats`, `prevents`, `diagnoses`, `measures`, or `analyzes`?

**Where to Check:** The outgoing neighbors of the Tail candidate entity.

**Accept if:** The Tail entity has at least one outgoing edge with one of the specified relation types.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): The entity `therapeutic or preventive procedure` has an outgoing edge `- treats -> `acquired abnormality``. — Hard Negative contrast: The entity `experimental model of disease` (Hard Negative for the same query `(congenital abnormality, result_of, ?)`) does not have outgoing edges of these "action" types; its edges are `affects`, `complicates`, etc.

**Rationale:** Entities that represent procedures (diagnostic, therapeutic, laboratory) or activities are defined by the actions they perform. These actions are represented by specific outgoing relations like `treats`, `measures`, etc. The presence of these relations is a strong structural indicator that the candidate is a causal agent (a valid Tail).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Causal Type Mismatch

**Signal:** [Negative] — This pattern enforces the fundamental directionality of causality: processes cause states, not the other way around.

**Confidence:** [High] — This is a strong domain-based constraint. A violation of this expected causal flow is a reliable indicator that the candidate is incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head entity a type of process or activity, while the Tail entity is a type of static state or condition?

**Where to Apply:** The entity names and definitions, interpreted through the lens of biomedical causality.

**Accept if:** The Head entity type is a process/function/activity (e.g., contains "procedure", "function", "activity") and the Tail entity type is a state/condition (e.g., contains "abnormality", "attribute", "injury", "disease").

**Concrete Example:**
- For `[Negative]`: Principle: "Processes cause states, not vice-versa." — Hard Negative type: A candidate like `acquired abnormality` for the query `(biologic function, result_of, ?)` represents a state being the cause of a process. This inverts the typical causal relationship. — Correct answer contrast: A correct relationship like `(acquired abnormality, result_of, disease or syndrome)` follows the correct pattern of a process/state (disease) causing a resulting state (abnormality).

**Rationale:** The `result_of` relation implies a causal link from Tail to Head. In the biomedical domain, there is a strong convention that dynamic processes, functions, and events cause static states, conditions, and abnormalities. This pattern uses this domain principle to disqualify candidates that would invert this causal arrow.

### Pattern 4.2: Hierarchical Specificity

**Signal:** [Positive] — This pattern leverages the hierarchical organization of biological systems, where specific, lower-level phenomena are often the result of broader, higher-level processes.

**Confidence:** [Medium] — This reasoning is sound for many biological hierarchies but can be complex to apply and may have exceptions. It is best used when simpler patterns are inconclusive.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on domain knowledge, does the Tail entity represent a broader, higher-level, or more encompassing biological context from which the Head entity could emerge?

**Where to Apply:** Entity names and definitions, particularly for entities describing functions, processes, or organizational levels.

**Accept if:** The Tail describes a system or process that is organizationally "above" or more general than the Head (e.g., organism-level vs. cellular-level, biological process vs. molecular event).

**Concrete Example:**
- For `[Positive]`: Principle: "Functions at lower levels of organization are the result of processes at higher levels." — Correct answer type: For the query `(molecular function, result_of, ?)`, a candidate like `biologic function` is a good fit. A specific molecular event is the mechanistic result of a broader biological function. — Hard Negative contrast: The inverse, `(biologic function, result_of, molecular function)`, is less likely to be the primary relationship. While a single molecular event can influence a whole biological function, the function itself is an emergent property of many such events, not the result of a single one.

**Rationale:** This pattern captures a common mode of explanation in biology. When a specific event or function (Head) is the `result_of` a broader process (Tail), it reflects a valid causal hierarchy. This provides a useful signal when textual or simple structural patterns are insufficient, especially for distinguishing directions in function-to-function relationships.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | As a primary filter to exclude candidates that are static objects or concepts. |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | As a primary filter to exclude candidates that invert the causal flow.        |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | To identify strong candidates that are explicitly defined as actions/procedures. |
| 4    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | To identify relationships within a clear function-to-function hierarchy.       |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | As a broad-coverage signal for identifying process-like or function-like causes. |
| 6    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a fallback to reason about hierarchical relationships when other signals are weak. |

**Application order:** Apply patterns top-down. The highest-ranked patterns are high-precision negative filters to quickly prune the candidate space. Following these are high-precision positive patterns that identify specific, reliable types of causal relationships. The lower-ranked patterns provide broader coverage with less precision and are best used to score remaining candidates or as confirmatory evidence.

**Priority rationale:**

- **Rank 1 (Pattern 2.2)** and **Rank 2 (Pattern 4.1)** are ranked first because they are high-confidence negative filters. They are very precise and can efficiently eliminate large classes of incorrect candidates based on fundamental type or causal mismatches.
- **Rank 3 (Pattern 3.1)** is the highest-ranked positive pattern because it identifies a structurally distinct and causally unambiguous class of Tail entities (actions/procedures), making it very reliable when it fires.
- **Rank 4 (Pattern 2.3)** is ranked next. It is also a precise positive pattern, but its scope is limited to the specific case of function-to-function hierarchies, making it less broadly applicable than 3.1.
- **Rank 5 (Pattern 2.1)** is a general-purpose positive pattern with wide coverage. It is ranked below the more specific patterns because its breadth comes at the cost of precision; it can occasionally fire on hard negatives.
- **Rank 6 (Pattern 4.2)** is ranked last because it requires the most abstract domain reasoning. It serves as a valuable tool for resolving ambiguity in complex cases (like function hierarchies) but is less direct and more open to interpretation than the other patterns.