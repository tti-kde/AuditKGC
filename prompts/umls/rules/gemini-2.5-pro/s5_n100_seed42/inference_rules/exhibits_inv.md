# Relation Analysis: `exhibits_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an entity (like an organism or group) that demonstrates or possesses the Head, which is a behavior or characteristic. This is the inverse of the `exhibits` relation, so `(Head, exhibits_inv, Tail)` is equivalent to `(Tail, exhibits, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Actor

**Signal:** [Positive] — This is a fundamental type constraint; only actors like organisms or groups can exhibit behavior.

**Confidence:** [High] — This pattern establishes the necessary type for the Tail entity, filtering out inanimate objects, abstract concepts (other than groups), and locations.

**Verification Type:** [Semantic] — Identifying an entity as an "actor" (organism or group) requires interpreting the meaning of its name and description.

**Verification Query:** Does the Tail's name or description identify it as a type of biological organism or a collective group of organisms?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail is described as an animal, human, or a social/demographic group.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile`): "Reptiles are tetrapod animals in the class Reptilia, comprising today's turtles, crocodilians, snakes, amphisbaenians, lizards, tuatara, and their extinct relatives." — Hard Negative contrast: `virus` is a hard negative for `(behavior, exhibits_inv, ?)`. Its description is "A virus is a small infectious agent...". While biological, it is not considered an actor that exhibits complex behavior in the same way as an animal or group.

**Rationale:** The `exhibits` relation connects an actor to a behavior. Therefore, the Tail of `exhibits_inv` must be a valid actor. This pattern captures the essential semantic type of valid candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Inheritance via Behavior Hierarchy

**Signal:** [Positive] — This pattern captures property inheritance through the `isa` hierarchy of behaviors.

**Confidence:** [High] — This is a very reliable inference pattern. If an entity exhibits a specific behavior (e.g., `individual behavior`), it logically also exhibits the more general behavior (e.g., `behavior`).

**Verification Type:** [Semantic] — This pattern requires a two-hop path traversal and reasoning, which is a semantic interpretation of the graph structure.

**Verification Query:** Does the Tail have an `exhibits` edge to an entity which, in turn, has an `isa` edge to the Head?

**Where to Check:** The Tail's neighbor list for an outgoing `exhibits` edge, and then the neighbors of that entity for an outgoing `isa` edge.

**Accept if:** There exists an entity `B_specific` such that the graph contains the edges `(Tail) -exhibits-> (B_specific)` and `(B_specific) -isa-> (Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile` for query `(behavior, exhibits_inv, ?)`): The dictionary for `reptile` shows `- exhibits -> individual behavior`. The dictionary for `individual behavior` shows `- isa -> behavior`. This two-hop path supports the inference. — Hard Negative contrast: `organism` is a hard negative for the same query. Its dictionary entry shows no outgoing `exhibits` edges, so the required path cannot be formed.

**Rationale:** This pattern formalizes the common-sense rule of inheritance. It is highly precise because it relies on explicitly modeled `exhibits` and `isa` relationships in the graph. It correctly identifies candidates that exhibit a more specific version of the behavior mentioned in the query Head.

### Pattern 3.2: Shared `performs_inv` Neighbor

**Signal:** [Positive] — The `performs` relation is a very strong, and often synonymous, proxy for `exhibits`.

**Confidence:** [High] — If a group is known to perform a certain behavior, it is almost certain that it also exhibits it. This provides a direct, high-precision structural signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, single edge between the Head and Tail.

**Verification Query:** Does the Tail appear as a neighbor of the Head with the relation `performs_inv`?

**Where to Check:** The Head's neighbor list for a `performs_inv` edge pointing to the Tail.

**Accept if:** The Head's neighbor list contains the entry `performs_inv -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group` for query `(behavior, exhibits_inv, ?)`): The entity dictionary for the head `behavior` contains the edge `- performs_inv -> family group`. — Hard Negative contrast: `mammal` is a hard negative for this query. The entity dictionary for `behavior` does not contain a `performs_inv -> mammal` edge.

**Rationale:** The act of "performing" a behavior is a direct manifestation of "exhibiting" it. This pattern leverages an existing, semantically close relation in the graph to make a high-confidence inference.

### Pattern 3.3: Head is `associated_with` Tail

**Signal:** [Positive] — An association between a behavior and an entity is a strong indicator that the entity might exhibit the behavior.

**Confidence:** [Medium] — Association is a weaker condition than `performs` or `exhibits`, but it is still a highly relevant signal that connects the Head and Tail in a meaningful way.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, single edge between the Head and Tail.

**Verification Query:** Does the Head have an `associated_with` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbor list contains the entry `associated_with -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group` for query `(individual behavior, exhibits_inv, ?)`): The entity dictionary for the head `individual behavior` contains the edge `- associated_with -> family group`. — Hard Negative contrast: `amphibian` is a hard negative for this query. The entity dictionary for `individual behavior` does not contain an `associated_with -> amphibian` edge.

**Rationale:** If the knowledge graph explicitly states that a behavior (Head) is associated with an entity (Tail), it is highly plausible that the entity exhibits that behavior. This pattern captures this direct structural evidence.

### Pattern 3.4: Tail Type via `isa` Hierarchy

**Signal:** [Positive] — This pattern structurally verifies that the Tail is of a valid type (an organism or a group) to exhibit behavior.

**Confidence:** [Medium] — This is a strong filtering criterion but has low discriminative power among validly-typed candidates. It's a necessary but not sufficient condition.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isa` edge.

**Verification Query:** Does the Tail have an `isa` edge to the entity `organism` or the entity `group`?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains `isa -> organism` or `isa -> group`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile`): `- isa -> organism`. Correct answer (`family group`): `- isa -> group`. — Hard Negative contrast: `virus` is a hard negative for `(behavior, exhibits_inv, ?)`. Its dictionary shows `isa -> entity` and `isa -> physical object`, but not `isa -> organism` or `isa -> group`.

**Rationale:** This pattern uses the graph's own type system (`isa` links) to enforce the semantic constraint that only organisms or groups can exhibit behavior. It is more reliable than purely textual analysis (Pattern 2.1) when the structure is present.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Preference

**Signal:** [Positive] — This pattern favors more specific concepts over general ones, reflecting how knowledge is often represented.

**Confidence:** [Low] — This is a heuristic for tie-breaking or ranking, as broad categories can sometimes be correct. Its reliability depends on the KG's modeling conventions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a specific class of organism or group, rather than a top-level, highly general category like "organism"?

**Where to Apply:** The entity names of the Tail candidates, comparing their relative levels of abstraction.

**Accept if:** The Tail represents a more specific concept than other competing candidates (e.g., `animal` is more specific than `organism`).

**Concrete Example:**
- For `[Positive]`: Principle: "Exhibits" relations are typically asserted on the most specific applicable class (e.g., we say "birds fly," not "animals fly"). — Correct answer type: For `(behavior, exhibits_inv, ?)`, `animal` is a correct answer. — Hard Negative contrast: `organism` is a hard negative for the same query. From a domain knowledge perspective, `organism` is too broad, including microbes and plants which don't exhibit "behavior" in the same sense as animals. `animal` is a more appropriate and specific level of abstraction.

**Rationale:** Knowledge graphs often encode facts at the most specific level possible. This pattern uses that principle as a heuristic to prefer candidates like `animal` or `bird` over an overly broad category like `organism`, which is a good strategy when direct structural evidence is ambiguous or absent.

### Pattern 4.2: Actor-Behavior Plausibility

**Signal:** [Positive] — This pattern uses common-sense reasoning to match the type of behavior with a plausible actor.

**Confidence:** [Low] — This relies on interpreting the semantics of entity names, which can be ambiguous. It serves as a fallback when structural signals are missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity a type of actor that can plausibly perform the specific type of action described by the Head (e.g., social vs. individual)?

**Where to Apply:** The entity names of the Head and Tail.

**Accept if:** The Tail is a type of entity known to perform the action. For example, if the Head is `social behavior`, the Tail should be a social animal or a human group.

**Concrete Example:**
- For `[Positive]`: Principle: Only entities capable of social interaction can exhibit social behavior. — Correct answer type: For `(social behavior, exhibits_inv, ?)`, a correct answer is `group`. A group is by definition a social construct and a plausible actor for social behaviors. — Hard Negative contrast: For `(individual behavior, exhibits_inv, ?)`, `group` is a hard negative. While individuals *in* a group show individual behavior, the "group" as a single entity is a less plausible actor for "individual behavior" than it is for "social behavior".

**Rationale:** This pattern provides a reasoning path when structural links are absent. It leverages the semantic distinction in the names of behaviors (e.g., "social" vs. "individual") to assess the plausibility of a candidate Tail, helping to discriminate in cases like `group` being a valid exhibitor of social but not individual behavior.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | High       | Semantic          | Always; this is the core inheritance logic for this relation.              |
| 2    | 3.2        | [Positive] | High       | Deterministic     | When a direct `performs` link exists between Head and Tail.                |
| 3    | 3.3        | [Positive] | Medium     | Deterministic     | When a direct `associated_with` link exists between Head and Tail.         |
| 4    | 3.4        | [Positive] | Medium     | Deterministic     | To filter candidates based on their structural type (`organism` or `group`). |
| 5    | 2.1        | [Positive] | High       | Semantic          | When structural type information (Pattern 3.4) is missing.                 |
| 6    | 4.2        | [Positive] | Low        | Semantic          | As a fallback to check semantic plausibility (e.g., social vs. individual). |
| 7    | 4.1        | [Positive] | Low        | Semantic          | As a heuristic to rank candidates by specificity (e.g., `animal` vs `organism`). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it represents the most powerful and generalizable inference rule: inheritance through a concept hierarchy. It explains the widest range of cases with high precision.
- **Patterns 3.2 and 3.3** are ranked next as they represent direct, 1-hop structural evidence. `performs` (3.2) is semantically stronger than `associated_with` (3.3), so it is ranked higher.
- **Pattern 3.4** is a fundamental structural type check. It's ranked below the more direct evidence patterns because while it's a good filter, it's less discriminative among plausible candidates.
- **Pattern 2.1** is the textual equivalent of 3.4 and is ranked lower as structural evidence is preferred over semantic interpretation of text.
- **Patterns 4.2 and 4.1** are ranked last as they rely on general knowledge. They are useful fallbacks for ranking or for handling entities with sparse structural information, but they are less precise than patterns based on concrete graph structure. 4.2 is slightly more useful than 4.1 as it can actively discriminate between behavior types.