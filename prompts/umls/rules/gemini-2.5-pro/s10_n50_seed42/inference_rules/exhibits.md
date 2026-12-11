# Relation Analysis: `exhibits`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is an organism or a group, displays or is characterized by the Tail entity, which is a type of behavior or activity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Suffix "behavior"

**Signal:** [Positive] — This pattern identifies candidates that are explicitly named as types of behavior, which is the expected range for the `exhibits` relation.

**Confidence:** [High] — In all sample cases, every correct answer is an entity whose name ends with "behavior" (e.g., `behavior`, `social behavior`, `individual behavior`), and no hard negatives share this characteristic.

**Verification Type:** [Deterministic] — This is a simple, unambiguous string matching rule on the entity name.

**Verification Query:** Does the Tail candidate's name end with the word "behavior"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail name ends with the literal string " behavior".

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): "behavior" — Hard Negative contrast: The name `neoplastic process` does not end with "behavior".

**Rationale:** The `exhibits` relation in this knowledge graph consistently links an agent (organism or group) to an action. The naming convention for these actions is highly regular, always using the suffix "behavior". This makes the suffix a very precise and reliable positive signal.

---

## 3. Structural Patterns

### Pattern 3.1: Head `performs` Tail

**Signal:** [Positive] — The `performs` relation is a strong semantic parallel to `exhibits`, directly stating that the Head entity carries out the Tail activity.

**Confidence:** [High] — This is a direct, explicit link between the Head and Tail that strongly implies the `exhibits` relationship, especially for group-type entities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head entity have a `performs` edge pointing to the Tail candidate?

**Where to Check:** The outgoing edges from the Head entity in the graph.

**Accept if:** An edge of the form `(Head, performs, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`social behavior`): For the query `(professional or occupational group, exhibits, ?)`, the Head's dictionary entry includes `- performs -> \`social behavior\``. — Hard Negative contrast: The hard negative `medical device` for the same query has `produces` and `uses` edges from the Head, but not `performs`.

**Rationale:** The verb "performs" is semantically very close to "exhibits" in the context of actions and behaviors. If a group `performs` a behavior, it is almost certain that it also `exhibits` it. This pattern is highly precise for the cases it covers.

### Pattern 3.2: Direct Inverse Relation `exhibits_inv`

**Signal:** [Positive] — The existence of a direct inverse edge is a strong confirmation of the forward relationship.

**Confidence:** [High] — This pattern relies on an explicitly stored `exhibits_inv` edge, which serves as direct evidence for the `exhibits` relation.

**Verification Type:** [Deterministic] — This pattern checks for a single, specific edge between the Tail and the Head.

**Verification Query:** Does the Tail candidate have an `exhibits_inv` edge pointing to the Head entity?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** An edge of the form `(Tail, exhibits_inv, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): For the query `(reptile, exhibits, ?)`, the `behavior` entity dictionary contains the edge `- exhibits_inv -> \`reptile\``. — Hard Negative contrast: The hard negative `social behavior` for the same query does not have an `exhibits_inv` edge to `reptile` in its dictionary entry.

**Rationale:** The presence of the explicit inverse relation `(Tail, exhibits_inv, Head)` is the most direct structural confirmation possible for the query `(Head, exhibits, Tail)`. Its presence is a very strong positive signal.

### Pattern 3.3: Inherited Exhibitor Property via `isa`

**Signal:** [Positive] — This pattern captures taxonomic inheritance; if a general class of entity exhibits a behavior, a specific member of that class is also likely to.

**Confidence:** [Medium] — This is a powerful generalization pattern but can be less precise than a direct link. It may correctly identify plausible candidates but can sometimes over-generalize, as a specific subclass may not exhibit all behaviors of its parent class.

**Verification Type:** [Semantic] — It requires traversing `isa` links and matching entities, which involves semantic hierarchy reasoning.

**Verification Query:** Does the Head entity have an `isa` edge to an entity `X`, where `X` is also a neighbor of the Tail candidate via an incoming `exhibits_inv` edge?

**Where to Check:** The `isa` neighbors of the Head and the `exhibits_inv` neighbors of the Tail.

**Accept if:** There exists an entity `X` such that `(Head, isa, X)` and `(Tail, exhibits_inv, X)` both exist in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): For the query `(bird, exhibits, ?)`, the `bird` entity has `- isa -> \`animal\`` and the `behavior` entity has `- exhibits_inv -> \`animal\``. The shared hypernym is `animal`. — Hard Negative contrast: For the hard negative `neoplastic process`, its entity dictionary shows no outgoing `exhibits_inv` edges, so no such shared hypernym `X` can be found.

**Rationale:** This pattern formalizes the common-sense inference that behaviors are often attributable to entire classes of organisms or groups. If `animal`s exhibit a behavior, it is a strong clue that a `bird` (which `isa` `animal`) might also exhibit it.

### Pattern 3.4: Pathological/Structural Relation Exclusion

**Signal:** [Negative] — The presence of these relations indicates the candidate is a disease, condition, or part of the Head, not a behavior it exhibits.

**Confidence:** [High] — A large number of hard negatives are pathological conditions or anatomical parts. These are consistently linked to organisms via relations like `affects_inv` (is affected by), `process_of_inv` (is the process of), and `part_of_inv` (has part).

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, disqualifying edge types.

**Verification Query:** Does an edge of type `affects_inv`, `process_of_inv`, or `part_of_inv` exist from the Head to the Tail candidate?

**Where to Check:** Existing edges between the Head and the Tail candidate.

**Accept if:** An edge of type `affects_inv`, `process_of_inv`, or `part_of_inv` exists from the Head to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): For the query `(bird, exhibits, ?)`, the sample data shows `Existing relations with Head: [affects_inv, process_of_inv]`. — Correct answer contrast: Correct answers like `behavior` are not linked to the Head via these relations; they are linked via `exhibits` or `performs`.

**Rationale:** An organism or group `has` a disease, `undergoes` a process, or `is composed of` parts. It does not `exhibit` them in the same way it exhibits a behavior. The presence of these specific incoming relations is a strong signal that the candidate is of the wrong semantic type.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Action Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that the `exhibits` relation connects an agent to an action.

**Confidence:** [Low] — This is a broad, high-level constraint useful as a fallback when more specific signals are absent, but it is less precise than KG-specific textual or structural patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a type of agent (an organism or a collective group) capable of action, and is the Tail entity a type of action or behavior that such an agent can exhibit?

**Where to Apply:** The names and definitions of the Head and Tail entities.

**Accept if:** The Head can be classified as an agent and the Tail can be classified as a behavior or action appropriate for that agent.

**Concrete Example:**
- For `[Positive]`: Principle: "The `exhibits` relation connects an agent to an action it performs." — Correct answer type: A `human` (agent) can `exhibit` `social behavior` (action). — Hard Negative contrast: A `human` (agent) does not `exhibit` a `neoplastic process` (a disease state) in the same sense; rather, the process occurs within the human. The disease is a condition, not a performed action.

**Rationale:** This pattern captures the core ontological types of the relation's domain (agents) and range (actions). It serves as a valuable sanity check to filter out categorically invalid candidates, such as linking an agent to an object, a place, or a pathological condition, especially when more direct evidence from the graph is unavailable.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; a primary filter for valid Tail candidates.                        |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When checking group-type Heads; very strong signal.                        |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always; provides direct, high-precision confirmation.                      |
| 4    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always; excellent for pruning common hard negatives (diseases, parts).     |
| 5    | 3.3        | [Positive] | [Medium]   | [Semantic]        | When direct links (3.1, 3.2) are absent; good for inherited properties.    |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback when KG-specific signals are missing or ambiguous.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (2.1 - Tail Suffix):** This is the most powerful and precise pattern. It's a deterministic check on the candidate's name that perfectly separates correct answers from hard negatives across all samples.
- **Rank 2 (3.1 - `performs`):** This structural pattern is extremely high-precision, as `performs` is a strong semantic parallel to `exhibits`. It's ranked second because its coverage appears focused on group-type entities.
- **Rank 3 (3.2 - Direct Inverse):** This is another high-precision structural check. A direct inverse link is unambiguous evidence. It's ranked just below `performs` as it's a confirmation rather than a parallel action verb.
- **Rank 4 (3.4 - Pathological Exclusion):** This negative pattern is ranked high because it is extremely effective at eliminating a large and common class of hard negatives (diseases, abnormalities) with high confidence.
- **Rank 5 (3.3 - Inherited Exhibitor):** This pattern provides broader coverage by using `isa` links but has lower precision than direct structural links. It's a valuable tool for inference but is ranked lower to prevent over-generalization when more precise signals are available.
- **Rank 6 (4.1 - Agent-Action Type):** The general knowledge pattern is the ultimate fallback. It has the broadest applicability but the lowest precision and requires semantic interpretation, so it is correctly placed last.