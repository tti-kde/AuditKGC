# Relation Analysis: `exhibits_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an entity (an organism or group) that exhibits the Head (`behavior`). This is the inverse of the `exhibits` relation, meaning `(Tail, exhibits, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Agent Keyword Match

**Signal:** [Positive] — This signal supports the candidate because entities that exhibit behavior are typically described as organisms or groups.

**Confidence:** [Medium] — This is a strong heuristic for identifying agent-like entities but can include some hard negatives if they are also described as such. It is effective at filtering out non-agents.

**Verification Type:** [Semantic] — This requires interpreting the definition to see if the entity is described as an agent, not just matching literal keywords.

**Verification Query:** Does the Tail's description identify it as a type of organism or a group of living things?

**Where to Look:** The Tail's entity description.

**Accept if:** The description contains keywords such as "organism", "animal", "vertebrate", "group", or similar terms indicating an agent capable of behavior.

**Concrete Example:**
- For `[Positive]`: Correct answer (`animal`): "Animals are multicellular eukaryotic organisms that form the biological kingdom Animalia." — Hard Negative contrast: The description for `virus` ("A virus is a small infectious agent...") does not identify it as an organism or group in the same way, making it less likely to exhibit complex behavior.

**Rationale:** The `exhibits` relation connects an agent (the exhibitor) to an action or property (the exhibited). For the head `behavior`, the exhibitor must be an agent. This pattern checks for textual evidence of agency in the candidate's definition.

---

## 3. Structural Patterns

### Pattern 3.1: Exhibits a Behavior Subtype

**Signal:** [Positive] — This signal supports the candidate because if an entity exhibits a specific type of behavior, it logically also exhibits the general category of behavior.

**Confidence:** [High] — This is a strong structural inference based on the `isa` hierarchy. `individual behavior` and `social behavior` are subtypes of `behavior`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, verifiable edges in the graph.

**Verification Query:** Does the Tail have an `exhibits` edge to an entity that is a known subtype of the Head (`behavior`), such as `individual behavior` or `social behavior`?

**Where to Check:** The Tail's outgoing edges for the `exhibits` relation.

**Accept if:** The Tail has an `exhibits` edge to `individual behavior` or `social behavior`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`bird`): `- exhibits -> \`individual behavior\`` — Hard Negative contrast: The `organism` entity has no outgoing `exhibits` edges listed in its dictionary entry, so this pattern does not fire.

**Rationale:** This pattern leverages the type hierarchy. The KG states that `individual behavior` and `social behavior` are kinds of `behavior` (via the `isa_inv` edges on `behavior`). Therefore, any entity that exhibits these specific behaviors can be inferred to exhibit behavior in general. This pattern effectively filters out candidates like `organism` and `virus` which lack these specific connections.

### Pattern 3.2: Performs Behavior

**Signal:** [Positive] — This signal supports the candidate because the `performs` relation is semantically very close to `exhibits` in this context, indicating the candidate carries out the behavior.

**Confidence:** [High] — This is a direct structural link between the candidate and the head entity, using a highly related predicate.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge between the Head and the Tail candidate.

**Verification Query:** Does the Head (`behavior`) have a `performs_inv` edge pointing to the Tail?

**Where to Check:** The Head's incoming edges for the `performs_inv` relation.

**Accept if:** The Head entity's neighbor list contains the entry `performs_inv -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): The Head `behavior` has the edge `- performs_inv -> \`family group\``. — Hard Negative contrast: The correct answer `animal` is not in the `performs_inv` list for `behavior`, demonstrating this pattern is specific to group-like entities. The hard negative `virus` is also not in this list.

**Rationale:** The `performs` relation provides an alternative structural path connecting agents (especially groups) to the `behavior` they carry out. This pattern captures a distinct set of correct answers (the "group" entities) that are linked to `behavior` via this parallel relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Category, Not Instance

**Signal:** [Negative] — This signal disfavors the candidate because the relation `exhibits_inv` with a general head like `behavior` typically applies to classes of entities, not specific named instances.

**Confidence:** [High] — This is a strong ontological distinction. When a pattern fires for a specific, named entity, it is often a sign of a type mismatch for general relations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires interpreting the name and description to distinguish a class from an instance.

**Verification Query:** Does the Tail's name and description refer to a specific, singular entity (e.g., a proper noun, a specific organization with a unique name) rather than a general category?

**Where to Apply:** The Tail's name and description.

**Accept if:** The description identifies the entity as a single, specific instance, often with a proper name.

**Concrete Example:**
- For `[Negative]`: Principle: "Relations involving abstract concepts like 'behavior' typically apply to general categories (e.g., 'birds'), not specific instances (e.g., 'Tweety Bird')." — Hard Negative type: `age group` is described as "The Family – also called the Santiniketan Park Association...", which is a proper name for a single, specific group. — Correct answer contrast: `family group`, `population group`, and `bird` are all general categories that encompass many individuals, not a single named entity.

**Rationale:** This pattern explains why a candidate like `age group` is a hard negative even though it satisfies the structural patterns (Pattern 3.2). The underlying reason is an ontological mismatch: the query seeks a *class* of entity that exhibits behavior, and `age group` is a specific *instance*.

### Pattern 4.2: Specificity Preference

**Signal:** [Negative] — This signal disfavors the candidate because knowledge graphs often encode facts at the most specific appropriate level, making broad superclasses less likely to be the intended answer.

**Confidence:** [Low] — This is a useful heuristic for tie-breaking but is not a definitive rule, as sometimes the superclass is indeed the correct answer.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires reasoning about the Tail's position in the `isa` hierarchy relative to other candidates.

**Verification Query:** Is the Tail a broad superclass that is an ancestor to many other, more specific, correct answers?

**Where to Apply:** The Tail's `isa_inv` (subclass) relationships in the context of the overall set of correct answers.

**Accept if:** The Tail is a high-level category (like `organism`) and many of its subclasses (like `bird`, `fish`, `reptile`) are also correct answers.

**Concrete Example:**
- For `[Negative]`: Principle: "When a property applies to many specific subclasses, the KG prefers to link the property to those subclasses rather than the general superclass." — Hard Negative type: `organism` is a superclass to `animal`, `bird`, `fish`, `reptile`, `amphibian`, etc., all of which are correct answers. This suggests `organism` itself is too general to be the intended answer. — Correct answer contrast: `bird` is a more specific class and is not a superclass for the other correct answers.

**Rationale:** This pattern addresses why a seemingly correct candidate like `organism` is a hard negative. The relation `exhibits behavior` is more informatively applied to specific kinds of organisms rather than the most general category. This heuristic helps prune overly general answers in favor of more specific ones.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal      | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ----------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative]  | [High]     | [Semantic]        | To disqualify specific instances when a general category is expected.      |
| 2    | 3.1        | [Positive]  | [High]     | [Deterministic]   | The primary structural signal for identifying organisms that exhibit behavior. |
| 3    | 3.2        | [Positive]  | [High]     | [Deterministic]   | The primary structural signal for identifying groups that perform behavior.   |
| 4    | 4.2        | [Negative]  | [Low]      | [Semantic]        | To down-weight overly general superclass candidates like `organism`.       |
| 5    | 2.1        | [Positive]  | [Medium]   | [Semantic]        | As a general semantic check for agency when structural signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it is a high-precision negative filter that explains a key hard negative (`age group`) that other positive patterns would incorrectly accept. Disqualifying clear mismatches is a top priority.
- **Pattern 3.1** and **3.2** are ranked next as they are the strongest, most direct pieces of positive structural evidence. They have high confidence and cover the two main types of correct answers (organisms and groups).
- **Pattern 4.2** is ranked fourth. It is another negative filter, but it's more of a heuristic (`[Low]` confidence) than 4.1. It is useful for pruning overly general candidates like `organism` that might otherwise seem plausible.
- **Pattern 2.1** is ranked last. While useful, this broad semantic pattern is less precise than the structural patterns. It serves as a good fallback or initial filter when more specific structural evidence is unavailable.