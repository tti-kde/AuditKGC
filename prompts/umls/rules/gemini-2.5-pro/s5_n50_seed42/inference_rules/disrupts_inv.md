# Relation Analysis: `disrupts_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an agent, substance, or event that causes a disruption in the Head entity, which is a biological structure or process. This is the inverse of the `disrupts` relation, so `(Head, disrupts_inv, Tail)` is equivalent to `(Tail, disrupts, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Agent/Substance

**Signal:** [Positive] — The `disrupts` relation implies an actor (the Tail) and a target (the Head); the Tail's name should reflect this active role.

**Confidence:** [High] — This pattern effectively distinguishes active agents from passive structures or states, which are common hard negatives.

**Verification Type:** [Semantic] — This requires interpreting the entity name as a category (e.g., substance, factor, event vs. structure, state).

**Verification Query:** Does the Tail entity's name denote a substance, chemical, biological factor, or injurious event?

**Where to Look:** The Tail entity name.

**Accept if:** The name suggests an active agent, such as by containing keywords like "substance", "factor", "antibiotic", "vitamin", "hormone", "enzyme", "poison", "injury", or similar terms.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): "The name 'pharmacologic substance' clearly identifies an active agent capable of causing an effect." — Hard Negative contrast: "The name `anatomical abnormality` describes a passive state or condition, not an active agent that causes disruption."

**Rationale:** The semantics of `disrupts` require an agent that performs the action. Entity names that fall into categories like "substance," "factor," or "event" are strong candidates for this role, while names indicating "structure" or "state" are not.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Disruptor

**Signal:** [Positive] — If a candidate entity class is already known to disrupt other things in the knowledge graph, it is a strong candidate for disrupting the specific Head in the query.

**Confidence:** [High] — The presence of outgoing `disrupts` edges is direct structural evidence of the candidate's functional capability, which is highly correlated with correct answers.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the entity's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `disrupts` edge to any entity listed in its dictionary entry?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `- disrupts -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- disrupts -> 'gene or genome'` — Hard Negative contrast: The dictionary entry for `anatomical abnormality` shows no outgoing `disrupts` edges.

**Rationale:** This pattern verifies that the candidate belongs to a class of entities that can perform the `disrupts` action. It is a powerful filter that removes many hard negatives which are structurally passive (e.g., `body space or junction`, `anatomical abnormality`).

### Pattern 3.2: Tail is a Pathological State or Result

**Signal:** [Negative] — This pattern identifies candidates that are typically outcomes or effects of processes, rather than the initiating agents of disruption.

**Confidence:** [Medium] — This is a strong heuristic for identifying passive states, but some entities (like `injury or poisoning`) can be both an effect and a cause, requiring this signal to be weighed against others.

**Verification Type:** [Semantic] — It requires interpreting relation types like `causes_inv` and `result_of_inv` as indicators of being an "effect".

**Verification Query:** Is the Tail entity's graph neighborhood dominated by incoming edges indicating it is the result of other processes (e.g., `causes_inv`, `result_of_inv`)?

**Where to Check:** The Tail's neighbor list, particularly its top relations.

**Accept if:** The Tail's top relations include a significant number of incoming "result" or "causation" relations like `causes_inv`, `result_of_inv`, or `manifestation_of_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`congenital abnormality`): Its top relations are `causes_inv(25)` and `result_of_inv(17)`. — Correct answer contrast: The dictionary entry for `vitamin` does not show `causes_inv` or `result_of_inv` as top relations; it is primarily defined by what it does or what produces it.

**Rationale:** Entities that are primarily defined as the results of other conditions are pathological states. In the context of `disrupts`, these states are the conditions being created, not the active agents creating them. This pattern helps disqualify such entities.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biological Scale Mismatch

**Signal:** [Negative] — This pattern fires to disfavor a candidate when its typical level of biological action does not match the organizational level of the Head entity.

**Confidence:** [Medium] — This is a useful heuristic for fine-grained distinctions but relies on general domain knowledge that may have exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail an agent that typically acts at a much lower biological level of organization (e.g., molecular) than the Head (e.g., tissue, organ)?

**Where to Apply:** Compare the typical scope of action for the Tail's entity type with the organizational level of the Head entity, based on general biological knowledge.

**Accept if:** The Tail is an entity that acts at a molecular or cellular level (e.g., `enzyme`, `receptor`) and the Head is a higher-level entity like `tissue` or `organ`.

**Concrete Example:**
- For `[Negative]`: Principle: "Biological agents have characteristic scales of action (e.g., molecular, cellular, tissue)." — Hard Negative type: "`enzyme` is a hard negative for the head `tissue`. Enzymes are proteins that catalyze specific reactions at a molecular/cellular level. It is less plausible to say an enzyme directly disrupts a whole tissue." — Correct answer contrast: "`vitamin` is a correct answer for `tissue`. Vitamin deficiencies are known to cause tissue-level pathologies (e.g., scurvy affecting connective tissue), making the pairing plausible at this scale."

**Rationale:** This pattern captures implicit ontological reasoning about biological scale. It helps resolve ambiguity when multiple "active agent" candidates exist by penalizing pairings where the agent's scale of action is mismatched with the target's level of organization. It is particularly useful when structural and textual signals are not sufficient to distinguish between similar candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first to confirm the Tail is a functionally active disruptor. |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply to verify the Tail's type is an agent, not a structure/state. |
| 3    | 3.2        | [Negative] | [Medium]   | [Semantic]        | Apply to filter out candidates that are structurally positioned as results.  |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Use as a fallback to resolve ambiguity between otherwise valid agent types. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Pattern 3.1** is ranked first because it uses direct, deterministic structural evidence (`disrupts` edges) from the graph to verify the candidate's function. This is the most reliable positive signal.
-   **Pattern 2.1** is ranked second. It provides a fundamental semantic type check based on entity names. It is highly effective at eliminating broad categories of incorrect answers but is semantic rather than deterministic.
-   **Pattern 3.2** is ranked third. It provides a negative structural signal to identify entities that are "effects" rather than "causes." It is useful but ranked lower than the primary positive signals because it's more heuristic and has known exceptions.
-   **Pattern 4.1** is ranked last because it relies on general domain knowledge outside the provided graph data. It is essential for resolving fine-grained ambiguities that other patterns cannot, but it should only be used as a fallback when more direct evidence is inconclusive.