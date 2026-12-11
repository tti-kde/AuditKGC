# Relation Analysis: `part_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a constituent part, component, or feature of the Tail entity.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a "Part", not a "Whole"

**Signal:** [Negative] — This pattern identifies candidates that are themselves "parts" in other `part_of` relationships, making them unsuitable as the "whole" entity in this query's context.

**Confidence:** [High] — This is a strong structural disqualifier. If a candidate is a component of other things, it's unlikely to be the composite whole that an abstract abnormality is "part of".

**Verification Type:** [Deterministic] — The check is for the simple existence of a specific outgoing edge type, which is a binary condition.

**Verification Query:** Does the Tail candidate have any outgoing `part_of` edges to any other entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one outgoing `part_of` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell`): "- part_of -> `alga`" — Correct answer contrast: The dictionary entry for correct answers like `mammal` shows no outgoing `part_of` edges.

**Rationale:** The query `(acquired abnormality, part_of, ?)` seeks a "whole" entity that can contain the abnormality. An entity like `cell` is structurally defined as a "part" via its outgoing `(cell, part_of, organism)` edges. This makes it the wrong hierarchical level to be the "whole" in this context. This pattern detects this category error.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biological Host Plausibility

**Signal:** [Positive] — This pattern favors candidates that are biologically plausible hosts for the type of abnormality described in the Head entity.

**Confidence:** [Medium] — This relies on interpreting the Head's definition as representative of the class. While the example (`Heterochromia`) is specific to animals, the `acquired abnormality` class could be broader. However, it provides a strong signal for discriminating between major biological kingdoms.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on biological domain knowledge, is the Tail a type of organism where an abnormality like the one described in the Head's definition (e.g., affecting skin, hair, or eyes) could plausibly occur?

**Where to Apply:** The Tail entity's name and type, evaluated against the Head entity's definition and general biological principles.

**Accept if:** The Tail is an organism from a kingdom (e.g., Animalia, Fungi, Bacteria) where acquired abnormalities are known to manifest, and not from a kingdom (e.g., Plantae) where the specific examples given are inapplicable.

**Concrete Example:**
- For `[Positive]`: Principle: "The Head's definition mentions heterochromia, an abnormality of the iris, hair, or skin, which are structures found in animals." — Correct answer type: "Entities like `mammal` and `reptile` are animals and possess these or analogous structures." — Hard Negative contrast: "Entities like `plant` and `alga` belong to a different biological kingdom and lack these structures, making them implausible hosts for this specific type of abnormality."

**Rationale:** When structural signals are not decisive (e.g., distinguishing `animal` from `plant`), general knowledge about the entity types is required. The Head's definition provides a strong clue that the context is the animal kingdom or microorganisms, not plants. This pattern uses that domain knowledge to filter candidates that are biologically incompatible hosts.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first; provides a strong structural disqualification.         |
| 2    | 4.1        | Positive | Medium     | Semantic          | Apply when Pattern 3.1 does not fire, to assess biological plausibility. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a high-confidence, deterministic structural rule. It identifies a clear category error (a "part" cannot be the "whole" in this context) and precisely excludes the hard negative `cell` without affecting any correct answers.
- **Pattern 4.1 is ranked second** as a fallback. It is a semantic pattern that requires domain knowledge and is therefore less precise than a direct structural check. It is useful for distinguishing between candidates that are structurally similar (e.g., `animal` vs. `plant`), which Pattern 3.1 cannot do.