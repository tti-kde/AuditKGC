# Relation Analysis: `occurs_in_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a process, condition, or dysfunction) is observed to happen within the context of the Head entity (which can be a population group OR another pathological process). This is the inverse of `occurs_in`, so `(Head, occurs_in_inv, Tail)` is equivalent to `(Tail, occurs_in, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological Process

**Signal:** [Positive] — The `occurs_in` relation in this domain typically describes where a disease, disorder, or abnormality is found.

**Confidence:** [High] — Correct answers are consistently pathological processes, while many hard negatives are normal functions.

**Verification Type:** [Semantic] — This requires interpreting entity names for keywords related to pathology, which is not a simple string match.

**Verification Query:** Does the Tail's name or definition contain keywords indicating it is a disease, disorder, abnormality, or pathological process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains keywords such as "abnormality", "dysfunction", "disease", "syndrome", "injury", "poisoning", "pathologic", "neoplastic", or "anomaly".

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): The name itself, "[congenital abnormality]", clearly indicates a pathological condition. — Hard Negative contrast: The name `biologic function` suggests a normal process, not a pathology.

**Rationale:** The `occurs_in` relation in this biomedical context is primarily used to locate pathological phenomena. Entities representing normal functions are consistently incorrect candidates for this relation, making the presence of pathological terms a strong positive signal.

### Pattern 2.2: Tail is Not a Normal Function

**Signal:** [Negative] — Normal biological functions are part of a system's baseline operation, they don't "occur in" a population or disease context in the same way a pathology does.

**Confidence:** [High] — This pattern reliably identifies and excludes a common class of hard negatives.

**Verification Type:** [Semantic] — Determining if a function is "normal" requires interpreting its name and definition, not just keyword matching.

**Verification Query:** Does the Tail's name or definition describe a normal, non-pathological biological function or process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The name contains "function" (but not "dysfunction"), "process" (but not "neoplastic process"), or its definition describes a normal physiological activity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biologic function`): "Nitric oxide (nitrogen monoxide) is a molecule and chemical compound...a signaling molecule involved in many physiological and..." — Correct answer contrast: `injury or poisoning` is explicitly a deviation from a normal state of health.

**Rationale:** This pattern is the inverse of 2.1 and serves as a powerful filter. While many things co-occur, the specific semantics of `occurs_in` in this knowledge graph are reserved for pathological or abnormal events. This pattern disqualifies candidates representing normal physiology.

---

## 3. Structural Patterns

### Pattern 3.1: Inheritance via Hypernym

**Signal:** [Positive] — If a condition occurs in a general category (e.g., `group`), it is highly plausible that it also occurs in a specific member of that category (e.g., `family group`).

**Confidence:** [Medium] — This is a strong indicator for generating candidates, but it often lacks precision as it can fire for both correct answers and closely related hard negatives.

**Verification Type:** [Deterministic] — This pattern relies on checking for the existence of specific `isa` and `occurs_in_inv` edges.

**Verification Query:** Does the Head have an `isa` (is a) edge to an entity `X`, where `X` in turn has an `occurs_in_inv` edge to the Tail?

**Where to Check:** The Head's outgoing `isa` edges and the neighbors of the resulting hypernym(s).

**Accept if:** A path `Head -isa-> X -occurs_in_inv-> Tail` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query `(family group, occurs_in_inv, ?)`, the graph contains `family group`: `- isa -> \`group\`` and `group`: `- occurs_in_inv -> \`disease or syndrome\``. — Hard Negative contrast: For the hard negative `biologic function`, the `group` entity has no `occurs_in_inv` edge to it, so the path does not exist.

**Rationale:** This pattern formalizes taxonomic inheritance. It leverages the graph's class hierarchy to infer that a property of a parent class (`group`) is likely inherited by a child class (`family group`). It is a fundamental path-based reasoning strategy.

### Pattern 3.2: Tail Occurs in Peer Groups

**Signal:** [Positive] — If a condition is known to occur in several different population groups, it is a strong candidate for occurring in the specific group mentioned in the Head.

**Confidence:** [Medium] — This pattern effectively identifies conditions with a general prevalence but may not distinguish the correct answer from other prevalent-but-incorrect conditions.

**Verification Type:** [Semantic] — It requires checking for `occurs_in` edges to entities that are semantically similar to the Head (i.e., other groups).

**Verification Query:** Does the Tail have outgoing `occurs_in` edges to entities that are peers of the Head (e.g., other types of groups)?

**Where to Check:** The Tail's outgoing `occurs_in` edges.

**Accept if:** The Tail has one or more `occurs_in -> Y` edges where `Y` is a group or population (e.g., name contains "group", "population").

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): For query `(age group, occurs_in_inv, ?)`, the entity `anatomical abnormality` has edges `- occurs_in -> \`group\``, `- occurs_in -> \`patient or disabled group\``, and `- occurs_in -> \`population group\``. — Hard Negative contrast: The hard negative `physiologic function` only has an edge `- occurs_in -> \`temporal concept\``, which is not a population group.

**Rationale:** This pattern checks for a demonstrated propensity. A condition that is already linked to multiple population groups is a much more likely candidate to occur in another population group than a condition with no such existing links.

### Pattern 3.3: Tail is Not a Hypernym of the Head

**Signal:** [Negative] — A general category cannot "occur in" one of its own sub-categories; this would violate the ontological hierarchy.

**Confidence:** [High] — This is a deterministic check for a logically invalid relationship. When it fires, it is a definitive disqualification.

**Verification Type:** [Deterministic] — This pattern involves a simple check for a specific edge type between the Head and Tail.

**Verification Query:** Does an `isa` (is a) edge exist from the Head to the Tail?

**Where to Check:** The Head's outgoing neighbors for an `isa` edge pointing to the Tail.

**Accept if:** The edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): In Sample 1, for the query `(family group, occurs_in_inv, ?)`, the hard negative is `group`. The dictionary shows `family group`: `- isa -> \`group\``. The pattern fires, correctly identifying this as an invalid relationship. — Correct answer contrast: For the correct answer `disease or syndrome`, there is no `(family group, isa, disease or syndrome)` edge.

**Rationale:** The `occurs_in` relation implies a process within a context. A superclass (like `group`) cannot be a process that occurs within its own subclass (like `family group`). This pattern enforces this fundamental ontological constraint.

### Pattern 3.4: Symmetric `occurs_in` Relationship

**Signal:** [Positive] — In cases of high comorbidity between two conditions, the `occurs_in` relation can be symmetric. The existence of the forward relation is strong evidence for the inverse.

**Confidence:** [High] — This is a highly specific structural pattern. While rare, its presence is a very strong positive signal, as seen in Sample 5 where it perfectly identifies the correct answer.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge.

**Verification Query:** Does an `occurs_in` edge exist from the Head to the Tail?

**Where to Check:** The Head's outgoing neighbors for an `occurs_in` edge pointing to the Tail.

**Accept if:** The edge `(Head, occurs_in, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): In Sample 5, for query `(mental or behavioral dysfunction, occurs_in_inv, ?)`, the dictionary for the Head shows `mental or behavioral dysfunction`: `- occurs_in -> \`neoplastic process\``. — Hard Negative contrast: For the hard negative `cell or molecular dysfunction`, the dictionary entry for `mental or behavioral dysfunction` has no outgoing `occurs_in` edge to it.

**Rationale:** This pattern captures a specific type of relationship where two pathological processes are so intertwined that they are considered to occur within each other. The query asks for `(Tail, occurs_in, Head)`, and finding `(Head, occurs_in, Tail)` is strong evidence of this symmetric link.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Epidemiological Link

**Signal:** [Positive] — This pattern uses domain knowledge to confirm if an association between a condition and a population is plausible.

**Confidence:** [Medium] — This requires external domain knowledge and is less objective than structural patterns, but it is crucial for distinguishing between multiple plausible candidates when structural evidence is ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical or sociological knowledge, is there a known reason why the Tail (a condition) would be specifically associated with the Head (a group or context)?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of epidemiology, genetics, or sociology.

**Accept if:** A known link exists, such as genetic diseases in family groups, age-related diseases in age groups, or occupational hazards in professional groups.

**Concrete Example:**
- For `[Positive]`: Principle: "Certain diseases have a strong correlation with specific demographic factors." — Correct answer type: For `(family group, occurs_in_inv, congenital abnormality)`, this is a strong link because many congenital abnormalities have a genetic basis and are tracked within families. — Hard Negative contrast: A condition with no known genetic link would be a less plausible candidate for occurring in a `family group` compared to one with a known genetic link.

**Rationale:** This pattern provides a real-world plausibility check that may not be fully captured by the graph's explicit structure. It helps to prioritize candidates that have a known, logical association with the given context, serving as a valuable tie-breaker.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune ontologically invalid candidates.              |
| 2    | 3.4        | [Positive] | [High]     | [Deterministic]   | Apply early; if it fires, the candidate is very likely correct.            |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to filter out candidates that are normal functions, not pathologies. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Use to confirm a candidate is the correct type (a pathology).              |
| 5    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Use to find candidates via taxonomic inheritance.                          |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use to find candidates that are known to occur in similar types of groups. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker when multiple pathological candidates remain.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.3):** This negative filter is ranked first because it is a deterministic check for a fundamental logical error. Pruning these candidates immediately is most efficient.
- **Rank 2 (Pattern 3.4):** This positive pattern is ranked second due to its extremely high precision. Although its coverage is low, a positive signal is nearly definitive.
- **Rank 3 (Pattern 2.2):** This semantic negative filter is next as it removes a large and common class of incorrect answers (normal functions) with high confidence.
- **Rank 4 (Pattern 2.1):** The positive counterpart to 2.2, confirming the candidate is of the correct semantic type (a pathology). It's a necessary but not sufficient condition.
- **Rank 5 & 6 (Patterns 3.1, 3.2):** These are the main structural patterns for generating plausible candidates. They are powerful but have lower precision than the top-ranked patterns, as they can fire for closely related hard negatives. 3.1 (Hypernym) is ranked slightly above 3.2 (Peers) as it represents a more direct logical inference path.
- **Rank 7 (Pattern 4.1):** The general knowledge pattern is ranked last. It acts as the final arbiter when structural and basic textual signals are insufficient to distinguish between multiple plausible pathological candidates.