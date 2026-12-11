# Relation Analysis: `disrupts_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent, event, or substance that disrupts, interferes with, or alters the normal operation of the Head entity, which is typically a biological process, function, or structure.

---

## 2. Textual Patterns

### Pattern 2.1: Active Substance or Factor
**Signal:** [Positive] — This pattern identifies candidates that are described as active agents, which is the expected role for a "disruptor".

**Confidence:** [Medium] — It correctly identifies the type of entity for most correct answers but also matches some hard negatives that are also substances.

**Verification Type:** [Semantic] — Requires interpreting terms like "active", "molecule", or "catalyst" in a biological context.

**Verification Query:** Does the Tail's name or definition describe it as a biologically or pharmacologically active substance, molecule, factor, or catalyst?

**Where to Look:** The Tail's entity name and definition text.

**Accept if:** The name or definition contains keywords indicating biological activity, such as "active substance", "signaling molecule", "catalyst", "hormone", "vitamin", "enzyme", "receptor", "drug", or "medication".

**Concrete Example:**
- For `[Positive]`: Correct answer (`biologically active substance`): "A pharmacon or pharmakon (from Greek: (φάρμακον), adapted from pharmacos) is a biologically active substance." — Hard Negative contrast: The definition for `environmental effect of humans` ("...changes to biophysical environments and ecosystems...") describes a high-level outcome, not an active substance.

**Rationale:** The `disrupts` relation implies an active agent (the Tail) acting upon a target (the Head). Entities described as active substances, molecules, or factors are therefore strong candidates. This pattern filters out abstract concepts or passive entities.

### Pattern 2.2: Abstract Process or Phenomenon
**Signal:** [Negative] — This pattern identifies candidates that are abstract concepts rather than concrete agents capable of causing disruption.

**Confidence:** [High] — Abstract phenomena are unlikely to be direct disruptors of specific biological processes in the way this relation implies.

**Verification Type:** [Semantic] — It requires recognizing terms that denote abstract concepts.

**Verification Query:** Does the Tail's name or definition identify it as a general phenomenon, process, or environmental effect?

**Where to Look:** The Tail's entity name and definition text.

**Accept if:** The name or definition contains keywords like "phenomenon", "process", "effect", or "impact" in a general or abstract sense.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`human caused phenomenon or process`): "The ideomotor phenomenon is a psychological phenomenon wherein a subject makes motions unconsciously." — Correct answer contrast: The definition for `hormone` ("A hormone... is any member of a class of signaling molecules...") describes a concrete class of molecules, not an abstract phenomenon.

**Rationale:** The `disrupts` relation typically connects a concrete agent to a process. High-level, abstract concepts like "phenomenon" or "effect" are not specific agents and are thus poor candidates for being a direct disruptor.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a "Disruptor"
**Signal:** [Positive] — This pattern confirms that the candidate is known to be a "disruptor" elsewhere in the graph, making it a plausible agent for this specific disruption.

**Confidence:** [High] — An entity that never disrupts anything is a very unlikely candidate for a `disrupts_inv` relation. The presence of this edge is a strong prerequisite.

**Verification Type:** [Deterministic] — The presence or absence of a `disrupts` edge in the candidate's neighbor list is a binary check.

**Verification Query:** Does the Tail have at least one outgoing `disrupts` edge to any entity in the knowledge graph?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry starting with `disrupts ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): `- disrupts -> \`cell\`` — Hard Negative contrast: The neighbor list for `environmental effect of humans` contains no outgoing `disrupts` edges.

**Rationale:** The `disrupts_inv` relation implies the Tail is the agent of disruption. It is therefore highly probable that a valid Tail entity will also have outgoing `disrupts` relationships to other entities in the graph, establishing its role as a "disruptor".

### Pattern 3.2: High Neighbor Overlap
**Signal:** [Positive] — A high degree of shared neighbors suggests that the Head and Tail are situated in a similar conceptual space, increasing the likelihood of a direct relationship.

**Confidence:** [Medium] — While a strong indicator, some hard negatives can also be structurally close, so this pattern is better for ranking than for absolute filtering.

**Verification Type:** [Semantic] — "High" overlap is relative and requires a threshold (e.g., Jaccard > 0.4), making it an interpretive measure.

**Verification Query:** Do the Head and the Tail share a significant number of common neighbors?

**Where to Check:** The "Common Neighbor Overlap (Jaccard)" value provided in the sample data, or by comparing the neighbor lists of the Head and Tail.

**Accept if:** The Jaccard similarity of the Head's and Tail's neighbor sets is high (e.g., > 0.4).

**Concrete Example:**
- For `[Positive]`: Correct answer (`injury or poisoning`): Common Neighbor Overlap (Jaccard): 0.550 — Hard Negative contrast: `human caused phenomenon or process` has a low overlap of 0.204.

**Rationale:** Entities that disrupt a process are often related to the same set of concepts (e.g., diseases, functions, dysfunctions) as the process itself. A high Jaccard similarity indicates this shared context, making a direct `disrupts` link more plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Agent Specificity
**Signal:** [Positive] — This pattern uses domain knowledge to favor candidates that are specific, active agents over those that are abstract or overly general categories.

**Confidence:** [Medium] — This is a reliable principle in biology and medicine, but its application depends on correctly classifying the candidate, which can be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a general biomedical perspective, is the Tail a specific type of substance, factor, or event known to be an active agent in biological systems, as opposed to an abstract concept or a passive collection?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of general biomedical knowledge.

**Accept if:** The Tail represents a concrete biological agent (e.g., a molecule, a pathogen) or a specific disruptive event (e.g., injury), rather than a high-level abstract category (e.g., 'effects', 'phenomena') or a passive, overly broad class (e.g., 'body substance').

**Concrete Example:**
- For `[Positive]`: Principle: "Disruption of a biological process requires a specific, active agent or event." — Correct answer type: `hormone` is a well-defined class of active signaling molecules known to influence biological processes. — Hard Negative contrast: `environmental effect of humans` is an abstract outcome category, not a specific agent that can directly act on a biological process.

**Rationale:** Biological disruption is caused by specific mechanisms. Abstract concepts or overly broad categories lack the specificity to be considered direct causal agents. This pattern uses domain knowledge to filter out candidates that are conceptually at the wrong level of abstraction to be a "disruptor".

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a candidate must be a "disruptor" to be considered.    |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to filter out candidates that are abstract phenomena or processes.    |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use to rank remaining candidates; higher overlap indicates a stronger link. |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use to confirm that candidates are the correct type (active substances).   |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback for ambiguous cases to check for plausible agent specificity.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic structural prerequisite. If a candidate has no history of disrupting anything in the graph, it's extremely unlikely to be the correct answer. This provides the highest precision filter.
- **Pattern 2.2 is ranked second** as a high-confidence negative filter. It effectively removes candidates that are categorically incorrect (abstract concepts vs. concrete agents), which is a very precise operation.
- **Pattern 3.2 is ranked third** because it provides a strong quantitative signal for ranking plausible candidates. While not a perfect filter (as some hard negatives also have high overlap), it is excellent for prioritizing the most likely answers among those that pass the initial checks.
- **Pattern 2.1 is ranked fourth** as it describes the ideal "type" of the candidate. It's a good positive signal but is less precise than the filters above it, as several hard negatives also match this description.
- **Pattern 4.1 is ranked last** as the general knowledge fallback. It formalizes the domain intuition for why certain candidates are inappropriate, serving as a final check when KG-native signals are insufficient to distinguish between the top candidates and the hardest negatives.