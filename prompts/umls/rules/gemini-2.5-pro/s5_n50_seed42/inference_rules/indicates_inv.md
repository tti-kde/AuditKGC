# Relation Analysis: `indicates_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a measurable sign, factor, or result that provides evidence for the Head, which is typically a biological state, process, or organism.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name is a Test Result

**Signal:** [Positive] — An entity whose name explicitly identifies it as a "test" or "result" is by definition an indicator.

**Confidence:** [High] — This is a very direct and reliable signal based on the entity's designated role.

**Verification Type:** [Deterministic] — This pattern relies on a simple, unambiguous keyword match in the entity name.

**Verification Query:** Does the Tail's name contain the substring "test" or "result"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the literal substring "test" or "result".

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or **test** **result**" — Hard Negative contrast: The name `immunologic factor` (a hard negative in Sample 1) does not contain "test" or "result".

**Rationale:** The function of a test or result is to provide information about a state or condition. This aligns perfectly with the semantics of the `indicates` relation, making this a highly precise pattern.

### Pattern 2.2: Tail Name is a Factor

**Signal:** [Positive] — The term "factor" often refers to a variable or substance that is measured to assess a biological condition.

**Confidence:** [Medium] — "Factor" is a strong clue but is more general than "test result" and can sometimes refer to causal agents rather than just indicators.

**Verification Type:** [Deterministic] — This is a straightforward keyword match.

**Verification Query:** Does the Tail's name contain the substring "factor"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the literal substring "factor".

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): "immunologic **factor**" — Hard Negative contrast: The name `receptor` (a hard negative in Sample 2) does not contain "factor".

**Rationale:** In a biomedical context, an "immunologic factor" or similar entity is typically something measured to understand the state of the immune system, making it a likely indicator for conditions like infections.

### Pattern 2.3: Tail is an Activity or Group

**Signal:** [Negative] — An activity, event, or social group is semantically incompatible with being a direct biological indicator of a disease or function.

**Confidence:** [High] — This pattern reliably filters out candidates from entirely incorrect semantic categories.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords that define the entity's type.

**Verification Query:** Does the Tail's name contain keywords such as "activity", "group", or "organization"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains "activity", "group", or "organization".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`governmental or regulatory activity`): "governmental or regulatory **activity**" — Correct answer contrast: The names `laboratory or test result` and `immunologic factor` do not contain these disqualifying keywords.

**Rationale:** This pattern provides a strong negative signal by identifying candidates whose fundamental type (e.g., a social construct or event) cannot logically serve as a biological marker or test result in the context of the `indicates` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Indicator

**Signal:** [Positive] — If a candidate entity is already known to indicate other conditions, it is highly likely to be an indicator-type entity.

**Confidence:** [High] — This pattern identifies candidates that have previously been established in the graph as having an indicative function, which is strong evidence.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the graph.

**Verification Query:** Does the Tail have any outgoing edges with the relation `indicates`?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the form `- indicates -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): `- indicates -> \`\`disease or syndrome\`` — Hard Negative contrast: The entity `biologically active substance` has no outgoing `- indicates ->` edges in its neighbor list.

**Rationale:** The `indicates_inv` relation implies `(Tail, indicates, Head)`. A candidate Tail that already has outgoing `indicates` edges to other entities demonstrates that it is the correct *type* of entity to be the subject of an `indicates` triple, making it a very strong candidate.

### Pattern 3.2: Tail Measures or Evaluates the Head

**Signal:** [Positive] — Relations like `measurement_of` and `evaluation_of` are semantically very close to `indicates`.

**Confidence:** [High] — If the Tail is a direct measurement or evaluation of the Head, it is almost by definition an indicator for it. This is a highly precise inference path.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge between the Head and Tail.

**Verification Query:** Does the Tail have an outgoing `evaluation_of`, `measurement_of`, or `manifestation_of` edge pointing to the Head?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** An edge `(Tail, evaluation_of, Head)`, `(Tail, measurement_of, Head)`, or `(Tail, manifestation_of, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result` for Head `organism function`): The dictionary for `laboratory or test result` shows `- evaluation_of -> \`\`organism function\`` and `- measurement_of -> \`\`organism function\``. — Hard Negative contrast: In Sample 1, the hard negative `immunologic factor` has no such edges pointing to the head `organism function`.

**Rationale:** These structural paths represent a strong, explicit semantic link. A test result that is an "evaluation of" a function is a direct indicator of that function's status. This pattern leverages existing, closely related graph paths to make a high-confidence inference.

### Pattern 3.3: Tail is a Superclass of the Head

**Signal:** [Negative] — A general category (Tail) does not "indicate" a specific member of that category (Head). The logical relationship is reversed.

**Confidence:** [High] — This is a strong logical constraint. The presence of a specific instance implies the category, but the category does not indicate the specific instance.

**Verification Type:** [Deterministic] — This is a direct check for an `isa` edge between the Head and Tail.

**Verification Query:** Does the Head have an outgoing `isa` edge pointing to the Tail?

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an edge `- isa -> \`\`Tail\`\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organism` for Head `rickettsia or chlamydia` in Sample 3): The dictionary for `rickettsia or chlamydia` shows `- isa -> \`\`organism\``. — Correct answer contrast: The Head `rickettsia or chlamydia` has no `isa` relationship with the correct answer `immunologic factor`.

**Rationale:** The `indicates` relation flows from a specific observation to a potential condition. If the Tail is a superclass of the Head, the relationship is hierarchical, not indicative. This pattern correctly disqualifies candidates that are in a taxonomic parent relationship with the Head.

### Pattern 3.4: Tail is Associated with the Head

**Signal:** [Positive] — An entity known to be associated with the Head is a plausible indicator.

**Confidence:** [Medium] — `associated_with` is a weaker and more general link than `measurement_of`, but it still provides a positive signal of relatedness.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge between the Head and Tail.

**Verification Query:** Does the Tail have an outgoing `associated_with` edge pointing to the Head?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** An edge `(Tail, associated_with, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor` for Head `virus` in Sample 5): The dictionary for `virus` shows an incoming edge `associated_with_inv -> \`\`immunologic factor\``, which is equivalent to `(immunologic factor, associated_with, virus)`. — Hard Negative contrast: In Sample 5, the hard negative `archaeon` has no `associated_with` relationship with `virus`.

**Rationale:** While not as precise as `measurement_of`, a documented association between two entities suggests that the presence or level of one (the Tail) could provide information about the other (the Head), making it a useful, positive structural signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Compatibility

**Signal:** [Positive] — This pattern enforces the core logic of the relation: an indicator must be an observable phenomenon, and the indicated entity must be a state that can be inferred from it.

**Confidence:** [Medium] — This is a powerful heuristic for filtering out nonsensical pairings, but it requires some domain interpretation of the entity types.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail an entity type that can be measured as a sign, symptom, or marker, and is the Head an entity type representing a condition, process, or organism that could be indicated by such a marker?

**Where to Apply:** Entity names and definitions, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The Tail represents a measurable phenomenon (e.g., a substance level, a test outcome, a physical sign) and the Head represents a biological state, process, or organism.

**Concrete Example:**
- For `[Positive]`: Principle: "Indicators are measurable phenomena that provide evidence for underlying biological states." — Correct answer type: `laboratory or test result` is inherently a measurable phenomenon. `immunologic factor` (like an antibody titer) is also measurable. These are valid indicator types. The Heads (`organism function`, `virus`) are biological states/entities. The pairing is semantically valid. — Hard Negative contrast: `age group` is a demographic category, not a measurable biological marker. `educational activity` is a social event. These are semantically incompatible types for an indicator in a biomedical context.

**Rationale:** This pattern captures the fundamental semantic constraint of the `indicates` relation. It serves as a crucial fallback to ensure logical consistency when more specific textual or structural signals are absent, preventing matches between semantically incompatible entity types.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | When a direct `measurement_of`/`evaluation_of` path exists.                |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are a superclass of the Head.                |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When a candidate is already known to be an indicator for other things.     |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a candidate's name explicitly identifies it as a "test" or "result".  |
| 5    | 2.3        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are activities or groups.                    |
| 6    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | When a direct `associated_with` path exists.                               |
| 7    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | When a candidate's name identifies it as a "factor".                       |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general check for semantic compatibility, especially if other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because a direct structural path like `measurement_of` is almost synonymous with `indicates`, offering the highest precision.
- **Pattern 3.3** is ranked second as a high-precision negative filter that eliminates logically inconsistent candidates based on graph hierarchy.
- **Pattern 3.1** is ranked third because identifying a candidate as an "indicator type" based on its existing outgoing `indicates` edges is a very strong structural heuristic.
- **Patterns 2.1 and 2.3** are high-precision textual filters that are nearly as reliable as the top structural patterns but are based on naming conventions rather than explicit graph links.
- **Patterns 3.4 and 2.2** are medium-confidence positive signals. `associated_with` is a broader structural link, and "factor" is a more general term, making them less precise than the top-ranked patterns.
- **Pattern 4.1** is ranked last. It is the most general pattern, relying on domain knowledge to check for basic semantic plausibility. It's essential as a fallback but less precise than the specific, observable evidence used in higher-ranked patterns.