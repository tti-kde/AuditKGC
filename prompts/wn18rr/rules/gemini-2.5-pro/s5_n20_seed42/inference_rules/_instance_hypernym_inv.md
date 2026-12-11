# Relation Analysis: `_instance_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a specific example or instance of the general class represented by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Mentions Head Class Name

**Signal:** [Positive] — This indicates that the Tail entity is explicitly defined as being a member of the Head's class.

**Confidence:** [High] — This is a very strong signal, as definitions are meant to classify entities. It holds true for the correct answers in almost all sample cases.

**Verification Type:** [Semantic] — This check requires matching the Head's class name, which may involve ignoring suffixes (like `_NN_1`) or handling synonyms, making it a semantic task.

**Verification Query:** Does the Tail's definition contain a noun or noun phrase that matches the name of the Head entity?

**Where to Look:** The definition text of the Tail candidate. The name of the Head entity (e.g., "promontory" from `__promontory_NN_1`).

**Accept if:** The Tail's definition contains the base noun of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__jebel_musa_NN_1`): "a **promontory** in northern Morocco opposite the Rock of Gibraltar; one of the Pillars of Hercules" — Hard Negative contrast: The definition for `__cape_york_NN_1` ("the northern tip of Cape York Peninsula...") does not contain the word "promontory".

**Rationale:** For an entity to be an instance of a class, its description will very often name that class directly. This pattern captures the most direct form of textual evidence for an `instance-of` relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Subclass of Head

**Signal:** [Negative] — An entity cannot be both a subclass (`_hypernym`) and an instance (`_instance_hypernym`) of the same parent class. These are mutually exclusive ontological relationships.

**Confidence:** [High] — This is a definitive exclusion rule based on the fundamental structure of type hierarchies.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge type between the Tail and the Head.

**Verification Query:** Does the Tail have an outgoing `_hypernym` edge pointing to the Head?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** An edge `(Tail, _hypernym, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__sinn_fein_NN_1`): `- _hypernym -> \`\_\_political_movement_NN_1\`` — Correct answer contrast: The correct answer `__fatah_NN_1` does not have a `_hypernym` edge to `__political_movement_NN_1`; its `_instance_hypernym` edge points to a different entity (`__terrorist_organization_NN_1`).

**Rationale:** This pattern correctly identifies and excludes candidates that are subclasses (more general concepts) rather than instances (specific examples), which is a common source of error for this relation, as seen in Sample 3.

### Pattern 3.2: Candidate is Derivationally Related to Head

**Signal:** [Negative] — Derivationally related forms (e.g., agent noun vs. instrument noun, noun vs. verb) represent different concepts, not an instance-class relationship.

**Confidence:** [High] — This is a strong exclusionary rule. An entity like "trumpeter" (a person) is fundamentally different from "trumpet" (an instrument), and one is not an instance of the other.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Is there a `_derivationally_related_form` edge between the Head and the Tail?

**Where to Check:** The neighbors of both the Head and the Tail candidate.

**Accept if:** An edge of type `_derivationally_related_form` exists between the Head and Tail in either direction.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__trumpet_NN_1`): The head `__trumpeter_NN_1` has the edge `- _derivationally_related_form -> \`\_\_trumpet_NN_1\``. — Correct answer contrast: The correct answer `__satchmo_NN_1` has no `_derivationally_related_form` edge connecting it to `__trumpeter_NN_1`.

**Rationale:** This pattern prevents confusion between related concepts that are not in an instance-of hierarchy. It correctly filtered the hard negative `__trumpet_NN_1` in Sample 5.

### Pattern 3.3: Transitive Instance via Hypernym Chain

**Signal:** [Positive] — This pattern identifies candidates that are instances of a subclass of the Head, which makes them plausible "grand-instances" of the Head.

**Confidence:** [Low] — This pattern often has low precision. As seen in Sample 3, it can identify correct answers (`__fatah_NN_1`) but also many hard negatives (`__grapo_NN_1`, etc.) that fit the same structure. It indicates plausibility but is not highly discriminative.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Tail have an `_instance_hypernym` edge to an entity Z, which in turn has a `_hypernym` edge to the Head?

**Where to Check:** 2-hop paths starting from the Tail candidate.

**Accept if:** A path of the form `(Tail, _instance_hypernym, Z)` and `(Z, _hypernym, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__fatah_NN_1`): has an edge `- _instance_hypernym -> \`\_\_terrorist_organization_NN_1\``. The head `__political_movement_NN_1` has an edge `- _hypernym_inv -> \`\_\_terrorist_organization_NN_1\``, which implies `(__terrorist_organization_NN_1, _hypernym, __political_movement_NN_1)`. — Hard Negative contrast: A hard negative like `__sinn_fein_NN_1` does not fit this 2-hop structure; it has a direct `_hypernym` link to the head.

**Rationale:** This pattern formalizes the common-sense reasoning that an instance of a subclass is also (transitively) an instance of the superclass. While ontologically sound, its low precision in the samples means it should be used as a weak signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Instance vs. Class Distinction

**Signal:** [Positive] — This pattern leverages the fundamental ontological principle that instances are specific, unique entities, while classes are general categories.

**Confidence:** [Medium] — This is a core principle of the `instance-of` relation. Its confidence is medium because automatically determining if something is an "instance" vs. a "class" can be ambiguous without clear definitions or naming conventions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity's definition, does the Head represent a general category and the Tail represent a specific, unique member of that category?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted with general world knowledge.

**Accept if:** The Head is an abstract class (e.g., "musician", "city", "creek") and the Tail is a specific, named entity that is a member of that class (e.g., "Satchmo", "Rome", "Bull Run").

**Concrete Example:**
- For `[Positive]`: Principle: "An instance is a specific entity, while a hypernym is a general class." — Correct answer type: `__satchmo_NN_1` refers to a specific person (Louis Armstrong), a unique entity that is an instance of a "trumpeter". — Hard Negative contrast: `__trumpet_NN_1` refers to a *type* of musical instrument. It is a class of objects, not a specific, individual trumpet, and therefore cannot be an instance of "trumpeter".

**Rationale:** This pattern captures the essential semantics of the `_instance_hypernym` relation. It is particularly useful for filtering out candidates that are themselves classes, especially when a structural `_hypernym` link (Pattern 3.1) is missing or the candidate is from a different conceptual domain (e.g., instrument vs. player).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively exclude candidates that are subclasses. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply early to exclude derivationally related but distinct concepts.       |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Primary positive signal; use when the Tail's definition is available.      |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to check the fundamental instance/class nature, especially for ambiguity. |
| 5    | 3.3        | [Positive] | [Low]      | [Deterministic]   | Use as a low-confidence signal when higher-ranked patterns are inconclusive. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic exclusion rule based on fundamental ontological structure. If a candidate is a subclass, it cannot be an instance.
- **Pattern 3.2** is ranked second as it provides another highly precise, deterministic exclusion for a common type of confusion (e.g., agent vs. instrument).
- **Pattern 2.1** is the highest-ranked positive pattern because it relies on direct, explicit textual evidence in the entity's definition, which is a very strong indicator.
- **Pattern 4.1** is ranked next. It captures the core semantics of the relation but is less precise than direct textual or structural evidence, requiring more interpretation. It serves as a crucial semantic check.
- **Pattern 3.3** is ranked last because it has the lowest precision. It identifies a broad set of plausible candidates but often includes many hard negatives, making it better for generating possibilities than for confirming a single correct answer.