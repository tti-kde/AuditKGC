# Relation Analysis: `carries_out_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an actor (e.g., an organization, a person, or a biological structure like a gene) that performs or is responsible for the Head entity, which is an activity, process, or function.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Action by Name

**Signal:** [Negative] — An entity whose name identifies it as an action, process, or phenomenon cannot be the actor carrying out another action.

**Confidence:** [High] — This is a strong semantic constraint. Words like "activity", "process", "function", or "effect" in a name are reliable indicators that the entity is not an actor.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name, which is a simple string match.

**Verification Query:** Does the Tail's name contain any of the following keywords: "activity", "procedure", "technique", "process", "function", "effect", "phenomenon"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`machine activity`): "The name contains the word 'activity'." — Correct answer contrast: The name of the correct answer `organization` does not contain any of the disqualifying keywords.

**Rationale:** The relation `(Tail, carries_out, Head)` requires the Tail to be an actor and the Head to be an action. If the Tail's name itself describes an action, it violates this fundamental type requirement. This pattern effectively filters out a common class of hard negatives where an action is mistaken for an actor.

### Pattern 2.2: Actor Naming Convention

**Signal:** [Positive] — The Tail entity's name contains keywords that suggest it is an actor, such as an organization or a biological agent.

**Confidence:** [Medium] — This is a useful heuristic, as entity names often encode their type. However, it's not exhaustive, and some actors may not follow this naming convention.

**Verification Type:** [Deterministic] — This pattern relies on a simple keyword match in the entity name.

**Verification Query:** Does the Tail's name contain keywords such as "organization", "society", "gene", or "genome"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional society`): "The name contains the word 'society'." — Hard Negative contrast: The name of the hard negative `receptor` does not contain any of the actor-related keywords.

**Rationale:** In this knowledge graph, actors that carry out activities are frequently organizations or specific biological entities. Their names often reflect this, providing a quick, albeit heuristic, signal for identifying plausible candidates. This pattern is particularly useful for distinguishing actors from other entity types like substances or concepts.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Actor Type

**Signal:** [Positive] — A candidate is more likely to be the correct actor if the graph already contains evidence that this type of entity can perform actions.

**Confidence:** [High] — The presence of outgoing `carries_out` edges is strong structural evidence that the candidate entity is an "actor" within the graph's ontology. This is a fundamental prerequisite for this relation.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type connected to the candidate entity.

**Verification Query:** Does the Tail have at least one outgoing `carries_out` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry starting with `- carries_out ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organization`): `- carries_out -> diagnostic procedure` — Hard Negative contrast: The hard negative `receptor` has no outgoing `carries_out` edges in its dictionary entry, indicating it is not defined as an actor in the graph.

**Rationale:** This pattern leverages the graph's explicit structure. If an entity is ever the subject of a `carries_out` triple, it is by definition an actor. This is a highly reliable way to filter out candidates that are objects, concepts, or processes, which can never perform actions. This applies to both organizational actors (e.g., `organization`) and biological actors (e.g., `gene or genome`).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Scope of Activity Alignment

**Signal:** [Positive] — An actor is more likely to carry out an activity that aligns with its primary purpose or domain.

**Confidence:** [Medium] — This requires domain-specific reasoning and is not always clear-cut, but it is essential for distinguishing between several plausible actor candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the specific activity described by the Head entity within the typical scope of activities for the type of actor described by the Tail entity?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of domain knowledge about organizations and their functions.

**Accept if:** The Head's activity is a primary, secondary, or plausible function of the Tail actor type, based on real-world understanding.

**Concrete Example:**
- For `[Positive]`: Principle: "An actor's purpose defines the activities it performs." — Correct answer type: For the query `(diagnostic procedure, carries_out_inv, ?)`, a `health care related organization` is a strong candidate because performing diagnostic procedures is a core function of healthcare providers. — Hard Negative contrast: A `professional society` is a weaker candidate for the same query. While it is involved in the field, its primary activities are typically setting standards, publishing, and networking, not directly performing clinical procedures on patients.

**Rationale:** When structural signals identify multiple plausible candidates of the same general type (e.g., several kinds of organizations), this pattern provides a way to discriminate based on a finer-grained semantic fit. It addresses the "plausible but wrong" hard negatives by asking which actor's mission is most aligned with the specific action in the query.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; establishes if the candidate is an "actor" type.        |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply; strong filter to remove candidates that are actions themselves. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a tie-breaker when multiple plausible actors pass the first checks. |
| 4    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | Apply as a confirmatory signal or when structural signals are sparse.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Structural Actor Check)** is ranked first because it is the most fundamental and reliable test. It uses the graph's explicit semantics (`carries_out` edges) to verify if a candidate can even be an actor. A failure here is a strong disqualification.
- **Pattern 2.1 (Textual Action Name)** is ranked second. It is a highly precise `[Negative]` filter that uses a simple, deterministic check to eliminate a very common type of hard negative (mistaking an action for an actor).
- **Pattern 4.1 (GK Scope Alignment)** is ranked third because it is the essential tie-breaker. After the first two patterns have identified a set of plausible actors, this semantic pattern provides the fine-grained reasoning needed to select the best fit based on real-world knowledge of their functions.
- **Pattern 2.2 (Textual Actor Name)** is ranked last. While useful, this positive heuristic based on naming conventions is less robust than the structural check in Pattern 3.1. It serves as a good supporting signal but is not the primary decision driver.