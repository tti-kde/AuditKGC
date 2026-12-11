# Relation Analysis: `uses_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an object, substance, or concept that is used by the Tail. The Tail is an agent (e.g., a group) or an activity (e.g., a procedure) that performs the action of using the Head.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an "Actor" Entity

**Signal:** [Positive] — This pattern identifies candidates that are semantically capable of performing a 'uses' action, which is a prerequisite for this relation.

**Confidence:** [High] — An entity that has no outgoing `uses` edges to any object is very unlikely to be a correct "user" for the specific Head in the query. This is a powerful filter.

**Verification Type:** [Deterministic] — This is a direct check for the existence of at least one specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing `uses` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains at least one edge of the type `uses`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`group`): `- uses -> clinical drug` — Hard Negative contrast: The `pathologic function` entity (a hard negative in Sample 2) has no outgoing `uses` edges in its dictionary entry, indicating it is not an "actor" entity and cannot use things.

**Rationale:** This pattern establishes the fundamental semantic role of the Tail as an agent or activity that can employ resources. Candidates that do not fit this role (e.g., states, passive functions) are effectively filtered out.

### Pattern 3.2: Tail Uses a Superclass of the Head

**Signal:** [Positive] — This pattern follows a standard ontological inference: if an entity uses a general category of things, it is plausible that it also uses a specific member of that category.

**Confidence:** [High] — This provides strong, direct evidence linking the Tail's known behaviors to the Head's specific type. It is a highly precise signal when present.

**Verification Type:** [Semantic] — This requires resolving the `isa` hierarchy of the Head, which is a semantic operation.

**Verification Query:** Does the Tail have a `uses` edge to an entity `Z`, where the Head has an `isa` (or `isa` chain) relationship to `Z`?

**Where to Check:** The Tail's outgoing `uses` edges and the Head's incoming `isa` edges.

**Accept if:** A common entity `Z` is found such that `(Tail, uses, Z)` and `(Head, isa*, Z)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`age group`): `- uses -> medical device` — The query Head `drug delivery device` has an edge `isa -> medical device`. This creates the path `(age group, uses, medical device)` and `(drug delivery device, isa, medical device)`. — Hard Negative contrast: The hard negative `molecular biology research technique` has an edge `- uses -> research device`, but the Head `drug delivery device` is not a type of `research device`.

**Rationale:** This pattern operationalizes a common-sense rule of generalization. It is highly reliable because it is grounded in both the Tail's demonstrated behavior (`uses`) and the Head's formal classification (`isa`).

### Pattern 3.3: Tail Produces the Head

**Signal:** [Positive] — An entity that produces a tool or resource is often also a user of that same tool or resource.

**Confidence:** [Medium] — This is a strong correlational signal, as production and use are often linked activities. However, it is not a logically necessary connection, and it can sometimes fire for hard negatives where the producer is distinct from the user.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge between the Head and Tail.

**Verification Query:** Does the Tail have a `produces` edge pointing to the Head?

**Where to Check:** The Tail's outgoing `produces` edges (or, equivalently, the Head's incoming `produces_inv` edges).

**Accept if:** The edge `(Tail, produces, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): `- produces -> drug delivery device` — Hard Negative contrast: The hard negative `diagnostic procedure` (from Sample 1) does not have a `produces` edge pointing to `drug delivery device` in its dictionary entry.

**Rationale:** This pattern captures a common real-world heuristic where creators are also users. It is particularly effective for identifying groups that use the products they create, but it is less precise than patterns based on the `uses` relation itself.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor/Action Uses a Resource

**Signal:** [Positive] — This pattern provides a basic semantic sanity check: the `uses` relation connects an actor or action to a resource, not a passive state to an object.

**Confidence:** [Medium] — This is a reliable principle for filtering out categorically incorrect candidates, but it lacks the precision to distinguish between multiple plausible actors or actions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the entity types, is the Tail an actor (e.g., a person, group, organization) or an action (e.g., a procedure, activity), and is the Head a resource (e.g., a tool, substance, concept) that can be used?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Tail's type is agentive (an actor or action) and the Head's type is a consumable or usable resource.

**Concrete Example:**
- For `[Positive]`: Principle: "Active agents or actions use resources, while passive processes or states do not." — Correct answer type: A `diagnostic procedure` is an action that can logically 'use' a `pharmacologic substance` as part of its execution. — Hard Negative contrast: A `pathologic function` (from Sample 2) is a biological state or process; it is not an agent and cannot 'use' a `clinical drug` in an active, intentional sense. It may be affected by a drug, but that is a different relationship.

**Rationale:** This pattern applies a fundamental understanding of agent-object semantics. It serves as a crucial fallback when structural signals are ambiguous or absent, allowing the system to reject candidates that are structurally similar but semantically nonsensical for the `uses` relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.2        | [Positive]            | [High]     | [Semantic]        | Always apply as a high-precision positive signal. |
| 2    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply as a primary filter for candidate viability. |
| 3    | 3.3        | [Positive]            | [Medium]   | [Deterministic]   | Apply when `uses`-based patterns are absent. |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Apply as a fallback semantic sanity check. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **1. Pattern 3.2 (Tail Uses a Superclass of the Head):** Ranked first for its high precision. It combines direct behavioral evidence (`uses`) with ontological structure (`isa`), making it the most logically sound and specific positive signal.
- **2. Pattern 3.1 (Tail is an "Actor" Entity):** Ranked second. While less specific to the query Head than 3.2, it is a critical, high-confidence filter. A candidate failing this check is almost certainly incorrect, making it a foundational test of a candidate's viability.
- **3. Pattern 3.3 (Tail Produces the Head):** Ranked third. This pattern is a strong heuristic but is correlational, not definitional. It is less reliable than patterns directly involving the `uses` or `isa` relations, as production does not strictly entail use.
- **4. Pattern 4.1 (Actor/Action Uses a Resource):** Ranked last. This general knowledge pattern provides a crucial semantic backstop to filter out categorically invalid candidates (like `pathologic function`). It is ranked lower because it lacks the specificity to discriminate between plausible, structurally similar candidates (e.g., `diagnostic procedure` vs. `laboratory procedure`).