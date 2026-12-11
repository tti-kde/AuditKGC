# Relation Analysis: `performs_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity performs the Head activity/procedure. This is the inverse of the `performs` relation, so it identifies the actor for a given action.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group Entity

**Signal:** [Positive] — This is a positive signal because all observed correct answers are types of groups, which are the actors that perform activities.

**Confidence:** [High] — All correct answers across all samples are a type of group, and their names consistently reflect this (e.g., ending in "group").

**Verification Type:** [Deterministic] — This is a simple check for a keyword in the entity name, which is not subject to interpretation.

**Verification Query:** Does the Tail entity's name end with the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name has the suffix " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): "family group" — Hard Negative contrast: The name of the hard negative `diagnostic procedure` does not end in "group".

**Rationale:** In this knowledge graph, entities capable of performing actions are consistently categorized and named as a type of "group". This naming convention serves as a strong and reliable type indicator for identifying potential actors.

### Pattern 2.2: Tail is an Activity or Process

**Signal:** [Negative] — This is a negative signal because an action cannot be the performer of another action in the context of this relation.

**Confidence:** [High] — The `performs` relation connects an actor to an action. The Tail of `performs_inv` must be an actor, not another action. This is a fundamental semantic constraint.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords in the entity name that denote an activity or process.

**Verification Query:** Does the Tail entity's name contain any of the following keywords: "activity", "procedure", "process", "effect", "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic procedure" — Correct answer contrast: The name of the correct answer `family group` does not contain any of these disqualifying keywords.

**Rationale:** This pattern prevents a common error type where one activity is mistaken for the performer of another. The performer (Tail) and the performed action (Head) must belong to different semantic categories.

### Pattern 2.3: Tail is an Inanimate Object or Substance

**Signal:** [Negative] — This is a negative signal because inanimate objects, substances, or products are not agents that can "perform" activities.

**Confidence:** [High] — This is a strong ontological constraint. While objects can be *used in* an activity, they are not the actors performing it.

**Verification Type:** [Semantic] — Identifying an entity as an object or substance may require interpreting its name or definition beyond simple keyword matching.

**Verification Query:** Does the Tail entity's name or description indicate it is a physical object, chemical substance, device, or product?

**Where to Look:** The Tail entity name and description. Look for keywords like "object", "device", "compound", "lipid", "product", "substance".

**Accept if:** The Tail's name or definition identifies it as an inanimate object or substance.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid`): "In biology and biochemistry, a lipid is a biomolecule..." — Correct answer contrast: The description for `population group` refers to "organisms of the same group or species," which are agents, not inanimate substances.

**Rationale:** This pattern excludes entities that are thematically related to the Head activity (e.g., as a subject of study or a tool used) but are not the agent performing the activity.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Actor in the Graph

**Signal:** [Positive] — This is a positive signal because it indicates the candidate entity is of the "actor" type, which is required for the subject of a `performs` relation.

**Confidence:** [High] — Having outgoing `performs` edges is strong structural evidence that an entity is an actor. The absence of this signal is a strong negative indicator.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing `performs` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more `performs ->` entries.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): `- performs -> activity` — Hard Negative contrast: The dictionary entry for `lipid` shows no outgoing `performs` edges.

**Rationale:** The `performs_inv` relation seeks an actor. Entities that already appear as actors (subjects) in other `performs` triples in the graph are excellent candidates. This pattern leverages the graph's existing structure to verify a candidate's semantic role.

### Pattern 3.2: Tail is a Sub-type of Group

**Signal:** [Positive] — This is a positive signal because the actors in this knowledge graph are ontologically classified as `group` or a sub-type thereof.

**Confidence:** [High] — This is a precise structural type check that is consistently met by correct answers and failed by most hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable `isa` relationship in the graph.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `group`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the edge `isa -> group`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): `- isa -> group` — Hard Negative contrast: The dictionary entry for the hard negative `lipid` shows `- isa -> chemical`, not `group`.

**Rationale:** This pattern uses the graph's explicit ontology (`isa` hierarchy) to confirm the candidate's type. It is more precise than name-based heuristics and confirms the candidate fits the "actor" role as defined in this specific KG.

### Pattern 3.3: Tail is the Object of the Head Procedure

**Signal:** [Negative] — This is a negative signal because if a candidate is being acted upon by the Head procedure, it cannot also be the actor performing it.

**Confidence:** [High] — This identifies a mutually exclusive relationship. An entity is either the actor or the subject of a procedure, but not both in the same context.

**Verification Type:** [Deterministic] — This checks for specific incoming edges from the Head, which is an observable graph feature.

**Verification Query:** Does the Tail have an incoming `analyzes` or `measures` edge from the Head entity?

**Where to Check:** The Tail's neighbor list for `analyzes_inv -> [Head]` or `measures_inv -> [Head]`, or the "Existing relations with Head" field in the sample data.

**Accept if:** The Tail is the object of an `analyzes` or `measures` relation where the Head is the subject.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid` for Head `diagnostic procedure`): The sample data shows `Existing relations with Head: [analyzes, measures]`. The `lipid` dictionary confirms this pattern with `- measures_inv -> laboratory procedure`. — Correct answer contrast: The dictionary for the correct answer `patient or disabled group` does not show any incoming `analyzes` or `measures` edges.

**Rationale:** This pattern is highly effective at discriminating between actors and the subjects/objects of a procedure. Many hard negatives are entities that are measured, analyzed, or diagnosed by a procedure, making this a precise exclusionary rule.

### Pattern 3.4: Tail Exhibits the Head Behavior

**Signal:** [Positive] — This is a positive signal because `exhibits` is a semantically similar relation to `performs`, especially when the Head is a type of behavior.

**Confidence:** [Medium] — This pattern is highly precise when it applies (i.e., for `behavior`-type Heads), but its coverage is limited as not all activities are "exhibited".

**Verification Type:** [Deterministic] — This is a direct check for an existing edge between the Tail and Head.

**Verification Query:** Does the Tail have an outgoing `exhibits` edge to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the edge `exhibits -> [Head]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group` for Head `behavior`): `- exhibits -> behavior` — Hard Negative contrast: The hard negative `diagnostic procedure` does not have an outgoing `exhibits` edge to `behavior`.

**Rationale:** For actions that can be described as behaviors, the `exhibits` relation provides a strong, alternative structural path that confirms the actor-action relationship. It's a valuable signal for a specific subset of queries.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor-Action Semantic Plausibility

**Signal:** [Positive] — This is a positive signal as it validates the fundamental semantics of the relation: an agent performs an action.

**Confidence:** [Medium] — This relies on general world knowledge, which is powerful but less precise and consistent than direct KG evidence. It serves as a good fallback when textual or structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail an agent (e.g., a person, group, organization) capable of performing the action described by the Head?

**Where to Apply:** The entity names and descriptions of the Head and Tail.

**Accept if:** The Tail represents an agentive entity and the Head represents an action that such an agent can plausibly perform in the real world.

**Concrete Example:**
- For `[Positive]`: Principle: "Groups of people are agents that can perform organized activities." — Correct answer type: A `professional or occupational group` (like scientists) can perform a `research activity`. — Hard Negative contrast: A `lipid` (a molecule) cannot, as an agent, perform a `diagnostic procedure`; it is the object of the procedure.

**Rationale:** This pattern captures the core real-world semantics of the `performs` relation. It is essential for cases where the KG's naming conventions or structural links are incomplete or ambiguous, allowing the system to fall back on a common-sense understanding of "who can do what".

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are objects of the action.  |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply to filter out candidates that are themselves actions.          |
| 3    | 2.3        | [Negative] | [High]     | [Semantic]        | Always apply to filter out candidates that are inanimate objects/substances. |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Primary positive structural signal to confirm the candidate is a `group`.    |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | Strong positive textual signal if the structural `isa` link is missing.    |
| 6    | 3.1        | [Positive] | [High]     | [Deterministic]   | Strong positive signal confirming the candidate is an "actor" type.        |
| 7    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | A high-precision signal for queries where the Head is a `behavior`.        |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback semantic check when other signals are absent or conflicting.       |

**Application order:** Apply patterns top-down. The top-ranked negative patterns (3.3, 2.2, 2.3) are highly precise filters and should be used to prune the candidate list immediately. Following that, the positive patterns (3.2, 2.1, 3.1) should be used to identify strong candidates from the remaining pool. The more specialized (3.4) and general (4.1) patterns are applied last to handle specific cases or as a final check.

**Priority rationale:**

- **Rank 1-3 (Negative Filters):** Patterns 3.3, 2.2, and 2.3 are ranked highest because they are exclusionary and highly precise. Identifying a candidate as the object of a procedure (3.3) or as the wrong semantic type (action/object) (2.2, 2.3) is a definitive reason for disqualification.
- **Rank 4 (Structural Type):** Pattern 3.2 is the most reliable positive signal, as it uses the graph's explicit `isa` ontology to verify the candidate's type as an actor (`group`).
- **Rank 5 (Textual Type):** Pattern 2.1 is a textual proxy for 3.2. It is highly effective but ranked just below the structural version as naming conventions can be less rigid than ontological links.
- **Rank 6 (Functional Role):** Pattern 3.1 checks the candidate's functional role in the graph. It's a strong indicator but ranked below the direct type checks because an entity could be a valid actor type (`group`) even if it has no outgoing `performs` edges yet in an incomplete graph.
- **Rank 7 (Specialist Signal):** Pattern 3.4 is very precise for `behavior` heads but has low coverage otherwise, so it is ranked lower than the more general patterns.
- **Rank 8 (General Knowledge):** Pattern 4.1 is the fallback. It is essential for robustness but is ranked last because it is less precise and objective than patterns based on direct KG evidence.