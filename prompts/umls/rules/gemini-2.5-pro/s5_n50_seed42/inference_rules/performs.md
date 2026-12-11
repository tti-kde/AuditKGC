# Relation Analysis: `performs`

## 1. Basic Properties

**Core Meaning:** The Head (a group of people) carries out, engages in, or executes the Tail (an activity, behavior, or procedure).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity/Process

**Signal:** [Positive] — This pattern identifies that the candidate is of the correct semantic type (an action) to be the object of the `performs` relation.

**Confidence:** [High] — All correct answers are activities, behaviors, or procedures, and this is often indicated in their names.

**Verification Type:** [Semantic] — This requires interpreting the name to identify the concept of an action, not just matching a literal string.

**Verification Query:** Does the Tail's name or description contain keywords like 'activity', 'procedure', 'behavior', 'technique', or 'process', indicating it is an action that can be performed?

**Where to Look:** The Tail entity name and description.

**Accept if:** The name or description contains words indicating it is an action or process.

**Concrete Example:**
- For `[Positive]`: Correct answer (`daily or recreational activity`): "Recreation is an activity of leisure..." — Hard Negative contrast: The name `professional or occupational group` does not contain activity-related keywords; it denotes a collection of people, not an action.

**Rationale:** The `performs` relation connects an actor to an action. This pattern verifies that the Tail entity is, in fact, an action. This is a fundamental type constraint for the relation.

### Pattern 2.2: Tail is Not a Group

**Signal:** [Negative] — This pattern identifies candidates that are of the wrong semantic type (a group of actors, rather than an action).

**Confidence:** [High] — A group cannot "perform" another group; this indicates a type mismatch. This is a very reliable disqualifier.

**Verification Type:** [Deterministic] — This is a simple, unambiguous check for the substring "group" in the entity name.

**Verification Query:** Does the Tail's name contain the word 'group'?

**Where to Look:** The Tail entity name.

**Accept if:** The entity name contains the substring "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`population group`): "population group" — Correct answer contrast: The name `behavior` does not contain the word "group". This pattern correctly fires on hard negatives like `population group`, `professional or occupational group`, and `family group` across multiple sample cases.

**Rationale:** The Head of the `performs` relation is a group. The Tail must be an activity. If the Tail candidate is also a group, it violates the fundamental semantics of the relation. This is a powerful and precise negative filter.

### Pattern 2.3: Tail is Not a Static Object or Location

**Signal:** [Negative] — This pattern disqualifies candidates that are static physical entities or locations, which cannot be "performed".

**Confidence:** [Medium] — While generally reliable, some abstract concepts might be difficult to classify. However, for clear cases like anatomical parts or geographic areas, it is a strong negative signal.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to understand its fundamental type.

**Verification Query:** Does the Tail's name or description identify it as a physical object, anatomical part, or geographic area?

**Where to Look:** The Tail entity name and description.

**Accept if:** The candidate is identified as a static physical entity, anatomical structure, or location.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical structure`): "Standard anatomical terms of location deal unambiguously with the anatomy of animals..." — Correct answer contrast: The entity `research activity` is an action, not a static object, as implied by its name.

**Rationale:** The verb "to perform" implies an action, process, or behavior. Static entities like objects, body parts, or places cannot be performed. This pattern enforces this basic semantic constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Performable by a Group

**Signal:** [Positive] — The existence of an incoming `performs_inv` edge structurally confirms that the candidate entity is the type of thing that can be performed by a group.

**Confidence:** [High] — This is direct evidence from the graph that the candidate fits the role of the Tail in a `performs` relation, even if the specific link to the query Head is missing.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have any incoming edges of the type `performs_inv`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains at least one `performs_inv -> [some_entity]` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- performs_inv -> \`age group\`` — Hard Negative contrast: The entity `professional or occupational group` has outgoing `performs` edges, but its neighbor list shows no incoming `performs_inv` edges, indicating it is an actor, not an action.

**Rationale:** The `performs_inv` relation is the inverse of `performs`. If an entity has an incoming `performs_inv` link, it means that in some other triple, it serves as the object of a `performs` relation. This is extremely strong evidence that it is an "activity" type.

### Pattern 3.2: Tail is an `activity` Sub-type

**Signal:** [Positive] — An `isa -> activity` edge provides strong ontological evidence that the candidate is of the correct semantic category.

**Confidence:** [High] — This pattern leverages the graph's explicit type hierarchy to confirm the candidate's nature as an activity.

**Verification Type:** [Deterministic] — This is a direct check for a specific `isa` edge in the candidate's neighbor list.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `activity`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains the edge `isa -> 'activity'`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- isa -> \`activity\`` — Hard Negative contrast: The entity `geographic area` has the edge `- isa -> \`spatial concept\``, which is the wrong type.

**Rationale:** The graph's ontology explicitly categorizes entities. If a candidate is a subtype of `activity`, it is by definition the correct kind of entity to be the Tail of a `performs` relation. This is more specific and reliable than keyword matching.

### Pattern 3.3: Co-occurrence with `exhibits`

**Signal:** [Positive] — The `exhibits` relation appears to be a specific type of `performs` for behaviors, making its existence a strong predictor.

**Confidence:** [High] — In all sample cases where this pattern could apply (i.e., for the candidate `behavior`), the existence of an `(Head, exhibits, Tail)` edge correlates perfectly with the correctness of `(Head, performs, Tail)`.

**Verification Type:** [Deterministic] — This is a direct check for an existing edge between the Head and the candidate Tail.

**Verification Query:** Does an edge `(Head, exhibits, Tail)` already exist in the graph?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge `exhibits -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior` for query `(family group, performs, ?)`): The `family group` entity has the edge `- exhibits -> \`behavior\``. — Hard Negative contrast: No hard negatives have an existing `exhibits` link from the head entity.

**Rationale:** Some relations in a knowledge graph have strong correlations or hierarchical relationships. The data suggests that `exhibits` is a sub-relation or a very strong correlate of `performs`. When this edge exists, it provides high-confidence evidence for the more general `performs` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Activity-Group Specialization Match

**Signal:** [Positive] — This pattern provides a positive signal when the complexity of the activity aligns with the nature of the group.

**Confidence:** [Medium] — This reasoning requires semantic interpretation of both the Head and Tail and is not based on explicit graph signals, but it is crucial for resolving ambiguities that other patterns cannot.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail an activity that requires a level of specialization (general vs. technical) consistent with the nature of the Head group?

**Where to Apply:** The names and descriptions of the Head and Tail entities. Compare general-purpose groups (like `family group`) with specialized groups (like `professional or occupational group`) against general activities (like `behavior`) and specialized activities (like `laboratory procedure`).

**Accept if:** A general group is paired with a general activity, OR a specialized group is paired with an activity that matches its specialization.

**Concrete Example:**
- For `[Positive]`: Principle: "Specialized, technical activities are performed by professional/occupational groups, while general activities can be performed by any group." — Correct answer type: The pairing `(professional or occupational group, performs, laboratory procedure)` is logical, as a professional group would perform a technical procedure. — Hard Negative contrast: The pairing `(family group, performs, laboratory procedure)` is illogical, as a family is a general group not expected to perform specialized lab work. This explains why `laboratory procedure` is a hard negative for `family group` in Sample 1 but a correct answer for `professional or occupational group` in Sample 2.

**Rationale:** This pattern captures real-world constraints that are not explicitly encoded in the graph structure or simple textual features. It helps discriminate between candidates that are all valid "activities" but are only performed by specific *types* of groups, preventing overgeneralization.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first as a high-precision filter to remove invalid `group` candidates. |
| 2    | 2.3        | [Negative]            | [Medium]   | [Semantic]        | Apply as a filter to remove invalid static object/location candidates.     |
| 3    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Check if the candidate is structurally marked as "performable" (`performs_inv`). |
| 4    | 3.2        | [Positive]            | [High]     | [Deterministic]   | Check if the candidate is ontologically an `activity` (`isa -> activity`). |
| 5    | 3.3        | [Positive]            | [High]     | [Deterministic]   | For `behavior` candidates, check for the highly correlated `exhibits` relation. |
| 6    | 2.1        | [Positive]            | [High]     | [Semantic]        | Use as a broader semantic check if structural patterns (3.1, 3.2) are absent. |
| 7    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a final check to ensure the specialization of the group and activity match. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (2.2, 2.3):** These are high-precision negative filters that eliminate entire classes of invalid candidates based on fundamental type constraints. Applying them first is most efficient.
- **Rank 3 & 4 (3.1, 3.2):** These are the strongest positive signals based on direct, deterministic structural evidence from the graph (`performs_inv` and `isa` links). They are highly reliable indicators of a candidate's correct type.
- **Rank 5 (3.3):** This pattern is ranked high due to its near-perfect precision for the specific cases it covers, acting as a strong positive signal when applicable.
- **Rank 6 (2.1):** This is a semantic fallback for the structural patterns above. It is broader but slightly less precise than checking for specific edges like `isa -> activity`.
- **Rank 7 (4.1):** This general knowledge pattern is ranked last because it requires reasoning beyond the explicit graph data. It is essential for resolving fine-grained ambiguities that other patterns cannot, such as why a specific activity is appropriate for one group but not another.