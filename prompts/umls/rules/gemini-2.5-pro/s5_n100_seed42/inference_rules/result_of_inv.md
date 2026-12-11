# Relation Analysis: `result_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a cause, process, or condition that leads to the Tail as an outcome or result. This is derived from the base relation `(Tail, result_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Non-Causal Entity Type

**Signal:** [Negative] — This pattern identifies candidates that belong to a semantic type that cannot plausibly be the result of a biomedical process or cause.

**Confidence:** [High] — Abstract concepts, locations, and other non-processual entities are almost never the direct result of a biological cause in this ontology.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to determine its fundamental type.

**Verification Query:** Does the Tail's name or definition identify it as a purely conceptual entity (e.g., 'idea', 'concept'), a spatial entity (e.g., 'location', 'space'), or a qualitative descriptor without a biological manifestation?

**Where to Look:** The Tail's entity name and definition.

**Accept if:** The Tail's name contains keywords like "concept", "idea", "space", "junction", "area", "location", "geographic", "qualitative", and its definition confirms it is not a biological state, process, or event.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): The name contains "space" and "junction". Its definition describes it as a structural complex ("...multiprotein junctional complexes..."). A `pathologic function` (Head/Cause) does not result in a physical structure.
- Correct answer contrast: `clinical attribute` is a plausible result, as it represents a measurable state of an organism resulting from a function or dysfunction.

**Rationale:** The `result_of_inv` relation implies a causal link within a biomedical domain. Entities that are purely abstract, conceptual, or represent static locations are not valid results of biological or procedural causes. This pattern effectively filters out candidates that represent a category error.

---

## 3. Structural Patterns

### Pattern 3.1: Hierarchical Link (`isa`)

**Signal:** [Positive] — This pattern captures a frequent modeling convention in the knowledge graph where causality and taxonomy are linked.

**Confidence:** [High] — The presence of a direct `isa` link between the Head (Cause) and Tail (Result) is a very strong, high-precision indicator of a valid relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Is there a direct `isa` edge between the Head and the Tail, in either direction?

**Where to Check:** The `isa` edges of both the Head and the Tail entities.

**Accept if:** The triple `(Head, isa, Tail)` or `(Tail, isa, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query `(pathologic function, result_of_inv, ?)`, the candidate `disease or syndrome` has an edge `- isa -> \`pathologic function\``, satisfying the `(Tail, isa, Head)` condition.
- Hard Negative contrast: For the same query, the hard negative `anatomical abnormality` has no direct `isa` link to or from `pathologic function`.

**Rationale:** This pattern reveals a tight coupling between the causal (`result_of`) and taxonomic (`isa`) structures in this KG. A specific condition (e.g., `disease or syndrome`) is often modeled as both a *result* of a general process (e.g., `pathologic function`) and a *subtype* of it. This makes the `isa` link a powerful predictor for `result_of_inv`.

### Pattern 3.2: High Neighbor Overlap

**Signal:** [Positive] — This pattern uses shared context as a proxy for semantic relatedness, suggesting a plausible causal link.

**Confidence:** [Medium] — While high overlap is a strong indicator, some "near-miss" hard negatives can also be contextually similar. It is a good general signal but less precise than a direct structural link like `isa`.

**Verification Type:** [Semantic] — Jaccard similarity is a continuous score that requires interpretation, making it a semantic measure of structural similarity.

**Verification Query:** Do the Head and the Tail share a significant number of neighboring entities, regardless of the relation type?

**Where to Check:** The 1-hop neighbor lists of the Head and the Tail entities.

**Accept if:** The Jaccard similarity of the two neighbor sets is high (e.g., > 0.6).

**Concrete Example:**
- For `[Positive]`: Correct answer (`experimental model of disease`): For the query `(pathologic function, result_of_inv, ?)`, the candidate `experimental model of disease` has a Jaccard similarity of 0.841 with the head, sharing many neighbors like `disease or syndrome` and `neoplastic process`.
- Hard Negative contrast: The hard negative `qualitative concept` has a Jaccard similarity of only 0.093, indicating very different graph contexts.

**Rationale:** Entities that are causally related in a biomedical context tend to interact with a similar set of other entities (e.g., they affect the same functions, co-occur with the same diseases). High neighbor overlap is a strong, generalizable signal of this shared context and thus a plausible causal relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Causal Narrative

**Signal:** [Positive] — This pattern leverages domain knowledge to validate the plausibility of the proposed causal relationship when structural signals are ambiguous.

**Confidence:** [Medium] — This is a useful fallback but is less reliable than concrete graph signals because it relies on interpretation and general knowledge that may not perfectly match the KG's specific semantics.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is it plausible that the Head entity, as a process or condition, could directly lead to the Tail entity as an outcome?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biomedical domain knowledge.

**Accept if:** A domain expert would agree that the statement "The Head causes the Tail" is plausible.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical procedures can have complications." — Correct answer type: For the query `(laboratory procedure, result_of_inv, ?)`, the candidate `injury or poisoning` is a plausible result, representing an iatrogenic complication. — Hard Negative contrast: For the same query, `mental process` is a less plausible direct result. While a procedure might cause anxiety, it's not a typical or direct outcome in the way a complication or a test result is.

**Rationale:** This pattern acts as a semantic sanity check. When the graph structure is sparse or ambiguous, applying basic domain knowledge about causality can help distinguish plausible relationships from nonsensical ones that might be proposed by a purely statistical model.

### Pattern 4.2: Mismatch in Causal Agency

**Signal:** [Negative] — This pattern identifies cases where the type of cause and the type of effect are fundamentally incompatible.

**Confidence:** [Medium] — This is effective for catching certain category errors but requires careful application of domain knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head represent a type of causal agent (e.g., a biological process, a social behavior) that is fundamentally incapable of producing the Tail (e.g., a human-designed artifact)?

**Where to Apply:** The names and definitions of the Head and Tail, reasoning about the nature of the entities and the type of causality implied.

**Accept if:** The Head's causal power is of a different nature than what would be required to produce the Tail.

**Concrete Example:**
- For `[Negative]`: Principle: "Biological or social processes do not directly create artificial research constructs." — Hard Negative type: For the query `(social behavior, result_of_inv, ?)`, the candidate `experimental model of disease` is an invalid result. Social behavior is a process within organisms, while an experimental model is a tool created by researchers. The causal agencies are mismatched. — Correct answer contrast: For the same query, `mental or behavioral dysfunction` is a plausible result, as social behavior can directly cause or contribute to it.

**Rationale:** Causality is not uniform; different types of causes produce different types of effects. This pattern uses domain knowledge to enforce these constraints, filtering out candidates where the proposed causal link violates fundamental principles about the entities involved, even if they are semantically related in other ways.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first; a direct `isa` link is a top-tier positive signal.     |
| 2    | 2.1        | Negative | High       | Semantic          | Apply early to prune candidates that are of a fundamentally wrong type.    |
| 3    | 3.2        | Positive | Medium     | Semantic          | Apply as a strong, general signal of semantic proximity.                   |
| 4    | 4.1        | Positive | Medium     | Semantic          | Use as a fallback to confirm plausibility when structural signals are weak. |
| 5    | 4.2        | Negative | Medium     | Semantic          | Use as a final check to catch subtle category errors in causality.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-precision structural pattern. It reflects a specific and reliable modeling choice in the KG, making it the most trustworthy signal when present.
- **Pattern 2.1** is ranked second. As a high-confidence negative filter, it is extremely efficient at removing large numbers of clearly incorrect candidates (e.g., abstract concepts, locations), significantly narrowing the search space for the more nuanced patterns that follow.
- **Pattern 3.2** is ranked third. It provides a strong, quantitative measure of contextual similarity. It is more general than Pattern 3.1 but less precise, making it the best general-purpose structural signal.
- **Pattern 4.1** is ranked fourth as the primary general knowledge fallback. It allows for reasoning when structural signals are absent, providing a crucial semantic "sanity check" based on domain expertise.
- **Pattern 4.2** is ranked last. It is a more specific negative application of domain knowledge, useful for resolving tough cases and catching subtle errors that other patterns might miss, but its application is less frequent than the broader positive check of Pattern 4.1.