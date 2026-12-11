# Relation Analysis: `carries_out_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent, actor, or structure that performs or is responsible for the Head, which is a process, function, or activity. This is the inverse of the `carries_out` relation, meaning `(Tail, carries_out, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Indicates Actor Type

**Signal:** [Positive] — This pattern identifies candidates that belong to the two primary classes of actors observed in the data: organizations and biological components.

**Confidence:** [High] — The naming conventions for correct Tail entities are very consistent across the samples, falling into one of these two categories.

**Verification Type:** [Semantic] — This requires recognizing keywords that signify a type, which is a semantic task.

**Verification Query:** Does the Tail's name contain keywords indicating it is an organization (e.g., "organization", "society") or a biological actor (e.g., "gene", "cell", "receptor")?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains "organization", "society", OR "gene", "genome", "cell", "receptor".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care related organization`): "health care related **organization**" — Hard Negative contrast: `sign or symptom` (from Sample 1) does not contain any of the specified keywords.

**Rationale:** The agents (Tails) that carry out actions (Heads) in this knowledge graph are consistently named in a way that reveals their type. This pattern captures these two distinct but important naming conventions.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence of `location_of`

**Signal:** [Positive] — This pattern identifies a strong co-occurring relationship where the actor is also the location of the activity.

**Confidence:** [High] — This structural relationship, `(Tail, location_of, Head)`, is present in the vast majority of correct examples and effectively filters out many hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Candidate, location_of, Head)` exist in the graph?

**Where to Check:** The Candidate's outgoing edges in the Entity Dictionary.

**Accept if:** The Candidate has an outgoing `location_of` edge pointing to the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care related organization`): `- location_of -> therapeutic or preventive procedure` — Hard Negative contrast: The dictionary for `sign or symptom` (from Sample 1) shows no outgoing `location_of` edge to `therapeutic or preventive procedure`.

**Rationale:** An activity or function (Head) is often carried out by the entity (Tail) at which it is physically or conceptually located. This structural correlation is a highly reliable indicator for the `carries_out` relationship.

### Pattern 3.2: Tail is an Organization or Anatomical Structure

**Signal:** [Positive] — This pattern validates that the candidate belongs to a valid semantic super-class for an actor in this domain.

**Confidence:** [High] — All correct answers in the samples are instances of either `organization` or `fully formed anatomical structure`, making this a reliable type filter.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isa` edge.

**Verification Query:** Does the Candidate have an `isa` edge to `organization` or `fully formed anatomical structure`?

**Where to Check:** The Candidate's outgoing `isa` edges in the Entity Dictionary.

**Accept if:** The Candidate has an edge `isa -> organization` OR `isa -> fully formed anatomical structure`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`gene or genome`): `- isa -> fully formed anatomical structure` — Hard Negative contrast: The dictionary for `sign or symptom` (from Sample 1) has no `isa` edge to either `organization` or `fully formed anatomical structure`.

**Rationale:** The agents capable of `carrying out` actions in this KG are consistently modeled as belonging to one of two high-level types. This pattern uses the `isa` hierarchy to enforce this strong type constraint, filtering out candidates of inappropriate types like conditions, phenomena, or attributes.

### Pattern 3.3: Head Treats Candidate

**Signal:** [Negative] — This pattern identifies candidates that are the object of a therapeutic action, which is mutually exclusive with being the actor performing it.

**Confidence:** [High] — If a procedure (Head) treats a condition (Candidate), the condition cannot be the agent carrying out the procedure.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge.

**Verification Query:** Does an edge `(Head, treats, Candidate)` exist in the graph?

**Where to Check:** The Head's outgoing edges.

**Accept if:** The Head has an outgoing `treats` edge pointing to the Candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`injury or poisoning`): The dictionary for the Head `therapeutic or preventive procedure` shows the edge `- treats -> injury or poisoning`. — Correct answer contrast: No `(therapeutic or preventive procedure, treats, health care related organization)` edge exists; an organization is not a condition to be treated.

**Rationale:** The `treats` relation defines a patient/object role for the candidate with respect to the Head (a procedure). This role is semantically incompatible with the agent role implied by `carries_out_inv`. This provides a powerful and precise exclusion criterion.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent/Action Congruence

**Signal:** [Positive] — This pattern provides a semantic check on the fundamental logic of the relation: an agent must be capable of performing the specified action.

**Confidence:** [Medium] — While this principle is universally true for the relation, its application requires semantic interpretation, which can be less precise than deterministic structural checks. It is most useful as a fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Candidate an agent semantically capable of performing the action described by the Head?

**Where to Apply:** The names and descriptions of the Head and Candidate entities.

**Accept if:** The semantic type of the Candidate is a plausible actor for the semantic type of the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Actions are performed by agents with corresponding capabilities." — Correct answer type: For a Head like `health care activity`, a Tail like `health care related organization` is a congruent agent, as healthcare organizations are entities that perform healthcare activities. — Hard Negative contrast: For the same Head, a Tail like `injury or poisoning` is not an agent but a passive condition, and thus lacks the capability to perform an activity.

**Rationale:** This pattern captures the core meaning of agency inherent in the `carries_out` relation. It serves as a crucial semantic backstop to rule out candidates that are phenomena, objects, or abstract concepts rather than actors, especially in cases where more specific textual or structural signals are absent or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first; strongly excludes candidates that are medical conditions. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply when Head is an activity/function; strong positive structural signal. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | A primary type filter to ensure the candidate is an organization or structure. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | A textual check for actor type; useful when `isa` links are sparse.        |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | A general semantic fallback to verify the agent-action relationship.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.3** is ranked first because it is a highly precise, deterministic exclusion rule. Identifying a candidate as the object of a `treats` relation definitively disqualifies it from being the actor.
- **Pattern 3.1** is ranked second as it's the strongest positive structural signal, linking the actor to the action via location. It has high precision and covers the majority of correct cases across different domains (organizational and biological).
- **Pattern 3.2** is ranked third. It provides a crucial, high-confidence type check using the `isa` hierarchy, ensuring the candidate is a valid type of actor. It is broader than 3.1 but essential for filtering.
- **Pattern 2.1** is ranked fourth as a textual proxy for Pattern 3.2. It is useful but relies on naming conventions, which can be less reliable than explicit structural `isa` links.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it provides a fundamental semantic check but is less precise and harder to automate. It is best used as a final validation step or when more concrete signals are unavailable.