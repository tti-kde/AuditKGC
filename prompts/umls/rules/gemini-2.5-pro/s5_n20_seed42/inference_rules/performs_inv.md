# Relation Analysis: `performs_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an agent or group that carries out the activity, behavior, or procedure specified by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group

**Signal:** [Positive] — The entities that perform actions in this dataset are consistently social or demographic groups.

**Confidence:** [High] — All correct answers across all sample cases are explicitly named as a type of "group".

**Verification Type:** [Deterministic] — This is a simple substring match on the entity name.

**Verification Query:** Does the Tail's name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains the substring "group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional or occupational group`): "professional or occupational group" — Hard Negative contrast: The name `diagnostic procedure` does not contain the word "group".

**Rationale:** The agents capable of "performing" the actions (Head entities) in this knowledge graph are consistently modeled as collective entities whose names include the word "group". This provides a strong, high-coverage positive signal.

### Pattern 2.2: Tail is an Activity or Procedure

**Signal:** [Negative] — An activity cannot perform another activity; this indicates the candidate is of the wrong semantic type (an action, not an actor).

**Confidence:** [High] — This is a strong logical exclusion. If a candidate is itself an action, it cannot be the agent performing another action.

**Verification Type:** [Deterministic] — This is a keyword match on the entity name.

**Verification Query:** Does the Tail's name contain the keywords "activity", "procedure", or "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains "activity", "procedure", or "behavior".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "diagnostic procedure" — Correct answer contrast: The name `family group` does not contain any of the disqualifying keywords.

**Rationale:** This pattern identifies candidates that are actions themselves, rather than actors. In the context of the `performs` relation, an action cannot be the subject (the performer). This is a reliable way to prune candidates of the incorrect semantic type.

### Pattern 2.3: Tail is a Substance, Object, or Concept

**Signal:** [Negative] — Inanimate objects, substances, and abstract concepts lack agency and cannot "perform" actions.

**Confidence:** [High] — This pattern correctly identifies and excludes candidates that are semantically incompatible with being an agent.

**Verification Type:** [Semantic] — It requires interpreting the entity's definition to determine its fundamental type.

**Verification Query:** Does the Tail's definition describe it as a substance, compound, object, device, product, or abstract concept?

**Where to Look:** The Tail entity definition.

**Accept if:** The definition indicates the Tail is an inanimate object, substance, or abstract idea rather than an agent.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid`): "In biology and biochemistry, a lipid is a biomolecule that is soluble in nonpolar solvents." — Correct answer contrast: The definition for `patient or disabled group` ("A patient lift... an assistive device that allows patients...") describes the context of a group of people, not the group itself as an object. The name is the primary signal here, indicating a group of people.

**Rationale:** The `performs` relation implies agency. This pattern excludes entities that are clearly not agents, such as chemicals, physical objects, or abstract ideas like `classification`. This is a powerful filter for semantically invalid candidates that might be proposed by an embedding model.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Actor Type

**Signal:** [Positive] — The presence of outgoing `performs` edges indicates that the candidate entity is of the correct type to be an actor/agent.

**Confidence:** [High] — All correct answers are groups that have outgoing `performs` edges, demonstrating their role as actors in the graph.

**Verification Type:** [Deterministic] — This is a direct check of the candidate's outgoing edges.

**Verification Query:** Does the Tail have at least one outgoing `performs` edge to any entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains at least one edge of the type `performs ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): `- performs -> \`activity\`` — Hard Negative contrast: The entity `lipid` has no outgoing `performs` edges; its neighbors are relations like `affects`, `causes`, and `interacts_with`.

**Rationale:** This pattern structurally confirms that the candidate is an "actor" entity that performs actions. It's a more robust signal than just name matching, as it's based on the entity's explicitly modeled function within the graph.

### Pattern 3.2: Tail is an Action Type

**Signal:** [Negative] — The presence of an incoming `performs_inv` edge indicates the candidate is an action that is *performed*, not an agent that *performs*.

**Confidence:** [High] — This is a direct structural contradiction. An entity cannot be both the subject and object of the `performs` relation in this context.

**Verification Type:** [Deterministic] — This is a direct check of the candidate's incoming edges.

**Verification Query:** Does the Tail have at least one incoming `performs_inv` edge from any entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The neighbor list contains at least one edge of the type `performs_inv ->`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`research activity`): `- performs_inv -> \`age group\`` — Correct answer contrast: The entity `professional or occupational group` has outgoing `performs` edges, but its dictionary entry shows no incoming `performs_inv` edges.

**Rationale:** This pattern identifies candidates that are on the wrong side of the `performs` relationship. If an entity is known to be performed by others (indicated by `performs_inv`), it cannot itself be the performer. This is a highly precise exclusion rule.

### Pattern 3.3: Competing Relation Exists

**Signal:** [Negative] — If a different, specific relationship already exists between the Head and Tail, the `performs_inv` relation is less likely.

**Confidence:** [Medium] — The existence of another relation (e.g., a procedure `measures` a substance) often provides a more accurate description of the relationship than `performs`, making `performs_inv` redundant or incorrect.

**Verification Type:** [Deterministic] — This checks for the existence of any direct edge between the Head and Tail in the provided sample data.

**Verification Query:** Does a direct relationship (other than `performs` or `performs_inv`) already exist between the Head and the Tail, as listed in the "Existing relations with Head" field?

**Where to Check:** The "Existing relations with Head" field for the candidate in the sample case.

**Accept if:** The "Existing relations with Head" field is present and contains relation types other than `performs` or `performs_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`lipid` in Sample 2): The sample notes "Existing relations with Head: [analyzes, measures]", indicating that `(diagnostic procedure, measures, lipid)` is a known, more specific relation. — Correct answer contrast: For the correct answer `patient or disabled group` in Sample 2, no competing pre-existing relations are listed.

**Rationale:** This pattern acts as a heuristic to prune candidates that are already connected to the head via a different, often more specific, semantic link. For example, a `diagnostic procedure` `measures` a `lipid`; it is not `performed_by` a `lipid`. This helps resolve ambiguity when multiple relationships are plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent vs. Non-Agent Distinction

**Signal:** [Positive] — This pattern leverages the core semantic requirement that the performer of an action must be an agent.

**Confidence:** [High] — The distinction between agents (people, groups, organizations) and non-agents (objects, substances, concepts) is fundamental and universally applicable to this relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail an entity type that represents an agent or a collective of agents capable of organized action?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of common sense ontology.

**Accept if:** The Tail can be understood as a person, a group of people, an organization, or another entity with agency.

**Concrete Example:**
- For `[Positive]`: Principle: "The `performs` relation connects an agent to an action." — Correct answer type: "Entities like `family group` or `professional or occupational group` represent collections of human agents who can perform activities." — Hard Negative contrast: "Entities like `lipid` (a substance) or `classification` (a concept) lack agency and cannot perform actions in this sense."

**Rationale:** This pattern captures the fundamental semantic constraint on the `performs` relation that is not always explicitly captured by textual keywords or graph structure. It serves as a robust fallback to filter out entire categories of semantically invalid candidates, especially if their names are ambiguous or they have sparse structural information.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates that are actions, not actors.       |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to prune candidates whose names identify them as actions.            |
| 3    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates that are inanimate objects, substances, or concepts. |
| 4    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to prune candidates that have a different, competing relation with the head. |
| 5    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to identify candidates that are structurally confirmed as "actors".  |
| 6    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to identify candidates whose names suggest they are groups of people. |
| 7    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a fallback to confirm agency when other signals are weak or absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (Patterns 3.2, 2.2, 2.3):** These negative patterns are ranked highest because they are based on strong logical or semantic exclusion. Identifying a candidate as an action, object, or substance is a highly precise way to disqualify it. Structural evidence (3.2) is ranked just above textual (2.2) as it's a more direct representation of the entity's role in the graph.
- **Rank 4 (Pattern 3.3):** This negative pattern is also precise but more heuristic. A competing relation is a strong indicator against `performs_inv`, but it's not a strict logical contradiction like the patterns above it.
- **Rank 5-6 (Patterns 3.1, 2.1):** These are the primary positive patterns. The structural pattern (3.1, checking for `performs` edges) is ranked higher than the textual one (2.1, checking for "group" in the name) because it directly confirms the entity's functional role as an actor, which is more precise than a name-based heuristic.
- **Rank 7 (Pattern 4.1):** The General Knowledge pattern is ranked last. It captures the core semantics of agency but relies on interpretation. It is most valuable as a final check or when more concrete textual and structural signals are unavailable or ambiguous.