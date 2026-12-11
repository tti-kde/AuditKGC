# Relation Analysis: `property_of`

## 1. Basic Properties

**Core Meaning:** The Head is an abstract attribute, characteristic, or sequence that describes or is an intrinsic part of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Head Name Defines Tail Type

**Signal:** [Positive] — This pattern leverages a common naming convention where the Head entity explicitly names the type of the Tail entity it can be a property of.

**Confidence:** [Medium] — This is a strong heuristic when the naming convention is present, but it doesn't apply to all cases (e.g., `clinical attribute`).

**Verification Type:** [Semantic] — It requires parsing the Head's name and understanding the Tail's type from its name or definition.

**Verification Query:** Does the Head's name follow the pattern "[X] attribute" or "[X] sequence", and does the Tail's name or definition identify it as being of type "X"?

**Where to Look:** The Head entity name and the Tail entity name/definition.

**Accept if:** The Head's name is a composite like "[Noun Phrase] [Property Type]" (e.g., "group attribute", "amino acid sequence"), and the Tail entity is an instance or type of that Noun Phrase (e.g., `group`, `amino acid peptide or protein`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid peptide or protein` for head `amino acid sequence`): The Head `amino acid sequence` contains the noun phrase "amino acid". The Tail `amino acid peptide or protein` is of this type. — Hard Negative contrast: For the same Head, the hard negative `group` is not related to "amino acid".

**Rationale:** This pattern captures a common and intentional modeling choice in knowledge graphs where entity names are composed to encode relationships. When an attribute is specific to a class of entities, its name often reflects that class.

---

## 3. Structural Patterns

### Pattern 3.1: Direct Inverse Relation Match

**Signal:** [Positive] — The presence of a direct `property_of_inv` edge is the most explicit and reliable confirmation of the `property_of` relationship.

**Confidence:** [High] — This is a definitional, structural confirmation of the relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `property_of_inv` edge pointing to the Head?

**Where to Check:** The candidate Tail's list of neighbors.

**Accept if:** An edge `(Tail, property_of_inv, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`gene or genome` for head `nucleotide sequence`): `- property_of_inv -> nucleotide sequence` — Hard Negative contrast: The hard negative `professional or occupational group` has no `property_of_inv` edge to `nucleotide sequence`.

**Rationale:** The `property_of_inv` relation is the explicit inverse of `property_of`. Its presence provides the strongest possible structural evidence for the correctness of the candidate, as it means the relationship is already encoded in the graph from the Tail's perspective.

### Pattern 3.2: Hypernym Inverse Relation Match

**Signal:** [Positive] — This pattern generalizes the direct inverse match by leveraging the `isa` hierarchy, connecting a specific property to an entity that possesses a more general version of that property.

**Confidence:** [High] — It relies on explicit `isa` and `property_of_inv` links, making it a robust structural inference.

**Verification Type:** [Semantic] — It requires traversing the `isa` hierarchy, which is a semantic operation.

**Verification Query:** Does the Tail have a `property_of_inv` edge pointing to an entity that is a hypernym (`isa`) of the Head?

**Where to Check:** The Head's `isa` hypernyms and the Tail's `property_of_inv` targets.

**Accept if:** There exists an entity `H_hyper` such that `(Head, isa, H_hyper)` and `(Tail, property_of_inv, H_hyper)` both exist in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`alga` for head `clinical attribute`): The Head `clinical attribute` has `- isa -> organism attribute`. The Tail `alga` has `- property_of_inv -> organism attribute`. — Hard Negative contrast: The hard negative `finding` does not have a `property_of_inv` edge to `organism attribute`.

**Rationale:** This pattern correctly identifies that a specific attribute (e.g., `clinical attribute`) is a property of an entity (e.g., `alga`) because that entity is known to have the general category of attribute (e.g., `organism attribute`).

### Pattern 3.3: Mutually Exclusive Relation (`evaluation_of`)

**Signal:** [Negative] — The presence of an `evaluation_of` relation indicates a different semantic relationship that is mutually exclusive with `property_of`.

**Confidence:** [Medium] — This pattern is derived from a specific hard negative but reflects a valid ontological distinction. Its applicability may be limited but is precise where it applies.

**Verification Type:** [Deterministic] — It checks for the existence of a specific edge.

**Verification Query:** Does the Tail have an `evaluation_of` edge pointing to the Head?

**Where to Check:** The candidate Tail's list of neighbors.

**Accept if:** An edge `(Tail, evaluation_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`finding` for head `clinical attribute`): `- evaluation_of -> clinical attribute` — Correct answer contrast: The correct answer `animal` has no `evaluation_of` edge to `clinical attribute`.

**Rationale:** An entity that is an `evaluation_of` an attribute (like a `finding`) is a result or observation, not the object that possesses the attribute. An object has a property; a finding is an evaluation of that property. This makes the relationships mutually exclusive.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Abstract Property of Concrete Entity

**Signal:** [Positive] — This pattern enforces the core ontological constraint of the relation: properties are abstract, and they belong to more concrete entities.

**Confidence:** [Low] — This is a broad, conceptual check and serves as a fallback or a general filter rather than a precise discriminator between similar candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an abstract characteristic or descriptor, and is the Tail a more concrete entity (like an organism, object, or group) that can possess such a characteristic?

**Where to Apply:** Entity names and definitions, interpreted with domain knowledge about what constitutes a property versus an object.

**Accept if:** The Head can be understood as a quality, sequence, measurement, or attribute, and the Tail can be understood as a physical or conceptual object/entity that is described by that quality.

**Concrete Example:**
- For `[Positive]`: Principle: "A sequence is a property of a larger structure it defines." — Correct answer type: `gene or genome` is a biological structure that is fundamentally defined by its `nucleotide sequence`. — Hard Negative contrast: A `professional or occupational group` is a social construct, not a biological structure, and is therefore not described by a nucleotide sequence.

**Rationale:** This pattern captures the fundamental semantics of the `property_of` relation. It is useful for filtering out candidates that are ontologically invalid, such as other properties or processes, especially when more direct structural or textual signals are absent. For example, it correctly identifies that an `experimental model of disease` (a process) cannot be the entity that a `clinical attribute` is a property of.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A direct inverse edge is the strongest possible signal.                                |
| 2    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply if 3.1 fails. Checks for the same strong signal one level up the `isa` hierarchy.                   |
| 3    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to filter out specific, known-confusing candidates that have a different, mutually exclusive relation. |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Apply when structural signals are absent. Good for cases where naming conventions are strong.             |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a general sanity check or when all other patterns fail to provide a clear signal.                  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it checks for a direct, explicit structural confirmation of the relation via its inverse. It is the most precise and reliable signal possible.
- **Pattern 3.2 is ranked second** as it is a slightly more general but equally reliable version of 3.1, leveraging the `isa` hierarchy. It is highly precise because it still relies on explicit graph structure.
- **Pattern 3.3 is ranked third** to act as a high-precision filter. By placing a specific negative pattern high, we can quickly disqualify known confusing candidates before evaluating weaker positive signals.
- **Pattern 2.1 is ranked fourth** as it moves from definitive structural evidence to strong textual heuristics. It is reliable when the naming convention applies but has less coverage than the structural patterns.
- **Pattern 4.1 is ranked last** because it relies on general domain reasoning, which is less precise and more subjective than observable graph features. It serves as a valuable fallback to ensure ontological correctness when other signals are ambiguous or absent.