# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** The Head and Tail entities represent words that are derivationally related, meaning they share a common root but belong to different grammatical categories (e.g., a noun and a verb like 'painter' and 'paint') or have a close semantic origin.

---

## 2. Textual Patterns

### Pattern 2.1: Different Part-of-Speech Tags

**Signal:** [Positive] — This relation almost always connects words from different grammatical classes (e.g., noun to verb), so matching parts-of-speech is a strong negative indicator.

**Confidence:** [High] — This pattern holds true for all correct examples in the sample data and effectively filters a significant number of hard negatives that are of the same word class as the head.

**Verification Type:** [Deterministic] — The part-of-speech tag is explicitly encoded in the entity name format (`_NN_`, `_VB_`, etc.) and can be checked with a simple string comparison.

**Verification Query:** Do the Head and Tail entity names have different part-of-speech tags (the text between the underscores)?

**Where to Look:** The `_XX_` suffix in the entity names (e.g., `__painter_NN_1`, `__paint_VB_1`).

**Accept if:** The part-of-speech tag of the Head is different from the part-of-speech tag of the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__paint_VB_1`): The Head `__painter_NN_1` has tag `_NN_` and the Tail `__paint_VB_1` has tag `_VB_`. The tags are different. — Hard Negative contrast: The hard negative `__painting_NN_2` has tag `_NN_`, which is the same as the Head's tag.

**Rationale:** Derivational morphology is the process of forming a new word from an existing word, typically by changing its word class. This pattern directly captures the linguistic nature of this relation.

### Pattern 2.2: Shared Root Word

**Signal:** [Positive] — Derivationally related words often share a common lexical root.

**Confidence:** [Medium] — This is a very common and strong signal, but not universal. Some valid pairs, like `__empty_VB_1` and `__voidance_NN_1`, do not share a name root but are related semantically.

**Verification Type:** [Deterministic] — This can be checked by comparing the string stems of the Head and Tail names.

**Verification Query:** Does the root word of the Head's name appear as a substring in the Tail's root word, or vice-versa?

**Where to Look:** The entity names, ignoring the `__` prefix and `_XX_Y` suffix.

**Accept if:** The root of one name is a substring of the other (e.g., 'paint' is a substring of 'painter').

**Concrete Example:**
- For `[Positive]`: Correct answer (`__paint_VB_1`): The root "paint" is a substring of the Head's root "painter" (`__painter_NN_1`). — Hard Negative contrast: The root of hard negative `__fresco_VB_1` is "fresco", which has no overlap with "painter".

**Rationale:** This pattern identifies the most common form of derivational relationship where words are built upon a shared stem. Its main weakness is handling suppletive forms or semantic-only derivations.

### Pattern 2.3: Semantic Definition Similarity

**Signal:** [Positive] — Even when names differ, the definitions of derivationally related forms describe the same core concept from different grammatical perspectives (e.g., an action vs. the result of that action).

**Confidence:** [Medium] — This is a powerful pattern for catching cases that name-based methods miss, but it relies on semantic interpretation which can be less precise than deterministic string matching.

**Verification Type:** [Semantic] — Determining if two definitions describe the same core concept requires understanding their meaning, not just matching keywords.

**Verification Query:** Does the definition of the Head describe a concept, action, or state that is semantically equivalent to the concept described in the Tail's definition?

**Where to Look:** The "Description" field for both the Head and Tail entities.

**Accept if:** The definitions are semantically close or one defines an action/agent while the other defines the corresponding state/result.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__voidance_NN_1`): Its definition is "the act of removing the contents of something". The Head `__empty_VB_1` has the definition "make void or empty of contents". These describe the same core action. — Hard Negative contrast: The hard negative `__filling_NN_6` has the definition "the act of filling something", which is the semantic opposite of emptying.

**Rationale:** This pattern serves as a crucial fallback when purely lexical signals (like shared root words) are absent. It correctly identifies pairs like (`__empty_VB_1`, `__voidance_NN_1`) by focusing on the underlying meaning.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relation Check

**Signal:** [Positive] — The `_derivationally_related_form` relation is frequently symmetric in the knowledge graph.

**Confidence:** [High] — If the Tail entity already has a `_derivationally_related_form` edge pointing back to the Head, it is almost certainly a correct answer. This is the strongest and most reliable signal available.

**Verification Type:** [Deterministic] — This is a direct lookup of a specific edge in the graph.

**Verification Query:** Does the Tail have a `_derivationally_related_form` edge pointing back to the Head?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The Tail's neighbor list contains the entry `_derivationally_related_form -> \`\_\_Head_entity_name\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__paint_VB_1`): The dictionary entry for `__paint_VB_1` shows the edge `- _derivationally_related_form -> \`\_\_painter_NN_1\``, which points back to the head of the query. — Hard Negative contrast: The dictionary entry for the hard negative `__paint_VB_2` does not contain an edge `_derivationally_related_form -> \`\_\_painter_NN_1\``.

**Rationale:** The presence of the symmetric edge is explicit confirmation of the relationship in the graph. While not all valid pairs might have this explicitly stored, its presence is a near-perfect predictor.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of structural and textual patterns provides strong, observable signals that are sufficient for this relation. The linguistic nature of the relation is well-captured by part-of-speech tags, root word matching, and definition analysis, making abstract general knowledge reasoning unnecessary.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A positive hit is a near-certain answer.               |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply as a strong filter. Candidates with the same POS are very unlikely.  |
| 3    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to candidates that pass 2.1. Good signal for common derivations.      |
| 4    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when name-based patterns (2.2) fail or are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most precise signal. Checking for an existing symmetric edge is a direct verification with almost no chance of a false positive.
- **Pattern 2.1** is ranked second. It is a highly reliable, deterministic filter based on the fundamental linguistic principle of this relation (changing word class). It effectively prunes the search space.
- **Pattern 2.2** is ranked third. It is a strong heuristic that covers many cases but is ranked below 2.1 because it has known exceptions (e.g., semantic derivations without shared roots), making it slightly less reliable as a universal rule.
- **Pattern 2.3** is ranked last. While crucial for handling exceptions to name-based patterns, it is semantic and thus more computationally expensive and potentially less precise than the deterministic patterns. It serves as the final check for candidates that are plausible but not confirmed by stricter rules.