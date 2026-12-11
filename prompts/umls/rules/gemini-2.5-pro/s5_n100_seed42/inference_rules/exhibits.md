# Relation Analysis: `exhibits`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is an organism or a group, demonstrates or characteristically shows the Tail entity, which is a type of behavior or activity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "behavior"

**Signal:** [Positive] — This indicates the candidate is of the correct semantic type (an action or mannerism), which is the core meaning of the relation's tail.

**Confidence:** [High] — All correct answers across all samples are a type of "behavior", and this keyword strongly distinguishes them from most hard negatives which are pathologies or objects.

**Verification Type:** [Deterministic] — This is a simple substring check on the entity name.

**Verification Query:** Does the Tail entity's name contain the word "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains the substring "behavior".

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior`): "individual behavior" — Hard Negative contrast: The name `congenital abnormality` does not contain the word "behavior".

**Rationale:** The `exhibits` relation in this knowledge graph connects agents (organisms, groups) to their actions. The word "behavior" is a direct and reliable textual marker for this category of action, consistently present in correct tails and absent in most hard negatives.

### Pattern 2.2: Tail Name Suggests Pathology, Object, or Abstract Concept

**Signal:** [Negative] — The presence of these keywords indicates the candidate is a condition, physical object, or abstract idea, none of which are "exhibited" in the sense of an action being performed.

**Confidence:** [High] — This pattern successfully identifies and excludes a large majority of the hard negatives across all samples, which are consistently pathologies, devices, or regulations.

**Verification Type:** [Deterministic] — This is a keyword search within the Tail's name.

**Verification Query:** Does the Tail entity's name contain any of the following keywords: "dysfunction", "abnormality", "process", "syndrome", "disease", "device", "law", "object", "classification", "product", "function"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell or molecular dysfunction`): "cell or molecular dysfunction" — Correct answer contrast: The name `behavior` does not contain any of the disqualifying keywords.

**Rationale:** This pattern acts as a strong filter against common incorrect candidate types. An entity that `exhibits` a behavior is an agent performing an action. Pathologies, physical objects, and abstract concepts are fundamentally different semantic types and are therefore invalid tails for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Type of Behavior or Activity

**Signal:** [Positive] — This pattern structurally confirms that the candidate belongs to the correct semantic class of 'behavior' or 'activity', which is the expected type for the tail of the `exhibits` relation.

**Confidence:** [High] — This is a very precise structural check. All correct answers are subclasses of `behavior` or `activity`, while hard negatives are not.

**Verification Type:** [Deterministic] — This involves checking for specific `isa` edges in the graph.

**Verification Query:** Does the Tail have an `isa` edge to the entity `behavior` or the entity `activity`?

**Where to Check:** The Tail entity's outgoing `isa` edges.

**Accept if:** An edge `isa -> `behavior`` or `isa -> `activity`` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior`): `- isa -> \`\_\_behavior\`` — Hard Negative contrast: The entity `congenital abnormality` has `- isa -> \`\_\_anatomical abnormality\`` but no `isa` edge to `behavior` or `activity`.

**Rationale:** The `isa` hierarchy provides a formal definition of an entity's type. By verifying that a candidate is structurally classified as a `behavior` or `activity`, we can be highly confident it is a valid candidate for an entity to `exhibit`. This is more robust than relying on name patterns alone.

### Pattern 3.2: Head-Tail Pathological or Partitive Relation

**Signal:** [Negative] — The existence of these relations indicates the Tail is a condition affecting the Head or a part of the Head, rather than a behavior the Head performs.

**Confidence:** [High] — This is a very reliable disqualifier. In the sample data, numerous hard negatives (pathologies, abnormalities) have these specific incoming relations from the Head, while no correct answers do.

**Verification Type:** [Deterministic] — This is a check for the existence of specific edges between the Head and Tail.

**Verification Query:** Does an edge of type `affects_inv`, `part_of_inv`, or `process_of_inv` exist from the Head to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has an edge of type `affects_inv`, `part_of_inv`, or `process_of_inv` pointing to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`congenital abnormality`): In the `human` entity dictionary: `- affects_inv -> \`\_\_congenital abnormality\`` and `- part_of_inv -> \`\_\_congenital abnormality\`` — Correct answer contrast: The `human` entity has no `affects_inv`, `part_of_inv`, or `process_of_inv` edge to `behavior`.

**Rationale:** Relations like `affects_inv` (is affected by), `part_of_inv` (has part), and `process_of_inv` (is process of) establish that the Tail is a property, part, or pathological process related to the Head. These relationships are semantically incompatible with the `exhibits` relation, which implies an agent performing an action.

### Pattern 3.3: Head Performs Tail

**Signal:** [Positive] — The `performs` relation is a semantic near-synonym for `exhibits`, especially for group entities, making its presence a strong positive signal.

**Confidence:** [Medium] — This is a strong indicator, as seen in samples for `age group` and `family group`. However, it can sometimes point to a correct but less specific answer (e.g., `behavior` when `individual behavior` is the precise answer), making it slightly less reliable than a direct type check.

**Verification Type:** [Deterministic] — This is a direct check for a `performs` edge.

**Verification Query:** Does the Head have a `performs` edge to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `performs -> Tail` exists from the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior`): In the `age group` entity dictionary: `- performs -> \`\_\_individual behavior\`` — Hard Negative contrast: The `age group` entity has no `performs` edge to `regulation or law`.

**Rationale:** The `performs` relation explicitly links an agent to an activity. This is semantically very close to `exhibits`. When this edge exists, it provides strong evidence that the Tail is an action associated with the Head, making it a plausible candidate for the `exhibits` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent Exhibits Action

**Signal:** [Positive] — This pattern captures the core semantic constraint of the relation: an agent (the Head) must be capable of performing an action (the Tail).

**Confidence:** [Medium] — This principle is fundamental to the relation but requires semantic interpretation, making it less precise than direct structural or textual evidence. It serves as a valuable fallback when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an agent (an organism or a group) and is the Tail a characteristic action, mannerism, or activity that such an agent can perform?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be understood as an agent, and the Tail can be understood as a volitional or characteristic action.

**Concrete Example:**
- For `[Positive]`: Principle: "Living organisms and social groups perform actions, they do not 'perform' diseases or body parts." — Correct answer type: `human` (an organism/agent) can perform `behavior` (an action). — Hard Negative contrast: A `human` *has* a `disease or syndrome` (a state or condition); they do not perform it as an action.

**Rationale:** This pattern provides a semantic safety net. While textual and structural patterns are highly effective, they can fail on novel entities or incomplete graph data. This general knowledge check ensures that the fundamental agent-action relationship holds, preventing semantically nonsensical inferences like an organism "exhibiting" a medical device or a law.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that are pathologies or parts.      |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to prune candidates whose names indicate they are not behaviors.     |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The most reliable positive signal; check if the candidate is a `behavior`. |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | A strong textual proxy for Pattern 3.1.                                    |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a strong hint, especially for group-type heads.                     |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback semantic check for when structural/textual signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** Negative structural patterns are ranked highest because they identify definitive semantic mismatches (`part_of`, `affects`). A candidate that is a pathology of the head is definitively not a behavior it exhibits. This is the most precise pruning rule.
- **Rank 2 (Pattern 2.2):** This negative textual pattern is also a highly precise pruning rule, catching hard negatives based on name conventions that signal a non-behavior type. It's ranked just below the structural rule as names can occasionally be misleading.
- **Rank 3 (Pattern 3.1):** This is the most precise positive pattern. Structurally confirming a candidate's type via `isa` is more robust than any other signal. If a candidate is a `behavior`, it is highly likely to be correct.
- **Rank 4 (Pattern 2.1):** This is the textual equivalent of 3.1. It's highly effective but ranked lower because the structural `isa` link is the ground truth, whereas a name is a proxy.
- **Rank 5 (Pattern 3.3):** The `performs` relation is a strong signal but ranked lower because it can sometimes point to a correct but overly general answer, making it less precise than the `isa` type check.
- **Rank 6 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the least precise and most subjective. It is a crucial fallback for reasoning about entities with sparse KG connections but should only be used when more concrete evidence is unavailable.