# Relation Analysis: `co-occurs_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a biological function or process that co-occurs with the Head entity's function or process. The `_inv` suffix indicates that the underlying `co-occurs_with` relation points from the Tail to the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is an Abnormality, Not a Function

**Signal:** [Negative] — This relation connects functions or processes, so a candidate representing a state of abnormality is semantically incorrect.

**Confidence:** [High] — The naming convention is a strong type indicator. "Abnormality" is a distinct category from "function" or "process".

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity's name contain the word "abnormality"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "abnormality".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`acquired abnormality`): "The entity name is `acquired abnormality`." — Correct answer contrast: The name `organ or tissue function` does not contain "abnormality".

**Rationale:** The relation `co-occurs_with` connects different types of functions or processes. An "abnormality" is a state or condition, not a function. Therefore, candidates with "abnormality" in their name are of the wrong semantic type for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing Forward Relation

**Signal:** [Negative] — The existence of a `(Head, co-occurs_with, Tail)` edge strongly suggests the inverse relation `(Head, co-occurs_with_inv, Tail)` is not true, implying the base relation is not symmetric.

**Confidence:** [High] — This is a deterministic check of a specific, highly discriminative structural feature observed in multiple hard negatives and absent from all correct answers.

**Verification Type:** [Deterministic] — The check is for the presence or absence of a specific edge type between two entities.

**Verification Query:** Does a `co-occurs_with` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head's neighbor list contains an edge of type `co-occurs_with` pointing to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physiologic function`): The Head entity `cell function` has the edge `- co-occurs_with -> \`physiologic function\`` in its dictionary entry. — Correct answer contrast: The Head entity `cell function` does not have a `co-occurs_with` edge pointing to the correct answer `organ or tissue function`.

**Rationale:** In the sample data, three hard negatives (`physiologic function`, `genetic function`, `molecular function`) have a pre-existing `co-occurs_with` edge from the Head. No correct answers have this edge. This indicates that `co-occurs_with` is directional and not symmetric; if A is known to co-occur with B in one direction, it is unlikely that B also co-occurs with A (which is what `co-occurs_with_inv` implies).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Adjacency in Biological Hierarchy

**Signal:** [Positive] — This relation appears to connect functions at adjacent levels of biological organization, with `co-occurs_with_inv` pointing from a lower level to a higher level.

**Confidence:** [Medium] — This principle effectively explains the distinction between the correct answers and the remaining hard negative (`organism function`), but it requires interpreting a conceptual hierarchy that is not explicit in the graph structure.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail entity a function at a level of organization immediately above or conceptually parallel to the Head entity?

**Where to Apply:** The entity names, which describe levels of biological organization (e.g., cell, tissue, organism) or conceptual domains (e.g., mental, physiologic).

**Accept if:** The Tail represents a function at an adjacent higher level in the biological scale (e.g., `organ or tissue function` is one level above `cell function`) or a parallel high-level system (e.g., `mental process`).

**Concrete Example:**
- For `[Positive]`: Principle: "The `co-occurs_with_inv` relation links a function to another at an adjacent, higher level of biological organization." — Correct answer type: "`organ or tissue function` is the direct hierarchical level above `cell function`." — Hard Negative contrast: "`organism function` is two levels above `cell function`, making it too distant. `molecular function` is a level below, which is the wrong direction for the `_inv` relation."

**Rationale:** After filtering candidates with textual and structural patterns, this domain-specific reasoning is necessary. The `co-occurs_with` relation appears to be directed from higher levels of organization to lower ones (e.g., `organism` to `tissue`, `cell` to `molecule`). Therefore, the inverse relation `co-occurs_with_inv` should point "up" the hierarchy. This pattern favors candidates that are one step up (like `organ or tissue function`) over those that are too far up (`organism function`) or in the wrong direction (`molecular function`).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first. If a `(Head, co-occurs_with, Tail)` edge exists, the candidate is very likely incorrect. |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply to filter candidates of the wrong semantic type (e.g., abnormalities instead of functions).         |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply to remaining candidates to find the one with the most plausible semantic relationship to the Head.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, structural rule with high precision. It correctly identifies and excludes three of the five hard negatives based on a clear, observable graph property.
- **Pattern 2.1 is ranked second** because it is also a high-confidence, deterministic rule that cleanly filters another hard negative based on a clear semantic type mismatch encoded in the entity name.
- **Pattern 4.1 is ranked last** because it is a semantic, general knowledge pattern. It is essential for distinguishing the correct answers from the final, most difficult hard negative (`organism function`), but it relies on external domain knowledge about biological hierarchies, making it less precise and more interpretive than the structural and textual patterns. It serves as the final arbiter when more direct signals are not decisive.