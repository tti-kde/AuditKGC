# Relation Analysis: `precedes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a process or function that precedes the Head entity in a temporal or causal sequence within a biological or pathological context. The query `(Head, precedes_inv, Tail)` asks "What precedes the Head?".

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is a Process or Function

**Signal:** [Positive] — The `precedes_inv` relation connects biological/pathological processes and functions, so candidates of this type are favored.

**Confidence:** [High] — Across all samples, correct answers are consistently entities representing functions, processes, dysfunctions, or diseases.

**Verification Type:** [Semantic] — This requires interpreting the entity name/definition to identify its conceptual type, not just a keyword match.

**Verification Query:** Does the Tail entity's name or definition indicate it is a biological or pathological function, process, dysfunction, or disease?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "function", "process", "dysfunction", "syndrome", "disease", or its definition describes it as a biological or pathological event or state.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): The name contains the keyword "function". — Hard Negative contrast: `quantitative concept`'s name and definition ("Concept testing... is the process of using surveys...") indicate it is an abstract concept related to research methodology, not a biological process.

**Rationale:** The `precedes` relation, and by extension its inverse, describes temporal sequences of events. In this biomedical knowledge graph, these events are overwhelmingly biological functions, pathological processes, or diseases. Candidates that are not of this type are highly unlikely to be correct.

### Pattern 2.2: Irreflexive Relation

**Signal:** [Negative] — A process or function cannot precede itself.

**Confidence:** [High] — This is a logical certainty for any temporal precedence relation.

**Verification Type:** [Deterministic] — This is a simple string comparison.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): For the query `(genetic function, precedes_inv, ?)`, the candidate `genetic function` is a hard negative because its name is identical to the head. — Correct answer contrast: `organism function` is not identical to `genetic function`.

**Rationale:** The `precedes` relation is irreflexive by definition. An event cannot happen before itself. Therefore, `(X, precedes_inv, X)` is logically impossible. This is a powerful and reliable negative filter.

---

## 3. Structural Patterns

### Pattern 3.1: Mismatched Neighborhood Schema

**Signal:** [Negative] — Candidates from different semantic domains will have fundamentally different types of relationships to other entities in the graph.

**Confidence:** [Medium] — This is a strong heuristic for filtering out-of-domain candidates but may not distinguish between closely related entities within the same dense cluster.

**Verification Type:** [Semantic] — This requires comparing the sets of relation types, which represents the semantic role of the entities.

**Verification Query:** Does the set of relation types connected to the Tail entity have a very low overlap with the set of relation types connected to the Head entity?

**Where to Check:** The lists of incoming and outgoing relation types for both the Head and Tail entities in the Entity Dictionary.

**Accept if:** The Jaccard similarity between the set of relation types for the Head and the set of relation types for the Tail is below a low threshold (e.g., < 0.1).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biomedical occupation or discipline`): For the query `(genetic function, precedes_inv, ?)`, the head `genetic function` has relations like `affects`, `process_of`, `result_of`. The candidate `biomedical occupation or discipline` has relations like `issue_in`, `method_of`, `practices_inv`. The sets of relation types are almost completely disjoint. — Correct answer contrast: `organism function` has relations like `affects`, `process_of`, `result_of`, which are very similar to the head's relations.

**Rationale:** Entities that are semantically close and can be related by precedence are typically embedded in the graph in a similar way, sharing connections to similar types of entities via similar types of relations. A candidate with a completely different structural signature is likely from a different, unrelated part of the ontology.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Coherence

**Signal:** [Positive] — Temporally related biological processes typically occur within the same physiological system or pathological context.

**Confidence:** [Low] — This is a soft, subjective constraint useful for tie-breaking, as "coherence" is not strictly defined and requires domain expertise.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, do the Head and Tail entities plausibly belong to the same biological pathway, system, or disease narrative?

**Where to Apply:** The entity names and definitions, interpreted through the lens of domain knowledge (e.g., oncology, immunology, cell biology).

**Accept if:** The Head and Tail processes are known to be part of a single, coherent system (e.g., both are steps in cancer progression, or both are functions related to the immune response).

**Concrete Example:**
- For `[Positive]`: Principle: "Temporally related biological processes usually occur within the same physiological system or pathological context." — Correct answer type: For the head `neoplastic process`, the candidate `cell or molecular dysfunction` is a coherent choice, as both are fundamental concepts in oncology. — Hard Negative contrast: A hypothetical candidate like `learning` (a mental process) would be incoherent. While it is a "process," it belongs to the domain of neuroscience, which is distinct from the context of neoplasia.

**Rationale:** This pattern formalizes the intuition that the entities in this relation should be "about" the same thing. It serves as a semantic fallback for when structural and simple textual signals are insufficient to distinguish between multiple plausible candidates that are all "processes" or "functions". It helps explain why candidates, while being the correct "type", might still be wrong because they are from the wrong context.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first; an irreflexive check is a definitive exclusion.        |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | As a primary filter; candidate must be a process/function type.            |
| 3    | 3.1        | [Negative] | [Medium]   | [Semantic]        | To exclude candidates that are the right type but in the wrong domain.       |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a final tie-breaker when multiple plausible candidates remain.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2 is ranked first** because it is a logically certain, deterministic rule with the highest possible precision for exclusion.
- **Pattern 2.1 is ranked second** because it is a very strong typing constraint. If a candidate is not a process or function, it is almost certainly incorrect. It's a highly effective filter.
- **Pattern 3.1 is ranked third** as a structural complement to 2.1. It uses the graph structure to enforce the same "same domain" constraint, catching candidates that might have misleading names but whose graph connections reveal their true context.
- **Pattern 4.1 is ranked last** because it is the most subjective and relies on external domain knowledge. It is best used as a soft, semantic tie-breaker when more concrete, observable signals fail to distinguish between multiple otherwise plausible candidates.