# Relation Analysis: `performs`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a group or agent, carries out the Tail entity, which is an activity, process, or behavior.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity or Process

**Signal:** [Positive] — This is a positive signal because the `performs` relation requires the object of the relation (the Tail) to be an action or process.

**Confidence:** [High] — All correct answers are types of activities, procedures, or behaviors, indicating this is a strong type constraint for the Tail.

**Verification Type:** [Semantic] — This requires interpreting the Tail's name or definition to identify it as an action, not just matching a literal string.

**Verification Query:** Does the Tail's name or definition indicate it is a type of activity, procedure, behavior, or technique?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords such as "activity", "procedure", "behavior", or "technique".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): "health care **activity**" — Hard Negative contrast: The name `family group` does not contain any keywords indicating it is an activity; instead, it indicates it is a group.

**Rationale:** The `performs` relation connects an agent to an action. This pattern verifies that the Tail entity is, in fact, an action-like concept. It's a fundamental check on the semantic type of the Tail.

### Pattern 2.2: Tail is a Group

**Signal:** [Negative] — This is a negative signal because an agent cannot "perform" another agent or group; this indicates a semantic type mismatch.

**Confidence:** [High] — This pattern identifies a fundamental ontological error. A group performing another group is nonsensical for this relation.

**Verification Type:** [Deterministic] — This pattern checks for a specific, unambiguous keyword ("group") in the Tail's name.

**Verification Query:** Does the Tail's name contain the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains the word "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`family group`): "family **group**" — Correct answer contrast: The name `diagnostic procedure` does not contain the word "group".

**Rationale:** This pattern effectively filters out candidates that are of the same semantic type as the Head (groups) rather than the correct type for the Tail (activities). The hard negatives `family group` and `population group` are correctly identified and excluded by this rule.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Performed by a Group

**Signal:** [Positive] — This is a positive signal because if an entity type is generally performed by groups, it is a plausible candidate for being performed by a specific group (the Head).

**Confidence:** [High] — This structural property is present in all correct answers and absent in the hard negatives that represent other groups, making it a very reliable indicator of the correct entity type.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge and neighbor in the graph.

**Verification Query:** Does the Tail have an outgoing `performs_inv` edge to the entity `group`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an edge of the form `- performs_inv -> \`\_\_group\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`activity`): `- performs_inv -> \`\_\_group\`` — Hard Negative contrast: The entity `family group` has no `performs_inv` edges in its neighbor list; it only has outgoing `performs` edges.

**Rationale:** This pattern structurally enforces the semantic type of the Tail. Entities that can be the object of a `performs` relation from a group should have incoming `performs` edges from groups, which are represented as outgoing `performs_inv` edges in the dictionary. This correctly filters out candidates like `family group` and `population group`.

### Pattern 3.2: Tail is a Type of Activity

**Signal:** [Positive] — This is a positive signal as it confirms the Tail belongs to the broad semantic category of "activity" or "event", which is the expected type for this relation.

**Confidence:** [Medium] — Most correct answers are subclasses of `activity`. However, some hard negatives (e.g., `occupational activity`) also satisfy this condition, so it is not perfectly discriminative on its own but serves as good supporting evidence.

**Verification Type:** [Semantic] — This pattern requires traversing `isa` links, which represents a semantic "is a type of" hierarchy.

**Verification Query:** Does the Tail have an `isa` (is a) relationship pointing to `activity` or `event`, either directly or through a chain of `isa` links?

**Where to Check:** The Tail's neighbor list for `isa` edges.

**Accept if:** The Tail's neighbor list contains an edge `- isa -> \`\_\_activity\`` or `- isa -> \`\_\_event\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- isa -> \`\_\_activity\`` — Hard Negative contrast: The entity `family group` has an edge `- isa -> \`\_\_group\``, indicating it is the wrong semantic type.

**Rationale:** This pattern uses the graph's class hierarchy to verify the Tail's type. It's a structural way to confirm the same intuition as the textual Pattern 2.1. It is useful for confirming a candidate is of the right general type, even if it doesn't distinguish between all correct and incorrect subtypes of activity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Group vs. Individual Action

**Signal:** [Negative] — This is a negative signal because a group, by definition, cannot perform an action that is exclusively individual.

**Confidence:** [High] — This is a strong logical constraint based on the definitions of "group" and "individual". A collective cannot perform a singular action.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name or definition explicitly describe it as an "individual" action or behavior?

**Where to Apply:** The Tail's name and definition, looking for the keyword "individual" as a qualifier for the action.

**Accept if:** The Tail's name contains the word "individual" (e.g., "individual behavior").

**Concrete Example:**
- For `[Negative]`: Principle: "A collective entity (a group) cannot perform an action defined as exclusively singular (individual)." — Hard Negative type: `individual behavior` is an action that, by its name, is performed by a single person, making it an invalid action for a group entity. — Correct answer contrast: `social behavior` is explicitly a group action, and `behavior` is a general term applicable to both individuals and groups.

**Rationale:** This pattern resolves the ambiguity between `behavior` (correct), `social behavior` (correct), and `individual behavior` (incorrect). While structurally similar, `individual behavior` is semantically incompatible with a group agent like `patient or disabled group`. This requires reasoning beyond simple graph structure.

### Pattern 4.2: Mismatch of Group Type and Activity Domain

**Signal:** [Negative] — This is a negative signal because the activity's domain is unrelated to the group's defining characteristic.

**Confidence:** [Medium] — This is a strong heuristic for pruning irrelevant candidates, but there could be exceptions. For the given sample, it correctly identifies hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail an activity from a domain (e.g., occupational, governmental) that is semantically inconsistent with the Head's group type (e.g., patient, family)?

**Where to Apply:** Compare the semantic domain implied by the Head's name (e.g., "patient") with the domain implied by the Tail's name (e.g., "occupational", "governmental").

**Accept if:** The Tail's name indicates a domain, such as "occupational" or "governmental", that does not align with the Head's defining characteristic.

**Concrete Example:**
- For `[Negative]`: Principle: "A group defined by a non-occupational, non-governmental characteristic (like health status) is unlikely to perform activities specific to those domains." — Hard Negative type: `occupational activity` and `governmental or regulatory activity` are activities tied to professional and state functions, which are not primary functions of a `patient or disabled group`. — Correct answer contrast: `health care activity` and `daily or recreational activity` are domains highly relevant to a group defined by health status.

**Rationale:** This pattern provides a finer level of discrimination than just checking if the Tail is an "activity". It uses world knowledge to assess the semantic compatibility between the specific type of group (Head) and the specific domain of the activity (Tail), explaining why `occupational activity` is a hard negative while `health care activity` is a correct answer.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate candidates that are groups, not activities.    |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply to eliminate activities explicitly defined as "individual".          |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate is a type of entity that can be performed.      |
| 4    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply to check for semantic mismatch between the group's type and activity's domain. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Use as a general check that the candidate is an activity-like concept.     |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use to confirm the candidate's class hierarchy aligns with being an activity.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 (Tail is a Group)** is ranked first because it is a high-precision, deterministic negative filter that catches fundamental type errors.
- **Pattern 4.1 (Group vs. Individual Action)** is ranked second as another high-precision negative filter that catches a clear logical contradiction.
- **Pattern 3.1 (Tail is Performed by a Group)** is the highest-ranked positive pattern. It is a strong, deterministic structural signal that confirms the candidate is of the correct ontological type.
- **Pattern 4.2 (Mismatch of Group Type and Activity Domain)** is ranked next. It's a powerful semantic filter but is ranked below the more absolute logical/structural rules because it relies on nuanced domain reasoning.
- **Pattern 2.1 (Tail is an Activity or Process)** and **Pattern 3.2 (Tail is a type of Activity)** are ranked last. They are good for broad categorization but have lower precision as they also fire on several hard negatives. They serve as useful confirmation or fallback signals.