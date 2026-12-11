# Relation Analysis: `result_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a consequence, outcome, or effect of the Tail entity; the Tail is a cause or originator of the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Conceptual Entity Origin

**Signal:** [Positive] — This pattern identifies the creation of abstract concepts, which is a distinct and reliable subtype of the `result_of` relation.

**Confidence:** [High] — The samples show this is a highly specific and accurate pattern for non-biological entities, distinguishing them from the more common biological causality.

**Verification Type:** [Semantic] — It requires identifying the semantic type of the Head and Tail entities (conceptual vs. cognitive process).

**Verification Query:** Is the Head entity a conceptual or spatial entity, and is the Tail entity a mental or cognitive process?

**Where to Look:** Head and Tail entity names and definitions, and any `isa` relationships.

**Accept if:** The Head entity is identified as a `spatial concept`, `idea or concept`, or similar abstract type, and the Tail entity is identified as a `mental process` or involves cognition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental process`): For the query (`body location or region`, `result_of`, ?), the Head `body location or region` is an `isa -> spatial concept`. The Tail `mental process` is defined via "Cognition". The classification of the body into regions is a result of a mental process. — Hard Negative contrast: Hard negatives for this query, like `molecular function` or `natural phenomenon or process`, are physical/biological processes, not cognitive ones, and are thus inappropriate causes for a conceptual entity.

**Rationale:** Abstract concepts, classifications, and spatial regions (as concepts) do not have physical causes; they are the result of mental processes like observation, categorization, and definition. This pattern isolates this specific type of causality.

### Pattern 2.2: Pathological Cause

**Signal:** [Positive] — Pathological states, events, or processes are a common and direct cause of other biological phenomena.

**Confidence:** [Medium] — This pattern has high recall, covering many correct answers. However, its precision is medium as some pathological entities can be effects or co-occurrent states rather than direct causes, leading to some false positives (as seen in hard negatives).

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity's name.

**Verification Query:** Does the Tail entity's name contain a keyword indicating a pathology, abnormality, or injury?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains "abnormality", "dysfunction", "disease", "syndrome", "injury", "poisoning", "pathologic", or "neoplastic".

**Concrete Example:**
- For `[Positive]`: Correct answer (`acquired abnormality`): For the query (`cell function`, `result_of`, ?), the candidate `acquired abnormality` contains the keyword "abnormality". — Hard Negative contrast: The hard negative `physiologic function` does not contain any of the specified pathological keywords.

**Rationale:** In a biomedical context, a `result_of` relationship often describes how a normal function or state (the Head) is altered by a pathological condition or event (the Tail). Entity names in this knowledge graph frequently use these suffixes to denote the entity's type, making this a reliable signal.

### Pattern 2.3: Procedural/Activity Cause

**Signal:** [Positive] — Human-performed activities and procedures are events that can directly cause outcomes, particularly changes in a patient's condition.

**Confidence:** [Medium] — This pattern is effective for identifying iatrogenic (medically-induced) causes for conditions. Its confidence is medium because the validity of this pattern is highly dependent on the Head entity (see Pattern 4.1).

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity's name.

**Verification Query:** Does the Tail entity's name end with the word "procedure" or "activity"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with "procedure" or "activity".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): For the query (`mental or behavioral dysfunction`, `result_of`, ?), the candidate `health care activity` ends with "activity". — Hard Negative contrast: For the same query, the hard negative `organism function` does not end in "procedure" or "activity".

**Rationale:** Medical procedures and other health care activities are interventions that, by their nature, are intended to cause effects. They are therefore plausible candidates for the `Tail` in a `result_of` relation, especially when the `Head` is a condition that could be affected by such an intervention.

### Pattern 2.4: General Phenomenon/Process Cause

**Signal:** [Positive] — This is a general-purpose pattern to identify causal entities that are described as processes or phenomena but are not explicitly pathological or procedural.

**Confidence:** [Low] — This pattern acts as a broad-coverage fallback. Its confidence is low because the keywords are very general and can match many entities that are not plausible causes.

**Verification Type:** [Deterministic] — This pattern relies on a straightforward keyword match in the entity's name.

**Verification Query:** Does the Tail entity's name contain the word "phenomenon", "process", "effect", or "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains "phenomenon", "process", "effect", or "behavior".

**Concrete Example:**
- For `[Positive]`: Correct answer (`environmental effect of humans`): For the query (`cell function`, `result_of`, ?), the candidate `environmental effect of humans` contains the keyword "effect". — Hard Negative contrast: The hard negative `molecular function` does not contain any of these general causal keywords (as "function" is handled by other patterns).

**Rationale:** Entities named as a "process" or "phenomenon" are, by definition, events or series of actions that unfold over time and can lead to results. This pattern captures these explicitly named causal agents when more specific patterns do not apply.

---

## 3. Structural Patterns

N/A

The `result_of` relation in this dataset appears to be used for complex feedback loops where `(A, result_of, B)` and `(B, result_of, A)` can both exist (e.g., between functions at different biological scales). This makes simple structural patterns based on inverse relations or path-finding unreliable. The primary discriminative signals are found in the textual names, which serve as strong type indicators.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatched Scope of Causality

**Signal:** [Negative] — This pattern provides evidence against a candidate by identifying a mismatch in the causal scope between the Head and Tail.

**Confidence:** [High] — When it applies, this is a strong negative signal. A fundamental biological process is defined by its intrinsic biological drivers, not by external, complex human activities.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a fundamental, low-level biological function, and is the Tail a high-level, external human activity or procedure?

**Where to Apply:** Compare the semantic types of the Head and Tail. Look for Heads like `cell function` or `molecular function` and Tails like `diagnostic procedure`, `laboratory procedure`, or `health care activity`.

**Accept if:** The Head entity represents a basic biological function, and the Tail entity represents a complex, external intervention like a medical procedure.

**Concrete Example:**
- For `[Negative]`: Principle: "Basic biological functions are caused by other biological phenomena, not by complex external procedures." — Hard Negative type: In the query (`cell function`, `result_of`, ?), candidates like `laboratory procedure` and `diagnostic procedure` are correctly identified as unlikely causes. A lab procedure does not cause "cell function" in general; it might cause a specific *change* or *dysfunction*, but not the fundamental process itself. — Correct answer contrast: For a query with a Head like `mental or behavioral dysfunction`, a `diagnostic procedure` is a plausible cause (e.g., via injury or error), so the pattern correctly does not fire.

**Rationale:** This pattern leverages domain knowledge about the appropriate levels of abstraction for causality. It prevents the system from making nonsensical inferences, such as a medical test causing the existence of cellular biology, and provides a crucial filter for candidates generated by broader patterns like 2.3.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Head is an abstract or conceptual entity.                         |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | When the Head is a basic function and the Tail is a procedure/activity.    |
| 3    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | For any query, to identify pathological causes.                            |
| 4    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | For any query, to identify procedural/activity-based causes.               |
| 5    | 2.4        | [Positive] | [Low]      | [Deterministic]   | As a fallback to identify general processes/phenomena as causes.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it handles a very distinct and high-precision case (conceptual causality) that is separate from the more common and ambiguous biological causality.
- **Pattern 4.1** is ranked second. As a high-confidence negative pattern, it is extremely valuable for pruning the candidate space early, especially for candidates generated by the lower-ranked Pattern 2.3. Applying it early prevents incorrect inferences.
- **Pattern 2.2** is ranked third as it is the most common and reliable positive pattern for biological causality, identifying pathological states as causes.
- **Pattern 2.4** is ranked fourth. It is another strong positive signal but is more context-dependent than 2.2, as its candidates are subject to being filtered by the higher-ranked Pattern 4.1.
- **Pattern 2.4** is ranked last. It is a low-confidence, broad-coverage pattern intended as a final fallback when more specific signals from entity names (like "abnormality" or "procedure") are absent.