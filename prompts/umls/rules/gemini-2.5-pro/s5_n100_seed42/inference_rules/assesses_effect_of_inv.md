# Relation Analysis: `assesses_effect_of_inv`

## 1. Basic Properties

**Core Meaning:** The relation `(Head, assesses_effect_of_inv, Tail)` indicates that the Tail entity is a procedure or activity that is used to assess the effects of the Head entity, which is typically a substance, function, or phenomenon. This is the inverse of `(Tail, assesses_effect_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure

**Signal:** [Positive] — The presence of the word "procedure" in the Tail's name strongly suggests it is an activity capable of performing an assessment.

**Confidence:** [High] — This pattern holds for all correct answers in the sample data and for none of the hard negatives, making it a highly reliable textual signal.

**Verification Type:** [Deterministic] — This is a direct substring match on the entity name, which is unambiguous.

**Verification Query:** Does the Tail entity's name contain the word "procedure"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "The name 'diagnostic procedure' contains the word 'procedure'." — Hard Negative contrast: "The name 'biomedical occupation or discipline' does not contain the word 'procedure'."

**Rationale:** The action of "assessing an effect" is inherently a procedure or process. Naming conventions in this domain often explicitly label such entities with the word "procedure", making this a simple and effective heuristic.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has `assesses_effect_of` Outgoing Edges

**Signal:** [Positive] — An entity that is known to be the subject of the `assesses_effect_of` relation for any object is a plausible candidate for this query.

**Confidence:** [High] — In the sample data, all correct answers have outgoing `assesses_effect_of` edges, while none of the hard negatives do. This is a powerful filter.

**Verification Type:** [Deterministic] — The presence of a specific edge type in an entity's neighbor list is a binary, observable fact.

**Verification Query:** Does the Tail candidate have at least one outgoing `assesses_effect_of` edge to any entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `assesses_effect_of -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): `- assesses_effect_of -> \`\_\_amino acid peptide or protein\`` — Hard Negative contrast: The neighbor list for `gene or genome` contains no outgoing `assesses_effect_of` edges.

**Rationale:** The inverse relation `assesses_effect_of_inv` implies that the Tail performs the action `assesses_effect_of`. Therefore, a valid Tail must be the kind of entity that can be the subject of an `assesses_effect_of` triple. Checking for the existence of any such outgoing edge is a strong indicator of the Tail's functional capability.

### Pattern 3.2: Tail's `assesses_effect_of` Range Matches Head's Type

**Signal:** [Positive] — If a candidate procedure is known to assess things of a certain type, and the Head entity is of that same type, it is a very strong signal.

**Confidence:** [High] — This pattern correctly distinguishes between closely related candidates, such as `laboratory procedure` and `diagnostic procedure` in the samples, by matching the specific function of the procedure to the entity being assessed.

**Verification Type:** [Semantic] — This requires comparing the type of the Head with the types of the Tail's known relation objects, which is a semantic match.

**Verification Query:** Does the Tail candidate have an outgoing `assesses_effect_of` edge to an entity that is either the same as the Head, or a hypernym of/semantically similar type to the Head?

**Where to Check:** The Tail's neighbor list for `assesses_effect_of` edges, and the Head's type.

**Accept if:** There exists an entity `Y` such that `(Tail, assesses_effect_of, Y)` is in the graph, and `Y` is semantically compatible with the Head (e.g., same entity, or `Y` is a function type and Head is a specific function).

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure` in query for `organism function`): `- assesses_effect_of -> \`\_\_organism function\`` — Hard Negative contrast: For the same query, the hard negative `diagnostic procedure` has `assesses_effect_of` edges pointing to substances (e.g., `pharmacologic substance`), but not to functions like `organism function`.

**Rationale:** This pattern refines Pattern 3.1. It's not enough that the Tail *can* assess things; it must be known to assess things of the *same category* as the Head. This leverages the known range of the `assesses_effect_of` relation for a given subject (the Tail) to predict a new, specific object (the Head).

### Pattern 3.3: Tail Measures or Analyzes Head

**Signal:** [Positive] — A procedure that assesses the effect of something is often also documented as measuring or analyzing it, providing strong correlational evidence.

**Confidence:** [Medium] — This pattern is present for all correct answers but can also appear for some hard negatives, making it a good but not perfectly precise signal.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge between the Tail and Head.

**Verification Query:** Does the Tail candidate have an outgoing `measures` or `analyzes` edge to the Head entity?

**Where to Check:** The Tail candidate's neighbor list for outgoing edges to the Head.

**Accept if:** The Tail's neighbor list contains `measures -> {Head}` or `analyzes -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure` for head `hormone`): `- analyzes -> \`\_\_hormone\`` and `- measures -> \`\_\_hormone\`` — Hard Negative contrast: For the same query, the hard negative `pharmacologic substance` has no `measures` or `analyzes` edges to `hormone`.

**Rationale:** The relations `measures` and `analyzes` are semantically related to `assesses_effect_of`. Finding a direct `measures` or `analyzes` path from the Tail to the Head is a strong indicator that the more specific `assesses_effect_of` relation might also hold.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint on Tail

**Signal:** [Positive] — This pattern enforces the fundamental semantic requirement that the entity performing an assessment must be a process or activity.

**Confidence:** [High] — This is a core principle of the relation's meaning and effectively filters out entire categories of incorrect candidates (e.g., objects, substances, concepts, outcomes).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail candidate an activity, procedure, technique, or process?

**Where to Apply:** The Tail entity's name and description, using general domain knowledge about biomedical ontologies.

**Accept if:** The Tail entity can be classified as a process or activity, rather than a static object, substance, condition, or abstract concept.

**Concrete Example:**
- For `[Positive]`: Principle: "The subject of 'assesses effect of' must be a process or activity." — Correct answer type: "`laboratory procedure` is inherently a process. Its description confirms it is a 'pathological laboratory procedure to perform... analysis'." — Hard Negative contrast: "`hazardous or poisonous substance` is a type of substance, a physical object, not a process. It cannot perform an assessment."

**Rationale:** The verb "assesses" requires an agent or process to perform the action. This pattern ensures the Tail belongs to the correct ontological category (a process/activity) to be a valid subject for this relation. It is especially valuable when structural signals are sparse, such as for new entities in the graph that lack established edge patterns.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Semantic]        | First check; highly precise for discriminating between similar procedures. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | A powerful and essential filter; if this fails, the candidate is likely wrong. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | A very reliable and fast check based on entity naming conventions.         |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Good secondary evidence when a direct `assesses_effect_of` link is missing. |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | Fallback and sanity check, crucial when structural signals are unavailable. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it offers the highest precision by matching not just the capability to assess, but the capability to assess the *specific type* of the Head entity. It was the key to resolving the most difficult cases in the samples.
- **Pattern 3.1** is ranked second. It is a prerequisite for 3.2 and an extremely strong filter. A candidate that cannot assess anything is almost certainly not the answer.
- **Pattern 2.1** is third. It is a highly precise, deterministic textual pattern that is very effective for this dataset's naming conventions. It's ranked below the structural patterns because it's less generalizable than checking functional capabilities.
- **Pattern 3.3** is ranked fourth as strong correlational evidence. While not perfectly discriminating, the presence of a `measures` or `analyzes` link is a significant positive signal.
- **Pattern 4.1** is ranked last. As a general semantic constraint, it has the broadest applicability but is the least specific. It is the ultimate fallback and sanity check when more concrete structural or textual evidence is missing or ambiguous.