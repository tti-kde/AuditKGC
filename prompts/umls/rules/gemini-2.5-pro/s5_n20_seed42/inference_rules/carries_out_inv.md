# Relation Analysis: `carries_out_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent or actor that performs, or carries out, the activity or process specified by the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity, Process, or Phenomenon

**Signal:** [Negative] — This is a strong negative signal because an activity or process cannot be an actor that carries out another action; it is the action itself.

**Confidence:** [High] — This is a fundamental type constraint. An entity described as an activity, process, or phenomenon is not an agent and thus cannot be the subject of the `carries_out` relation.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity's name.

**Verification Query:** Does the Tail's name contain any of the keywords: "activity", "process", "phenomenon", or "effect"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the following substrings: "activity", "process", "phenomenon", "effect".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`activity` from Sample 4): The name is "activity". — Correct answer contrast (`professional society` from Sample 4): The name "professional society" does not contain any of the disqualifying keywords.

**Rationale:** The `carries_out_inv` relation requires the Tail to be an actor. Entities whose names explicitly classify them as activities, processes, or phenomena are actions or occurrences, not actors. This pattern reliably filters out candidates that have the wrong semantic type.

### Pattern 2.2: Biological Tail for Human Activity Head

**Signal:** [Negative] — This indicates a domain mismatch. Biological components do not perform large-scale human activities like research or administration.

**Confidence:** [High] — This is a strong ontological constraint. The agent and action must belong to compatible domains.

**Verification Type:** [Deterministic] — The pattern relies on specific keywords in the Head and Tail names to identify their respective domains.

**Verification Query:** Does the Head's name suggest it is a human-centric activity, and does the Tail's name suggest it is a biological component?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head's name contains a keyword like "activity", "procedure", or "technique", AND the Tail's name contains a keyword like "gene", "genome", "receptor", or "cell".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`receptor` from Sample 1): The Head `molecular biology research technique` contains "technique", and the Tail name is "receptor". — Correct answer contrast (`professional society` from Sample 1): The Tail name "professional society" does not contain any of the biological keywords.

**Rationale:** This pattern identifies a clear semantic mismatch. Human-centric activities (e.g., research, diagnostics) are performed by people or organizations, not by molecular or cellular components.

### Pattern 2.3: Organizational Tail for Biological Function Head

**Signal:** [Negative] — This indicates a domain mismatch. Human organizations do not perform molecular-level biological functions.

**Confidence:** [High] — This is a strong ontological constraint, representing a fundamental mismatch between the actor's and action's domains.

**Verification Type:** [Deterministic] — The pattern uses keywords in the Head and Tail names to infer their domains.

**Verification Query:** Does the Head's name suggest it is a biological function, and does the Tail's name suggest it is a human organization?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head's name contains a keyword like "function" or "process" AND the Tail's name contains a keyword like "organization" or "society".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organization` from Sample 5): The Head `molecular function` contains "function", and the Tail name is "organization". — Correct answer contrast (`gene or genome` from Sample 5): The Tail name "gene or genome" does not contain any of the organizational keywords.

**Rationale:** This pattern is the inverse of 2.2 and is based on the same principle of domain compatibility. Biological functions are carried out by biological entities (genes, proteins, cells), not by social constructs like organizations.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Actor

**Signal:** [Positive] — This is a positive signal because it structurally confirms the Tail's role as an agent capable of performing actions.

**Confidence:** [Medium] — While this pattern effectively identifies entities that are actors, it does not guarantee they perform the *specific* activity in the Head. It serves as a good general filter but can have false positives.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing `carries_out` edge to any entity in the knowledge graph?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `carries_out -> [Some Entity]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organization` from Sample 2): `- carries_out -> \`diagnostic procedure\`` — Hard Negative contrast: The dictionary for `research activity` (Hard Negative from Sample 2) shows no outgoing `carries_out` edges, indicating it is not a known actor in the graph.

**Rationale:** The `carries_out_inv` relation implies `(Tail, carries_out, Head)`. An entity that is already known to `carry_out` other activities is a plausible candidate for being an actor in this context. This pattern helps distinguish actors (like organizations or genes) from non-actors (like phenomena or conditions).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor-Activity Domain Mismatch

**Signal:** [Negative] — This is a negative signal because an actor can only perform actions within its domain of capability (e.g., social, biological).

**Confidence:** [High] — This is a fundamental principle of agency and action. A mismatch in domains is a strong indicator that the relationship is incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is there a semantic domain mismatch between the Head (the activity) and the Tail (the actor)?

**Where to Apply:** The entity names and descriptions, interpreted through the lens of general domain knowledge (e.g., biology, sociology).

**Accept if:** The Head is identified as a human/social activity (e.g., "research", "education") and the Tail is a non-human entity (e.g., a biological component, a physical object), OR the Head is a biological process (e.g., "molecular function") and the Tail is a human organization.

**Concrete Example:**
- For `[Negative]`: Principle: "Actors and actions must belong to compatible semantic domains." — Hard Negative type: A human `organization` is proposed as the actor for a `molecular function`. Organizations are social constructs and do not perform actions at the molecular level. — Correct answer contrast: A `gene or genome` is a biological entity known to be responsible for carrying out biological functions, making it a compatible actor.

**Rationale:** This pattern provides a semantic safety net for cases where the simple keyword matching in patterns 2.2 and 2.3 might fail. It enforces a core ontological constraint that actors and their actions must be semantically compatible, which is a powerful filter for this relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to reject clear biological-tail/human-head mismatches.  |
| 2    | 2.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to reject clear human-tail/biological-head mismatches.  |
| 3    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to reject candidates that are activities, not actors.   |
| 4    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply if keyword-based filters don't fire, to catch semantic mismatches.   |
| 5    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply to remaining candidates to find positive evidence of being an actor. |

**Application order:** Apply patterns top-down. The top three patterns are high-precision, deterministic negative filters that should be used to immediately prune the candidate list. Pattern 4.1 serves as a semantic check for the same type of domain mismatch. Finally, Pattern 3.1 provides a positive signal for candidates that survive the negative filters, helping to score plausible actors over entities not known to perform any actions.

**Priority rationale:**

- **Rank 1-3 (2.2, 2.3, 2.1):** These are the highest-precision patterns. They are deterministic keyword-based checks for fundamental type errors (domain mismatch, action-as-actor). They should be applied first to eliminate clearly incorrect candidates with high confidence.
- **Rank 4 (4.1):** This pattern captures the same domain-mismatch logic as 2.2 and 2.3 but on a semantic level. It is ranked below the deterministic patterns as it requires more interpretation, but it is a high-confidence negative signal that serves as a robust fallback.
- **Rank 5 (3.1):** This is the only positive pattern. It is ranked last because it is less precise than the negative filters. It identifies plausible actors but cannot distinguish between them effectively. It is best used to score the candidates that have not been eliminated by the higher-ranked, more precise negative patterns.