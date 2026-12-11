# Relation Analysis: `diagnoses_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a medical condition, and the Tail is a method, procedure, or observation used to diagnose the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Diagnostic Method Naming Convention

**Signal:** [Positive] — The pattern identifies names corresponding to specific diagnostic methods or observations, which are the expected entity types for this relation.

**Confidence:** [High] — Naming conventions like "procedure", "sign", or "symptom" are strong indicators of an entity's role in the diagnostic process.

**Verification Type:** [Deterministic] — This is a direct keyword search on the entity's name.

**Verification Query:** Does the Tail's name contain "sign", "symptom", or "procedure", while not being the exact string "diagnostic procedure"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the keywords ("sign", "symptom", "procedure") and is not the specific name "diagnostic procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): "sign or **symptom**" — Hard Negative contrast: The name `diagnostic procedure` is explicitly excluded, and other hard negatives like `finding` or `laboratory or test result` do not contain the required keywords.
- For `[Positive]`: Correct answer (`laboratory procedure`): "laboratory **procedure**" — Hard Negative contrast: The name `diagnostic procedure` is explicitly excluded, and other hard negatives like `finding` or `laboratory or test result` do not contain the required keywords.

**Rationale:** This pattern captures the common entity types that perform a diagnosis: a specific procedure or an observable sign/symptom. It correctly excludes the overly general concept `diagnostic procedure` while accepting specific instances like `laboratory procedure`.

### Pattern 2.2: Is a Result, Not a Method

**Signal:** [Negative] — A "result" is the output of a diagnostic process, not the process itself. The relation `diagnoses` is performed by a method, not by its result.

**Confidence:** [High] — The distinction between a procedure and its result is fundamental in the medical domain and a reliable disqualifier.

**Verification Type:** [Deterministic] — This is a direct keyword search for "result" in the entity's name.

**Verification Query:** Does the Tail's name contain the word "result"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains the substring "result".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): "laboratory or test **result**" — Correct answer contrast: The names `sign or symptom` and `laboratory procedure` do not contain the word "result".

**Rationale:** Entities representing results (e.g., `laboratory or test result`) typically `indicate` a condition rather than `diagnose` it. This pattern correctly identifies and excludes these entities, which are common sources of confusion.

---

## 3. Structural Patterns

### Pattern 3.1: Lacks Diagnostic Capability

**Signal:** [Negative] — An entity cannot diagnose a condition if it is not modeled in the graph as being capable of diagnosing anything.

**Confidence:** [High] — The absence of any outgoing `diagnoses` edge is a strong indicator that the entity does not fit the semantic role of the Tail in a `(Tail, diagnoses, Head)` triple.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge type connected to the Tail.

**Verification Query:** Does the Tail have zero outgoing edges of the type `diagnoses`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's list of outgoing edges does not contain any `diagnoses -> ...` entries.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`finding`): The neighbor list for `finding` contains `evaluation_of`, `manifestation_of`, `associated_with`, etc., but no `diagnoses` edges. — Correct answer contrast: `sign or symptom` has `diagnoses -> acquired abnormality`, and `laboratory procedure` has `diagnoses -> acquired abnormality`.

**Rationale:** This pattern serves as a fundamental check. If an entity type is never the source of a `diagnoses` relation, it cannot be a valid answer for `diagnoses_inv`. This effectively filters out entities like `finding`, `laboratory or test result`, and `research activity`.

### Pattern 3.2: Overly General Concept

**Signal:** [Negative] — The relation prefers specific methods or observations over their abstract, general categories.

**Confidence:** [High] — If a candidate is a hypernym (a more general category) of another valid candidate, the more specific one is almost always the correct answer.

**Verification Type:** [Deterministic] — This pattern checks for specific incoming hierarchical edges (`isa`, `method_of`) from other plausible candidates.

**Verification Query:** Does the Tail have an incoming `isa` or `method_of` edge from another entity that has at least one outgoing `diagnoses` edge?

**Where to Check:** The Tail entity's neighbor list for `isa_inv` or `method_of_inv` edges. An `isa_inv -> X` edge on the Tail means `(X, isa, Tail)`.

**Accept if:** The Tail has an `isa_inv` or `method_of_inv` edge pointing to an entity that is known to have outgoing `diagnoses` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): `- method_of_inv -> \`laboratory procedure\`` (meaning `laboratory procedure` is a `method_of` `diagnostic procedure`). The entity `laboratory procedure` is a correct answer and has `diagnoses` edges. — Correct answer contrast: Neither `sign or symptom` nor `laboratory procedure` are hypernyms of other diagnostic methods in the sample data.

**Rationale:** This pattern is highly precise for resolving ambiguity between closely related entities. It correctly disqualifies general concepts like `diagnostic procedure` (which is a category for methods like `laboratory procedure`) and `finding` (which is a category for observations like `sign or symptom`).

### Pattern 3.3: Is an Actor, Not an Action

**Signal:** [Negative] — The relation seeks the method or action of diagnosis, not the actor who performs it.

**Confidence:** [High] — Distinguishing between an actor and the action they perform is a key semantic distinction. An entity that `performs` a diagnostic procedure is not the procedure itself.

**Verification Type:** [Deterministic] — This pattern checks for an outgoing `performs` edge, indicating the entity is an actor.

**Verification Query:** Does the Tail have an outgoing edge of type `performs`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's list of outgoing edges contains a `performs -> ...` entry.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group`): `- performs -> \`laboratory procedure\`` — Correct answer contrast: The entities `sign or symptom` and `laboratory procedure` do not have outgoing `performs` edges.

**Rationale:** This pattern correctly disqualifies entities representing actors (like `professional or occupational group`) who may carry out a diagnosis but are not the diagnostic method itself. The relation `diagnoses_inv` is about the "how" of diagnosis, not the "who".

---

## 4. General Knowledge Patterns

### Pattern 4.1: Diagnostic Modality Principle

**Signal:** [Positive] — This pattern formalizes the core meaning of the relation from a domain perspective.

**Confidence:** [Medium] — This requires some domain knowledge to apply correctly but provides a robust semantic check when textual or structural signals are ambiguous or absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a medical domain perspective, is the Tail a specific method, test, observation, or finding used in a clinical context to identify a disease or condition?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of general medical knowledge.

**Accept if:** The Tail can be classified as a specific diagnostic modality. This excludes abstract concepts (e.g., the process of diagnosis itself), actors (e.g., doctors), and outcomes (e.g., a test result).

**Concrete Example:**
- For `[Positive]`: Principle: "A medical diagnosis is established using specific tools, tests, or observations." — Correct answer type: A `laboratory procedure` is a type of test, and a `sign or symptom` is a type of observation; both are valid diagnostic modalities. — Hard Negative contrast: A `professional or occupational group` is an actor, not a modality. A `laboratory or test result` is an outcome, not a modality. `diagnostic procedure` is the abstract concept of the entire process, not a specific modality.

**Rationale:** This pattern captures the fundamental semantics of the `diagnoses` relation. It serves as a valuable fallback when entity names are non-standard or the local graph structure is sparse, allowing for reasoning based on the inherent nature of the entities involved.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; highest precision for excluding overly general candidates.   |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply; precisely distinguishes actors from actions.                 |
| 3    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; a fundamental check for an entity's diagnostic capability.   |
| 4    | 2.2        | [Negative] | [High]     | [Deterministic]   | High-precision check for names indicating a result, not a method.          |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | Strong positive signal when entity names follow standard conventions.      |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback or confirmation when other signals are weak/ambiguous. |

**Application order:** Apply patterns top-down. The negative structural patterns (3.2, 3.3, 3.1) are the most powerful and should be applied first to filter out invalid candidates. The textual patterns (2.2, 2.1) provide strong, complementary signals based on naming conventions. The General Knowledge pattern (4.1) is a semantic fallback.

**Priority rationale:**

- **Rank 1 (Pattern 3.2 - Overly General Concept):** This is ranked first because it resolves the most subtle and common type of error: choosing a general category (e.g., `diagnostic procedure`) over the correct specific instance (e.g., `laboratory procedure`). Its precision is extremely high.
- **Rank 2 (Pattern 3.3 - Is an Actor):** This is ranked second as it cleanly separates the "who" from the "how," another common point of confusion with very high precision.
- **Rank 3 (Pattern 3.1 - Lacks Diagnostic Capability):** This is a powerful and fundamental negative filter. Any candidate failing this check is almost certainly incorrect. It is ranked below 3.2 and 3.3 because those patterns resolve ambiguities among candidates that *do* have diagnostic capability.
- **Rank 4 (Pattern 2.2 - Is a Result):** This textual pattern is highly precise for disqualifying a specific, common type of hard negative (`laboratory or test result`) and complements the structural patterns.
- **Rank 5 (Pattern 2.1 - Diagnostic Method Name):** This positive textual pattern is effective for identifying correct candidates with clear naming, but it is ranked below the negative filters because disqualifying wrong answers is often more reliable than confirming right ones.
- **Rank 6 (Pattern 4.1 - GK Principle):** General knowledge is ranked last as it is less deterministic and serves as a final semantic check when the more concrete textual and structural signals are insufficient.