# Relation Analysis: `co-occurs_with`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity are processes, functions, or conditions that are observed to happen at the same time or in conjunction with each other.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Type Match (Function/Process)

**Signal:** [Positive] — This relation typically connects entities of similar semantic types, specifically biological functions and processes.

**Confidence:** [Medium] — This pattern identifies a class of plausible candidates but is not sufficient on its own, as some hard negatives also match this type.

**Verification Type:** [Deterministic] — This is a check for a specific suffix in the entity name.

**Verification Query:** Does the Tail entity's name end with the word "function" or "process"?

**Where to Look:** The suffix of the Tail entity's name.

**Accept if:** The Tail entity name ends with "function" or "process".

**Concrete Example:**
- For `[Positive]`: Correct answer (`physiologic function`): "physiologic function" — Hard Negative contrast: The name `health care activity` does not end in "function" or "process".

**Rationale:** The sample data shows that for a `mental process` (Head), all correct answers are types of biological functions (`physiologic function`, `molecular function`, etc.). This suggests that `co-occurs_with` connects entities within the same broad semantic category of biological function/process.

### Pattern 2.2: Disqualifying Semantic Type (Non-Function/Process)

**Signal:** [Negative] — The relation connects intrinsic biological processes/functions, not external activities, structural states, or pathological events.

**Confidence:** [High] — The presence of these keywords strongly indicates a different semantic category that is inconsistent with the observed `co-occurs_with` pairings.

**Verification Type:** [Deterministic] — This is a check for specific keywords within the entity name.

**Verification Query:** Does the Tail entity's name contain the words "abnormality", "injury", "poisoning", or "activity"?

**Where to Look:** The full name of the Tail entity.

**Accept if:** The Tail entity name contains any of the specified disqualifying keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): "anatomical abnormality" — Correct answer contrast: The name `physiologic function` does not contain any of the disqualifying keywords.

**Rationale:** Hard negatives like `health care activity`, `anatomical abnormality`, and `injury or poisoning` represent different kinds of concepts (interventions, structures, and pathological events, respectively) than the `mental process` head. This pattern acts as a strong filter to exclude semantically incompatible candidates.

---

## 3. Structural Patterns

### Pattern 3.1: High Common Neighbor Overlap

**Signal:** [Positive] — Entities that co-occur are often involved in the same broader biological and pathological contexts, resulting in a high degree of shared neighbors in the graph.

**Confidence:** [Medium] — A high Jaccard score is a strong indicator of relatedness, but it does not distinguish between correct answers and the most similar hard negatives.

**Verification Type:** [Semantic] — The Jaccard score is a continuous value, and the threshold for "high" is interpretive.

**Verification Query:** Is the Jaccard similarity of the 1-hop neighborhoods of the Head and the Tail entity greater than 0.6?

**Where to Check:** The common neighbor overlap statistics provided in the sample data.

**Accept if:** The Jaccard similarity score is high (e.g., > 0.6).

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell function`): "Common Neighbor Overlap (Jaccard): 0.735" — Hard Negative contrast: For `health care activity`, the Jaccard score is only 0.228, indicating a much weaker contextual overlap.

**Rationale:** Two functions or processes that co-occur are likely to be affected by the same diseases, result in similar dysfunctions, and be studied in similar experimental models. This shared context is reflected as a high number of common neighbors in the knowledge graph.

### Pattern 3.2: Existence of Other Relations

**Signal:** [Positive] — If two biological processes co-occur, they are often related in other fundamental ways (e.g., one affects the other, one is part of the other), leading to other direct edges between them in the graph.

**Confidence:** [High] — The complete absence of any other direct relationship is a strong sign that two entities are unrelated and thus unlikely to co-occur.

**Verification Type:** [Deterministic] — This is a binary check for the presence or absence of any edge between the two entities.

**Verification Query:** Does at least one direct relation of any type already exist between the Head and the Tail entity?

**Where to Check:** The "Existing relations with Head" list for the candidate Tail entity.

**Accept if:** The list of existing relations is not empty.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organ or tissue function`): "Existing relations with Head: [result_of, affects, precedes_inv, result_of_inv, affects_inv]" — Hard Negative contrast: For `health care activity`, there are no existing relations with the head.

**Rationale:** The `co-occurs_with` relation often exists alongside a rich web of other connections. Its absence suggests the entities operate in separate domains. This pattern effectively filters out candidates that are contextually distant from the head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Avoid Tautological/Hypernymic Relationship

**Signal:** [Negative] — An entity does not "co-occur" with its own broader category; this would be a redundant, tautological statement.

**Confidence:** [High] — This is a strong ontological principle. Co-occurrence implies a relationship between two distinct but related peers, not between an instance and its class.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain knowledge perspective, is the Tail entity a direct superclass or an all-encompassing category that contains the Head entity?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biological ontology.

**Accept if:** The Tail represents a broader category that the Head is an instance of (e.g., "process" is an instance of "organism function").

**Concrete Example:**
- For `[Negative]`: Principle: "Co-occurrence requires two distinct phenomena; a phenomenon does not co-occur with its own superclass." — Hard Negative type: `organism function` is a broad superclass that includes `mental process` as one of its types. The relationship is hierarchical (`isa`), not peer-level (`co-occurs_with`). — Correct answer contrast: `cell function` is a component or parallel process to a `mental process`, not its superclass.

**Rationale:** This pattern addresses cases where a candidate is semantically too broad or general. The `co-occurs_with` relation is for parallel phenomena. A candidate like `organism function` is not parallel to `mental process`; it is the category that `mental process` belongs to.

### Pattern 4.2: Distinguish Dynamic Process from Static Blueprint

**Signal:** [Negative] — `co-occurs_with` connects dynamic, contemporaneous processes, not a dynamic process with its underlying, static "blueprint" or potential.

**Confidence:** [High] — This pattern distinguishes between processes that happen in real-time together versus a process and its foundational, but not contemporaneous, basis.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain knowledge perspective, does the Tail represent an underlying potential or blueprint (like genetics) rather than a dynamic function that unfolds in time alongside the Head?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biological causality and temporality.

**Accept if:** The Tail represents a foundational or causal blueprint for function, rather than the function-in-action itself.

**Concrete Example:**
- For `[Negative]`: Principle: "Co-occurrence implies contemporaneous action; it does not link a real-time process to its underlying genetic potential." — Hard Negative type: `genetic function` refers to the genetic code and its expression, which is the basis for all functions but is better described as a preceding cause or a standing condition, not a co-occurring peer process to a `mental process`. — Correct answer contrast: `physiologic function` is a dynamic process that happens in real-time, concurrently with a `mental process`.

**Rationale:** This pattern provides the fine-grained distinction needed to separate the most difficult hard negatives. While `genetic function` is fundamentally related to `mental process`, the relationship is more causal or foundational (`result_of`, `precedes`) rather than the contemporaneous relationship implied by `co-occurs_with`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Deterministic]   | First, to eliminate candidates of a clearly incorrect semantic type.       |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | To eliminate candidates that are tautological hypernyms of the head.       |
| 3    | 4.2        | [Negative] | [High]     | [Semantic]        | To eliminate candidates that are foundational blueprints, not peer processes. |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | To check for general relatedness; absence is a strong negative signal.     |
| 5    | 3.1        | [Positive] | [Medium]   | [Semantic]        | As a general signal of contextual similarity for remaining candidates.      |
| 6    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | As a final confirmation that the candidate belongs to the expected class.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2):** This is the most precise and deterministic filter. It removes semantically incompatible candidates based on simple keyword matching, cleaning up the candidate pool significantly.
- **Rank 2 & 3 (Patterns 4.1, 4.2):** These high-confidence General Knowledge patterns are ranked next because they resolve the ambiguity between correct answers and the most difficult hard negatives (`organism function`, `genetic function`) that share strong textual and structural similarities. They are highly precise negative filters.
- **Rank 4 (Pattern 3.2):** The absence of any other relation is a very strong negative signal. It's ranked after the more specific negative filters because it's a more general check for relatedness.
- **Rank 5 & 6 (Patterns 3.1, 2.1):** These are positive, medium-confidence patterns. They are good for identifying a broad set of plausible candidates but lack the precision to make the final selection. They are best used as confirmatory signals for candidates that have already passed the higher-ranked negative filters.