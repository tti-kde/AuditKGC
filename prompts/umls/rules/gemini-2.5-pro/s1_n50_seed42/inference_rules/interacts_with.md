# Relation Analysis: `interacts_with`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a social or professional group, engages in a reciprocal action or relationship with the Tail entity, which is often another social group or unit.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group Entity

**Signal:** [Positive] — The `interacts_with` relation in this context connects group-like entities, so candidates that are explicitly named as groups are more plausible.

**Confidence:** [Medium] — This pattern correctly identifies the type for all correct answers but also fires on some hard negatives (`age group`, `population group`), so it is not sufficient on its own.

**Verification Type:** [Deterministic] — This is a simple substring match on the entity name.

**Verification Query:** Does the Tail entity name contain the substring "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The literal string "group" is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): "family group" — Hard Negative contrast: The name `injury or poisoning` does not contain the substring "group".

**Rationale:** The sample data shows the Head (`professional or occupational group`) interacting with other entities that are also defined as groups. This pattern filters for candidates that match this fundamental type characteristic, effectively excluding entities like procedures or conditions.

### Pattern 2.2: Tail is a Procedure or Medical Condition

**Signal:** [Negative] — A group `performs` a procedure or `treats` a condition; it does not "interact with" it in the social sense implied by the sample data.

**Confidence:** [High] — This pattern reliably identifies and excludes a class of hard negatives whose relationship with the Head is better described by other relations like `performs` or `diagnoses`.

**Verification Type:** [Semantic] — It requires recognizing keywords related to medical procedures and conditions in the entity's name or description.

**Verification Query:** Does the Tail entity name or description identify it as a procedure, process, medical condition, or a classification thereof?

**Where to Look:** The Tail entity name and description.

**Accept if:** The name or description contains keywords such as "procedure", "process", "condition", "disease", "injury", "poisoning", or "technology".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Correct answer contrast: The name and description for `patient or disabled group` do not contain these keywords, instead focusing on people ("patients in hospitals and nursing homes and people...").

**Rationale:** This pattern captures a key semantic distinction. The `interacts_with` relation implies a peer-level or social interaction between agents or groups. Procedures and conditions are not agents; they are objects of actions like `performs` or `treats`. Excluding them is a high-precision step.

---

## 3. Structural Patterns

### Pattern 3.1: `treats` Path Implies Interaction

**Signal:** [Positive] — The act of treating a group of patients is a specific, professional form of interaction.

**Confidence:** [High] — The existence of a `treats` edge is a very strong, explicit signal that a professional interaction occurs between the two entities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have a `treats` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- treats -> [Tail]` exists for the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): The dictionary for `professional or occupational group` contains the edge `- treats -> patient or disabled group`. — Hard Negative contrast: The dictionary for `professional or occupational group` shows no `treats` edge to `age group`.

**Rationale:** This pattern leverages path-based reasoning. If a professional group is known to `treat` a patient group, it is logical to infer they also `interact_with` them. This provides a highly reliable, though not always present, signal.

### Pattern 3.2: `performs` Path Excludes Interaction

**Signal:** [Negative] — A group `performs` an activity or procedure; this is a different type of relationship than social interaction. The data suggests they are mutually exclusive.

**Confidence:** [High] — The existence of a `performs` edge indicates a subject-action relationship, which contrasts with the peer-to-peer nature of `interacts_with` in this context.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have a `performs` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- performs -> [Tail]` exists for the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The dictionary for `professional or occupational group` contains the edge `- performs -> therapeutic or preventive procedure`. — Correct answer contrast: The dictionary for `professional or occupational group` does not contain a `performs` edge pointing to `patient or disabled group`.

**Rationale:** This pattern identifies relationships that are semantically incompatible with `interacts_with`. A professional group acts *upon* a procedure, which is a one-way action, unlike the reciprocal nature of "interaction". This is a strong signal for disqualifying a candidate.

### Pattern 3.3: Shared `isa` Parent (`conceptual entity`)

**Signal:** [Positive] — Entities that interact are often of the same high-level ontological type. Here, social groups are classified as conceptual entities.

**Confidence:** [Medium] — This pattern is effective at filtering out entities of a completely different nature (like activities), but it is not specific enough to distinguish between correct and incorrect "group" candidates.

**Verification Type:** [Deterministic] — This pattern checks for a specific `isa` edge in the candidate's neighbor list.

**Verification Query:** Does the Tail have an `isa` edge pointing to `conceptual entity`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbors include an edge `isa -> conceptual entity`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): The dictionary for `family group` contains the edge `- isa -> conceptual entity`. — Hard Negative contrast: The dictionary for `diagnostic procedure` contains `- isa -> activity` but not `- isa -> conceptual entity`.

**Rationale:** This pattern enforces type consistency at a high level. The Head is a `conceptual entity`, and the correct Tail entities are also `conceptual entity`. This helps exclude candidates like `diagnostic procedure` which is an `activity`, providing a structural basis for the type-checking done in the textual patterns.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Social Unit vs. Statistical Category

**Signal:** [Positive] — This pattern favors candidates that represent coherent social units over abstract demographic categories, reflecting the nature of professional interaction.

**Confidence:** [Medium] — This requires semantic interpretation but is crucial for resolving ambiguity between plausible-seeming "group" entities where structural and simple textual signals are insufficient.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a sociological perspective, does the Tail entity represent a coherent social unit capable of interaction, rather than an abstract statistical or demographic category?

**Where to Apply:** The entity names and their common-sense meanings. This is used to differentiate between various "group" entities.

**Accept if:** The Tail represents a defined social unit with which a professional would engage as a collective (e.g., a family, a patient cohort), not just a statistical grouping (e.g., an age bracket).

**Concrete Example:**
- For `[Positive]`: Principle: "Professional groups interact with other organized social units, not abstract demographic categories." — Correct answer type: `family group` is a fundamental social unit. `patient or disabled group` is a defined cohort that interacts with the healthcare system. — Hard Negative contrast: `age group` and `population group` are abstract demographic classifications. A professional interacts with individuals *within* these categories, but not with the category itself as an interacting agent.

**Rationale:** This pattern provides the necessary nuance to distinguish between correct answers like `family group` and hard negatives like `age group`. While both are "groups," the `interacts_with` relation implies an interaction between organized agents. A family is an agent; an age bracket is a classification. This reasoning is essential when other signals are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                               |
| ---- | ---------- | ---------- | ---------- | ----------------- | ----------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates via `performs` edge. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to disqualify procedure/condition candidates.     |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence candidates via `treats` edge.   |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply to distinguish between social units and statistical groups. |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a general filter for group-like entities.            |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a structural filter for `conceptual entity` type.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.2) & 2 (2.2):** High-confidence negative patterns are ranked first because they are the most efficient way to prune the search space. Pattern 3.2 is a deterministic structural check and is therefore the most precise. Pattern 2.2 is slightly more general but equally effective at removing a class of incorrect candidates.
- **Rank 3 (3.1):** The most precise positive signal. An existing `treats` path is a strong indicator of interaction, making it the most reliable way to confirm a candidate.
- **Rank 4 (4.1):** This general knowledge pattern is ranked relatively high because it solves the most difficult part of this specific problem: distinguishing between different types of "group" entities. It provides the semantic nuance that structural and simple textual patterns lack.
- **Rank 5 (2.1) & 6 (3.3):** These are broad, lower-precision filters that check for the correct entity type. They are useful for initial filtering but are not discriminative enough to be ranked higher. They serve as a baseline check that candidates are of the right general category.