# Relation Analysis: `_also_see_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a concept that is semantically related to the Tail, often as a synonym or near-synonym, such that the Tail's entry suggests "also seeing" the Head for related information.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Keywords in Definitions

**Signal:** [Positive] — Shared specific terminology between definitions is a strong indicator of the direct semantic relationship that `_also_see` captures.

**Confidence:** [High] — This pattern is highly precise because it relies on specific, non-generic word overlap, which is a direct reflection of synonymy or close conceptual mapping.

**Verification Type:** [Deterministic] — This is a check for the presence of identical strings (keywords) in both definitions.

**Verification Query:** Does the Head's definition contain significant non-stopword keywords (nouns, verbs, adjectives) that also appear in the Tail's definition?

**Where to Look:** The full text of the Head's and Tail's definitions.

**Accept if:** There is an overlap of one or more significant, non-stopword keywords between the two definitions.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__undetermined_JJ_2`): "Head (`__uncertain_JJ_2`) definition: 'not **established** beyond doubt; still undecided or **unknown**'. Tail (`__undetermined_JJ_2`) definition: 'not precisely determined or **established**; not fixed or **known** in advance'. They share variants of 'establish' and 'know'." — Hard Negative contrast: "The definition for `__complex_JJ_1` ('complicated in structure; consisting of interconnected parts') shares no significant keywords with the Head's definition."

**Rationale:** The `_also_see` relation connects semantically close concepts. A direct and reliable signal for this is when their formal definitions use the same specific terminology to describe the concept, beyond common stopwords.

### Pattern 2.2: Shared Negative Prefix

**Signal:** [Positive] — The presence of a shared morphological feature, like a negative prefix, suggests the entities belong to a similar conceptual class.

**Confidence:** [Medium] — This is a useful heuristic for concepts related to negation or absence, but it's not universally applicable and many unrelated words can share a prefix.

**Verification Type:** [Deterministic] — This pattern checks for a specific string prefix in the entity names.

**Verification Query:** Does the Tail entity's base name start with a negative prefix (e.g., 'un-', 'in-') if the Head entity's base name also starts with one?

**Where to Look:** The entity names of the Head and Tail, ignoring the part-of-speech suffix.

**Accept if:** Both the Head and Tail entity names (e.g., 'uncertain', 'undetermined') begin with a prefix from the same class, such as negative prefixes.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__undetermined_JJ_2`): "Head name is `uncertain` (starts with 'un-'). Tail name is `undetermined` (starts with 'un-')." — Hard Negative contrast: "The hard negative `__complex_JJ_1`'s name does not start with a negative prefix, unlike the Head `uncertain`."

**Rationale:** For concepts expressing negation, lack, or opposition, synonyms and closely related terms often share the same morphological structure, including the type of negative prefix used. This provides a quick, if not perfectly reliable, filter.

---

## 3. Structural Patterns

### Pattern 3.1: Semantic Similarity of Derivational Forms

**Signal:** [Positive] — This pattern suggests that if the noun forms (or other derivations) of two adjectives are synonyms, the adjectives themselves are likely to be synonyms.

**Confidence:** [High] — This pattern leverages a different, often more canonical, part of the graph (`_derivationally_related_form` links to nouns) to confirm the semantic relationship, making it a robust signal.

**Verification Type:** [Semantic] — It requires assessing the semantic similarity of the neighbor nodes, not just their existence.

**Verification Query:** Do the Head and the Tail each have an outgoing `_derivationally_related_form` edge to entities that are themselves semantically similar or synonymous?

**Where to Check:** The neighbors of the Head and Tail that are connected by the `_derivationally_related_form` relation.

**Accept if:** The Head has a neighbor `N_H` via `_derivationally_related_form`, the Tail has a neighbor `N_T` via `_derivationally_related_form`, and `N_H` and `N_T` are semantically similar (e.g., based on their names).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__undetermined_JJ_2`): Head `__uncertain_JJ_2`: `- _derivationally_related_form -> \`\_\_uncertainty_NN_1\``. Tail `__undetermined_JJ_2`: `- _derivationally_related_form -> \`\_\_indetermination_NN_1\``. The neighbor names "uncertainty" and "indetermination" are strong synonyms. — Hard Negative contrast: The hard negative `__indistinct_JJ_1` has a neighbor `- _derivationally_related_form -> \`\_\_softness_NN_8\``. The names "uncertainty" and "softness" are not semantically related.

**Rationale:** Concepts linked by `_also_see` are often in the same semantic field. This relatedness frequently extends to their derivational forms (e.g., the noun form of an adjective). Checking for synonymy between these derivational neighbors provides an alternative and powerful path for confirming the relationship.

### Pattern 3.2: Synonym of an `_also_see` Neighbor (Triangle Closing)

**Signal:** [Positive] — This pattern implements a "friend of a friend" logic; if the Tail is related to an entity Z, and Z is a synonym for the Head, it's likely the Tail is also related to the Head.

**Confidence:** [Medium] — This relies on an existing `_also_see` link on the candidate and a semantic check, which can be less reliable than direct comparison. The quality of the signal depends on the density and accuracy of existing `_also_see` links.

**Verification Type:** [Semantic] — Requires assessing the synonymy between the Head and the Tail's neighbor.

**Verification Query:** Does the Tail have an outgoing `_also_see` edge to an entity `Z` which is a synonym of the Head?

**Where to Check:** The `_also_see` neighbors of the Tail, and the definitions of the Head and that neighbor `Z`.

**Accept if:** The Tail has an edge `(Tail, _also_see, Z)` and the entity `Z` is a strong synonym of the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__undetermined_JJ_2`): The Tail `__undetermined_JJ_2` has an edge `- _also_see -> \`\_\_inconclusive_JJ_1\``. The entity `__inconclusive_JJ_1` ("not conclusive; not putting an end to doubt or question") is a strong synonym of the Head `__uncertain_JJ_2` ("not established beyond doubt; still undecided or unknown"). — Hard Negative contrast: The hard negative `__indefinite_JJ_1` has a neighbor `- _also_see -> \`\_\_indistinct_JJ_1\``. The concept "indistinct" is not as close a synonym to "uncertain" as "inconclusive" is.

**Rationale:** In a semantic graph, `_also_see` links often form dense clusters of related concepts. This pattern checks for a triangle closing `(Tail, Z, Head)`, where the `(Tail, Z)` edge exists and the `(Z, Head)` relationship is inferred via synonymy. This is a common structural motif in semantic networks.

---

## 4. General Knowledge Patterns

N/A

The `_also_see` relation is fundamentally about lexical and semantic relationships internal to the language model represented by the graph. The provided textual and structural patterns, which rely on analyzing definitions, morphology, and graph structure, are sufficient to capture this internal logic. External general knowledge is not required, as the necessary "knowledge" is about synonymy, which is already the basis for the semantic verification steps in the patterns above.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; a definitive signal for synonymy.                      |
| 2    | 3.1        | [Positive]            | [High]     | [Semantic]        | Apply when Pattern 2.1 fails or is ambiguous; a very strong secondary check. |
| 3    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | Use as a filter when candidates have existing `_also_see` links.           |
| 4    | 2.2        | [Positive]            | [Medium]   | [Deterministic]   | Use as a low-cost, broad filter to disqualify morphologically dissimilar candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 (Shared Keywords)** is ranked first due to its high precision and deterministic nature. It directly tests for the core meaning of the relation using explicit evidence from the definitions, and in the sample, it uniquely identified the correct answer.
- **Pattern 3.1 (Derivational Similarity)** is ranked second. It is also a high-confidence pattern that leverages a different structural path (`_derivationally_related_form`) for validation. It's an excellent way to confirm a hypothesis or filter candidates when direct definition overlap is subtle, but it is ranked below 2.1 because it is semantic and slightly less direct.
- **Pattern 3.2 (Neighbor Synonym)** is ranked third. It is another structural-semantic pattern but is ranked lower because it depends on the candidate already having an `_also_see` link, which may not always be present. Its effectiveness is tied to the local density of the graph.
- **Pattern 2.2 (Negative Prefix)** is ranked last. It is a useful, low-cost heuristic for pruning candidates that are morphologically dissimilar, but it has low precision as many unrelated concepts can share a prefix. It serves as a weak filter rather than a strong positive signal.