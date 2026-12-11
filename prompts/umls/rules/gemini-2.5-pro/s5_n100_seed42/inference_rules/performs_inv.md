# Relation Analysis: `performs_inv`

## 1. Basic Properties

**Core Meaning:** The Head (an activity, behavior, or procedure) is performed by the Tail (an agent, typically a group of people). This is the inverse of the `performs` relation, so `(Head, performs_inv, Tail)` is equivalent to `(Tail, performs, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group

**Signal:** [Positive] — This signal identifies that the candidate is an agentive entity of the correct type (a group) to be a performer.

**Confidence:** [High] — In all sample cases, every correct answer is an entity whose name ends with "group", and most hard negatives are not groups.

**Verification Type:** [Deterministic] — This is a direct string match on the entity name, which is unambiguous.

**Verification Query:** Does the Tail entity's name end with the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name ends with the suffix " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): "family group" — Hard Negative contrast: The name `diagnostic procedure` does not end with " group".

**Rationale:** The `performs` relation in this knowledge graph connects actors (performers) to actions. The actors in all provided examples are explicitly named as types of "group". This strong naming convention is a highly reliable indicator of the entity's type and its capability to be a performer.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Performs a Super-Activity of the Head

**Signal:** [Positive] — This suggests the candidate is the right type of actor for a general class of action that includes the specific Head action.

**Confidence:** [High] — If a candidate performs a general activity (e.g., `activity`), it is very likely to perform a specific type of that activity (e.g., `daily or recreational activity`).

**Verification Type:** [Semantic] — This requires looking up the type hierarchy of the Head entity, which is a semantic operation.

**Verification Query:** Does the Tail candidate have an outgoing `performs` edge to an entity that is a direct or indirect hypernym of the Head?

**Where to Check:** The Tail candidate's outgoing `performs` edges, and the Head's `isa` (hypernym) path.

**Accept if:** The Tail has an edge `performs -> X` and the Head has an edge `isa -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group` for head `daily or recreational activity`): The head `daily or recreational activity` has an edge `- isa -> \`activity\``. The candidate `family group` has the edge `- performs -> \`activity\``. — Hard Negative contrast: The hard negative `diagnostic procedure` is an activity itself and has `performs_inv` edges, not outgoing `performs` edges to a super-activity.

**Rationale:** This pattern generalizes from the specific action in the query to the broader capabilities of the candidate. It's a powerful way to infer behavior based on established patterns, especially when the exact `(Tail, performs, Head)` edge is the one being predicted.

### Pattern 3.2: Tail Exhibits the Head Behavior

**Signal:** [Positive] — The `exhibits` relation is a semantic near-synonym for `performs` when the action is a behavior, making this a very strong signal.

**Confidence:** [High] — For behavioral heads, `exhibits` and `performs` are used interchangeably to link an actor to the behavior. The presence of one strongly implies the other.

**Verification Type:** [Deterministic] — This is a check for a specific, observable edge in the graph.

**Verification Query:** Does the Tail candidate have an outgoing `exhibits` edge pointing to the Head entity?

**Where to Check:** The Tail candidate's outgoing edges, or equivalently, the Head's incoming `exhibits_inv` edges.

**Accept if:** The graph contains the edge `(Tail, exhibits, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group` for head `behavior`): The `behavior` entity dictionary shows the edge `- exhibits_inv -> \`population group\``, which is equivalent to `(population group, exhibits, behavior)`. — Hard Negative contrast: The hard negative `diagnostic procedure` has no `exhibits` relationship with `behavior`.

**Rationale:** This pattern captures a very strong semantic overlap between two different relations. When the Head is a `behavior`, an entity that `exhibits` it is almost certainly also an entity that `performs` it.

### Pattern 3.3: Candidate is Measured/Analyzed by Head

**Signal:** [Negative] — This pattern identifies candidates that are the object or subject matter of a procedure, not the performer of it.

**Confidence:** [High] — If a procedure measures or analyzes a substance, that substance is definitionally not the agent performing the procedure. This is a strong disqualifier.

**Verification Type:** [Deterministic] — This is a check for a specific, observable edge between the Head and the candidate.

**Verification Query:** Does the Head have an outgoing `measures` or `analyzes` edge pointing to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The graph contains the edge `(Head, measures, Tail)` OR `(Head, analyzes, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid` for head `diagnostic procedure`): The `diagnostic procedure` entity dictionary shows the edge `- measures -> \`lipid\``. — Correct answer contrast: The correct answer `patient or disabled group` is not measured by the `diagnostic procedure`; no such edge exists.

**Rationale:** This pattern effectively resolves ambiguity for procedure-type heads. Candidates with high structural similarity might be linked because they are the *object* of the action. This pattern uses the specific relation types (`measures`, `analyzes`) to correctly identify this alternative role and disqualify the candidate as a performer.

### Pattern 3.4: Candidate has Professional Capabilities

**Signal:** [Negative] — This signal helps distinguish between lay groups (subjects of a procedure) and professional groups (actors who conduct procedures), a distinction that appears to be a specific modeling choice in the KG.

**Confidence:** [Medium] — This is an interpretation of a subtle modeling choice seen in Sample 2. It is effective for that case but may not generalize perfectly if the KG's modeling is inconsistent.

**Verification Type:** [Semantic] — It requires interpreting relations like `diagnoses` or `manages` as indicators of professional capability.

**Verification Query:** Does the Tail candidate have an outgoing `diagnoses`, `manages`, or `practices` edge to any entity?

**Where to Check:** The Tail candidate's outgoing edges.

**Accept if:** The Tail has an outgoing edge of type `diagnoses`, `manages`, or `practices`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group` for head `diagnostic procedure`): The candidate has the edge `- diagnoses -> \`disease or syndrome\``. — Correct answer contrast: The correct answer `patient or disabled group` has no outgoing `diagnoses`, `manages`, or `practices` edges.

**Rationale:** In some contexts (like `diagnostic procedure`), the KG appears to model lay groups (`patient group`, `age group`) as "performing" the procedure (i.e., undergoing it), while professional groups are the implicit actors but are not linked via `performs_inv`. The presence of professional-action edges like `diagnoses` serves as a marker for this latter type of group, which should be excluded as a candidate in this specific context.

### Pattern 3.5: Tail is a type of Group

**Signal:** [Positive] — This provides structural confirmation that the candidate belongs to the correct high-level category of entities that can be performers.

**Confidence:** [Medium] — While being a `group` is a good indicator, the textual name pattern (2.1) has better coverage in the samples. This pattern is a useful structural complement.

**Verification Type:** [Deterministic] — This is a direct check for an `isa` relationship in the graph.

**Verification Query:** Does the Tail candidate have an `isa` edge to the `group` entity, or is the candidate the `group` entity itself?

**Where to Check:** The Tail candidate's outgoing `isa` edges.

**Accept if:** The Tail has an edge `isa -> group` OR the Tail's name is "group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): The entity dictionary shows `- isa -> \`group\``. — Hard Negative contrast: The hard negative `diagnostic procedure` has no `isa -> group` edge.

**Rationale:** This pattern validates the candidate's type using the explicit ontological structure (`isa` links) of the graph. It reinforces the finding from the textual pattern that performers in this KG are groups.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor vs. Action/Object Distinction

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that the performer of an action must be an agent.

**Confidence:** [High] — This is a core ontological principle. An action requires an actor; an object or an abstract concept cannot perform an action.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail candidate an agent or group of agents capable of performing an action, as opposed to being an action, object, substance, or abstract concept itself?

**Where to Apply:** The name and definition of the Tail candidate, interpreted through the lens of basic ontology.

**Accept if:** The Tail entity can be understood as an agentive entity (e.g., a person, group of people, organization, or organism).

**Concrete Example:**
- For `[Positive]`: Principle: "The `performs` relation connects an agent to an action; the performer must be capable of agency." — Correct answer type: "Entities like `family group` or `professional or occupational group` represent collections of agents (humans) who can perform actions." — Hard Negative contrast: "Entities like `lipid` (a substance), `diagnostic procedure` (an action), or `intellectual product` (an abstract concept) are not agents and are categorically incapable of performing actions."

**Rationale:** This pattern provides a crucial semantic fallback when specific textual or structural signals are weak or misleading. It prevents nonsensical inferences by ensuring that candidates conform to the basic ontological requirements of the `performs` relation, filtering out candidates that are categorically incorrect regardless of any incidental structural similarity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first; strong disqualifier for procedure-type heads.          |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Primary positive identifier; candidate name should end in "group".         |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When Head is a `behavior`, this is a very strong positive signal.          |
| 4    | 3.1        | [Positive] | [High]     | [Semantic]        | Strong general pattern; check if candidate performs a super-activity.      |
| 5    | 3.4        | [Negative] | [Medium]   | [Semantic]        | To resolve ambiguity between professional actors and lay-group subjects.   |
| 6    | 3.5        | [Positive] | [Medium]   | [Deterministic]   | Good structural confirmation that the candidate is in the `group` hierarchy. |
| 7    | 4.1        | [Positive] | [High]     | [Semantic]        | Fallback semantic check to ensure the candidate is an agent.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.3):** A high-precision negative pattern is the most efficient way to prune the search space. Disqualifying a candidate that is the *object* of a procedure is a definitive and powerful rule.
- **Rank 2 (P2.1):** This textual pattern is the most reliable and broadly applicable positive signal. The "group" naming convention is a near-perfect filter for valid candidates in the sample data.
- **Rank 3 (P3.2):** This pattern is extremely precise for a specific subset of queries (where the head is a `behavior`). Its near-synonymy with `performs` in this context makes it a top-tier signal when applicable.
- **Rank 4 (P3.1):** This structural pattern is a powerful generalization that identifies capable actors even if the specific `performs` link is missing, making it a robust positive signal.
- **Rank 5 (P3.4):** This is a more nuanced negative pattern that handles a specific, tricky ambiguity in the data (professional vs. lay groups). It's ranked lower because it's more interpretive and may be specific to certain modeling choices.
- **Rank 6 (P3.5):** This structural check (`isa -> group`) is good confirmation but is largely subsumed by the more comprehensive textual pattern (P2.1) and is therefore ranked lower.
- **Rank 7 (P4.1):** The general knowledge pattern is the ultimate safety net, ensuring that the fundamental semantics of the relation are respected. It is ranked last as it is less specific than the KG-grounded signals.