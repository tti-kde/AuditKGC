# Relation Analysis: `carries_out_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent (e.g., an organization, a gene) that performs or executes the Head entity, which is an action (e.g., an activity, a function).

---

## 2. Textual Patterns

### Pattern 2.1: Organization-Activity Pair

**Signal:** [Positive] — This pattern identifies the common case where a human organization or group is the agent performing a large-scale activity.

**Confidence:** [Medium] — This is a strong indicator for one major class of this relation, but it does not cover the biological domain and isn't sufficient to distinguish between similar organizations.

**Verification Type:** [Semantic] — Identifying an entity as an "organization" or "activity" requires interpreting its name and definition, not just keyword matching.

**Verification Query:** "Does the Tail's name or definition suggest it is a human organization, society, or group, AND does the Head's name or definition suggest it is a human-performed activity, procedure, or technique?"

**Where to Look:** The names and definitions of the Head and Tail entities.

**Accept if:** The Tail's name/definition indicates it is an organization (e.g., contains "organization", "society") AND the Head's name/definition indicates it is an activity (e.g., contains "activity", "procedure", "research").

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional society` for Head `educational activity`): The Tail's name is "professional society" and its definition describes it as a "professional association". The Head's name is "educational activity". — Hard Negative contrast: For the same Head, the hard negative `neuroreactive substance or biogenic amine` is a chemical, not an organization capable of performing an educational activity.

**Rationale:** This pattern captures the semantic type signature for the most common manifestation of this relation: an organization performing a defined activity. It effectively filters out candidates from incorrect domains, such as biological entities or inanimate objects, when the Head is a human activity.

### Pattern 2.2: Biological Actor-Function Pair

**Signal:** [Positive] — This pattern identifies the second major class of this relation, where a biological component is the agent performing a biological function.

**Confidence:** [Medium] — This is a strong indicator for the biological domain but does not cover the organizational/activity domain.

**Verification Type:** [Semantic] — Identifying entities as "biological actors" or "functions" requires domain-specific interpretation of their names and definitions.

**Verification Query:** "Does the Tail's name or definition identify it as a functional biological unit (e.g., gene, protein), AND does the Head's name or definition describe a biological process or function at a molecular or cellular level?"

**Where to Look:** The names and definitions of the Head and Tail entities.

**Accept if:** The Tail's name/definition indicates it is a biological actor (e.g., "gene", "genome", "enzyme") AND the Head's name/definition indicates it is a biological function (e.g., "molecular function").

**Concrete Example:**
- For `[Positive]`: Correct answer (`gene or genome` for Head `molecular function`): The Tail's name is "gene or genome". The Head's name is "molecular function". — Hard Negative contrast: For the same Head, the hard negative `organization` is a human group, not a biological component capable of carrying out a molecular function.

**Rationale:** This pattern captures the specific semantic signature for the biological context of the `carries_out` relation. It correctly pairs biological actors with biological functions and excludes mismatched candidates like human organizations.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is an Actor Type

**Signal:** [Positive] — This pattern verifies that the Tail candidate is of the correct "actor" type by checking if it is known to perform any action at all.

**Confidence:** [High] — An entity that has no outgoing `carries_out` edges in the graph is fundamentally not an actor and cannot be the Tail for this relation. This is a powerful and reliable filter.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type connected to the Tail.

**Verification Query:** "Does the Tail have at least one outgoing `carries_out` edge to any entity in the graph?"

**Where to Check:** The outgoing neighbors of the Tail candidate.

**Accept if:** The Tail's neighbor list contains at least one `carries_out -> ...` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organization`): `- carries_out -> \`diagnostic procedure\`` — Hard Negative contrast: The dictionary for `phenomenon or process` shows no outgoing `carries_out` edges, indicating it is not an actor.

**Rationale:** This pattern acts as a structural type check. The `carries_out_inv` relation requires the Tail to be an agent that performs an action. If the graph has no evidence that a candidate ever performs any action, it is highly unlikely to be a correct Tail.

### Pattern 3.2: Tail is Location of Head

**Signal:** [Positive] — This pattern identifies a very common co-occurrence where the activity (Head) is said to be located at the organization (Tail) that performs it.

**Confidence:** [Medium] — This structural hint is frequently present for correct answers in both the organizational and biological domains, but it can also appear for plausible but incorrect hard negatives, making it a strong but not definitive signal.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Tail and Head.

**Verification Query:** "Does an edge `(Tail, location_of, Head)` exist in the graph?"

**Where to Check:** The outgoing neighbors of the Tail candidate.

**Accept if:** The Tail has an outgoing `location_of` edge pointing to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care related organization` for Head `diagnostic procedure`): The dictionary for `health care related organization` shows the edge `- location_of -> \`diagnostic procedure\``. — Hard Negative contrast: For the same query, the hard negative `injury or poisoning` does not have a `location_of -> \`diagnostic procedure\`` edge.

**Rationale:** The `location_of` relationship between an organization and an activity is a strong structural proxy for the `carries_out` relationship. If an activity happens at a location (which is an organization), it's very likely that the organization is responsible for carrying it out. This pattern holds for biological cases as well (e.g., a function is located in the gene that carries it out).

### Pattern 3.3: Mismatched Activity Domain

**Signal:** [Negative] — This pattern provides negative evidence when an actor known only for human activities is proposed as the agent for a biological function.

**Confidence:** [Medium] — This is a reliable exclusion rule when the domains are clearly distinct (human vs. biological), but it depends on the completeness of the Tail's known `carries_out` edges.

**Verification Type:** [Semantic] — It requires classifying the domains of the Head and the Tail's activities as either "biological" or "human-centric".

**Verification Query:** "Is the Head a biological function, and does the Tail only have `carries_out` edges that point to non-biological, human-centric activities?"

**Where to Check:** The Head's name/type and the full list of the Tail's outgoing `carries_out` edges.

**Accept if:** The Head's name suggests a biological function (e.g., "molecular function") AND all entities `X` for which `(Tail, carries_out, X)` exists are human activities (e.g., "diagnostic procedure", "educational activity").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organization` for Head `molecular function`): The Tail `organization` has an edge `- carries_out -> \`educational activity\``, which is a human activity, while the Head is `molecular function`. — Correct answer contrast: The correct Tail `gene or genome` has the edge `- carries_out -> \`genetic function\``, which is a biological function, so the condition of having *only* human-centric activities is not met.

**Rationale:** This pattern enforces semantic consistency across domains. An agent's known actions define its operational domain. An organization that only carries out administrative or educational activities is not a plausible agent for a molecular-level biological function.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Action Type Compatibility

**Signal:** [Positive] — This pattern enforces the fundamental semantic constraint that the Tail must be an agent capable of performing the action described by the Head.

**Confidence:** [High] — This principle is core to the relation's meaning, but its application requires abstract reasoning, making it a better fit for resolving ambiguity than for initial discovery.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Tail an entity type (e.g., organization, person, biological component) capable of performing the action described by the Head entity?"

**Where to Apply:** The entity names and definitions, interpreted through the lens of domain knowledge about agents and actions.

**Accept if:** The Tail can be classified as an agent and the Head as a corresponding action, respecting the distinction between human/organizational actions and biological/molecular functions.

**Concrete Example:**
- For `[Positive]`: Principle: "Agents perform actions, and the type of agent must match the type of action." — Correct answer type: For a Head like `research activity`, a Tail like `professional society` is a valid agent. For a Head like `molecular function`, a Tail like `gene or genome` is a valid agent. — Hard Negative contrast: For a Head like `molecular function`, a Tail like `professional society` is not a valid agent, as human groups do not perform molecular functions directly.

**Rationale:** This pattern captures the essential semantics of `carries_out`. It serves as a crucial fallback when specific textual or structural signals are sparse or conflicting. It allows the system to reason from first principles about what kinds of entities can perform what kinds of actions, preventing fundamental type errors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; if a candidate is not a known actor, it's very unlikely. |
| 2    | 3.3        | [Negative] | [Medium]   | [Semantic]        | Apply to filter out candidates with clear domain mismatches (e.g., human vs. bio). |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply as a strong positive signal when present.                            |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use to identify the common organization/activity pairing.                  |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use to identify the common biological actor/function pairing.              |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a fallback or for confirmation when other signals are weak/absent.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-precision structural filter based on a necessary condition for the Tail (it must be an actor).
- **Pattern 3.3** is ranked second as it's a strong negative filter that prevents logical errors by enforcing domain consistency, effectively pruning the search space.
- **Pattern 3.2** is ranked third. It is a strong, direct structural hint connecting the specific Head and Tail, but it's not perfectly sufficient, making it slightly less decisive than the primary filters.
- **Patterns 2.1 and 2.2** are ranked next. They capture the two primary semantic types of the relation from textual cues. They are effective but less precise than direct structural evidence.
- **Pattern 4.1** is ranked last as it represents the most general reasoning principle. It is essential for handling novel entities or resolving ambiguity but is less direct than observable KG features.