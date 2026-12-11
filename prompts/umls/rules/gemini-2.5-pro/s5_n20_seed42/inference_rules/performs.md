# Relation Analysis: `performs`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is a group of people, carries out, engages in, or is capable of executing the Tail entity, which is an activity, behavior, or procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group

**Signal:** [Negative] — A group of people cannot "perform" another group of people; this indicates a fundamental category error in the candidate.

**Confidence:** [High] — This is an ontological violation. The `performs` relation requires an action as its object, not another agentive group.

**Verification Type:** [Deterministic] — This is a simple string match on the candidate's name, which reliably identifies entities of the "group" type.

**Verification Query:** Does the Tail entity's name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group`): The name "professional or occupational group" contains "group". — Correct answer contrast: The name of the correct answer `behavior` does not contain "group".

**Rationale:** In the provided data, Head entities are always groups. The `performs` relation connects a group to an activity. A candidate that is itself a group, as indicated by its name, cannot be an activity and is therefore an invalid Tail for this relation. This pattern reliably filters out many hard negatives across the samples.

### Pattern 2.2: Tail is an Activity, Behavior, or Procedure

**Signal:** [Positive] — The naming convention for Tail entities strongly suggests they are actions, which is consistent with the meaning of `performs`.

**Confidence:** [Medium] — This is a strong heuristic that covers most correct answers, but not all (e.g., `molecular biology research technique`). It is a good positive signal but not exhaustive.

**Verification Type:** [Deterministic] — This pattern relies on matching specific suffixes in the entity name.

**Verification Query:** Does the Tail entity's name end with "activity", "behavior", or "procedure"?

**Where to Look:** The suffix of the Tail entity name.

**Accept if:** The Tail entity name ends with one of the specified suffixes.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): "health care activity" ends with "activity". — Hard Negative contrast: The name of the hard negative `geographic area` does not end in "activity", "behavior", or "procedure".

**Rationale:** The object of the `performs` relation is an action. Entity names in this knowledge graph frequently use suffixes to denote the entity's type. Correct tails for `performs` consistently have names ending in "activity", "behavior", or "procedure", indicating they belong to the correct semantic category of actions.

---

## 3. Structural Patterns

### Pattern 3.1: Head Exhibits Tail Behavior

**Signal:** [Positive] — The `exhibits` relation is a specific form of `performs` that applies to behaviors, making it a very strong positive signal when present.

**Confidence:** [High] — If a group `exhibits` a behavior, it is almost certain that they also `perform` it. This pattern has very high precision for a subset of candidates.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a direct edge `(Head, exhibits, Tail)` exist in the graph?

**Where to Check:** The existing relations between the Head and the candidate Tail as listed in the sample case data.

**Accept if:** An `exhibits` edge from the Head to the Tail is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): For the query (`family group`, `performs`, ?), the sample data shows for the candidate `behavior`: `Existing relations with Head: [exhibits, associated_with_inv]`. This confirms the edge `(family group, exhibits, behavior)` exists. — Hard Negative contrast: For the same query, the hard negative `laboratory procedure` has no existing `exhibits` relation with `family group`.

**Rationale:** The `exhibits` relation is semantically a subset of `performs`, specifically for behavioral tails. The presence of this more specific relation is a powerful and reliable indicator that the more general `performs` relation also holds.

### Pattern 3.2: Tail is a Performable Action

**Signal:** [Positive] — The existence of a `performs_inv` edge indicates that the candidate entity is structurally defined as something that can be performed by a group.

**Confidence:** [High] — This structural property directly confirms the candidate's role as a performable activity, which is the core requirement for a Tail in this relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type originating from the candidate entity.

**Verification Query:** Does the Tail candidate have at least one outgoing `performs_inv` edge to any other entity?

**Where to Check:** The neighbor list of the candidate Tail entity in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of type `performs_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`activity`): The Entity Dictionary entry for `activity` shows `- performs_inv -> group`. — Hard Negative contrast: The hard negative `professional or occupational group` has outgoing `performs` edges, but its dictionary entry shows no `performs_inv` edges.

**Rationale:** The `performs_inv` relation explicitly marks entities that are the object of a `performs` action. If a candidate entity has this property, it means it belongs to the correct ontological class (activities/behaviors) to be a valid Tail, even if the specific Head in the query is not one of its listed neighbors. This is a very strong structural signal.

### Pattern 3.3: Type Hierarchy Match

**Signal:** [Positive] — This pattern ensures that the Head and Tail belong to the correct high-level categories (Groups and Activities/Behaviors, respectively).

**Confidence:** [Medium] — This is a good semantic sanity check that filters out many invalid candidates, but it is more general than other patterns and may not be as discriminative on its own.

**Verification Type:** [Semantic] — This pattern requires traversing `isa` links, which represents a semantic hierarchy.

**Verification Query:** Does the Head entity have an `isa` path to `group`, and does the Tail entity have an `isa` path to either `activity` or `behavior`?

**Where to Check:** The `isa` edges in the neighbor lists for the Head and Tail entities in the Entity Dictionary.

**Accept if:** The Head is a subtype of `group` and the Tail is a subtype of `activity` or `behavior`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`daily or recreational activity`): The Head `family group` has an edge `isa -> group`. The Tail `daily or recreational activity` has an edge `isa -> activity`. — Hard Negative contrast: The hard negative `geographic area` has `isa -> entity` and `isa -> spatial concept`, but no path to `activity` or `behavior`.

**Rationale:** The `performs` relation connects entities of specific types. The Head is consistently a type of `group`, and the Tail is consistently a type of `activity` or `behavior`. Verifying this through the `isa` hierarchy provides a strong signal that the candidate pair is semantically plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Category Mismatch

**Signal:** [Negative] — This pattern uses basic world knowledge to disqualify candidates that are not actions or processes.

**Confidence:** [High] — The principle that actions are performed, while static objects, locations, or concepts are not, is a fundamental and highly reliable ontological constraint.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity a static physical object, a location, or an abstract concept rather than an action, process, or behavior?

**Where to Apply:** The name and description of the Tail entity.

**Accept if:** The Tail entity is identifiable as a non-action (e.g., a place, a thing, a static concept).

**Concrete Example:**
- For `[Negative]`: Principle: "Agentive groups perform actions, not interact with static entities in this manner." — Hard Negative type: `geographic area` and `anatomical structure` are hard negatives. These are a location and a physical part, respectively. They are not actions that can be performed. — Correct answer contrast: A correct answer like `research activity` is clearly an action or process that a group can undertake.

**Rationale:** This pattern captures fundamental semantic constraints that may not be explicitly encoded in textual suffixes or graph structures. A group cannot "perform" a geographic area or an anatomical structure. This pattern serves as a crucial fallback to eliminate candidates that are nonsensical from a real-world perspective, providing a robust filter against category errors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that are themselves groups.         |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Highest precision positive signal for `behavior`-type candidates.          |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Strongest structural indicator that a candidate is of the correct type.    |
| 4    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply to filter candidates that are ontologically invalid (not actions).   |
| 5    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | Good heuristic based on naming conventions when stronger signals are absent. |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | General semantic check to confirm Head/Tail types are plausible.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it's a simple, deterministic, and extremely high-precision negative rule that immediately disqualifies a common type of hard negative.
- **Pattern 3.1** is ranked second. It is a very high-precision positive signal for a specific subset of answers (behaviors), acting as a "smoking gun" when it fires.
- **Pattern 3.2** is ranked third as it provides strong, direct structural evidence from the graph that a candidate is of the correct ontological type (a performable action), making it a highly reliable positive signal.
- **Pattern 4.1** is a high-confidence semantic negative filter. It is ranked after the deterministic patterns because it requires interpretation, but it's essential for catching invalid candidates like `geographic area` that other patterns might miss.
- **Pattern 2.2** is a useful but less fundamental heuristic based on naming conventions. It's ranked lower because it's less reliable than structural or ontological evidence.
- **Pattern 3.3** is ranked last. While useful for confirming overall semantic plausibility, checking the `isa` hierarchy is a more general approach and serves best as a final confirmation rather than a primary discriminator.