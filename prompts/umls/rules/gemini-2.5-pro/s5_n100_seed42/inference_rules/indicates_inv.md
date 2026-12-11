# Relation Analysis: `indicates_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a sign, symptom, measurement, or biomarker that provides evidence for the presence or state of the Head entity. This is the inverse of the `indicates` relation, so `(Head, indicates_inv, Tail)` is equivalent to `(Tail, indicates, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Indicates Measurement or Finding

**Signal:** [Positive] — The name of the Tail entity explicitly suggests it is a type of finding or indicator, which aligns with the core meaning of the relation.

**Confidence:** [High] — Keywords like "result" or "factor" are strong, unambiguous indicators of the entity's role.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "result" or "factor"?

**Where to Look:** The Tail entity name.

**Accept if:** The entity name contains "result" or "factor".

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): "laboratory or test **result**" — Hard Negative contrast: The name `enzyme` does not contain "result" or "factor".

**Rationale:** The naming convention for entities that serve as indicators often includes terms that describe their function. This pattern captures entities explicitly named as results or factors, which are common types of indicators in a biomedical context.

### Pattern 2.2: Tail Name Indicates Activity or Group

**Signal:** [Negative] — The name suggests the Tail is an activity, process, or social group, which is semantically incompatible with being a specific biomedical indicator for a condition.

**Confidence:** [High] — Entities representing activities or groups are functionally distinct from indicators like test results or biomarkers.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "activity" or "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The entity name contains "activity" or "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`educational activity`): "educational **activity**" — Correct answer contrast: The name `immunologic factor` does not contain "activity" or "group".

**Rationale:** This pattern identifies and excludes candidates that are clearly of the wrong semantic type. An activity or a group is not a plausible indicator for a biological condition or function in the context of this knowledge graph.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Indicator Type

**Signal:** [Positive] — If a candidate entity has outgoing `indicates` edges to other entities, it demonstrates that its role in the graph is that of an "indicator," making it a plausible Tail for this relation.

**Confidence:** [High] — This pattern confirms the candidate's established function as an indicator, which is a very strong signal, even if the target is not the current Head.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types in the graph.

**Verification Query:** Does the Tail have at least one outgoing `indicates` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one outgoing `indicates` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): `- indicates -> \`bacterium\`` — Hard Negative contrast: The dictionary entry for `enzyme` shows no outgoing `indicates` edges.

**Rationale:** This pattern leverages the existing graph structure to identify the functional type of a candidate. Entities that already serve as indicators for some conditions are excellent candidates to be indicators for other, similar conditions.

### Pattern 3.2: Indicative Proxy Relation

**Signal:** [Positive] — The existence of a semantically similar relation like `measurement_of`, `evaluation_of`, or `associated_with` between the Tail and Head strongly suggests an indicative relationship.

**Confidence:** [High] — These proxy relations are semantically very close to `indicates` and represent direct, highly relevant evidence for the connection.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Tail and Head.

**Verification Query:** Does the Tail have an outgoing edge to the Head with a relation type of `measurement_of`, `evaluation_of`, `manifestation_of`, or `associated_with`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary for an edge pointing to the Head.

**Accept if:** An edge with one of the specified relation types exists from the Tail to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory or test result`): `- measurement_of -> \`organism function\`` — Hard Negative contrast: In Sample 1, the hard negative `immunologic factor` has `affects` and `disrupts` relations to `organism function`, but not any of the positive proxy relations.

**Rationale:** In many knowledge graphs, several relations can describe similar concepts. This pattern identifies other relations that are functional synonyms or strong correlates for `indicates`, providing a powerful structural shortcut.

### Pattern 3.3: Causal or Interactive Proxy Relation

**Signal:** [Negative] — The existence of a direct causal or interactive relationship (e.g., `affects`, `disrupts`, `produces`) suggests a different type of interaction than indication. An entity that causes a condition is distinct from one that indicates it.

**Confidence:** [High] — This pattern identifies a conflicting relationship type. While not mutually exclusive in the real world, in this ontology, these relationships appear to be used to describe different phenomena than indication.

**Verification Type:** [Deterministic] — This is a direct check for specific edge types between the Head and Tail.

**Verification Query:** Does the Tail have an outgoing edge to the Head with a relation type of `affects`, `disrupts`, `complicates`, or `causes`, OR does the Head have an outgoing `produces` edge to the Tail?

**Where to Check:** The neighbor lists for both the Head and Tail entities.

**Accept if:** An edge with one of the specified relation types and directions exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`immunologic factor`): `- affects -> \`organism function\`` — Correct answer contrast: In Sample 1, the correct answer `laboratory or test result` does not have any of these negative proxy relations with the head `organism function`.

**Rationale:** This pattern uses existing relationships to infer what the connection is *not*. If the graph already defines the relationship as causal or interactive, it's less likely to also be primarily indicative. This serves as a strong disqualifier for candidates that are participants rather than observers.

### Pattern 3.4: Tail is an Organism

**Signal:** [Negative] — An organism is a complex entity and is typically the subject of a condition, not an indicator of it. Indicators are usually properties, substances, or findings related to the organism.

**Confidence:** [High] — This is a strong semantic type constraint. The samples show organisms (`virus`, `rickettsia`) as Heads (the indicated condition) but not as Tails (the indicator).

**Verification Type:** [Deterministic] — This checks for a specific `isa` relationship in the graph.

**Verification Query:** Does the Tail have an outgoing `isa` edge to the entity `organism`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail has an edge `isa -> organism`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`fish`): `- isa -> \`organism\`` — Correct answer contrast: The correct answer `immunologic factor` has an `isa -> biologically active substance` edge, but not one to `organism`.

**Rationale:** This pattern enforces a fundamental type constraint. An indicator is a signal *about* something, while an organism is the thing itself. This prevents a category error where a whole organism is proposed as a sign or symptom.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Observable Signal or Measurement

**Signal:** [Positive] — This pattern provides a semantic fallback for when explicit textual or structural signals are missing, relying on the core meaning of the relation.

**Confidence:** [Medium] — This requires interpretation of the entity's name and definition, making it less precise than deterministic patterns, but it correctly captures the underlying principle of the relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Tail entity an observable measurement, finding, or biological signal, rather than a whole organism, an abstract concept, or a substance defined primarily by its functional role in a process (e.g., a catalyst)?

**Where to Apply:** The Tail entity's name and description.

**Accept if:** The Tail can be understood as a form of signal, measurement, or finding that would be used in a diagnostic or monitoring context.

**Concrete Example:**
- For `[Positive]`: Principle: "Indicators are observable signals, not the agents of a process." — Correct answer type: `immunologic factor` (e.g., an antibody) is a signal of the immune system's response. `laboratory or test result` is an explicit measurement. — Hard Negative contrast: `enzyme` is an agent/catalyst in a biological process. While its *level* can be measured (which would be a `laboratory or test result`), the enzyme itself is a participant, not a signal.

**Rationale:** This pattern formalizes the essential domain knowledge for this relation: the distinction between a signal and the system it describes. It is useful when more explicit graph patterns are absent, allowing for reasoning from the fundamental types of the entities involved.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always; strongest positive signal if a proxy relation already exists.      |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always; strongest negative signal if a conflicting relation already exists. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always; confirms candidate is the correct "type" of entity (an indicator). |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; strong positive signal from entity name.                           |
| 5    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always; strong negative filter for incorrect semantic types (organisms).   |
| 6    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always; strong negative filter for incorrect semantic types (activities).  |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | When other, higher-ranked patterns do not provide a clear signal.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Pattern 3.2** is ranked first because a direct structural path via a semantic proxy (`measurement_of`, etc.) between the specific Head and Tail is the most precise evidence possible, short of the query edge itself.
-   **Pattern 3.3** is ranked second as it is the direct counterpart to 3.2. It provides a highly precise negative signal by identifying an existing, conflicting relationship type.
-   **Pattern 3.1** is ranked third. It confirms the candidate's general role as an "indicator type" in the graph, which is a very strong, but slightly less specific, signal than a direct path to the Head.
-   **Pattern 2.1** follows, using high-precision keywords in the entity name as a strong signal when available. It's ranked below the structural patterns as graph structure is often more reliable than naming conventions.
-   **Patterns 3.4 and 2.2** are high-confidence negative filters that disqualify entire categories of entities based on type (`organism`) or name (`activity`). They are ranked below the primary positive signals.
-   **Pattern 4.1** is last. It is the most general but requires semantic interpretation, making it a valuable fallback for reasoning when more concrete textual and structural evidence is sparse, but less reliable than deterministic checks.