# Relation Analysis: `occurs_in`

## 1. Basic Properties

**Core Meaning:** The Head, a process, condition, or function, is observed or takes place within the broader context of the Tail, which is typically a population group, a temporal concept, or a larger-scale process.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Population Group

**Signal:** [Positive] — The relation `occurs_in` frequently specifies the population group in which a condition or process is observed.

**Confidence:** [High] — The presence of the word "group" in the Tail entity name is a very reliable indicator for this relation, as seen across multiple samples.

**Verification Type:** [Deterministic] — This pattern checks for a literal substring match in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): "patient or disabled **group**" — Hard Negative contrast: The name of the hard negative `anatomical abnormality` does not contain the word "group".

**Rationale:** Many correct answers for this relation are types of populations (e.g., `age group`, `population group`, `family group`). The word "group" is a strong and direct textual signal for this entity type.

### Pattern 2.2: Tail is a Temporal Context

**Signal:** [Positive] — Processes and functions, which are common Head entities, inherently occur over time, making a temporal concept a valid context.

**Confidence:** [High] — When the Head is a function or process, `temporal concept` is a highly plausible context, and this pattern correctly identifies it in the samples.

**Verification Type:** [Deterministic] — This pattern checks for a literal keyword in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "temporal"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "temporal".

**Concrete Example:**
- For `[Positive]`: Correct answer (`temporal concept`): "**temporal** concept" — Hard Negative contrast: The name of the hard negative `cell function` does not contain the word "temporal".

**Rationale:** This pattern captures the specific case where a process (the Head) is situated in time (the Tail). While its coverage is limited to temporal tails, it is highly precise when applicable.

### Pattern 2.3: Mirrored Function Type

**Signal:** [Negative] — Two entities of the same "function" type are more likely to be related mechanistically (e.g., `process_of`, `affects`) rather than by contextual occurrence.

**Confidence:** [High] — This pattern perfectly filters all hard negatives in samples where the head is a "function", indicating that `occurs_in` is not used for sibling-like concepts.

**Verification Type:** [Deterministic] — This is a simple keyword check in both the Head and Tail entity names.

**Verification Query:** Does the Head's entity name contain the word "function" and does the Tail's entity name also contain the word "function"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head's name contains "function" AND the Tail's name contains "function".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell function`): For the query `(molecular function, occurs_in, ?)`, the Head name is "molecular **function**" and the hard negative's name is "cell **function**". — Correct answer contrast: The correct answer `temporal concept` does not contain the word "function".

**Rationale:** The `occurs_in` relation implies a difference in kind or scale between the Head and Tail. If both are described as "functions," they are likely peers in an ontology, making a contextual containment relationship (`occurs_in`) inappropriate.

### Pattern 2.4: Geographic Location as Tail

**Signal:** [Negative] — The `occurs_in` relation in this knowledge graph is used for populations or abstract contexts, not for physical geography.

**Confidence:** [High] — The samples show that a geographic entity is a hard negative, even when intuitively plausible. The KG appears to use other relations like `associated_with` for location.

**Verification Type:** [Deterministic] — This pattern checks for specific keywords related to geography in the entity name.

**Verification Query:** Does the Tail's entity name contain the word "geographic" or "area"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "geographic" or "area".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`geographic area`): The name "geographic **area**" triggers the pattern. — Correct answer contrast: The name of the correct answer `population group` does not contain "geographic" or "area".

**Rationale:** This pattern captures a key modeling choice in the KG: `occurs_in` describes occurrence in populations or temporal contexts, while other relations are used for spatial location. This makes "geographic area" a reliable negative indicator.

---

## 3. Structural Patterns

### Pattern 3.1: Competing Mechanistic Relation

**Signal:** [Negative] — The existence of a more specific mechanistic or compositional relation between the Head and Tail makes the general `occurs_in` relation redundant and incorrect.

**Confidence:** [High] — This pattern successfully identifies a large number of hard negatives across all samples. These candidates are often semantically close but are correctly linked by a more precise relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edge types between the Head and Tail.

**Verification Query:** Does a relation of type `result_of`, `process_of`, `complicates`, `location_of`, `manifestation_of` (or their inverses) exist between the Head and the Tail?

**Where to Check:** The existing relations between the Head and the candidate Tail entity.

**Accept if:** An edge with one of the specified relation types exists in either direction between the Head and Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): For the query `(anatomical abnormality, occurs_in, ?)`, the sample data shows existing relations `[result_of, location_of, result_of_inv, co-occurs_with_inv, complicates_inv]` between the head and this candidate. — Correct answer contrast: For the correct answer `group`, the sample data shows no such existing mechanistic relations with the head `anatomical abnormality`.

**Rationale:** `occurs_in` is a contextual relation. If a direct, specific causal, compositional, or locational link is already defined in the graph, it takes precedence, and `occurs_in` is not appropriate. This is a powerful filter for closely related but incorrect entities.

### Pattern 3.2: Tail is a Common Context Hub

**Signal:** [Positive] — Entities that serve as valid contexts for `occurs_in` are often general categories that act as a context for many different phenomena.

**Confidence:** [High] — Correct Tail entities consistently show a high number of incoming `occurs_in_inv` edges, while hard negatives rarely do. This is a strong structural signature of a valid "context" entity.

**Verification Type:** [Semantic] — The number of edges is a quantitative proxy for the semantic role of being a "common context," which requires some interpretation.

**Verification Query:** Does the Tail entity have multiple incoming `occurs_in_inv` edges from a variety of other entities in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains three or more `occurs_in_inv` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`age group`): The entity dictionary for `age group` shows 7 `occurs_in_inv` edges, including `- occurs_in_inv -> \`anatomical abnormality\`` and `- occurs_in_inv -> \`congenital abnormality\``. — Hard Negative contrast: The entity dictionary for `geographic area` (a hard negative in Sample 4) shows zero `occurs_in_inv` edges.

**Rationale:** This pattern leverages the graph structure to identify entities that are established "hubs" for the `occurs_in` relation. An entity that many other things "occur in" is a very strong candidate to be a valid Tail.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Population vs. Location Context

**Signal:** [Positive] — From a biomedical and epidemiological perspective, conditions occur within populations, which are distinct from the geographic areas those populations inhabit.

**Confidence:** [Medium] — This requires interpreting entity names to distinguish a group of individuals from a place, but it correctly reflects a core distinction made in the domain and the KG.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail entity represent a population of organisms or a group of individuals, rather than a physical place?

**Where to Apply:** The names and descriptions of Tail candidates.

**Accept if:** The Tail can be understood from its name or definition as a collection of individuals (e.g., a species, an age demographic, a family).

**Concrete Example:**
- For `[Positive]`: Principle: "The `occurs_in` relation for a disease specifies the affected population, not the location." — Correct answer type: "An entity like `population group` represents the set of individuals in which the prevalence of a condition is measured." — Hard Negative contrast: "An entity like `geographic area` represents a physical location. While populations live in locations, the direct context for a disease's occurrence is the population itself."

**Rationale:** This pattern captures the domain-specific meaning of "occurrence" in epidemiology and biology. It provides a principled way to prefer population-based entities over location-based ones, even when textual keywords are ambiguous.

### Pattern 4.2: Contextual vs. Mechanistic Relationship

**Signal:** [Positive] — The `occurs_in` relation describes a contextual background (like time or a population), distinguishing it from direct mechanistic relationships like causality or composition.

**Confidence:** [Medium] — This requires domain understanding to differentiate between a "context" and a "mechanism," but it correctly identifies the fundamental role of the `occurs_in` relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain perspective, is the relationship between the Head and Tail one of contextual background rather than a direct mechanistic or part-whole relationship?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Tail provides a setting or population for the Head, rather than being a component, cause, or effect of the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Biological processes are related to each other mechanistically, but they happen within a broader, non-mechanistic context like time." — Correct answer type: "`molecular function` occurs in `temporal concept` because any process unfolds over time; time is a universal, non-mechanistic context." — Hard Negative contrast: "`molecular function` does not 'occur in' `cell function`; rather, it is a part of it or contributes to it mechanistically. The KG uses relations like `process_of` for such links."

**Rationale:** This pattern formalizes the core meaning of `occurs_in` as a non-mechanistic, contextual relation. It is crucial for distinguishing correct contextual answers from hard negatives that are semantically close but have a different, more direct relationship with the Head.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter candidates with competing mechanistic relations. |
| 2    | 2.3        | [Negative] | [High]     | [Deterministic]   | Apply to filter out sibling-like "function" candidates.                    |
| 3    | 2.4        | [Negative] | [High]     | [Deterministic]   | Apply to filter out geographic location candidates.                        |
| 4    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply to remaining candidates to find established "context hubs".          |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | A primary textual signal for identifying population-based answers.          |
| 6    | 2.2        | [Positive] | [High]     | [Deterministic]   | A primary textual signal for identifying temporal answers.                 |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use domain knowledge to confirm the Tail is a population, not a location.  |
| 8    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Use domain knowledge to confirm the relationship is contextual, not mechanistic. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (Negative Filters):** The highest priority is given to high-confidence negative patterns (3.1, 2.3, 2.4) that eliminate clearly incorrect candidates based on competing relations or violations of the relation's core meaning. This drastically reduces the search space.
- **Rank 4 (Structural Positive):** Pattern 3.2 is the strongest positive signal. A candidate's established role as a "context hub" in the graph is powerful evidence. It is ranked below the negative filters to avoid considering candidates that are already disqualified.
- **Rank 5-6 (Textual Positive):** Patterns 2.1 and 2.2 are high-confidence, deterministic textual checks for the most common types of correct answers (groups and time). They are highly reliable and easy to apply.
- **Rank 7-8 (General Knowledge):** The General Knowledge patterns (4.1, 4.2) are ranked last. They articulate the underlying principles behind the higher-ranked patterns and serve as a fallback to reason about candidates when the more explicit textual or structural signals are absent or ambiguous.