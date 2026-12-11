# Relation Analysis: `carries_out_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an activity, process, or procedure, and the Tail is an actor (typically an organization or group) that performs or executes the Head activity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Actor/Organization

**Signal:** [Positive] — This is a positive signal because only actors, such as organizations, can "carry out" an activity.

**Confidence:** [Medium] — This pattern correctly identifies the broad category of the Tail but is not sufficient to distinguish between correct answers and closely related hard negatives (e.g., `professional society`).

**Verification Type:** [Semantic] — This requires interpreting the name and definition to determine if the entity represents an actor, not just matching keywords.

**Verification Query:** Does the Tail's name or definition describe it as an organization, society, group of people, or an entity with a purpose that can perform actions?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name contains words like "organization", "society", or "group", or the definition describes an entity comprising people with a collective purpose.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organization`): "An organization or organisation is an entity comprising multiple people, such as an institution or an association, that has a particular purpose." — Hard Negative contrast: The name of `research activity` identifies it as an action, not an actor, and its definition describes it as a "list" or "subset" of institutions, not the acting entity itself.

**Rationale:** The `carries_out` relation requires an actor as its subject. This pattern filters for entities that are textually described as actors, which is a necessary (but not always sufficient) condition. It effectively filters out candidates that are clearly processes, conditions, or phenomena.

### Pattern 2.2: Tail is a Process or Phenomenon

**Signal:** [Negative] — This is a negative signal because an activity or phenomenon cannot be the actor that carries out another activity.

**Confidence:** [High] — This pattern identifies a fundamental type mismatch. If a candidate is an action or event, it cannot be the agent performing an action.

**Verification Type:** [Semantic] — While some names are deterministic (e.g., ending in "activity"), interpreting whether something is a "phenomenon" or "condition" requires semantic understanding.

**Verification Query:** Does the Tail's name or definition identify it as an activity, process, phenomenon, effect, or medical condition?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name contains keywords like "activity", "process", "phenomenon", "effect", "injury", "disease", or the definition describes it as such.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`research activity`): The entity name ends with the word "activity". — Correct answer contrast: The name `organization` does not contain any such keywords and its definition describes an actor.

**Rationale:** This pattern provides a strong exclusionary rule based on ontological typing. The subject of `carries_out` (and thus the tail of `carries_out_inv`) must be an agent. This pattern reliably disqualifies candidates that are actions, events, or states.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence via `location_of`

**Signal:** [Positive] — This is a positive signal because if an organization is the location where a procedure happens, it is highly probable that the organization is also responsible for carrying it out.

**Confidence:** [High] — This pattern identifies a very strong structural correlation. The path `(Tail, location_of, Head)` is a powerful proxy for `(Tail, carries_out, Head)`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail entity have a `location_of` edge pointing to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `- location_of -> \`\_\_Head\``, where `__Head` is the name of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care related organization`): `- location_of -> \`\_\_diagnostic procedure\`` — Hard Negative contrast: The entity dictionary for `research activity` shows no `location_of` edge pointing to `diagnostic procedure`.

**Rationale:** This pattern leverages a common co-occurrence in biomedical knowledge graphs. The entity that provides the physical location for an activity (e.g., a hospital for a surgery) is almost always the same entity responsible for executing it. While it doesn't filter out all hard negatives (`professional society`), its presence is a very strong positive indicator.

### Pattern 3.2: Tail is a Structural Actor

**Signal:** [Positive] — This is a positive signal because an entity that carries out other activities is structurally typed as an "actor," making it a plausible candidate to carry out the Head's activity.

**Confidence:** [Medium] — This is a good general heuristic to confirm the Tail is an actor, but it doesn't guarantee it performs the *specific* activity of the Head.

**Verification Type:** [Deterministic] — This pattern checks for the existence of any outgoing `carries_out` edge from the Tail.

**Verification Query:** Does the Tail entity have at least one outgoing `carries_out` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge starting with `carries_out ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organization`): `- carries_out -> \`\_\_educational activity\`` — Hard Negative contrast: The entity dictionary for `injury or poisoning` contains no outgoing `carries_out` edges, indicating it is not a structural actor.

**Rationale:** This pattern checks if the candidate entity has the structural role of an actor elsewhere in the graph. Entities that never carry out any activities are very unlikely to be the correct answer for a `carries_out_inv` query. This helps filter out non-actors like conditions or phenomena that might have slipped past textual filters.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor-Activity Semantic Coherence

**Signal:** [Positive] — This is a positive signal because it refines the selection of actors to those whose primary function aligns with the specific activity.

**Confidence:** [Medium] — This relies on nuanced domain understanding, which can be subjective, but it is crucial for distinguishing between highly similar candidates (e.g., a hospital vs. a medical association).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the specific type of organization described by the Tail a primary agent for directly providing or executing the specific type of activity described by the Head?

**Where to Apply:** The definitions of the Head and Tail entities, interpreted through the lens of domain knowledge about how organizations function.

**Accept if:** The Tail's definition implies direct service provision or operational execution (e.g., a hospital, a clinic) that is directly relevant to the Head's activity domain (e.g., diagnosis, treatment).

**Concrete Example:**
- For `[Positive]`: Principle: "Organizations that provide direct health services are the primary entities that carry out diagnostic procedures." — Correct answer type: A `health care related organization` (e.g., a hospital or clinic) is defined by its role in providing health services, including diagnosis. — Hard Negative contrast: A `professional society` (e.g., the American Medical Association) is primarily an advocacy, standards, or membership body; it does not typically provide direct diagnostic services to patients itself.

**Rationale:** This pattern addresses the limitations of broad textual and structural signals. While multiple entities might be "organizations" (Pattern 2.1) and even be the "location of" an activity (Pattern 3.1), general knowledge helps distinguish the entity whose core purpose is to *perform* that activity from those with a more peripheral relationship.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Negative | High       | Semantic          | Always apply first to disqualify candidates that are not actors.           |
| 2    | 3.1        | Positive | High       | Deterministic     | Apply to remaining candidates; strong evidence for inclusion if present.   |
| 3    | 4.1        | Positive | Medium     | Semantic          | Apply to distinguish between plausible actors (e.g., service vs. advocacy). |
| 4    | 3.2        | Positive | Medium     | Deterministic     | As a fallback or confirmation that the candidate is a structural actor.    |
| 5    | 2.1        | Positive | Medium     | Semantic          | As a general confirmation that the candidate is textually an organization. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because it is a high-confidence negative filter that removes fundamentally incorrect candidate types (processes, conditions) at the start.
- **Pattern 3.1** is ranked second as the strongest positive signal. Its deterministic nature and high correlation with the target relation make it the most reliable piece of evidence for inclusion.
- **Pattern 4.1** is ranked third because it provides the necessary semantic nuance to resolve ambiguity between candidates that pass the initial filters, such as distinguishing a service provider from an advocacy group. It is essential for handling the hardest negatives.
- **Pattern 3.2** is ranked fourth. It's a useful structural heuristic to confirm a candidate's role as an actor but is less specific than Pattern 3.1.
- **Pattern 2.1** is ranked last. It is the most general positive signal and serves as a basic sanity check, but it has the lowest precision of the group.