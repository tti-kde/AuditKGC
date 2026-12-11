# Relation Analysis: `occurs_in`

## 1. Basic Properties

**Core Meaning:** The Head (an event, process, or condition) takes place within the context, population, or broader process represented by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Demographic Group

**Signal:** [Positive] — This is a positive signal because many conditions and events are tracked by their occurrence within demographic cohorts.

**Confidence:** [Medium] — This pattern has good coverage for one major use of the relation, but it is not perfectly precise, as some hard negatives can also be groups.

**Verification Type:** [Deterministic] — This is a simple check of the entity's name for a specific suffix.

**Verification Query:** Does the Tail entity's name end with the word "group"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name ends with " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): "patient or disabled group" — Hard Negative contrast: The name of the hard negative `anatomical abnormality` does not end in "group".

**Rationale:** In epidemiological and medical contexts, conditions (`disease or syndrome`, `injury or poisoning`) are frequently described as occurring in specific populations. Entity names ending in "group" (e.g., `age group`, `population group`) are a strong, direct signal for this type of context.

### Pattern 2.2: Tail is a Conceptual Context

**Signal:** [Positive] — This is a positive signal for a specific subtype of the relation where a process occurs within an abstract framework.

**Confidence:** [High] — When this pattern applies, it is very reliable, as it identifies a distinct and less common usage of `occurs_in`.

**Verification Type:** [Deterministic] — This is a simple check of the entity's name for a specific suffix.

**Verification Query:** Does the Tail entity's name end with the word "concept"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name ends with " concept".

**Concrete Example:**
- For `[Positive]`: Correct answer (`temporal concept`): "temporal concept" — Hard Negative contrast: The name of the hard negative `organism function` from Sample 3 does not end in "concept".

**Rationale:** Biological or mental processes (like `cell function` or `mental process`) are often described as occurring within an abstract context, such as time. The `temporal concept` entity represents this, and its name is a highly specific indicator for this type of relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Context

**Signal:** [Positive] — This is a positive signal because it indicates the Tail entity is structurally positioned in the graph as a common context or container for events/processes.

**Confidence:** [High] — An entity's capacity to be a container for many different phenomena is a strong and generalizable indicator of its suitability as a Tail for `occurs_in`.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types in the Tail's neighbor list.

**Verification Query:** Does the Tail entity have at least one `occurs_in_inv` edge in its list of neighbors?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains one or more edges of the type `occurs_in_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): `- occurs_in_inv -> \`acquired abnormality\`` — Hard Negative contrast: The hard negative `anatomical abnormality` (from Sample 1) has no `occurs_in_inv` edges in its neighbor list.

**Rationale:** The `occurs_in_inv` relation signifies that something occurs *in* an entity. If a candidate Tail has many incoming `occurs_in_inv` edges, it means the graph already encodes it as a common setting, location, or context. This is a very strong structural clue that it is a valid Tail for this relation.

### Pattern 3.2: Structural Analogy of Context

**Signal:** [Positive] — This is a positive signal because it shows the Head entity type is already known to occur in contexts that are semantically similar to the candidate Tail.

**Confidence:** [High] — This pattern leverages existing graph structure to infer by analogy, which is a powerful form of reasoning. If a disease can occur in one type of group, it can likely occur in another.

**Verification Type:** [Semantic] — This requires comparing the semantic type of the candidate Tail with the types of existing neighbors, which is an act of interpretation.

**Verification Query:** Does the Head entity have an existing `occurs_in` edge to a neighbor that is semantically similar to the Tail candidate?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head has an edge `occurs_in -> X`, and entity `X` is of the same general type as the Tail candidate (e.g., both are demographic groups, or both are pathological processes).

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): The head `disease or syndrome` has an existing edge `- occurs_in -> \`age group\``. The candidate `family group` is semantically similar to `age group` (both are demographic groups). — Hard Negative contrast: For the same query, the hard negative `neoplastic process` is not semantically similar to `age group`.

**Rationale:** This pattern works on the principle of analogy. If an entity class (like `disease or syndrome`) is already known to occur in a certain type of context (like `age group`), it is highly probable that it can also occur in a similar context (like `population group` or `family group`).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Compatibility

**Signal:** [Positive] — This is a positive signal because the `occurs_in` relation typically connects entities from different, but compatible, semantic categories.

**Confidence:** [Medium] — This pattern provides a good "common sense" check and helps disambiguate cases, but it is less precise than direct structural or textual evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head-Tail pair fit one of the known semantic signatures for the `occurs_in` relation (e.g., condition-in-population, process-in-context, specific-pathology-in-general-pathology)?

**Where to Apply:** Entity names and definitions, to determine their semantic type.

**Accept if:** The Head and Tail entities match one of these patterns:
1. Head is a medical condition/event; Tail is a population, group, or location.
2. Head is a biological/mental process; Tail is an abstract context (e.g., time).
3. Head is a specific dysfunction/finding; Tail is a broader, containing disease or pathological process.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical conditions occur in populations." — Correct answer type: `population group` is a population where the condition `injury or poisoning` can occur. — Hard Negative contrast: `anatomical abnormality` is another medical condition, not a population, so it does not fit this semantic signature.

**Rationale:** This pattern captures the underlying logic of the `occurs_in` relation. It's not just about co-occurrence, but about a specific type of containment or contextualization. A condition occurs *in* a population, a process occurs *in* time, a specific finding occurs *in* a broader disease. This prevents illogical pairings, such as a population occurring in a disease.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always; checks if Tail is a valid "container" type. |
| 2    | 3.2        | [Positive]            | [High]     | [Semantic]        | Always; checks for analogous relations from the Head. |
| 3    | 2.2        | [Positive]            | [High]     | [Deterministic]   | When Tail name provides a clear "concept" signal. |
| 4    | 2.1        | [Positive]            | [Medium]   | [Deterministic]   | When Tail name provides a "group" signal. |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a fallback or confirmation using domain logic. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic structural check. An entity's established role as a "container" in the graph (evidenced by `occurs_in_inv` edges) is the strongest possible indicator of its suitability as a Tail.
- **Pattern 3.2** is ranked second. It is also a high-confidence structural pattern that uses analogical reasoning. It is slightly less precise than 3.1 because it requires a semantic similarity check, but it is extremely powerful when it fires.
- **Pattern 2.2** is ranked third because it is a deterministic textual pattern that is highly precise for the specific "process-in-concept" cases it covers. Its scope is narrow but its precision is very high.
- **Pattern 2.1** is ranked fourth. It is a useful and broad textual heuristic, but it is less precise than the structural patterns and 2.2, as "group" can sometimes appear in hard negatives.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it is the most abstract and serves as a final check on semantic plausibility. It is essential for cases where other signals are weak but is too general to be a primary discriminator.