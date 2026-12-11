# Relation Analysis: `affects`

## 1. Basic Properties

**Core Meaning:** The Head entity, which is typically a substance, activity, or biological process, causes a change or has an influence on the Tail entity, which is typically an organism, attribute, or another biological process/function.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Function, Process, or Dysfunction

**Signal:** [Positive] — This is a strong positive signal as the most common targets of the `affects` relation are biological or behavioral functions, processes, and their dysfunctions.

**Confidence:** [High] — This pattern has high coverage across the sample cases, identifying a large majority of correct answers.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity name, which is a binary condition.

**Verification Query:** Does the Tail's name contain any of the following keywords: "function", "process", "dysfunction", "syndrome", or "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): The name "molecular **function**" contains a target keyword. — Hard Negative contrast: The name "organism" (from Sample 3) does not contain any of the keywords.

**Rationale:** The `affects` relation in this knowledge graph frequently describes interactions where an agent influences a dynamic system. Entities named with "function", "process", "dysfunction", etc., explicitly represent these dynamic systems, making them highly plausible targets.

### Pattern 2.2: Tail is an Organism

**Signal:** [Positive] — This is a positive signal for a distinct class of valid `affects` relationships where a process or substance impacts a whole organism.

**Confidence:** [Medium] — This pattern is reliable for the cases it covers, but it applies to a smaller, specific subset of queries (e.g., where the Head is a function or disease).

**Verification Type:** [Semantic] — Identifying an "organism" requires recognizing a class of entities, not just matching a single keyword, as names can be specific (e.g., `bacterium`, `alga`).

**Verification Query:** Does the Tail's name or definition identify it as a type of organism (e.g., animal, plant, bacterium, virus)?

**Where to Look:** The Tail entity name and its `isa` relations if available, or its definition.

**Accept if:** The Tail is identifiable as a biological organism or a taxonomic group of organisms.

**Concrete Example:**
- For `[Positive]`: Correct answer (`bacterium`): The name "bacterium" identifies a type of organism. — Hard Negative contrast: The name "cell function" (a hard negative in Sample 5 for a different correct answer) clearly identifies a process, not an organism.

**Rationale:** Biological functions, substances, and diseases can have systemic effects on entire organisms, not just on specific sub-processes. This pattern captures this macro-level interaction.

### Pattern 2.3: Tail is an Attribute

**Signal:** [Positive] — This signal identifies a less common but valid category of `affects` relationships where a process influences a measurable property.

**Confidence:** [Low] — This pattern has low coverage as it applies to only a few examples, but it is precise for those cases.

**Verification Type:** [Deterministic] — The pattern relies on a straightforward keyword match for "attribute".

**Verification Query:** Does the Tail's name contain the keyword "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the word "attribute".

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism attribute`): The name "organism **attribute**" contains the keyword. — Hard Negative contrast: The name "human" (from Sample 5) does not contain the keyword.

**Rationale:** An agent can affect a system by changing its properties or attributes. This pattern captures this type of influence, which is distinct from affecting a process or an entire organism.

### Pattern 2.4: Tail is a Social Group or Information Entity

**Signal:** [Negative] — This is a strong negative signal because the `affects` relation in this KG is scoped to biological, chemical, and behavioral domains.

**Confidence:** [High] — This pattern reliably identifies and excludes out-of-scope candidates that are common hard negatives.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity name.

**Verification Query:** Does the Tail's name contain keywords indicative of social or informational concepts, such as "group", "result", "law", or "organization"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`patient or disabled group`): The name "patient or disabled **group**" contains a disqualifying keyword. — Correct answer contrast: The name "molecular function" (from Sample 2) does not contain any of these keywords.

**Rationale:** While a "health care activity" might affect a "patient group" in a colloquial sense, the `affects` relation in this biomedical KG is used for more direct, mechanistic interactions. This pattern prunes candidates that are semantically incompatible with this specific usage.

---

## 3. Structural Patterns

### Pattern 3.1: Specific Causal Relation (`causes`)

**Signal:** [Positive] — This is an extremely strong positive signal, as `causes` is a more specific and direct form of `affects`.

**Confidence:** [High] — If a `causes` relationship exists, the more general `affects` relationship is almost certainly implied.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge in the graph.

**Verification Query:** Does a `(Head, causes, Tail)` edge exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head's neighbor list contains the entry `causes -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): The `biologically active substance` entry has `- causes -> \`cell or molecular dysfunction\``. — Hard Negative contrast: The `biologically active substance` entry does not have a `causes` edge to the hard negative `mental or behavioral dysfunction` (it has a `complicates` edge instead).

**Rationale:** The presence of a `causes` edge is direct, explicit evidence from the graph that the Head instigates the Tail, which is a textbook case of the `affects` relation.

### Pattern 3.2: Specific Causal Relation (`disrupts`)

**Signal:** [Positive] — This is a strong positive signal, as `disrupts` is a specific, negative-valence form of `affects`.

**Confidence:** [High] — Disruption is a form of influence or effect.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge in the graph.

**Verification Query:** Does a `(Head, disrupts, Tail)` edge exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head's neighbor list contains the entry `disrupts -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental process`): The `biologically active substance` entry has `- disrupts -> \`mental process\``. — Hard Negative contrast: The `biologically active substance` entry has no `disrupts` edge to the hard negative `bacterium`.

**Rationale:** The `disrupts` relation indicates that the Head interferes with the normal operation of the Tail. This interference is a clear form of "affecting".

### Pattern 3.3: Complication Relation (`complicates`)

**Signal:** [Positive] — This is a strong positive signal indicating an interaction, which falls under the general umbrella of `affects`.

**Confidence:** [High] — If a Head entity complicates a Tail process or disease, it is by definition affecting it.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge in the graph.

**Verification Query:** Does a `(Head, complicates, Tail)` edge exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head's neighbor list contains the entry `complicates -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): The `biologically active substance` entry has `- complicates -> \`cell function\``. — Hard Negative contrast: The `biologically active substance` entry has no `complicates` edge to the hard negative `bacterium`.

**Rationale:** The `complicates` relation describes how one condition or substance can adversely influence another, which is a specific type of the `affects` relation.

### Pattern 3.4: Taxonomic Relationship (`isa`)

**Signal:** [Positive] — This signal is effective for capturing `affects` relationships between conceptually related entities, such as a general behavior affecting a specific one.

**Confidence:** [Medium] — This pattern is precise when it applies (e.g., between behaviors or concepts), but it does not apply to all types of `affects` relationships (e.g., substance-function).

**Verification Type:** [Semantic] — This pattern requires checking for one of three structural configurations (`isa` parent, child, or sibling).

**Verification Query:** Are the Head and Tail entities directly or indirectly related via `isa` links (i.e., one is an ancestor of the other, or they share a common parent)?

**Where to Check:** The `isa` outgoing edges for both the Head and Tail entities.

**Accept if:** `(Head, isa, Tail)` OR `(Tail, isa, Head)` OR there exists an entity `Z` such that `(Head, isa, Z)` and `(Tail, isa, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior`): For query `(social behavior, affects, ?)`, `social behavior` has `- isa -> \`behavior\`` and `individual behavior` has `- isa -> \`behavior\``. They share a common `isa` parent. — Hard Negative contrast: `mental or behavioral dysfunction` has `- isa -> \`disease or syndrome\`` and does not share an `isa` parent with `social behavior`.

**Rationale:** Entities that are close in a conceptual or type hierarchy often interact. A general concept can affect a more specific one, or sibling concepts can influence each other.

### Pattern 3.5: Shared Process Context (`process_of`)

**Signal:** [Positive] — This signal helps identify plausible interactions between two functions or processes that operate within the same larger biological context.

**Confidence:** [Medium] — This indicates that two processes are part of the same system, making an interaction plausible, but it's not as direct as a `causes` link.

**Verification Type:** [Semantic] — This pattern requires finding a common neighbor through a specific relation type, which implies a shared context.

**Verification Query:** Do the Head and Tail share a common neighbor via the `process_of` relation?

**Where to Check:** The `process_of` outgoing edges for both the Head and Tail entities.

**Accept if:** There exists an entity `Z` such that `(Head, process_of, Z)` and `(Tail, process_of, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): For query `(organ or tissue function, affects, ?)`, `organ or tissue function` has `- process_of -> \`disease or syndrome\`` and `molecular function` has `- process_of -> \`disease or syndrome\``. — Hard Negative contrast: The hard negative `human` has no outgoing `process_of` edges, so it cannot share a process context in this way.

**Rationale:** In biology, functions and processes are often nested. If two processes are both subprocesses (`process_of`) of the same larger system, they are co-located in a functional sense and are therefore more likely to be able to affect one another.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Target Type Compatibility

**Signal:** [Positive] — This provides a high-level semantic check to ensure the Head and Tail are of compatible types for an `affects` relationship.

**Confidence:** [Medium] — This is a powerful general heuristic but relies on an interpretation of entity types and can be less precise than direct graph evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head entity a type of agent (e.g., substance, activity, process) that can plausibly influence the Tail entity, which is a type of target (e.g., organism, function, attribute, disease)?

**Where to Apply:** Entity names and definitions, interpreted through the lens of biomedical ontology.

**Accept if:** The Head falls into a known class of agents and the Tail falls into a known class of targets, and a plausible interaction mechanism exists between these classes.

**Concrete Example:**
- For `[Positive]`: Principle: "A chemical substance can alter a biological function." — Correct answer type: For a query like `(chemical, affects, ?)`, a candidate like `biologic function` is a valid target type because chemicals are known agents that interact with and modify biological functions. — Hard Negative contrast: For the same query, a candidate like `group` is not a valid target type. In a biomedical context, a chemical does not directly "affect" a social group in the same way it affects a biological function.

**Rationale:** This pattern captures the fundamental semantic constraint of the `affects` relation in this domain. It helps filter out candidates that are categorically incompatible, even if they have spurious textual or structural similarities, serving as a good fallback when other signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check for this high-precision `causes` edge first.                  |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always check for this high-precision `disrupts` edge.                      |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | Always check for this high-precision `complicates` edge.                   |
| 4    | 2.4        | [Negative] | [High]     | [Deterministic]   | Apply early to prune out-of-scope candidates like social groups.           |
| 5    | 3.4        | [Positive] | [Medium]   | [Semantic]        | When Head/Tail are conceptual entities (e.g., behaviors, processes).       |
| 6    | 2.1        | [Positive] | [High]     | [Deterministic]   | Primary textual pattern for identifying the most common Tail types.        |
| 7    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Primary textual pattern for identifying organism Tails.                    |
| 8    | 3.5        | [Positive] | [Medium]   | [Semantic]        | When both Head and Tail are functions/processes, check for shared context. |
| 9    | 2.3        | [Positive] | [Low]      | [Deterministic]   | To identify the less common but valid "attribute" Tail type.               |
| 10   | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general semantic fallback if more specific signals are inconclusive.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Ranks 1-3 (3.1, 3.2, 3.3):** These structural patterns (`causes`, `disrupts`, `complicates`) are ranked highest because they represent existing, more specific versions of the `affects` relation. Their presence is extremely high-precision evidence.
- **Rank 4 (2.4):** A high-confidence negative pattern is ranked early to efficiently prune the search space and eliminate entire classes of incorrect candidates.
- **Rank 5 (3.4):** The `isa` relationship pattern is ranked next as it's a strong structural indicator for interactions between conceptually related entities.
- **Ranks 6-7 (2.1, 2.2):** These textual patterns are the workhorses, covering the two largest classes of correct tails (functions/processes and organisms). They are ranked high due to their broad coverage and reliability.
- **Rank 8 (3.5):** The `process_of` pattern is a more nuanced structural signal than `isa`, useful for function-to-function interactions, but ranked lower as it's less broadly applicable.
- **Rank 9 (2.3):** This textual pattern for "attribute" is ranked lower due to its low coverage, although it is precise when it applies.
- **Rank 10 (4.1):** The General Knowledge pattern is ranked last as it is the most abstract and serves as a final semantic check when more concrete textual and structural evidence is unavailable or conflicting.