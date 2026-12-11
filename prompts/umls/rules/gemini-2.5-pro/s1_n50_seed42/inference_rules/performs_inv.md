# Relation Analysis: `performs_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an activity or event, and the Tail is an entity (typically a group or organization) that performs this activity. This means the triple `(Tail, performs, Head)` holds true in the base graph.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group of Organisms

**Signal:** [Positive] — The performer of an activity is typically an agent, and in this context, often a group of people or organisms.

**Confidence:** [Medium] — This pattern effectively filters out non-agentive candidates like attributes or objects, but it is not specific enough to distinguish between different types of valid agentive groups.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to understand if it represents a collection of individuals.

**Verification Query:** Does the Tail's name or definition indicate it is a group of people or organisms?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains words like "group", "population", "family", or its definition describes a collection of individuals or organisms.

**Concrete Example:**
- For `[Positive]`: Correct answer (`age group`): name contains "group". The definition also refers to "...an Australian New Age group...". — Hard Negative contrast: The definition for `group attribute` describes a "monitoring system included in computer hard disk drives," which is a technology, not a group of organisms.

**Rationale:** The `performs` relation requires an agent as its subject. This pattern identifies candidates that meet this fundamental typing requirement, separating them from inanimate objects, abstract concepts, or activities.

### Pattern 2.2: Tail is an Activity or Event

**Signal:** [Negative] — An activity cannot perform another activity; this indicates a fundamental type mismatch for the performer role.

**Confidence:** [High] — This is a strong and reliable disqualifier based on ontological categories. An agent must be an entity, not an action.

**Verification Type:** [Semantic] — Requires identifying the conceptual type of the Tail from its name or definition.

**Verification Query:** Does the Tail's name or definition indicate it is an activity, event, or process?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains "activity", "event", "process", or its definition describes it as an action or occurrence.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`machine activity`): The name "machine activity" explicitly identifies it as an activity. — Correct answer contrast: The name `family group` identifies a collection of people, not an activity.

**Rationale:** The subject of a `performs` relation must be an actor/agent. An activity is an action, not an actor, so it cannot be the subject. This pattern enforces this logical constraint.

### Pattern 2.3: Tail is an Abstract Concept or Attribute

**Signal:** [Negative] — An abstract concept, attribute, or property cannot be a concrete agent that performs an activity.

**Confidence:** [High] — This is a strong type constraint. Performers are typically concrete entities (individuals, groups, organizations), not abstract properties.

**Verification Type:** [Semantic] — Requires interpreting the Tail's name and definition to determine if it's an abstract idea rather than a concrete entity.

**Verification Query:** Does the Tail's name or definition identify it as an attribute, property, or a high-level abstract concept rather than a concrete agent?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains terms like "attribute", "concept", "property", or its definition describes an abstract quality or idea.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group attribute`): The name contains "attribute", and the definition describes a "monitoring system," which is a technological concept, not an agent. — Correct answer contrast: `population group` is defined as "all the organisms of the same group or species," which is a concrete collection of entities.

**Rationale:** This pattern enforces the constraint that the performer of an action must be an agentive entity capable of acting, which excludes abstract concepts, properties, and attributes.

---

## 3. Structural Patterns

### Pattern 3.1: Alternative "Practices" Path

**Signal:** [Negative] — The existence of a more specific path involving `practices` and `method_of` suggests a different, non-`performs` relationship between the Tail and Head.

**Confidence:** [High] — This pattern identifies a specific, alternative explanatory path that makes the general `performs` relation redundant or incorrect. It is highly effective at excluding the most challenging hard negatives.

**Verification Type:** [Deterministic] — This pattern is based on a direct check for a specific 2-hop path in the graph.

**Verification Query:** Does the Tail have a `practices` edge to an entity `X`, where `X` also has an incoming `method_of` edge from the Head?

**Where to Check:** The outgoing edges of the Tail and the outgoing edges of the Head.

**Accept if:** There exists an entity `X` such that `(Tail, practices, X)` and `(Head, method_of, X)` are both present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group`): The path exists via `biomedical occupation or discipline`.
  - `professional or occupational group`: `- practices -> \`biomedical occupation or discipline\``
  - `health care activity`: `- method_of -> \`biomedical occupation or discipline\``
— Correct answer contrast: `age group` has no `practices` edge in its dictionary entry, so this path cannot be formed.

**Rationale:** In knowledge graphs, specific relations often take precedence over general ones. This pattern detects a case where the Tail (`professional or occupational group`) *practices* a discipline for which the Head (`health care activity`) is a *method*. This is a more precise relationship than simply saying the group "performs" the activity, and its presence is strong evidence against the more general `performs` link.

### Pattern 3.2: Candidate is a Known Performer

**Signal:** [Positive] — If a candidate is known to perform other activities, it structurally confirms its role as a potential agent, making it a more plausible candidate.

**Confidence:** [Medium] — This is a good indicator of agentive capability, effectively filtering out non-agents. However, it does not distinguish between correct agents and incorrect agents (like `professional or occupational group`) for a specific activity.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an edge type in the candidate's neighborhood.

**Verification Query:** Does the Tail have at least one outgoing `performs` edge to any entity?

**Where to Check:** The Tail's neighbor list in the entity dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the type `performs`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`age group`): `- performs -> \`activity\`` — Hard Negative contrast: `group attribute` has no outgoing `performs` edges in its dictionary entry, indicating it is not modeled as an agent that performs actions.

**Rationale:** This pattern uses past behavior (as recorded in the graph) to predict future behavior. An entity that is already the subject of a `performs` relation is structurally typed as an "actor" or "performer," making it a valid candidate type for the query.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Recipient vs. Provider Distinction

**Signal:** [Positive] — This pattern leverages domain knowledge to identify the Tail as a recipient or subject of the Head activity, which aligns with this KG's specific use of the `performs` relation.

**Confidence:** [Medium] — This reasoning is crucial for understanding the model's semantics but is less direct than observable structural patterns. It is most useful when structural signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of health care, is the Tail entity a typical recipient or subject of the Head activity, rather than a provider of it?

**Where to Apply:** Consider the typical roles of the entities involved in the domain of health care. The `performs` relation in this KG is used for the entity that is the subject of the activity, not necessarily the one actively carrying it out.

**Accept if:** The Tail represents a group that receives or is the subject of the Head activity (e.g., patients, populations), rather than a group that administers or provides it (e.g., doctors, nurses).

**Concrete Example:**
- For `[Positive]`: Principle: "In the context of health care, the `performs` relation connects an activity to the population group it affects or is applied to." — Correct answer type: A `patient or disabled group` is a classic recipient/subject of a `health care activity`. — Hard Negative contrast: A `professional or occupational group` (like doctors) is a *provider* of a `health care activity`. The KG appears to model this provider role with other relations (like `practices`), making `performs` the appropriate link for the recipient.

**Rationale:** This pattern addresses a key semantic ambiguity. While in standard English, professionals "perform" healthcare, this KG uses `performs` to link an activity to its subject/recipient. This domain-specific knowledge helps distinguish between groups that are subjects of care (correct answers) and providers of care (a key hard negative).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always check first; a highly precise disqualifier for provider-type groups. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply to disqualify candidates that are activities themselves.      |
| 3    | 2.3        | [Negative] | [High]     | [Semantic]        | Always apply to disqualify candidates that are abstract concepts/attributes. |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a primary positive signal to confirm the candidate is an agent.     |
| 5    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use to confirm agentive type when structural signals are sparse.           |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to resolve ambiguity between different types of agents.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This negative structural pattern is ranked first because it is deterministic and precisely targets the most difficult hard negative (`professional or occupational group`) with a clear, alternative explanatory path.
- **Ranks 2-3 (Patterns 2.2, 2.3):** These negative semantic patterns are ranked next. They are highly precise because they enforce fundamental type constraints (an activity or attribute cannot be a performer), reliably filtering out invalid candidates.
- **Rank 4 (Pattern 3.2):** This positive structural pattern is the most reliable way to confirm a candidate has the capability to be a performer. It is ranked above its textual counterpart (2.1) because it is based on deterministic graph structure rather than semantic interpretation.
- **Rank 5 (Pattern 2.1):** This positive textual pattern serves a similar purpose to 3.2 but relies on semantic interpretation of names/definitions, making it slightly less precise. It's a strong filter but secondary to the structural evidence.
- **Rank 6 (Pattern 4.1):** The general knowledge pattern is ranked last. It explains the core semantic distinction (recipient vs. provider) that underpins the other patterns but relies on external domain knowledge and interpretation, making it best suited as a fallback or for explaining model behavior when more direct signals are conflicting or absent.