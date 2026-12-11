# Relation Analysis: `causes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a cause of the Head entity, which is typically a pathological condition, disease, or injury.

---

## 2. Textual Patterns

N/A

**Rationale for Omission:** The entity names and definitions for this relation do not provide a reliable, discriminative signal. Both correct answers (e.g., `hazardous or poisonous substance`) and hard negatives (e.g., `pharmacologic substance`) are typically described as agents (substances, organisms, devices) that can interact with biological systems. Similarly, the Head is consistently a pathological state. While this confirms the semantic types, it does not help distinguish correct candidates from highly plausible hard negatives within the provided samples.

---

## 3. Structural Patterns

### Pattern 3.1: Hypernym Causal Inheritance

**Signal:** [Positive] — This pattern suggests the candidate inherits a causal property from its parent class.

**Confidence:** [High] — This represents a form of deductive reasoning; if a general class is known to cause an effect, a member of that class is a very strong candidate.

**Verification Type:** [Deterministic] — This pattern relies on the explicit presence of `isa` and `causes` edges in the graph.

**Verification Query:** Does the Tail have an `isa` edge to a parent entity `Z` which, in turn, has a `causes` edge to the Head?

**Where to Check:** The neighbor lists of the Tail and its hypernyms.

**Accept if:** There exists an entity `Z` such that the graph contains both `(Tail, isa, Z)` and `(Z, causes, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organic chemical`): In query (`pathologic function`, `causes_inv`, ?), `organic chemical` is a correct answer.
  - `organic chemical` dictionary: `- isa -> \`\`chemical\`\``
  - `chemical` dictionary: `- causes -> \`\`pathologic function\`\``
  — Hard Negative contrast: This pattern may also fire for hard negatives that are siblings of correct answers (e.g., `pharmacologic substance` `isa` `chemical viewed functionally`, which also `causes` `pathologic function`). However, the pattern is a powerful positive signal for identifying a class of highly plausible candidates.

**Rationale:** This pattern formalizes the common-sense inference that if a category of things (e.g., `chemical`) causes an outcome, then a specific member of that category (e.g., `organic chemical`) is a plausible cause.

### Pattern 3.2: Hyponym Effect Inheritance

**Signal:** [Positive] — This pattern suggests the Tail causes a general category of effect, of which the Head is a specific instance.

**Confidence:** [High] — This is another form of deductive reasoning. If a candidate is known to cause a general condition, it is a strong candidate for causing a specific sub-type of that condition.

**Verification Type:** [Deterministic] — This pattern relies on the explicit presence of `isa` and `causes` edges in the graph.

**Verification Query:** Does the Head have an `isa` edge to a parent entity `Z` which the Tail has a `causes` edge to?

**Where to Check:** The neighbor lists of the Head and the Tail.

**Accept if:** There exists an entity `Z` such that the graph contains both `(Head, isa, Z)` and `(Tail, causes, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`immunologic factor`): In query (`disease or syndrome`, `causes_inv`, ?), `immunologic factor` is a correct answer.
  - `disease or syndrome` dictionary: `- isa -> \`\`pathologic function\`\``
  - `immunologic factor` dictionary: `- causes -> \`\`pathologic function\`\``
  — Hard Negative contrast: This pattern may also fire for hard negatives (e.g., `biologically active substance` also `causes` `pathologic function`). Its strength lies in identifying candidates that are known to cause the correct *category* of outcome, making them highly plausible.

**Rationale:** This pattern captures the idea that if an agent causes a broad pathological process (e.g., `pathologic function`), it is a strong candidate for causing a more specific disease that is an instance of that process (e.g., `disease or syndrome`).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-Outcome Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic types required for a causal relationship in the biomedical domain.

**Confidence:** [Medium] — While this is a crucial sanity check, many plausible candidates (including hard negatives) will satisfy this, so its discriminative power for ranking is moderate.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, can the Tail be considered an "agent" (e.g., a substance, organism, device, process) and the Head be considered a pathological "outcome" (e.g., a disease, injury, dysfunction)?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of general biomedical domain knowledge.

**Accept if:** The Tail entity represents an active agent, and the Head entity represents a passive pathological state or condition.

**Concrete Example:**
- For `[Positive]`: Principle: "Causation flows from an agent to a pathological outcome." — Correct answer type: For `(injury or poisoning, causes_inv, hazardous or poisonous substance)`, the Tail (`hazardous or poisonous substance`) is a classic agent, and the Head (`injury or poisoning`) is a classic pathological outcome. — Hard Negative contrast: This pattern is not designed to distinguish between different types of agents (e.g., `hazardous or poisonous substance` vs. `pharmacologic substance`), but it would correctly filter out a semantically invalid pairing like `(substance, causes_inv, disease or syndrome)`, as a disease does not cause a substance in this context.

**Rationale:** This pattern serves as a fundamental semantic sanity check. When fine-grained structural signals are absent or ambiguous, ensuring that the candidate pair conforms to the expected agent-outcome roles of a `causes` relationship provides a robust baseline for inference. It prevents semantically nonsensical predictions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; strong deductive signal. |
| 2    | 3.2        | [Positive]            | [High]     | [Deterministic]   | Always apply; strong deductive signal, complementary to 3.1. |
| 3    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a fallback or sanity check when structural signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Hypernym Causal Inheritance)** is ranked first because it represents a highly precise, deductive-style inference based on class membership. If a candidate belongs to a class known to cause the Head, it is an extremely strong signal.
- **Pattern 3.2 (Hyponym Effect Inheritance)** is ranked second as it is also a high-precision, deductive-style pattern. It is complementary to 3.1, checking if the candidate causes a more general version of the Head's condition. Together, 3.1 and 3.2 cover the most reliable structural inheritance paths.
- **Pattern 4.1 (Agent-Outcome Type Constraint)** is ranked last. It is a crucial semantic sanity check but has lower precision for ranking candidates because most plausible options (including correct answers and hard negatives) will satisfy this basic type constraint. It is best used as a filter for nonsensical pairings or as a low-confidence signal when more specific structural evidence is unavailable.