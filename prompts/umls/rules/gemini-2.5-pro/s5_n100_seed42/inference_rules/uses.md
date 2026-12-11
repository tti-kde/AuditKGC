# Relation Analysis: `uses`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is typically an activity, procedure, or group, employs or makes use of the Tail entity, which is often a physical object, substance, or intellectual product, to achieve a goal.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity or Process

**Signal:** [Negative] — An agent or activity `performs` or `precedes` another activity; it does not `use` it as a tool or resource.

**Confidence:** [High] — This reflects a fundamental semantic distinction. The `uses` relation implies a tool-like relationship, which is incompatible with the Tail being an action itself.

**Verification Type:** [Semantic] — This requires interpreting the Tail's name and definition to determine if it represents an action, process, or behavior.

**Verification Query:** Does the Tail's name or definition describe it as a procedure, technique, behavior, or other type of activity or process?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail entity is described as a type of action, process, or behavior.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): "Behavior... is the range of actions and mannerisms made by individuals, organisms, systems, or artificial entities..." — Correct answer contrast: For the same query `(family group, uses, ?)`, the correct answer `clinical drug` is a substance/object, not an action.

**Rationale:** This pattern identifies a semantic type mismatch. The `uses` relation connects an actor/activity to a tool/resource. If the Tail is itself an activity, a different relation like `performs` or `exhibits` is more appropriate, making `uses` incorrect. This is observed in the hard negative `(family group, uses, behavior)`, where `performs` is the correct relation.

### Pattern 2.2: Semantic Domain Match in Names

**Signal:** [Positive] — This indicates that the tool (Tail) is designed for or relevant to the domain of the activity (Head).

**Confidence:** [Medium] — This is a strong heuristic, but not all valid pairs will share keywords, and coincidental matches are possible.

**Verification Type:** [Semantic] — It requires matching conceptual domains (e.g., 'diagnostic' is part of the 'medical' domain) rather than exact string matches.

**Verification Query:** Does the Tail's name contain a domain keyword (e.g., "medical", "research", "clinical") that matches the domain implied by the Head's name (e.g., "diagnostic procedure", "molecular biology research technique")?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** A shared or related domain keyword is found in both the Head and Tail names.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research device`): The name shares the keyword "research" with the Head `molecular biology research technique`. — Hard Negative contrast: For the same query, the hard negative `manufactured object` is too generic and lacks the specific "research" domain keyword.

**Rationale:** Activities and the tools they use often share terminology reflecting their domain. A `research technique` is likely to use a `research device`, and a `diagnostic procedure` is likely to use a `medical device`. This pattern captures this common naming convention.

---

## 3. Structural Patterns

### Pattern 3.1: `produces` to `uses` Chain for Groups

**Signal:** [Positive] — For group-type entities, producing an object or concept is strongly correlated with also using it.

**Confidence:** [High] — In the sample data, for heads like `population group` or `family group`, the existence of a `produces` edge is a very reliable predictor for a `uses` edge.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, produces, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has an outgoing `produces` edge to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research device`): The `population group` dictionary entry shows: `- produces -> \`\_\_research device\`` — Hard Negative contrast: For the same query `(population group, uses, ?)`, the hard negative `medical device` is not listed as a neighbor via the `produces` relation in the `population group` dictionary.

**Rationale:** This pattern identifies a common lifecycle in the knowledge graph where a group that creates (`produces`) a certain class of objects or ideas (`clinical drug`, `intellectual product`) is also considered a user (`uses`) of them.

### Pattern 3.2: Inverse Relation Type Check

**Signal:** [Positive] — This provides strong evidence that the Tail is the correct type of object to be used by the Head.

**Confidence:** [High] — The `uses_inv` edges on an entity explicitly document the types of entities that are known to use it. A match is a very strong, structurally-grounded signal.

**Verification Type:** [Semantic] — It involves matching the type of the Head entity against the neighbors of the Tail, which is a semantic type check.

**Verification Query:** Does the Tail entity have an outgoing `uses_inv` edge to an entity of the same type as the Head?

**Where to Check:** The Tail entity's outgoing `uses_inv` edges.

**Accept if:** The Head's entity type is found among the Tail's `uses_inv` neighbors.

**Concrete Example:**
- For `[Positive]`: Correct answer (`research device`): The `research device` dictionary entry shows: `- uses_inv -> \`\_\_molecular biology research technique\``, which is a perfect match for the Head entity `molecular biology research technique`. — Hard Negative contrast: The `manufactured object` dictionary shows `uses_inv` edges to groups and procedures, but not to `molecular biology research technique`.

**Rationale:** This pattern leverages the explicit inverse relations encoded in the graph. If the graph states that `research devices` are used by `molecular biology research techniques`, it provides direct, high-precision evidence for the query `(molecular biology research technique, uses, research device)`.

### Pattern 3.3: Co-occurring Diagnostic/Analytical Relations

**Signal:** [Positive] — The presence of these more specific relations strongly implies the more general `uses` relation.

**Confidence:** [High] — Relations like `analyzes` or `measures` are specific ways in which a procedure `uses` a substance or device. Their existence makes the `uses` relation highly probable.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges between the Head and Tail.

**Verification Query:** Does an edge exist between the Head and Tail with a relation type from the set {`analyzes`, `measures`, `assesses_effect_of`}?

**Where to Check:** The list of existing relations between the Head and Tail provided in the sample data.

**Accept if:** An edge with one of the specified relation types exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): For the query `(diagnostic procedure, uses, ?)`, the sample data explicitly states "Existing relations with Head: [assesses_effect_of, measures, analyzes]". — Hard Negative contrast: For the same query, the hard negative `drug delivery device` has no such existing relations listed in the sample data.

**Rationale:** In contexts like diagnostics or research, the general `uses` relation is often instantiated by more specific actions. A `diagnostic procedure` `uses` an `antibiotic` *by* `analyzing` it or `assessing` its effect. Finding these specific relations is strong evidence for the general one.

### Pattern 3.4: Competing `performs`/`exhibits` Relation

**Signal:** [Negative] — The relations `performs` and `exhibits` describe a fundamentally different interaction than `uses`.

**Confidence:** [High] — The presence of a `performs` or `exhibits` edge indicates an agent-action relationship, which is semantically distinct from and usually mutually exclusive with the agent-tool (`uses`) relationship.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, performs, Tail)` or `(Head, exhibits, Tail)` exist in the graph?

**Where to Check:** The list of existing relations between the Head and Tail.

**Accept if:** The Head has an outgoing `performs` or `exhibits` edge to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): For the query `(family group, uses, ?)`, the sample data shows "Existing relations with Head: [exhibits, performs, associated_with_inv]". — Correct answer contrast: For the same query, the correct answer `clinical drug` has an existing relation of `produces`, not `performs` or `exhibits`.

**Rationale:** If a `family group` `performs` or `exhibits` a `behavior`, it cannot also `use` that `behavior` in the sense of a tool. These relations are semantically competitive, and the presence of `performs` or `exhibits` is a strong disqualifier for `uses`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent/Activity uses Tool/Resource

**Signal:** [Positive] — This pattern captures the fundamental ontological structure of the `uses` relation.

**Confidence:** [Medium] — This is a powerful general principle, but its application can be subjective and it serves best as a fallback or confirmation when more specific signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head an agent (e.g., a group) or an activity (e.g., a procedure), and is the Tail a resource, tool, substance, or concept that can be employed by such a Head?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general world knowledge about agents, activities, and tools.

**Accept if:** The Head fits the role of an agent or activity, and the Tail fits the role of a usable tool, resource, or concept.

**Concrete Example:**
- For `[Positive]`: Principle: "Activities and agents utilize tools, substances, and concepts to function." — Correct answer type: For a Head like `therapeutic or preventive procedure` (an activity), a Tail like `food` (a substance/resource) fits the "usable resource" role, as in a dietary therapy. — Hard Negative contrast: For a Head like `family group` (an agent), a Tail like `behavior` (an activity) is not a tool to be used but an action to be performed. An agent `performs` an activity, it does not `use` it.

**Rationale:** This pattern provides a crucial semantic check when specific textual or structural signals are weak or missing. It ensures that the inferred relation `(Head, uses, Tail)` makes sense from a basic ontological perspective, preventing nonsensical pairings like an activity "using" another activity as a tool.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first; a strong disqualifier for agent-action pairs.          |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head is a group; `produces` is a strong proxy for `uses`.             |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | When Head is a procedure; specific analytical relations imply general use. |
| 4    | 3.2        | [Positive] | [High]     | [Semantic]        | Always; checks if Tail's `uses_inv` list validates the Head's type.       |
| 5    | 2.1        | [Negative] | [High]     | [Semantic]        | Always; disqualifies Tails that are activities/processes, not tools.       |
| 6    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When names have clear domain keywords (e.g., "research", "medical").       |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general semantic check, especially if higher-ranked patterns are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.4):** This deterministic, negative structural pattern is ranked first because it identifies a clear semantic contradiction (`performs` vs. `uses`) with the highest precision.
- **Rank 2 & 3 (P3.1, P3.3):** These are highly precise, deterministic, positive structural patterns that capture specific, reliable pathways (`produces` for groups, `analyzes` for procedures) that imply `uses`. They are ranked high due to their reliability when applicable.
- **Rank 4 (P3.2):** This structural pattern leverages explicit `uses_inv` edges. It's extremely reliable and provides a direct type-check, making it one of the strongest positive signals.
- **Rank 5 (P2.1):** This is the textual equivalent of P3.4 and is also a high-precision negative pattern. It's ranked just below the structural patterns as text interpretation can be slightly less deterministic than checking for an edge.
- **Rank 6 (P2.2):** This textual pattern is a useful heuristic but less precise than structural evidence or fundamental semantic exclusions. It's good for finding likely candidates but has a higher chance of error.
- **Rank 7 (P4.1):** The general knowledge pattern is the ultimate fallback. It has the broadest applicability but the lowest precision, relying on general ontological reasoning rather than concrete graph signals. It is essential for ensuring semantic coherence when other signals are sparse.