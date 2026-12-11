# Relation Analysis: `exhibits`

## 1. Basic Properties

**Core Meaning:** An organism or a group of organisms (Head) characteristically demonstrates or shows a particular type of action or mannerism (Tail).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "behavior"

**Signal:** [Positive] — The word "behavior" in the Tail's name is a very strong indicator of its semantic type, which aligns perfectly with the `exhibits` relation.

**Confidence:** [High] — This pattern holds for all correct answers in the samples and for none of the hard negatives, making it a highly reliable and precise signal.

**Verification Type:** [Deterministic] — This is a simple, unambiguous substring match on the entity name.

**Verification Query:** Does the Tail's entity name contain the word "behavior"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains the substring "behavior".

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior`): "The name 'individual behavior' contains the required substring." — Hard Negative contrast: "The name 'cell or molecular dysfunction' does not contain the substring 'behavior'."

**Rationale:** The `exhibits` relation connects an agent to a behavior. The entity names for behaviors in this knowledge graph consistently include the word "behavior", making this a powerful and deterministic filter.

### Pattern 2.2: Tail Definition Describes an Action or Mannerism

**Signal:** [Positive] — If the Tail's definition describes it as a set of actions or mannerisms, it fits the semantic role of something that can be "exhibited".

**Confidence:** [High] — This pattern correctly identifies the semantic type of the Tail, distinguishing behaviors from conditions, objects, or concepts.

**Verification Type:** [Semantic] — It requires interpreting the definition to understand if it describes a behavior, not just a keyword match.

**Verification Query:** Does the Tail's definition describe it as a type of action, mannerism, or behavior?

**Where to Look:** The Tail entity's description text.

**Accept if:** The definition describes the entity as a range of actions, mannerisms, or a way of conducting oneself.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): "Behavior (American English) or behaviour (Commonwealth English) is the range of actions and mannerisms made by individuals, organisms, systems, or artificial entities..." — Hard Negative contrast: The definition for `congenital abnormality` ("A birth defect, also known as a congenital disorder, is a condition present at birth...") describes a state or condition, not an action.

**Rationale:** This pattern captures the core meaning of the Tail entity. While the name pattern (2.1) is more direct, this semantic check on the definition provides a robust way to verify the entity's type, especially for candidates with less conventional names.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has `exhibits_inv` Edge

**Signal:** [Positive] — If a candidate Tail is already the object of an `exhibits` relation from any other entity, it confirms that it is the correct type of entity to be "exhibited".

**Confidence:** [High] — This is a very strong signal, as it shows the candidate has already been validated as a valid Tail for this specific relation type elsewhere in the graph.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail have at least one incoming `exhibits` edge (i.e., an `exhibits_inv` edge) from any entity?

**Where to Check:** The Tail's neighbor list for any `exhibits_inv` edge.

**Accept if:** The Tail's neighbor list contains one or more `exhibits_inv` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- exhibits_inv -> amphibian` — Hard Negative contrast: The entity dictionary for `cell or molecular dysfunction` shows no `exhibits_inv` edges in its neighbor list.

**Rationale:** The presence of an `exhibits_inv` edge is direct evidence that the candidate entity can serve as the tail in an `exhibits` triple. This pattern leverages existing graph structure to validate a candidate's role.

### Pattern 3.2: Head/Tail `isa` Type Check

**Signal:** [Positive] — This pattern enforces the fundamental type constraints of the relation: an organism/group exhibits a behavior.

**Confidence:** [High] — It's a precise structural implementation of the relation's core semantics. If the Head and Tail don't match these types, the relation is invalid.

**Verification Type:** [Deterministic] — This involves checking for specific `isa` edges in the Head's and Tail's neighbor lists.

**Verification Query:** Does the Head have an `isa` edge to `organism` or `group`, AND does the Tail have an `isa` edge to `behavior` (or is the entity `behavior` itself)?

**Where to Check:** The `isa` edges in the neighbor lists of the Head and Tail entities.

**Accept if:** The Head is a subtype of `organism` or `group`, and the Tail is a subtype of `behavior`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human`, `exhibits`, `individual behavior`): `human` has `- isa -> organism` and `individual behavior` has `- isa -> behavior`. — Hard Negative contrast: For the candidate `congenital abnormality`, its dictionary entry shows `- isa -> anatomical abnormality`. This fails the Tail type check.

**Rationale:** This pattern uses the graph's class hierarchy (`isa` links) to enforce strong type constraints on both the Head (agent) and Tail (behavior), effectively filtering out most invalid candidates.

### Pattern 3.3: `performs` Relation Implies `exhibits`

**Signal:** [Positive] — For group entities, the `performs` relation is a very close semantic neighbor to `exhibits`, and its presence is a strong positive indicator.

**Confidence:** [Medium] — This pattern is highly predictive when it applies (for group entities), but has low coverage as it doesn't apply to individual organisms like `human` or `amphibian`.

**Verification Type:** [Deterministic] — This is a check for a specific edge between the Head and Tail.

**Verification Query:** Does an edge `(Head, performs, Tail)` exist in the graph?

**Where to Check:** The Head's neighbor list for an outgoing `performs` edge to the Tail candidate.

**Accept if:** The Head's neighbor list contains a `performs` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`, `exhibits`, `individual behavior`): The `family group` entity has the edge `- performs -> \`individual behavior\``. — Hard Negative contrast: For the candidate `drug delivery device`, the `family group` entity does not have a `performs -> drug delivery device` edge.

**Rationale:** The concepts of a group "performing" a behavior and "exhibiting" a behavior are nearly synonymous. If the graph already encodes that a group performs a certain behavior, it is very likely that it also exhibits it.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Behavior Ontological Check

**Signal:** [Positive] — This pattern enforces the fundamental real-world constraint that agents (organisms, groups) are the kinds of things that have behaviors, and behaviors are the kinds of things that are exhibited.

**Confidence:** [High] — The principle is universally applicable and forms the logical basis for the `exhibits` relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an agent (an organism or a group of organisms capable of action) and is the Tail a type of behavior (an action or mannerism)?

**Where to Apply:** The names and definitions of the Head and Tail entities, to determine their fundamental ontological categories.

**Accept if:** The Head can be classified as an agent and the Tail can be classified as a behavior.

**Concrete Example:**
- For `[Positive]`: Principle: "The `exhibits` relation connects an agent to a behavior it performs." — Correct answer type: `human` is an agent (an individual organism) and `social behavior` is a behavior. This fits the principle. — Hard Negative contrast: `medical device` is an inanimate object, not an agent, and thus cannot exhibit behavior. `anatomical abnormality` is a physical condition, not a behavior that is exhibited.

**Rationale:** This pattern captures the core ontological requirements of the relation. It serves as a powerful fallback when more specific textual or structural signals are absent or ambiguous, ensuring that any inferred triple is semantically coherent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; a highly precise filter based on the Tail's name.                  |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; checks if the candidate is a known valid Tail for this relation.   |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always; enforces strong type constraints on both Head and Tail via `isa`.  |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | When Tail name is ambiguous or to confirm the output of other patterns.    |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When the Head is a group entity; provides a strong but specialized signal. |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fallback or final check for semantic coherence.                       |

**Application order:** Apply patterns top-down. The top three deterministic patterns (2.1, 3.1, 3.2) are expected to handle most cases with high precision. If they do not fire or conflict, the semantic patterns (2.2, 4.1) provide robust validation. Pattern 3.3 is a specialized rule for group entities.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a simple, deterministic, and extremely precise filter based on a naming convention that holds across all samples.
- **Pattern 3.1** is ranked second. Checking for an existing `exhibits_inv` edge is direct structural evidence of the candidate's fitness for the role, making it highly reliable.
- **Pattern 3.2** is ranked third. It uses the graph's explicit hierarchy (`isa`) to enforce strong type constraints, which is a very powerful and precise structural method.
- **Pattern 2.2** follows the deterministic checks. It provides strong semantic validation from definitions but is ranked lower than deterministic checks due to its interpretive nature.
- **Pattern 3.3** is ranked lower due to its limited coverage (only applies to group-like heads) and the fact that `performs` and `exhibits` are not perfectly identical, even if closely related.
- **Pattern 4.1** is ranked last as it represents the most general form of reasoning. It's essential for ensuring overall semantic plausibility but should be used after more concrete, graph-observable signals have been considered.