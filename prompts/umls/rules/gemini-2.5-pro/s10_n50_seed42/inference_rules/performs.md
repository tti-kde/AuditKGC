# Relation Analysis: `performs`

## 1. Basic Properties

**Core Meaning:** The Head, a group of people or organisms, carries out or engages in the Tail, which is an activity, behavior, or procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity or Process

**Signal:** [Positive] — This indicates the Tail is of the correct semantic type (an action) for the `performs` relation.

**Confidence:** [High] — The names of valid Tail entities consistently contain keywords that denote an action or process.

**Verification Type:** [Semantic] — This pattern relies on interpreting the meaning of keywords, and the absence of a specific keyword does not definitively rule out a candidate.

**Verification Query:** Does the Tail's name contain keywords like "activity", "behavior", "procedure", "technique", or "research"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name includes a word indicating it is a performable action.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): "activity" — Hard Negative contrast: The name `population group` does not contain any keywords indicating it is an action.

**Rationale:** The `performs` relation connects an agent (Head) to an action (Tail). Entity names ending in or containing "activity", "behavior", "procedure", etc., explicitly label the entity as an action, making it a suitable candidate for the Tail.

### Pattern 2.2: Tail is a Group

**Signal:** [Negative] — This indicates the Tail is of the same semantic type as the Head (a group), which is incorrect for this relation.

**Confidence:** [High] — A group cannot be performed; it is the agent that performs an action. This pattern reliably identifies type-mismatched candidates.

**Verification Type:** [Deterministic] — The naming convention of entities ending in "group" is a consistent and literal marker for this entity type in the provided data.

**Verification Query:** Does the Tail's name end with the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name ends with the suffix " group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`population group`): "population group" — Correct answer contrast: The name `educational activity` does not end with "group".

**Rationale:** The `performs` relation is asymmetric, linking a group (agent) to an activity (action). If the Tail is also a group, it violates the fundamental semantics of the relation. This is a strong disqualifying signal observed across multiple hard negatives.

### Pattern 2.3: Tail is a Physical or Spatial Concept

**Signal:** [Negative] — This pattern identifies candidates that are concepts of place or physical objects, which cannot be "performed".

**Confidence:** [Medium] — While reliable for the types it covers, it doesn't exclude all invalid types. However, it effectively filters out common incorrect categories.

**Verification Type:** [Semantic] — It requires interpreting the entity name to determine if it refers to a location or physical object.

**Verification Query:** Does the Tail's name or definition suggest it is a physical object (like a body part) or a geographic location?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name or definition indicates it is a physical entity or a location (e.g., contains "structure", "area").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical structure`): "anatomical structure" — Correct answer contrast: The name `behavior` refers to an action, not a physical object or location.

**Rationale:** The `performs` relation requires an action as its Tail. Physical objects like `anatomical structure` and locations like `geographic area` are not actions and therefore cannot be performed by a group.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an `activity` Sub-type

**Signal:** [Positive] — This structurally confirms that the Tail candidate belongs to the correct high-level category of `activity`.

**Confidence:** [High] — The ontology is consistent: all correct Tail entities are hyponyms of `activity`. This is a very precise and reliable indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable path in the knowledge graph.

**Verification Query:** Does the Tail have an `isa` or `isa_inv` path that leads to the `activity` entity?

**Where to Check:** The Tail's neighbor list, looking for `isa` edges or `isa_inv` edges that trace its lineage up to `activity`.

**Accept if:** A path like `Tail -isa-> X -isa-> activity` or `Tail -isa_inv<- Y` (where `Y` is a subtype of `activity`) exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- isa -> \`activity\`` — Hard Negative contrast: The `population group` entity has `- isa -> \`entity\`` but no structural path connecting it to `activity`.

**Rationale:** This pattern leverages the graph's explicit ontology (`isa` hierarchy) to perform a type check. If a candidate is structurally classified under `activity`, it is a valid type for the Tail of a `performs` relation. This is more robust than simple keyword matching.

### Pattern 3.2: Tail is a `group` Sub-type

**Signal:** [Negative] — This structurally confirms the Tail is a `group`, which is the wrong type for an entity that is "performed".

**Confidence:** [High] — This is a hard constraint based on the relation's semantics and is reliably reflected in the graph structure. A group cannot be an activity.

**Verification Type:** [Deterministic] — The pattern checks for a specific, observable `isa` path to the `group` entity.

**Verification Query:** Does the Tail have an `isa` or `isa_inv` path that leads to the `group` entity?

**Where to Check:** The Tail's neighbor list, looking for `isa` edges.

**Accept if:** A path like `Tail -isa-> group` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`family group`): `- isa -> \`group\`` — Correct answer contrast: The `behavior` entity has `- isa -> \`activity\`` and no `isa` path to `group`.

**Rationale:** This pattern uses the graph's ontology to identify and exclude candidates that are of the same type as the Head (a group). This is a powerful and precise negative filter that prevents symmetric errors where a group is proposed as the action.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Action Principle

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that an agent performs an action.

**Confidence:** [Medium] — This principle is universally true for the relation but relies on semantic interpretation, which can be less precise than direct structural or textual evidence from the KG. It is most useful when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head entity a collective agent (a group of actors) and is the Tail entity a performable action or process?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted through the lens of common sense and domain knowledge.

**Accept if:** The Head is conceptually a group of actors and the Tail is conceptually an action they can undertake.

**Concrete Example:**
- For `[Positive]`: Principle: "Groups of actors perform actions." — Correct answer type: An entity like `educational activity` is understood to be a process or action that can be performed by a group. — Hard Negative contrast: An entity like `geographic area` is a location; it is not an action and cannot be "performed" in this sense.

**Rationale:** This pattern captures the core logic of the `performs` relation. It serves as a valuable fallback when the KG's textual or structural data is sparse or ambiguous. It allows for reasoning about novel entities that may not have explicit `isa` links or conventional naming, by relying on the fundamental categories of "agent" and "action".

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are structurally a `group`. |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify candidates with "group" in their name.                 |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to confirm the candidate is structurally an `activity`.              |
| 4    | 2.3        | [Negative] | [Medium]   | [Semantic]        | Apply to filter out physical objects or locations.                         |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to find candidates whose names suggest they are actions.             |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when structural/textual signals are weak or conflicting.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.2) & 2 (2.2):** These are the highest-precision negative filters. Disqualifying a candidate because it is of the wrong fundamental type (`group` instead of `activity`) is a near-certain rule. The structural pattern (3.2) is ranked just above the textual one (2.2) as it relies on the formal ontology, which is typically more reliable than naming conventions.
- **Rank 3 (3.1):** This is the most precise positive pattern. Structurally confirming the candidate is an `activity` subtype is the strongest evidence for a correct answer.
- **Rank 4 (2.3) & 5 (2.1):** These are the semantic/textual counterparts to the structural type checks. Pattern 2.3 is a useful negative filter, while 2.1 is a strong positive signal based on keywords. They are ranked below the structural patterns as they are slightly less formal and precise.
- **Rank 6 (4.1):** The general knowledge pattern is the ultimate fallback. It captures the core semantics but is the least precise and most subjective, so it is used only when more concrete evidence from the graph is unavailable.