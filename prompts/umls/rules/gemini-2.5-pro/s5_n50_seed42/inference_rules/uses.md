# Relation Analysis: `uses`

## 1. Basic Properties

**Core Meaning:** The Head entity (an agent, group, or procedure) employs or makes use of the Tail entity (a tool, substance, or concept) to achieve a purpose.

---

## 2. Textual Patterns

### Pattern 2.1: Disqualifying Tail Type (Action/Process)

**Signal:** [Negative] — An entity that is an action, process, or behavior is typically performed or exhibited by an agent, not used as an external tool.

**Confidence:** [High] — This is a fundamental semantic distinction. If the Tail is an action, a different relation like `performs` or `exhibits` is almost always more appropriate.

**Verification Type:** [Semantic] — This requires interpreting the Tail's definition to determine if it describes an action or process, rather than a tool or substance.

**Verification Query:** Does the Tail's name or definition describe it as a range of actions, a behavior, a mannerism, or a process?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's definition contains phrases like "range of actions", "mannerisms", "process of", or is itself a procedure.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): "Behavior... is the range of actions and mannerisms made by individuals, organisms, systems..." — Correct answer contrast: The correct answer `clinical drug` is a substance/object, not an action. Its definition, while about trials, points to a physical entity.

**Rationale:** The `uses` relation implies an agent-tool or process-instrument relationship. An action is something the agent *does*, not something it *uses*. This pattern correctly identifies hard negatives like `behavior` (for `family group`) and `therapeutic or preventive procedure` (for `family group`).

### Pattern 2.2: Disqualifying Tail Property (Harmful Substance)

**Signal:** [Negative] — Entities explicitly defined as being poisonous, hazardous, or broadly harmful are generally not "used" in a constructive sense, especially by medical procedures or general groups.

**Confidence:** [High] — While exceptions exist (e.g., chemotherapy), the general terms for harmful substances are strong negative indicators in the contexts provided.

**Verification Type:** [Semantic] — Requires interpreting the definition to understand the substance's primary characteristic as harmful.

**Verification Query:** Does the Tail's definition state that it causes death, injury, or harm to organisms?

**Where to Look:** The Tail entity's definition.

**Accept if:** The definition includes phrases like "cause death, injury or harm", "poisons", or "hazardous".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Correct answer contrast: The correct answer `antibiotic` is defined by its beneficial action against bacteria, not by generalized harm.

**Rationale:** A procedure or group is unlikely to `use` something whose defining characteristic is being poisonous or hazardous. This pattern reliably filters out candidates like `hazardous or poisonous substance` for heads like `diagnostic procedure` and `therapeutic or preventive procedure`.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying Competing Relation

**Signal:** [Negative] — The existence of a more specific, semantically distinct relation between the Head and Tail suggests that the general-purpose `uses` relation is inappropriate.

**Confidence:** [High] — If the graph already encodes a precise relationship like `performs`, `exhibits`, or `measures`, adding a `uses` edge would be redundant and semantically confusing.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edge types between the Head and the candidate Tail.

**Verification Query:** Does an edge with a relation type from the set {`performs`, `exhibits`, `measures`, `analyzes`, `affects_inv`} exist from the Head to the candidate Tail?

**Where to Check:** The existing relations between the Head and the candidate Tail in the provided sample data or entity dictionary.

**Accept if:** An edge with one of the specified disqualifying relations exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): In Sample 5, `(family group, uses, behavior)` is a hard negative. The entity dictionary for `family group` shows the existing edge: `- performs -> \`behavior\``. — Correct answer contrast: For the correct answer `clinical drug`, `family group` has a `produces` edge, which is not on the disqualifying list (and is in fact a positive signal per Pattern 3.2).

**Rationale:** This pattern captures the principle of choosing the most precise relation. A group `performs` a behavior, it doesn't `use` it. A research technique `measures` a substance, it doesn't `use` it in the same sense as it `uses` a device. This is a highly reliable filter.

### Pattern 3.2: Group Co-occurrence with `produces`

**Signal:** [Positive] — When the Head is a group entity, there is a strong tendency for it to `use` the same things it is also modeled to `produce`.

**Confidence:** [Medium] — This pattern is empirically strong across the samples for `family group` and `population group`, but it has at least one observed exception (`medical device` for `family group`). It's a strong indicator but not infallible.

**Verification Type:** [Deterministic] — This pattern checks for a specific `produces` edge from the Head to the candidate Tail.

**Verification Query:** Is the Head a type of `group` (e.g., `family group`, `population group`), and does an edge `(Head, produces, Tail)` exist?

**Where to Check:** The Head entity's neighbor list for an outgoing `produces` edge to the candidate Tail.

**Accept if:** The Head is a group and the specified `produces` edge exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug`): For the query `(population group, uses, ?)`, `clinical drug` is a correct answer. The entity dictionary for `population group` shows: `- produces -> \`clinical drug\``. — Hard Negative contrast: For the hard negative `medical device`, the `population group` entity does not have a `produces -> \`medical device\`` edge in its dictionary entry.

**Rationale:** In this knowledge graph's model, social groups are conceptualized as agents that both create and utilize various products and concepts. The `produces` relation serves as a strong proxy for this tight association, effectively identifying likely `uses` candidates for these specific head types.

### Pattern 3.3: Unused Item

**Signal:** [Negative] — If a candidate Tail has no incoming `uses_inv` edges from any entity in the graph, it is unlikely to be a correct answer for a `uses` relation.

**Confidence:** [Medium] — The absence of any `uses_inv` edge suggests the KG does not recognize the item as being "used" at all. This is a strong hint, but its reliability depends on the completeness of the graph data.

**Verification Type:** [Deterministic] — This involves checking the candidate Tail's neighbor list for the presence of any `uses_inv` edges.

**Verification Query:** Does the candidate Tail's neighbor list contain zero edges of the type `uses_inv`?

**Where to Check:** The candidate Tail's entity dictionary entry for `uses_inv` neighbors.

**Accept if:** The list of neighbors for the candidate Tail has no `uses_inv` entries.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): The entity dictionary entry for `hazardous or poisonous substance` shows no `uses_inv` edges. — Correct answer contrast: The correct answer `antibiotic` has the edge `- uses_inv -> \`therapeutic or preventive procedure\``, indicating it is known to be used by at least one entity.

**Rationale:** This pattern leverages the global graph structure. If an item is never recorded as being used by anything, it's a poor candidate for a new `uses` fact. This effectively filters out candidates like `hazardous or poisonous substance` and `neuroreactive substance or biogenic amine`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent/Process-Tool/Substance Type Match

**Signal:** [Positive] — The `uses` relation is most plausible when it connects an agent or process to a tool, substance, or concept that can be employed.

**Confidence:** [Medium] — This is a fundamental semantic check on the types of entities involved. It's a good general heuristic but can be less precise than specific structural or textual signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From general knowledge, can the Head entity be classified as an agent (e.g., a group) or a process (e.g., a procedure), and can the Tail entity be classified as a tool, instrument, substance, or employable concept?

**Where to Apply:** The general semantic categories of the Head and Tail entities.

**Accept if:** The Head fits the role of an actor/process and the Tail fits the role of an instrument/material/concept.

**Concrete Example:**
- For `[Positive]`: Principle: "Processes use tools." — Correct answer type: A `diagnostic procedure` (a process) using a `medical device` (a tool) is a semantically valid pairing. — Hard Negative contrast: A `family group` (an agent) "using" `behavior` (an action) is a semantic mismatch; agents perform actions, they don't use them as external tools.

**Rationale:** This pattern enforces the core meaning of "to use." It provides a valuable sanity check when textual and structural signals are ambiguous, ensuring that the inferred relationship is semantically coherent. It helps distinguish between actions that are performed (`behavior`) and tools that are used (`clinical drug`).

### Pattern 4.2: Specificity Mismatch

**Signal:** [Negative] — A candidate Tail that is a broad, general category is often less correct than a more specific sub-type that is more appropriate to the Head's context.

**Confidence:** [Low] — This is a nuanced pattern for tie-breaking and refinement rather than a primary filter. Its application requires comparing candidates and can be context-dependent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the candidate Tail a broad, high-level category (e.g., `medical device`), while a more specific, contextually appropriate sub-category (e.g., `research device`) is also a plausible or known answer for the given Head?

**Where to Apply:** The relative specificity of candidates, especially when a general category and its specific subtypes appear as potential answers.

**Accept if:** The candidate Tail is a general category, and a more specific alternative is a better fit for the Head's function (e.g., a `research technique` uses a `research device`, not just any `medical device`).

**Concrete Example:**
- For `[Negative]`: Principle: "Prefer specific terms over general ones when the context demands it." — Hard Negative type: `medical device` is a hard negative for `population group`. While a population does use medical devices, the correct answers are more specific types like `drug delivery device`. The general term is too imprecise. — Correct answer contrast: `drug delivery device` is a specific type of tool that a population group might use en masse (e.g., for vaccinations), making it a more precise and correct answer.

**Rationale:** This pattern addresses the granularity issue observed in the samples. The KG prefers to link entities at the most appropriate level of specificity. A `molecular biology research technique` `uses` a `research device` specifically, making the general `medical device` or `manufactured object` less correct. This pattern helps make these fine-grained distinctions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a disqualifying relation is a very strong signal.      |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply; if the tail is an action, it's almost certainly not 'used'.  |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply; definitionally harmful things are rarely 'used'.             |
| 4    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Good filter for items the KG has no record of being used.                  |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply when the Head is a `group`; strong but not infallible positive signal. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a general semantic check for plausibility.                          |
| 7    | 4.2        | [Negative] | [Low]      | [Semantic]        | Use as a tie-breaker to prefer specific candidates over general ones.      |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.1, 2.2) are powerful filters for pruning the candidate space. The structural patterns (3.3, 3.2) then provide strong evidence based on graph structure. Finally, the general knowledge patterns (4.1, 4.2) serve to check for semantic plausibility and resolve fine-grained distinctions among the remaining candidates.

**Priority rationale:**

- **Rank 1 (3.1):** A deterministic check for a competing, more specific relation is the most precise and reliable signal available. It takes precedence over all others.
- **Rank 2 & 3 (2.1, 2.2):** These high-confidence semantic filters address fundamental properties of the Tail. They are nearly as reliable as 3.1 for disqualifying candidates based on their core meaning.
- **Rank 4 (3.3):** This deterministic negative signal is strong but ranked below the top tier because its reliability is contingent on the graph's completeness regarding `uses_inv` edges.
- **Rank 5 (3.2):** This is the strongest positive pattern, but it is restricted to `group` heads and has known exceptions, placing it in the middle of the ranking.
- **Rank 6 (4.1):** This general semantic check is crucial for overall coherence but lacks the precision of the higher-ranked, more specific patterns. It serves as a good baseline.
- **Rank 7 (4.2):** This pattern is the most nuanced, acting as a final-stage filter to handle issues of granularity. It is ranked last because it is less of a binary filter and more of a relative preference rule.