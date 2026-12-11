# Relation Analysis: `occurs_in`

## 1. Basic Properties

**Core Meaning:** The Head entity, a phenomenon such as a disease, abnormality, or biological function, is observed or takes place within the context of the Tail entity, which is typically a population, group, or broader condition.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "group"

**Signal:** [Positive] — The word "group" in the Tail's name explicitly indicates it is a population, which is a primary context for the `occurs_in` relation.

**Confidence:** [High] — This is a strong, literal signal for a major class of correct answers.

**Verification Type:** [Deterministic] — This pattern relies on a simple, unambiguous substring match in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The substring "group" is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): "family group" — Hard Negative contrast: For the query `(injury or poisoning, occurs_in, ?)`, the hard negative `anatomical abnormality` does not contain the word "group".

**Rationale:** In this knowledge graph, phenomena like diseases and injuries are often described as occurring in specific populations. The word "group" is a reliable and explicit marker for entities representing these populations.

### Pattern 2.2: Sibling Function/Process Name Match

**Signal:** [Negative] — This pattern identifies when the Head and Tail are peer-level processes or functions, which typically do not have an `occurs_in` relationship with each other.

**Confidence:** [High] — This is a very effective filter for hard negatives in queries where the head is a function or process, as these are often confused with other functions/processes by embedding models.

**Verification Type:** [Deterministic] — The pattern is a straightforward check for keywords in both entity names.

**Verification Query:** Does the Head's entity name contain "function" or "process", AND does the Tail's entity name also contain "function" or "process"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head's name contains "function" or "process", and the Tail's name also contains "function" or "process".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): For the query `(molecular function, occurs_in, ?)`, the Head name "molecular function" contains "function" and the hard negative Tail name "cell function" also contains "function". — Correct answer contrast: The correct answer `temporal concept` does not contain "function" or "process", so the pattern does not fire.

**Rationale:** The `occurs_in` relation typically connects a phenomenon to a broader context (like a population or time), not to another phenomenon of the same type and granularity. Two entities both described as a "function" or "process" are likely peers, and one does not "occur in" the other in this relational sense.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Container via `occurs_in_inv`

**Signal:** [Positive] — The existence of an `occurs_in_inv` edge on the Tail entity proves that it is a "container" type entity, making it a plausible candidate for the `occurs_in` relation.

**Confidence:** [High] — This is a direct structural confirmation of the Tail's role in the knowledge graph's ontology for this specific relation.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of a specific edge type in the graph.

**Verification Query:** Does the Tail entity have at least one outgoing `occurs_in_inv` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one `- occurs_in_inv ->` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`temporal concept`): `- occurs_in_inv -> \`cell function\`` — Hard Negative contrast: The hard negative `cell function` (for the query `(molecular function, occurs_in, ?)`), has no outgoing `occurs_in_inv` edges. Its dictionary entry shows `occurs_in -> temporal concept`, which is the wrong direction.

**Rationale:** If an entity `T` is already known to be a context where something else occurs (i.e., an edge `(X, occurs_in, T)` exists, which is stored as `T` having an `occurs_in_inv -> X` edge), then `T` is established as a valid "container" entity. This makes it a highly probable candidate for other `occurs_in` relations.

### Pattern 3.2: `associated_with` Path Exists

**Signal:** [Positive] — The `associated_with` relation often captures a similar, though perhaps less specific, connection between a phenomenon and a population, making its presence a strong indicator for `occurs_in`.

**Confidence:** [High] — This pattern identifies a strong correlation between two relation types, which is a reliable structural signal when present.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge between the Tail and the Head.

**Verification Query:** Does an edge `(Tail, associated_with, Head)` exist in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an edge `associated_with -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group`): For the query `(anatomical abnormality, occurs_in, ?)`, the candidate `population group` has the edge `- associated_with -> \`anatomical abnormality\``. — Hard Negative contrast: The hard negative `disease or syndrome` does not have an `associated_with` edge pointing to `anatomical abnormality`.

**Rationale:** The `associated_with` relation between a population/group and a disease/abnormality is a strong indicator of an epidemiological link. The `occurs_in` relation formalizes this link. Therefore, finding an existing `(Tail, associated_with, Head)` edge is strong evidence for inferring `(Head, occurs_in, Tail)`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Epidemiological or Pathological Context

**Signal:** [Positive] — This pattern uses domain knowledge to verify that the Head-Tail pairing is logical, where a specific phenomenon occurs within a broader, valid context.

**Confidence:** [Medium] — This relies on a correct interpretation of entity types, which is generally reliable but less certain than deterministic structural or textual patterns. It's most useful when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biomedical perspective, is the Head a specific phenomenon (e.g., disease, abnormality, function) and is the Tail a valid context in which that phenomenon is studied or observed (e.g., a population, a broader disease state)?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Tail represents a valid epidemiological, temporal, or pathological context for the Head phenomenon.

**Concrete Example:**
- For `[Positive]`: Principle: "Pathological functions are constituent parts of a disease or syndrome." — Correct answer type: `disease or syndrome` is a valid pathological context for a `pathologic function` to occur in. — Hard Negative contrast: `geographic area` is a locational context, but this KG's `occurs_in` relation is used for biological/population contexts, not geographical ones. The `associated_with` relation appears to be used for geography instead.

**Rationale:** This pattern formalizes the core meaning of the relation. A phenomenon `occurs_in` a context, not in another peer-level phenomenon. This helps distinguish valid containers (like `disease or syndrome` for `pathologic function`) from invalid ones (like `cell function` for `molecular function`) and distinguishes population contexts from geographical ones, which seem to be handled by a different relation in this KG.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; checks if the Tail is a structurally confirmed "container".        |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always; provides a strong negative signal to filter out invalid candidates. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always; checks for a highly correlated structural path.                    |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; a very reliable textual signal for population-based answers.       |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | When deterministic patterns are absent or ambiguous, to verify semantic fit. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it provides direct, structural evidence that the candidate Tail serves the exact role required by the `occurs_in` relation's inverse, making it the most precise and reliable signal.
- **Pattern 2.2** is ranked second because it is a high-precision negative filter. Eliminating obviously incorrect candidates early is highly valuable. It effectively prunes the search space, especially for function/process queries.
- **Pattern 3.2** is ranked third. It's another high-precision structural signal that leverages the semantic overlap between `occurs_in` and `associated_with`, indicating a strong, pre-existing link.
- **Pattern 2.1** is ranked fourth. While highly precise, it has less coverage than the structural patterns, as it only applies to tails explicitly named "group". It's a very strong signal when it fires.
- **Pattern 4.1** is ranked last. It is the most general pattern, relying on semantic interpretation. It serves as a crucial fallback to ensure candidates make sense from a domain perspective when more explicit textual or structural signals are not available.