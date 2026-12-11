# Relation Analysis: `result_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is an outcome, effect, or consequence of the Tail entity, which acts as the cause, origin, or trigger.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological or Abnormal Process Name

**Signal:** [Positive] — The presence of these keywords indicates the Tail is a pathological state or abnormal event, which are common causes for changes in biological function.

**Confidence:** [High] — This pattern correctly identifies a significant subset of correct answers while not firing on any of the provided hard negatives.

**Verification Type:** [Deterministic] — This is a simple keyword match against the entity name.

**Verification Query:** Does the Tail's name contain any of the keywords: "abnormality", "dysfunction", "injury", "poisoning", or "neoplastic"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): "anatomical **abnormality**" — Hard Negative contrast: The name `molecular function` does not contain any of these keywords.

**Rationale:** In a biomedical context, the `result_of` relation frequently links a biological state (Head) to a pathological or abnormal cause (Tail). Keywords indicating pathology are therefore a strong positive signal for the Tail entity.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Positive] — The existence of the inverse relation `result_of_inv` is a strong indicator that the forward relation `result_of` is also valid.

**Confidence:** [High] — This pattern has very high recall, firing on 12 out of 15 correct answers. While it also fires on several hard negatives, its presence is a powerful inclusionary signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge of type `result_of_inv` exist from the Tail to the Head?

**Where to Check:** The list of existing relations between the Tail candidate and the Head entity.

**Accept if:** The triple `(Tail, result_of_inv, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human caused phenomenon or process`): The sample data shows "Existing relations with Head: [result_of_inv]", which corresponds to the edge `(human caused phenomenon or process, result_of_inv, cell function)`. — Hard Negative contrast: For the hard negative `laboratory procedure`, the existing relations are `[measures_inv, assesses_effect_of_inv, affects_inv]`, which does not include `result_of_inv`.

**Rationale:** The `result_of` and `result_of_inv` relations are explicitly defined as inverses. The presence of one strongly implies the validity of the other. The high co-occurrence rate in the sample data confirms this is a primary structural feature of the graph.

### Pattern 3.2: Procedure or Measurement Entity

**Signal:** [Negative] — Entities representing procedures or measurements are designed to observe or diagnose phenomena, not to be the causal origin of underlying biological functions.

**Confidence:** [High] — This pattern provides a precise rule for excluding a specific class of incorrect candidates (e.g., `laboratory procedure`, `diagnostic procedure`) that are structurally and semantically distinct from valid causes.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, observable outgoing edge types.

**Verification Query:** Does the Tail have any outgoing edges with relation types `measures`, `diagnoses`, or `assesses_effect_of`?

**Where to Check:** The outgoing edges of the Tail candidate in the Entity Dictionary.

**Accept if:** The Tail has at least one outgoing edge with a relation type from the specified list.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): `- measures -> \`\_\_cell or molecular dysfunction\`` — Correct answer contrast: The entity `pathologic function` does not have outgoing edges like `measures` or `diagnoses`; its outgoing edges (`affects`, `result_of`, etc.) describe biological interactions, not diagnostic actions.

**Rationale:** The presence of outgoing relations like `measures` or `diagnoses` indicates the Tail's role in the knowledge graph is that of an action or tool for investigation. Such entities are not plausible causes for a fundamental `cell function` in the context of the `result_of` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Causal vs. Compositional Relationship

**Signal:** [Negative] — This pattern disqualifies candidates that are compositionally related to the Head (e.g., as a sub-process or a different level of abstraction) rather than being a distinct causal trigger.

**Confidence:** [Medium] — This requires domain knowledge to differentiate causal from compositional relationships, but it is effective at resolving ambiguity for candidates that look plausible based on purely structural signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biological standpoint, is the Tail entity better described as a sub-process, super-process, or a different level of abstraction of the Head entity, rather than a distinct causal event?

**Where to Apply:** Entity names and definitions, applying general biological knowledge about functional hierarchies.

**Accept if:** The Tail represents a function or process that is a component part or a different scale of the Head's function (e.g., a molecular process for a cellular Head, or a physiological system for which the Head is a component).

**Concrete Example:**
- For `[Negative]`: Principle: "Biological functions at different scales (e.g., molecular, cellular, physiological) are often compositionally related, not causally linked as separate events." — Hard Negative type: `physiologic function` is a hard negative for `cell function` because cell functions are the components that constitute physiologic functions. This is a part-whole/compositional relationship, not the kind of distinct cause-effect link that `result_of` represents in this KG. — Correct answer contrast: `injury or poisoning` is a distinct external event that can cause a change in `cell function`; it is not a component or a different scale of the function itself.

**Rationale:** The `result_of` relation in this dataset appears to model causality between distinct events or states, particularly from pathological or external triggers. It is not used for describing the normal internal composition or hierarchy of biological functions (e.g., how molecular functions constitute cell functions). This pattern uses domain knowledge to filter out candidates that are merely related by scale or composition, which other patterns might incorrectly favor.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply first to eliminate candidates that are clearly procedures or measurement activities.                |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to identify high-confidence candidates whose names indicate a pathological or abnormal process.      |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a strong, general-purpose signal; its presence greatly increases a candidate's likelihood.        |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Use as a tie-breaker for candidates that pass structural checks but are compositionally, not causally, related. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 is ranked first** because it is a highly precise negative filter. Identifying a candidate as a "procedure" is a near-certain disqualification and can prune the search space effectively.
- **Pattern 2.1 is ranked second** because it is a high-precision positive pattern. A keyword match for pathology is a very strong indicator of a correct answer and is more discriminative than the broader structural pattern.
- **Pattern 3.1 is ranked third** because while it has high recall for correct answers, its precision is lower (it also fires on many hard negatives). It is an excellent signal for boosting confidence but is less decisive on its own than the patterns ranked above it.
- **Pattern 4.1 is ranked last** because it is semantic and requires external domain knowledge, making it a fallback or tie-breaking mechanism. It is crucial for resolving cases where structural signals like Pattern 3.1 are misleading (e.g., distinguishing `pathologic function` from `physiologic function`).