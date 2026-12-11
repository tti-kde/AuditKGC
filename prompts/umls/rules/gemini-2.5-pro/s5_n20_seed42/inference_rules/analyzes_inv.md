# Relation Analysis: `analyzes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a substance or entity that is analyzed by the Tail, which is a procedure or method. This is the inverse of `analyzes`, so `(Tail, analyzes, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "procedure"

**Signal:** [Positive] — This indicates the Tail is a type of process or method, which is the expected entity type for something that performs an analysis.

**Confidence:** [High] — In all sample cases, all correct answers (`diagnostic procedure`, `laboratory procedure`) contain this keyword, while none of the hard negatives do.

**Verification Type:** [Deterministic] — This is a simple, non-ambiguous substring match on the entity name.

**Verification Query:** Does the Tail's name contain the word "procedure"?

**Where to Look:** The Tail entity's name.

**Accept if:** The string "procedure" is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: The name of the hard negative `clinical drug` does not contain the word "procedure".

**Rationale:** The entities that perform analysis in this knowledge graph are consistently categorized and named as types of procedures. This naming convention provides a highly reliable and computationally simple signal to identify correct candidate types.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Has Outgoing `analyzes` Edges

**Signal:** [Positive] — This indicates that the Tail is an entity capable of performing the `analyzes` action, making it a plausible candidate for analyzing the specific Head.

**Confidence:** [High] — This pattern perfectly separates all correct answers from all hard negatives in the provided samples. Correct tails are defined by their function, which is captured by outgoing `analyzes` edges.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type originating from the Tail, which is a direct graph query.

**Verification Query:** Does the Tail have at least one outgoing edge of type `analyzes`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more entries starting with `analyzes ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): `- analyzes -> \`\_\_body substance\`` — Hard Negative contrast: The hard negative `clinical drug` has no outgoing `analyzes` edges; its neighbors are `causes`, `ingredient_of_inv`, `isa`, `issue_in`, `uses_inv`.

**Rationale:** This pattern captures the fundamental functional role of the Tail. An entity that analyzes things must have outgoing `analyzes` relations in the graph. If it has none, it cannot be the correct answer for `analyzes_inv`, as this would imply it performs an analysis.

### Pattern 3.2: `measures_inv` Co-occurrence

**Signal:** [Positive] — The existence of a `measures_inv` relation between the Head and Tail suggests a strong semantic relationship, as measuring is a form of analysis.

**Confidence:** [Medium] — This signal is present in 7 out of 8 correct answers. However, it can also appear in hard negatives, making it a good but not perfectly precise indicator.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge between the Head and Tail.

**Verification Query:** Does an edge of type `measures_inv` exist from the Head to the Tail?

**Where to Check:** The "Existing relations with Head" list provided for each candidate in the sample data.

**Accept if:** The list of existing relations from the Head to the Tail includes `measures_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure` for head `steroid`): "Existing relations with Head: [measures_inv, assesses_effect_of_inv]" — Hard Negative contrast: For the hard negative `clinical drug` in the same query, the list is "Existing relations with Head: [ingredient_of]", which lacks `measures_inv`.

**Rationale:** Procedures that analyze substances often also measure them. The `measures` relation is semantically close to `analyzes`, so its presence is strong evidence. Its absence does not rule out a candidate, but its presence strengthens the case.

### Pattern 3.3: `assesses_effect_of_inv` Co-occurrence

**Signal:** [Positive] — Similar to `measures_inv`, the `assesses_effect_of_inv` relation indicates a functional overlap, as assessing the effect of a substance often involves analyzing it.

**Confidence:** [Medium] — This signal is present in 6 out of 8 correct answers. Like `measures_inv`, it's a strong hint but not a definitive rule, as it can also appear for hard negatives.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge between the Head and Tail.

**Verification Query:** Does an edge of type `assesses_effect_of_inv` exist from the Head to the Tail?

**Where to Check:** The "Existing relations with Head" list provided for each candidate in the sample data.

**Accept if:** The list of existing relations from the Head to the Tail includes `assesses_effect_of_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure` for head `chemical`): "Existing relations with Head: [measures_inv, assesses_effect_of_inv]" — Hard Negative contrast: For the hard negative `neoplastic process` in the same query, the list is "Existing relations with Head: [causes]", which lacks `assesses_effect_of_inv`.

**Rationale:** Assessing the effect of a substance is a specific type of analysis. The presence of this relation suggests the candidate procedure is equipped to interact with and evaluate the head substance, making `analyzes_inv` more likely.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Process or Method

**Signal:** [Positive] — This pattern enforces the fundamental semantic type constraint of the relation: the actor in an analysis must be a process, not a substance, object, or condition.

**Confidence:** [Medium] — This is a reliable domain principle, but it requires semantic interpretation of the entity's name and definition, making it less direct than structural or keyword-based patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Tail an action, process, or method, rather than a physical object, substance, or abstract concept?

**Where to Apply:** The Tail's name and definition. This pattern is most useful when textual keywords (Pattern 2.1) are absent and structural signals (Section 3) are sparse.

**Accept if:** The Tail entity represents a procedure, technique, or method.

**Concrete Example:**
- For `[Positive]`: Principle: "The `analyzes_inv` relation connects a substance (Head) to a procedure that analyzes it (Tail)." — Correct answer type: `diagnostic procedure` is defined as a "process of determining which disease or condition...". This fits the principle. — Hard Negative contrast: `tissue` is a biological material, `clinical drug` is a substance, and `sign or symptom` is an observation; none are processes or methods capable of performing an analysis.

**Rationale:** This pattern captures the core ontological constraint of the `analyzes` relation. It serves as a robust fallback when more specific textual or structural signals are not available, preventing semantically nonsensical inferences (e.g., a substance analyzing another substance).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; highly precise. |
| 2    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Always apply; simple and effective keyword check. |
| 3    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | Apply as a strong supporting signal. |
| 4    | 3.3        | [Positive]            | [Medium]   | [Deterministic]   | Apply as a strong supporting signal. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Apply as a fallback or for semantic validation. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it checks for the fundamental capability of the candidate to be an "analyzer". It was a perfect discriminator in the samples and is the most logically sound test of a candidate's validity.
- **Pattern 2.1 is ranked second** as it is also a highly precise and simple check based on a consistent naming convention. It is ranked just below 3.1 because function (having `analyzes` edges) is more fundamental than a name.
- **Patterns 3.2 and 3.3 are ranked third and fourth** because they identify strong co-occurring relations (`measures_inv`, `assesses_effect_of_inv`). They are highly indicative but less precise than the top two, as they sometimes fire on hard negatives.
- **Pattern 4.1 is ranked last** because it is the most general and least automatable. It relies on semantic understanding and serves as a crucial fallback to enforce type constraints when more specific, observable signals are missing.