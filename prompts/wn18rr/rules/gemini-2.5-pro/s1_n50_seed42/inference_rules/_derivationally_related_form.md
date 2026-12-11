# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity are different grammatical forms (e.g., noun, verb, adjective) of a word with the same underlying semantic root.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Derived Form in Definitions

**Signal:** [Positive] — The presence of a shared, non-trivial root word in the definitions of both the Head and Tail is strong evidence of a shared semantic concept, which is a prerequisite for a derivational relationship.

**Confidence:** [Medium] — This pattern is a strong filter, but it is not always sufficient to distinguish the correct answer from very similar hard negatives, as both may contain the same key term.

**Verification Type:** [Semantic] — This requires identifying morphological variants of a word, which is an act of interpretation beyond simple string matching.

**Verification Query:** Does the Head's definition contain a word that is a morphological variant of a key descriptive word found in the Tail's definition?

**Where to Look:** The full text of the entity definitions for both the Head and the Tail.

**Accept if:** A word in the Head's definition (e.g., "interconnecting") and a word in the Tail's definition (e.g., "interconnected") share the same morphological root.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__interlink_VB_2`): Head `__interconnection_NN_2` definition contains "interconnecting"; Tail `__interlink_VB_2` definition contains "interconnected". — Hard Negative contrast: The definition for `__interdepend_VB_1` ("be connected") does not share the specific root "interconnect".

**Rationale:** Derivationally related words, by definition, stem from a common root. Their formal definitions in a dictionary or knowledge graph frequently reference each other or use variants of the same root word to explain their meaning. This pattern captures this fundamental linguistic property.

### Pattern 2.2: Causative Verb for Action Noun

**Signal:** [Positive] — This pattern identifies a specific, common type of derivational relationship where a noun describes an action and the verb describes causing that action.

**Confidence:** [High] — This semantic fit is very specific and provides a strong signal to distinguish between different verb forms (e.g., causative vs. stative) that might otherwise be plausible candidates.

**Verification Type:** [Semantic] — It requires parsing the meaning of the definitions to identify "the act of" and "cause to" semantics, which is an interpretive task.

**Verification Query:** Does the Head's definition describe an action (e.g., using phrases like "the act of X-ing"), and does the Tail's definition describe a causative verb (e.g., using phrases like "cause to be X")?

**Where to Look:** The full text of the entity definitions.

**Accept if:** The Head's definition describes a noun of action, and the Tail's definition describes the corresponding causative verb.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__interlink_VB_2`): Head `__interconnection_NN_2` definition is "the act of interconnecting..."; Tail `__interlink_VB_2` definition is "cause to be interconnected...". — Hard Negative contrast: The definition for `__interlink_VB_1` is "be interwoven or interconnected", which is a stative ("be") rather than causative ("cause to be") verb, making it a poorer fit for the "act of" noun.

**Rationale:** Many nouns ending in "-tion" or "-ment" describe the result or act of a corresponding verb. When the noun is defined as "the act of...", the most direct derivational partner is the causative verb that brings about that action, not a stative verb describing the resulting state.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relationship

**Signal:** [Positive] — The existence of a reciprocal `_derivationally_related_form` edge indicates that the relationship is mutually acknowledged in the graph, making it a very strong confirmation.

**Confidence:** [High] — This is a deterministic structural pattern. If the Tail points back to the Head with the same relation, it is almost certainly the correct, intended link.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph, with no interpretation required.

**Verification Query:** Does the Tail entity have a `_derivationally_related_form` edge pointing back to the Head entity?

**Where to Check:** The outgoing edges from the Tail entity in the knowledge graph.

**Accept if:** The Tail's neighbor list contains the entry `- _derivationally_related_form -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__interlink_VB_2`): `- _derivationally_related_form -> \`\_\_interconnection_NN_2\`` — Hard Negative contrast: The hard negative `__interlink_VB_1` has the edge `- _derivationally_related_form -> \`\_\_interconnection_NN_1\``, which points to a different entity, not the Head.

**Rationale:** Derivational relationships are inherently symmetric from a conceptual standpoint (if A is derived from B, B is derivationally related to A). A well-curated knowledge graph will often represent this symmetry with reciprocal edges. The presence of this reciprocal edge is strong evidence that this is a known and verified link.

### Pattern 3.2: Competing Path via Hypernym

**Signal:** [Negative] — This pattern identifies candidates that are related to the Head, but indirectly, suggesting they are "siblings" in a hierarchy rather than direct derivational forms.

**Confidence:** [Medium] — This structure indicates a plausible but incorrect answer. It's a strong negative signal, but its applicability may be limited to cases where the graph has this specific `hypernym` structure.

**Verification Type:** [Deterministic] — This pattern is based on checking for the existence of two specific edges, which is a binary operation.

**Verification Query:** Does the Tail have a `_derivationally_related_form` edge to an entity `X` which is also a `_hypernym` of the Head?

**Where to Check:** The outgoing edges of the Head and the Tail.

**Accept if:** There exists an entity `X` such that `Head - _hypernym -> X` and `Tail - _derivationally_related_form -> X` are both present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__connect_VB_6`): The hard negative has the edge `- _derivationally_related_form -> \`\_\_joining_NN_1\``. The Head `__interconnection_NN_2` has the edge `- _hypernym -> \`\_\_joining_NN_1\``. This shared entity `__joining_NN_1` creates an indirect path that disqualifies the direct relation. — Correct answer contrast: The correct answer `__interlink_VB_2` does not share any neighbors with the Head in this manner.

**Rationale:** This pattern suggests that the Head and the Tail are both related to a more general concept (`X`), but in different ways (`_hypernym` vs. `_derivationally_related_form`). This makes them semantically close but derivationally distinct, positioning the Tail as a likely hard negative.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Shared Semantic Core and Different Grammatical Function

**Signal:** [Positive] — This pattern uses the core linguistic definition of a derivational relationship as a reasoning principle.

**Confidence:** [Low] — This is a fallback pattern for when other signals are weak. Assessing "shared semantic core" is subjective and less precise than concrete textual or structural matches.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic knowledge, do the Head and Tail entity names represent words that share a common semantic concept but differ in their grammatical function (part of speech)?

**Where to Apply:** The entity names, interpreted through the lens of English morphology and semantics. The part of speech is often indicated by suffixes in the entity name (e.g., `_NN_` for noun, `_VB_` for verb).

**Accept if:** The root words of the Head and Tail names are clear synonyms or share a direct etymological root, and their part-of-speech tags are different.

**Concrete Example:**
- For `[Positive]`: Principle: "Derivationally related forms connect words with a shared meaning but different grammatical roles." — Correct answer type: The noun `interconnection` (the concept of being linked) and the verb `interlink` (the act of linking) share a core meaning of "linking between things" but have different parts of speech (`_NN_` vs `_VB_`). — Hard Negative contrast: `interconnection` and `interdepend` are both `inter-` prefixed verbs, but "connecting" and "depending" are distinct semantic concepts, not just different grammatical forms of the same idea.

**Rationale:** This pattern formalizes the fundamental definition of the relation itself. It is useful when the specific wording in definitions is unhelpful or when structural links are missing. It serves as a general sanity check: if a candidate pair does not satisfy this basic linguistic principle, it is unlikely to be a correct `_derivationally_related_form`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a match is a near-certain positive identification.     |
| 2    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to filter out structurally close but incorrect candidates.           |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | Use to resolve ambiguity between candidates with similar definitions.      |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use as a primary filter to find candidates with relevant definition text.  |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback or confirmation when other signals are absent or weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the symmetric structural link is a deterministic, high-precision signal of a verified relationship in the graph.
- **Pattern 3.2** is ranked second because it is a precise structural pattern that identifies a common type of hard negative. Negative patterns that are highly specific are valuable for pruning incorrect candidates early.
- **Pattern 2.2** is ranked third because it captures a nuanced semantic relationship ("act of" vs. "cause to") that proved crucial for distinguishing the correct answer from a very close hard negative in the sample data. Its precision is very high in the cases it applies to.
- **Pattern 2.1** is ranked fourth. It is a broader, more generally applicable textual pattern than 2.2, making it a good filter, but its lower precision (it can fire on hard negatives) places it below the more decisive patterns.
- **Pattern 4.1** is ranked last as it relies on general domain knowledge, which is less precise and more subjective than concrete textual and structural evidence found in the graph itself. It is the ultimate fallback.