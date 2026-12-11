# Relation Analysis: `result_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a consequence, effect, or outcome that arises from the Tail entity, which acts as the cause, origin, or underlying process.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Cause

**Signal:** [Positive] — An entity is often the result of a pathological state, abnormality, or injury.

**Confidence:** [High] — This pattern identifies a large class of direct causal relationships in a biomedical context with high precision. While it doesn't cover all cases, it is very reliable when it applies.

**Verification Type:** [Semantic] — This requires interpreting the entity name/definition for pathological meaning, not just keyword matching.

**Verification Query:** Does the Tail's name or definition describe a pathological state, such as an abnormality, dysfunction, injury, or neoplastic process?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name or definition contains keywords indicating a pathological condition, such as `abnormality`, `dysfunction`, `injury`, `poisoning`, `pathologic`, or `neoplastic`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`injury or poisoning`): The name itself, "injury or poisoning", indicates a pathological/harmful event that can cause downstream effects, making it a plausible Tail for a query like `(cell function, result_of, ?)`. — Hard Negative contrast: The name "molecular function" does not imply a pathological state; it describes a normal biological mechanism.

**Rationale:** In biomedical knowledge graphs, many relationships describe how normal functions are altered by disease states. Identifying the Tail as a pathological cause is a strong indicator that it could produce the Head as a result.

### Pattern 2.2: Phenomenon or Process Cause

**Signal:** [Positive] — An entity can be the result of a broader phenomenon or process.

**Confidence:** [Medium] — The terms "phenomenon" and "process" are common in valid Tail entities. However, they can also appear in hard negatives, making this signal less precise than a specific pathological cause.

**Verification Type:** [Semantic] — Requires interpreting whether the Tail entity represents a process or phenomenon in a causal context.

**Verification Query:** Does the Tail's name or definition identify it as a type of phenomenon or process?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like `phenomenon`, `process`, or `effect`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human caused phenomenon or process`): The name "human caused phenomenon or process" explicitly categorizes the entity as a process/phenomenon, which can serve as a cause for an outcome like a change in `cell function`. — Hard Negative contrast: "diagnostic procedure" is an activity, not typically framed as a broad phenomenon causing a change in `cell function` in the same way `result_of` implies.

**Rationale:** The `result_of` relation often connects a specific outcome (Head) to a more general process or phenomenon (Tail) that brought it about. This pattern captures this common causal structure.

---

## 3. Structural Patterns

N/A

**Rationale:** The provided samples show that simple structural patterns are not reliably discriminative for this relation. Both correct answers and hard negatives exhibit high Jaccard similarity, share many common neighbors, and participate in similar 1-hop and 2-hop path structures. The graph is extremely dense, and many entities are connected by multiple, semantically similar relations (e.g., `result_of`, `manifestation_of`, `process_of`), making it difficult to isolate a purely structural signal for `result_of` alone. The core signal for this relation appears to be primarily semantic rather than structural.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Causal Hierarchy Plausibility

**Signal:** [Positive] — This pattern supports candidates that are plausible causes for the Head based on a general understanding of the domain's causal hierarchy.

**Confidence:** [Low] — This requires external domain knowledge and reasoning about levels of abstraction, making it less deterministic than KG-observable signals. It serves as a useful fallback when textual signals are absent or ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general scientific knowledge, is the Tail a plausible underlying mechanism, process, or state that could cause the Head to occur?

**Where to Apply:** The relationship between the concepts represented by the Head and Tail entities.

**Accept if:** The Tail represents a process or state that is generally understood in the domain to be a cause for the Head. This can include a lower-level mechanism causing a higher-level outcome or a broad condition causing a specific manifestation.

**Concrete Example:**
- For `[Positive]`: Principle: "Macroscopic phenomena are the result of microscopic processes." — Correct answer type: For the query `(natural phenomenon or process, result_of, ?)`, a valid answer is `molecular function`. This aligns with the principle that a large-scale natural phenomenon (like bioluminescence) is the result of a specific molecular-level function (an enzymatic reaction). — Hard Negative contrast: For the same query, `anatomical abnormality` is a hard negative. An anatomical abnormality is typically a result, not a cause, of a natural process.

**Rationale:** This pattern captures the fundamental semantic meaning of `result_of` (causality) that may not be explicitly encoded in entity names or simple graph structures. It is particularly useful for cases where the causal link crosses different levels of biological or physical organization, which may not be captured by the textual patterns.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Tail entity name/definition suggests a pathological state.        |
| 2    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When the Tail entity name/definition suggests a broad phenomenon or process. |
| 3    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback when textual signals are absent or to resolve ambiguity.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because identifying a pathological cause is a highly precise signal for a causal `result_of` link in a biomedical context. It has the highest reliability among the observed patterns.
- **Pattern 2.2 is ranked second** as it captures another common causal archetype (process -> outcome) but is less precise than Pattern 2.1 because the term "process" can be very broad and sometimes appears in non-causal contexts.
- **Pattern 4.1 is ranked last** because it relies on general domain knowledge outside the graph, making it the least deterministic and most difficult to apply automatically. It is essential for covering cases missed by textual patterns but should only be used when more concrete signals are unavailable.