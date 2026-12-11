# Relation Analysis: `performs_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an agent (typically a group of people or organisms) that performs the activity, process, or behavior specified by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group Entity

**Signal:** [Positive] — The names of correct answers consistently denote a type of group, which aligns with the semantic role of a performer.

**Confidence:** [High] — This naming convention is extremely consistent across all positive samples and provides strong discrimination against most hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for a suffix in the entity's name, which is a binary condition.

**Verification Query:** Does the Tail entity's name end with the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name ends with the literal string " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group`): The name "population group" ends with "group". — Hard Negative contrast: The name `individual behavior` does not end with "group".

**Rationale:** In this knowledge graph, entities that perform actions are consistently named as types of groups (e.g., `family group`, `age group`). This pattern captures a strong and reliable naming convention for performer entities.

### Pattern 2.2: Tail is an Activity or Process

**Signal:** [Negative] — An activity cannot typically perform another activity; this pattern identifies candidates that are semantically in the wrong category to be a performer.

**Confidence:** [Medium] — This is a strong heuristic, but relies on keywords that may not always be present. It effectively filters out a common type of hard negative.

**Verification Type:** [Semantic] — It requires recognizing keywords related to actions or processes within the entity name.

**Verification Query:** Does the Tail entity's name contain keywords suggesting it is an action, such as "activity", "procedure", "behavior", "effect", or "poisoning"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains any of the keywords: "activity", "procedure", "behavior", "effect", "poisoning".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`occupational activity`): The name "occupational activity" contains the disqualifying keyword "activity". — Correct answer contrast: The name `population group` does not contain any of these keywords.

**Rationale:** The performer of an action should be an agent, not another action. Hard negatives are frequently other activities or processes that are related to the head but are not agents. This pattern uses name-based type-checking to exclude them.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Activity Type

**Signal:** [Negative] — An entity that is classified as an "activity" or "event" is ontologically not an agent and therefore cannot be a performer.

**Confidence:** [High] — The `isa` relation is a strong indicator of an entity's fundamental type. If an entity `isa` `activity`, it is highly unlikely to be a performer.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, explicit `isa` edges in the graph.

**Verification Query:** Does the Tail have an `isa` edge pointing to `activity` or `event`?

**Where to Check:** The Tail entity's outgoing `isa` edges.

**Accept if:** An edge `(Tail, isa, activity)` or `(Tail, isa, event)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`occupational activity`): `- isa -> \`\_\_activity\`` — Correct answer contrast: `family group` does not have an `isa` edge to `activity`; its dictionary shows `- isa -> \`\_\_group\``.

**Rationale:** This pattern provides a structurally rigorous way to enforce the semantic constraint that the performer must be an agent, not an action. It is more reliable than keyword matching when the `isa` hierarchy is populated.

### Pattern 3.2: Tail Performs a General Activity of the Head

**Signal:** [Positive] — If a candidate group is known to perform a general category of activity, and the head activity is a specific instance of that category, it's strong evidence for the relationship.

**Confidence:** [Medium] — This pattern is powerful when the path exists, but its absence is not conclusive due to potential graph sparsity. It captures a common reasoning pattern.

**Verification Type:** [Semantic] — It requires finding a shared abstract concept (`Activity_Supertype`) which links the Head and Tail, involving a two-hop path.

**Verification Query:** Does the Tail have a `performs` edge to an entity `A`, where `A` is also a hypernym (`isa`) of the Head?

**Where to Check:** The Tail's outgoing `performs` edges and the Head's outgoing `isa` edges.

**Accept if:** There exists an entity `A` such that both `(Tail, performs, A)` and `(Head, isa, A)` are present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group`): The entity `population group` has the edge `- performs -> \`\_\_behavior\``. The query head `social behavior` has the edge `- isa -> \`\_\_behavior\``. The shared entity `behavior` completes the pattern. — Hard Negative contrast: For the query `(social behavior, performs_inv, ?)`, the hard negative `individual behavior` has no outgoing `performs` edges, so the pattern cannot fire.

**Rationale:** This pattern generalizes beyond a direct `(Tail, performs, Head)` link. It identifies that the Tail is a known performer of a class of actions to which the Head belongs, which is a strong positive signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agentive Tail, Actionable Head

**Signal:** [Positive] — This pattern enforces the fundamental semantic requirement of the `performs` relation: an agent acts upon an action.

**Confidence:** [Low] — This is a broad, high-level check and serves as a fallback when more specific textual or structural signals are absent. Its generality makes it less precise than KG-specific patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail an agent (e.g., a person, group, or organism) and is the Head an action or activity?

**Where to Apply:** The names and definitions of the Head and Tail entities.

**Accept if:** The Tail can be ontologically classified as an agent, and the Head can be classified as an action or process that such an agent can perform.

**Concrete Example:**
- For `[Positive]`: Principle: "Agent entities perform actions." — Correct answer type: `family group` is an agentive social construct capable of performing actions like `health care activity`. — Hard Negative contrast: `lipid` (from Sample 2) is a chemical substance, not an agent. It cannot "perform" a `diagnostic procedure`; it can only be the subject of one.

**Rationale:** This pattern captures the core real-world meaning of "performs". It is essential for filtering out candidates that are semantically nonsensical, such as inanimate objects or abstract concepts, especially when explicit `isa` links or clear naming conventions are missing.

### Pattern 4.2: Collective vs. Species-level Performer

**Signal:** [Negative] — The samples suggest this KG models activities of social/demographic groups, not entire biological species.

**Confidence:** [Low] — This is a subtle, dataset-specific observation useful for fine-tuning in ambiguous cases. It has low coverage but can be decisive when it applies.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a broad biological species (e.g., 'human', 'bird') rather than a more specific social, demographic, or occupational group?

**Where to Apply:** The name and definition of the Tail entity.

**Accept if:** The Tail represents an entire biological species rather than a sub-grouping of that species.

**Concrete Example:**
- For `[Negative]`: Principle: "The performers in this KG are social/demographic groups, not entire species." — Hard Negative type: `human` (from Sample 6) represents the entire species. While humans perform behaviors, the correct answers in this KG are consistently more specific social units like `population group`. — Correct answer contrast: `population group` is a socially or geographically defined subset of a species, not the species itself.

**Rationale:** This pattern addresses specific hard negatives like `human` or `bird` which are plausible performers but are incorrect in the context of this dataset. It captures the specific modeling choice of the KG to focus on activities of "groups" rather than the innate behavior of a species as a whole.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a Tail name ending in "group" is a very strong signal. |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; a strong structural filter to remove non-agent candidates.   |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | When a candidate is a group, check for this structural path to confirm it. |
| 4    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Apply as a textual filter if the structural `isa` check (3.1) is not possible. |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a general semantic check, especially if other signals are ambiguous.  |
| 6    | 4.2        | [Negative] | [Low]      | [Semantic]        | Use as a final tie-breaker to distinguish social groups from species.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a highly precise, deterministic, and easily verifiable textual signal that correctly identifies the vast majority of positive cases while excluding most negatives.
- **Pattern 3.1** is ranked second as a high-confidence, deterministic negative filter. It uses structural information (`isa`) to robustly exclude an entire class of incorrect candidates (activities).
- **Pattern 3.2** is ranked third. It's a positive structural pattern that captures a more complex reasoning path. It's very valuable when it fires but has less coverage than the simpler name/type checks, so it's ranked below them.
- **Pattern 2.2** is the textual equivalent of 3.1. It is ranked lower because it relies on semantic keyword matching, which is slightly less precise than a direct structural `isa` link.
- **Pattern 4.1** is ranked fifth as it represents the most basic semantic check (agent performs action). It's a low-priority fallback for when more specific, KG-grounded signals are inconclusive.
- **Pattern 4.2** is ranked last because it is a highly specialized, fine-grained distinction for resolving specific ambiguities (e.g., `human` vs. `population group`). It has the narrowest applicability and is best used as a final tie-breaker.