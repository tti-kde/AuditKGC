# Relation Analysis: `occurs_in`

## 1. Basic Properties

**Core Meaning:** The Head entity (a process, condition, or event) is found or happens within the context of the Tail entity (a group, location, time, or larger containing concept).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group

**Signal:** [Positive] — This is a positive signal because medical conditions and biological phenomena (common Heads) are frequently studied and reported in the context of the populations or groups they affect.

**Confidence:** [High] — The word "group" is a very specific and reliable indicator of a population context, which is a common type for a valid Tail in this relation.

**Verification Type:** [Deterministic] — This is a simple, unambiguous keyword match in the entity name.

**Verification Query:** Does the Tail's name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The substring "group" is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): "patient or disabled group" — Hard Negative contrast: The name of the hard negative `anatomical abnormality` does not contain the word "group".

**Rationale:** The `occurs_in` relation often describes the prevalence of a condition (Head) within a specific demographic or population (Tail). Entity names containing "group" explicitly denote such populations.

### Pattern 2.2: Tail is a Container Concept

**Signal:** [Positive] — This is a positive signal because processes, functions, and conditions often occur within the context of a larger system, process, or abstract concept.

**Confidence:** [Medium] — The keywords are strong indicators, but can sometimes be part of a more complex name that doesn't fit the container role. It is less specific than "group".

**Verification Type:** [Deterministic] — This is a keyword matching rule.

**Verification Query:** Does the Tail's name contain any of the following words: "concept", "process", "syndrome", or "area"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`temporal concept`): "temporal concept" — Hard Negative contrast: The name of the hard negative `cell function` does not contain any of the keywords ("concept", "process", "syndrome", "area").

**Rationale:** This pattern identifies Tails that represent abstract contexts (time), larger processes, or medical syndromes, which can serve as containers for the phenomena described by the Head entity. For example, a `pathologic function` (Head) can occur within a `disease or syndrome` (Tail).

### Pattern 2.3: Peer-Type Function/Process Exclusion

**Signal:** [Negative] — This is a negative signal because two entities of the same functional or process type are typically peers, not in a container-content relationship.

**Confidence:** [High] — When both Head and Tail are described as functions or processes, it's a strong indicator that they are sibling concepts rather than one occurring inside the other.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword check in both the Head and Tail names.

**Verification Query:** Does the Head's name contain "function" or "process", AND does the Tail's name also contain "function" or "process"?

**Where to Look:** The names of both the Head and Tail entities.

**Accept if:** The Head name contains "function" or "process", and the Tail name also contains "function" or "process".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): The Head is `molecular function` and the Tail is `cell function`. Both names contain "function". — Correct answer contrast: The correct answer `temporal concept` does not contain "function" or "process".

**Rationale:** A function does not typically "occur in" another function; they are more likely related by `process_of`, `precedes`, or `co-occurs_with`. This pattern effectively filters out hard negatives that are semantically too similar to the Head.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Structural Container

**Signal:** [Positive] — This is a positive signal because it indicates the Tail entity structurally serves the role of a container in the knowledge graph.

**Confidence:** [High] — The presence of `occurs_in_inv` edges is direct structural evidence that the Tail entity is a context in which other things are known to occur.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `occurs_in_inv` edge to any entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more `occurs_in_inv` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group`): `- occurs_in_inv -> \`\_\_acquired abnormality\`` — Hard Negative contrast: The hard negative `cell function` has no `occurs_in_inv` edges in its provided neighbor list.

**Rationale:** An entity that is a valid Tail for `occurs_in` is, by definition, a "container" of some sort. The most direct structural evidence for this role is the presence of existing `occurs_in_inv` edges, showing that other entities are already known to occur within it.

### Pattern 3.2: High Neighbor Overlap

**Signal:** [Negative] — This is a negative signal because a high degree of shared neighbors suggests the Head and Tail are semantically similar peers, not a phenomenon-in-context pair.

**Confidence:** [Medium] — This is a strong heuristic observed across the samples, but the specific threshold is an approximation. It's highly effective at filtering the provided hard negatives.

**Verification Type:** [Semantic] — This pattern relies on a numeric threshold (Jaccard similarity) which requires interpretation rather than a binary structural feature.

**Verification Query:** Is the Jaccard similarity of the common neighbors between the Head and the Tail greater than 0.5?

**Where to Check:** The "Common Neighbor Overlap (Jaccard)" value provided in the sample data.

**Accept if:** The Jaccard similarity value is greater than 0.5.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): For the query (`molecular function`, `occurs_in`, ?), the hard negative `cell function` has a "Common Neighbor Overlap (Jaccard): 0.833". — Correct answer contrast: The correct answer `temporal concept` has a "Common Neighbor Overlap (Jaccard): 0.107", which is not greater than 0.5.

**Rationale:** The `occurs_in` relation connects entities of different semantic types (e.g., a condition and a population). Entities with very high neighbor overlap are typically peers of the same type (e.g., two different functions, two different abnormalities), which are unlikely to be related by `occurs_in`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Phenomenon-in-Context Principle

**Signal:** [Positive] — This is a positive signal because it enforces the core semantic meaning of the relation.

**Confidence:** [Medium] — This principle is correct but requires semantic classification of entities, which can be ambiguous. It's most useful when more deterministic signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Can the Head entity be classified as a "phenomenon" (e.g., a process, event, condition, or abnormality) and the Tail entity be classified as a "context" (e.g., a population, location, time, or larger system)?

**Where to Apply:** The conceptual types of the Head and Tail entities, inferred from their names and descriptions.

**Accept if:** The Head is a type of phenomenon and the Tail is a type of context.

**Concrete Example:**
- For `[Positive]`: Principle: "The `occurs_in` relation connects a phenomenon to its context." — Correct answer type: For a Head like `injury or poisoning` (a phenomenon), a Tail like `population group` (a population context) is a valid pairing. — Hard Negative contrast: For the same Head, a Tail like `anatomical abnormality` is another phenomenon, not a context. They are peers and thus an unlikely `occurs_in` pair.

**Rationale:** This pattern captures the fundamental ontological constraint of the `occurs_in` relation. It provides a fallback reasoning mechanism when specific textual or structural patterns don't apply, and it explains *why* patterns like "High Neighbor Overlap" (Pattern 3.2) are negative signals (because high overlap implies same type, violating the phenomenon-in-context structure).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Negative] | High       | Deterministic     | First-pass filter to eliminate semantically similar hard negatives.        |
| 2    | 3.1        | [Positive] | High       | Deterministic     | When checking if a candidate is structurally suited to be a "container".   |
| 3    | 2.1        | [Positive] | High       | Deterministic     | When the Head is a condition/phenomenon and the Tail may be a population.  |
| 4    | 2.2        | [Positive] | Medium     | Deterministic     | When the Tail might be an abstract context, process, or system.            |
| 5    | 3.2        | [Negative] | Medium     | Semantic          | As a strong negative heuristic to disqualify candidates with high similarity. |
| 6    | 4.1        | [Positive] | Medium     | Semantic          | As a general semantic check, especially when other signals are ambiguous.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.3** is ranked first because it is a high-precision negative filter that effectively removes a large class of common hard negatives (semantic peers) based on a simple, deterministic check.
- **Pattern 3.1** is ranked second as it provides strong, direct structural evidence for a candidate's suitability as a "container" Tail, making it a highly reliable positive signal.
- **Patterns 2.1 and 2.2** are ranked next. They are high-precision, deterministic, positive signals based on keywords. Pattern 2.1 ("group") is slightly more precise than 2.2 ("concept", "process", etc.) but they are of similar utility.
- **Pattern 3.2** is ranked lower because, while effective, it is a heuristic based on a numeric threshold (`[Semantic]`) and is less precise than the direct structural or keyword matches above. It serves as a powerful secondary filter.
- **Pattern 4.1** is ranked last. It represents the core semantic principle but is the least deterministic and requires the most interpretation. It's the foundational logic that explains the other patterns and serves as a final check when other signals are weak or conflicting.