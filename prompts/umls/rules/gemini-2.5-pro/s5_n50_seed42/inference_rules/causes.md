# Relation Analysis: `causes`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a substance, organism, or material, brings about the Tail entity, which is a pathological condition, dysfunction, or abnormality.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Outcome Name

**Signal:** [Positive] — The pattern identifies candidates that are explicitly named as negative health outcomes, which are the expected effects for this relation.

**Confidence:** [High] — The names of entities in this knowledge graph are highly regular and descriptive of their class. The presence of these keywords is a very strong indicator of the entity's pathological nature.

**Verification Type:** [Semantic] — While based on keywords, the list represents the semantic category of "pathological condition," and a human would recognize synonyms not on the list.

**Verification Query:** Does the Tail's name contain any of the following keywords: "abnormality", "dysfunction", "disease", "syndrome", "poisoning", "pathologic", or "neoplastic"?

**Where to Look:** The entity name of the Tail candidate.

**Accept if:** The Tail's name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The name contains "disease" and "syndrome". — Hard Negative contrast: The name `laboratory procedure` does not contain any of these pathological keywords.

**Rationale:** The `causes` relation in this biomedical context links a causal agent to a negative health outcome. Entity names that explicitly state a pathological condition (e.g., disease, abnormality, dysfunction) are therefore highly likely to be correct tails.

### Pattern 2.2: Procedural Name

**Signal:** [Negative] — This pattern identifies candidates that are procedures or diagnostic tools, which are responses to conditions, not conditions themselves.

**Confidence:** [High] — The terms "procedure" and "diagnostic" are unambiguous indicators of an entity's role as a tool or method, which is incompatible with being a pathological effect caused by a substance or organism.

**Verification Type:** [Deterministic] — This is a direct keyword search for terms that disqualify a candidate.

**Verification Query:** Does the Tail's name contain the word "procedure" or "diagnostic"?

**Where to Look:** The entity name of the Tail candidate.

**Accept if:** The Tail's name contains either "procedure" or "diagnostic".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The name contains "procedure". — Correct answer contrast: The name `injury or poisoning` does not contain "procedure" or "diagnostic".

**Rationale:** A substance or organism `causes` a condition, not a medical procedure. Procedures are used to diagnose, treat, or study conditions. Therefore, any candidate named as a procedure is an invalid tail for this relation.

### Pattern 2.3: Normal Function Name

**Signal:** [Negative] — This pattern filters out candidates representing normal biological functions, as the `causes` relation implies a pathological or abnormal outcome.

**Confidence:** [Medium] — While generally reliable, some ambiguity can exist. However, in the context of the samples, it correctly identifies `organism function` as a hard negative. The exclusion of "dysfunction" and "pathologic" is crucial for precision.

**Verification Type:** [Deterministic] — The pattern relies on a specific keyword ("function") while excluding specific counter-keywords ("dysfunction", "pathologic").

**Verification Query:** Does the Tail's name contain the word "function" but NOT the words "dysfunction" or "pathologic"?

**Where to Look:** The entity name of the Tail candidate.

**Accept if:** The condition is met.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`organism function`): The name contains "function" but not "dysfunction" or "pathologic". — Correct answer contrast: The correct answer `pathologic function` contains "function" but is not filtered because it also contains "pathologic".

**Rationale:** The `causes` relation points to a negative or abnormal outcome. An entity representing a normal `organism function` is not a pathological state and is therefore an incorrect tail. This pattern distinguishes between normal functions and pathological ones like `pathologic function` or `cell or molecular dysfunction`.

---

## 3. Structural Patterns

### Pattern 3.1: Procedural Tail Signature

**Signal:** [Negative] — The presence of outgoing `diagnoses` or `measures` edges is a definitive structural marker that the candidate is a procedure or tool, not a condition.

**Confidence:** [High] — An entity that measures or diagnoses other entities is, by definition, a process or method. Such an entity cannot be the *effect* in a `causes` relationship. This is a highly precise exclusion criterion.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edge types, which is a binary check.

**Verification Query:** Does the Tail candidate have any outgoing `diagnoses` or `measures` edges to any other entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one outgoing `diagnoses` or `measures` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): `- diagnoses -> \`\_\_acquired abnormality\`` — Correct answer contrast: The entity `disease or syndrome` has no outgoing `diagnoses` or `measures` edges in its dictionary entry.

**Rationale:** This structural pattern reliably identifies entities that are diagnostic or laboratory procedures. These procedures are actions taken in response to a condition, not the condition itself. Therefore, they cannot be the tail of a `causes` relation.

### Pattern 3.2: Causable Entity Type

**Signal:** [Positive] — This pattern identifies candidates that are known to be effects in other causal relationships, indicating they are the right *type* of entity to be a tail for `causes`.

**Confidence:** [High] — If an entity is already recorded in the graph as being caused by something, it belongs to the class of "causable" things. This is a very strong positive signal.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific edge type (`causes_inv`) in the candidate's neighbor list.

**Verification Query:** Does the Tail candidate have at least one incoming `causes_inv` edge from any other entity?

**Where to Check:** The Tail candidate's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one `causes_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): `- causes_inv -> \`\_\_bacterium\`` — Hard Negative contrast: The `diagnostic procedure` entity has no `causes_inv` edges in its dictionary entry, indicating it is not a typical effect.

**Rationale:** The `causes_inv` relation marks an entity as an effect. A candidate that has been established as an effect of *any* cause is a very strong candidate for being the effect of the specific Head in the query. This pattern effectively identifies the correct semantic type for a tail.

### Pattern 3.3: `affects` Relation Co-occurrence

**Signal:** [Positive] — The `affects` relation indicates a direct interaction between the Head and Tail, which is often a precursor to or co-occurs with a causal relationship.

**Confidence:** [Medium] — While `affects` is a strong indicator of a relevant interaction, it is a broader relation than `causes`. It can fire on some hard negatives, making it less precise than other patterns, but it still provides a valuable positive signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge between the Head and Tail.

**Verification Query:** Does an `affects` edge exist between the Head and the Tail in either direction (i.e., `(Head, affects, Tail)` or `(Tail, affects, Head)`)?

**Where to Check:** The neighbor lists for both the Head and the Tail candidate.

**Accept if:** The Head's neighbor list contains an `affects -> Tail` edge, or the Tail's neighbor list contains an `affects -> Head` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome` in query `(lipid, causes, ?)`): The `lipid` entity dictionary entry contains: `- affects -> \`\_\_disease or syndrome\``. — Hard Negative contrast: In the same query, the hard negative `acquired abnormality` is not listed as being affected by `lipid` in `lipid`'s dictionary entry.

**Rationale:** If a substance (Head) is known to `affect` a condition (Tail), it is plausible that it also `causes` it. This pattern captures this strong contextual clue. The signal is bidirectional (`affects` or `affects_inv`) because the direction of the `affects` relation can vary, but the existence of the link itself is the key signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent-to-Pathology Principle

**Signal:** [Positive] — This pattern applies the fundamental biomedical principle that an external or internal agent can induce a pathological state.

**Confidence:** [Medium] — This is a core principle of toxicology and pathology, making it a reliable reasoning framework. Its confidence is medium only because applying it requires semantic interpretation of entity roles (agent vs. pathology), which can be less certain than direct structural or textual evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head an agent (e.g., substance, organism, chemical) and is the Tail a pathological condition (e.g., disease, disorder, abnormality)?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head can be classified as a causal agent and the Tail can be classified as a negative health outcome or pathological state.

**Concrete Example:**
- For `[Positive]`: Principle: "Exogenous or endogenous agents can disrupt normal physiology, leading to disease or dysfunction." — Correct answer type: An entity like `disease or syndrome` represents a clear pathological state. — Hard Negative contrast: An entity like `diagnostic procedure` represents a medical intervention or action, not a pathological state induced by an agent.

**Rationale:** This pattern formalizes the core domain knowledge underlying the `causes` relation. It serves as a robust fallback when specific textual keywords or structural links are absent. It helps distinguish valid pathological outcomes from other related concepts like procedures, normal functions, or abstract processes that are common hard negatives.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are clearly procedures.   |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to filter candidates with procedural names.                          |
| 3    | 2.3        | [Negative] | [Medium]   | [Deterministic]   | Apply to filter out candidates representing normal, non-pathological functions. |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to strongly favor candidates that are a known effect type in the KG. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to favor candidates with explicitly pathological names.              |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a secondary positive signal if a direct `affects` link exists.      |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to confirm the fundamental agent-pathology relationship.  |

**Application order:** Apply patterns top-down. The high-precision negative patterns (3.1, 2.2, 2.3) should be used first to prune the candidate list. Then, the high-confidence positive patterns (3.2, 2.1) should be used to identify the most likely candidates. The lower-ranked patterns (3.3, 4.1) serve as confirmation or as tie-breakers when stronger signals are absent or conflicting.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This structural negative pattern is ranked first because it is the most precise and reliable filter. An entity that `measures` or `diagnoses` is definitively a procedure, not a condition.
- **Rank 2 (Pattern 2.2):** This textual negative pattern is nearly as precise as 3.1 and provides similar filtering based on entity names.
- **Rank 3 (Pattern 2.3):** This negative pattern is also highly precise for what it targets (`organism function`), correctly distinguishing normal from pathological states.
- **Rank 4 (Pattern 3.2):** This is the strongest positive structural signal. An entity having a `causes_inv` edge is direct evidence of it being the correct semantic type (an effect), making it a top-tier candidate.
- **Rank 5 (Pattern 2.1):** This textual pattern is highly effective due to the regular naming conventions in the dataset. It's ranked just below the `causes_inv` structural pattern because structure confirms the entity's role in the graph more directly than its name.
- **Rank 6 (Pattern 3.3):** The `affects` co-occurrence is a good signal but is broader than `causes`, occasionally firing on hard negatives. It's a useful but less definitive signal than the higher-ranked patterns.
- **Rank 7 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the most abstract. It provides a crucial semantic check but should be used as a fallback when more concrete, KG-observable evidence is unavailable or ambiguous.