# Relation Analysis: `performs`

## 1. Basic Properties

**Core Meaning:** The Head, a group of agents, carries out or engages in the Tail, which is an activity or behavior.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group Entity

**Signal:** [Negative] — A group performs an activity; it does not perform another group.

**Confidence:** [High] — The names of group-like entities in this dataset consistently contain the word "group", making this a reliable textual filter.

**Verification Type:** [Deterministic] — This is a simple, case-sensitive substring match on the entity name.

**Verification Query:** Does the Tail's name contain the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains the substring "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group`): The name "professional or occupational group" contains "group".
- Correct answer contrast: The name `behavior` does not contain "group". The name `diagnostic procedure` does not contain "group".

**Rationale:** This pattern identifies entities that are of the same semantic type as the Head (groups), which are invalid as Tails for the `performs` relation. It effectively filters out a common type of hard negative.

### Pattern 2.2: Tail is an Activity Entity

**Signal:** [Positive] — The object of the `performs` relation is an action, which is often indicated by keywords like "activity", "behavior", or "procedure" in the entity name.

**Confidence:** [High] — The naming convention for activity-like entities is strong and consistent across the samples.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name.

**Verification Query:** Does the Tail's name contain any of the following keywords: "activity", "behavior", "procedure", or "technique"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`daily or recreational activity`): The name contains "activity". Another correct answer, `molecular biology research technique`, contains "technique".
- Hard Negative contrast: The name `professional or occupational group` does not contain any of these keywords. The name `geographic area` also does not.

**Rationale:** This pattern leverages the clear naming conventions for activity-type entities in the knowledge graph. It provides a strong positive signal that the candidate has the correct semantic type to be the object of a `performs` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Subtype of Activity

**Signal:** [Positive] — The `performs` relation requires the Tail to be an action or activity, which is ontologically captured by being a subtype of `activity` or `event`.

**Confidence:** [High] — This is a fundamental ontological constraint. If an entity is not classified as an activity, it cannot be "performed".

**Verification Type:** [Deterministic] — This pattern checks for specific, observable `isa` or `isa_inv` edges in the graph.

**Verification Query:** Does the Tail have an `isa` edge to `activity` or `event`, or does the entity `activity` have an `isa_inv` edge to the Tail?

**Where to Check:** The Tail's neighbor list for outgoing `isa` edges, and the `activity` entity's neighbor list for incoming `isa_inv` edges.

**Accept if:** The Tail's neighbors include `- isa -> \`\_\_activity\`` or `- isa -> \`\_\_event\``, OR the `activity` entity's neighbors include `- isa_inv -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- isa -> \`\_\_activity\``. Correct answer (`diagnostic procedure`): The `activity` entity has the edge `- isa_inv -> \`\_\_diagnostic procedure\``.
- Hard Negative contrast: The hard negative `professional or occupational group` has `- isa -> \`\_\_conceptual entity\``, but no `isa` link to `activity` or `event`.

**Rationale:** This pattern uses the graph's hierarchy (`isa` links) to formally verify the semantic type of the Tail. It is more robust than keyword matching on names and serves as a definitive check that the candidate is an activity.

### Pattern 3.2: Tail is a Subtype of Group

**Signal:** [Negative] — A group cannot perform another group. This pattern identifies candidates that are ontologically the wrong type.

**Confidence:** [High] — This is a strong ontological exclusion rule. An entity classified as a `group` is an agent, not an action.

**Verification Type:** [Deterministic] — This pattern checks for a specific `isa` edge.

**Verification Query:** Does the Tail have an `isa` edge to `group`?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbors include the edge `- isa -> \`\_\_group\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`family group`): The entity `family group` has the edge `- isa -> \`\_\_group\``.
- Correct answer contrast: The entity `behavior` has `- isa -> \`\_\_activity\``, not `group`. No correct answers are subtypes of `group`.

**Rationale:** This pattern provides a definitive structural reason to disqualify a candidate. It is the structural counterpart to the textual pattern 2.1 and is highly precise in filtering out hard negatives that are themselves potential performers rather than performable actions.

### Pattern 3.3: Head Exhibits the Tail Behavior

**Signal:** [Positive] — The `exhibits` relation appears to be a specific sub-relation of `performs` for behaviors. If a group `exhibits` a behavior, it is performing it.

**Confidence:** [High] — This is a direct structural link between the Head and Tail that strongly implies the `performs` relation. Its precision is very high, though its coverage is limited to behaviors.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge between the Head and the candidate Tail.

**Verification Query:** Does an `exhibits` edge exist from the Head to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbors include the edge `- exhibits -> \`\_\_Tail\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior` for Head `family group`): The `family group` entity dictionary shows the edge `- exhibits -> \`\_\_behavior\``.
- Hard Negative contrast: For the Head `family group`, there is no `exhibits` edge to hard negatives like `laboratory procedure` or `professional or occupational group`.

**Rationale:** This pattern captures a highly informative, direct structural relationship. When present, it is stronger evidence than general type compatibility because it links the specific Head and Tail entities. It is particularly effective for distinguishing between different types of activities.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The textual and structural patterns provide very strong and reliable signals based on ontological types (group vs. activity) and naming conventions. These patterns are sufficient to determine the validity of candidates with high confidence, making general knowledge fallbacks unnecessary for this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are structurally groups.  |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify candidates whose names indicate they are groups.       |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply to confirm the candidate is structurally an activity.         |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply as a strong positive signal if the candidate is a type of behavior.  |
| 5    | 2.2        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate's name is consistent with an activity type. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** This is the most precise exclusion rule. A candidate being structurally a `group` is a definitive disqualifier.
- **Rank 2 (Pattern 2.1):** This is the textual proxy for Pattern 3.2. It's also a high-precision negative filter and is computationally fast, but ranked slightly lower as it relies on naming conventions which could theoretically have exceptions.
- **Rank 3 (Pattern 3.1):** This is the most precise positive inclusion rule, verifying the candidate's fundamental semantic type using the graph's ontology. It's the necessary condition for a candidate to be valid.
- **Rank 4 (Pattern 3.3):** This pattern provides extremely strong, direct evidence for a specific subset of candidates (behaviors). While its coverage is lower than the type-checking patterns, its precision is maximal when it fires. It's ranked after the main type check because a candidate must first be an activity.
- **Rank 5 (Pattern 2.2):** This is the textual proxy for Pattern 3.1. It's a reliable and fast check but is ranked below the structural patterns as it's based on surface names rather than formal ontological links.