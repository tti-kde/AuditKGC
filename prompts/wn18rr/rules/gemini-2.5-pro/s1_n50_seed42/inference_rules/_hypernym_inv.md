# Relation Analysis: `_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a hypernym of the Tail; conversely, the Tail is a hyponym of the Head, meaning the Tail is a more specific kind of the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Definition Refines Head's Action Verb

**Signal:** [Positive] — This indicates the candidate is a specific manner of performing the head's action, which is characteristic of a hyponym relationship.

**Confidence:** [Low] — This pattern also fires on several hard negatives, making it a weak signal that should only be used for confirmation.

**Verification Type:** [Semantic] — It requires identifying a key verb from the head's definition and checking if the tail's definition modifies it.

**Verification Query:** Does the Tail's definition contain a key action verb from the Head's definition (e.g., "overcome", "defeat") and make it more specific with an adverb or a phrase of manner?

**Where to Look:** The definition text of the Head and the Tail.

**Accept if:** The Tail's definition contains a verb V that is also central to the Head's definition, and V is modified by an adverb or prepositional phrase.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__conquer_VB_3`): "overcome by conquest" — Hard Negative contrast: Hard negative `__immobilize_VB_3` ("make defenseless") does not use and refine a verb from the head's definition.

**Rationale:** Hyponyms often define themselves by specifying the manner or means of the hypernym's action. This pattern directly checks for that linguistic structure. However, its low confidence reflects that some hard negatives also fit this pattern, making it non-definitive.

---

## 3. Structural Patterns

### Pattern 3.1: Hyponym of Another Candidate

**Signal:** [Negative] — This indicates the candidate is likely "one step too far" in the hyponymy chain and is too specific.

**Confidence:** [High] — This "path of length 2" pattern is a classic indicator of a graph-structural hard negative in hierarchical relations.

**Verification Type:** [Deterministic] — This is a direct check of an observable edge in the graph.

**Verification Query:** Does the candidate Tail have an outgoing `_hypernym` edge pointing to any other entity that is also a candidate for the current query?

**Where to Check:** The outgoing `_hypernym` edges of the candidate Tail.

**Accept if:** The candidate Tail has an edge `(_hypernym -> X)` where entity `X` is also a candidate in the current query context.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__worst_VB_1`): `- _hypernym -> \`\_\_vanquish_VB_1\`` — Correct answer contrast: The correct answer `__vanquish_VB_1` is another candidate in the query, making `__worst_VB_1` a hyponym of a fellow candidate. Correct answers like `__destroy_VB_3` have no such outgoing `_hypernym` edges in the provided data.

**Rationale:** The query asks for direct hyponyms of the Head. A candidate that is a hyponym of *another* candidate hyponym is at a greater semantic distance from the Head and is therefore correctly excluded. This pattern is highly precise for identifying such cases.

### Pattern 3.2: Derivationally Related to an Agent Noun

**Signal:** [Positive] — This suggests the verb describes an action performed by an agent, a common characteristic for verbs in this semantic field of "overcoming" or "defeating".

**Confidence:** [Medium] — The pattern identifies several correct answers and does not fire on any of the hard negatives, but it does not cover all correct answers.

**Verification Type:** [Semantic] — It requires recognizing a morphological pattern (agent nouns ending in "-er" or "-or") in the name of a related entity.

**Verification Query:** Does the candidate Tail have a `_derivationally_related_form` edge to a noun entity whose name suggests an agent (e.g., ends in "-er" or "-or")?

**Where to Check:** The outgoing `_derivationally_related_form` edges from the candidate Tail.

**Accept if:** The candidate Tail has an edge `(_derivationally_related_form -> X)` where X's name ends in `er_NN_` or `or_NN_`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__survive_VB_2`): `- _derivationally_related_form -> \`\_\_survivor_NN_1\`` — Hard Negative contrast: Hard negative `__walk_over_VB_1` has a derivationally related form (`__walkover_NN_2`), but "walkover" is not an agent noun.

**Rationale:** Verbs describing actions like conquering, surviving, or vanquishing frequently have corresponding nouns for the agent performing the action. The presence of this specific derivational relationship is a good indicator that the candidate verb belongs to the correct semantic class.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatched Semantic Sense

**Signal:** [Negative] — This identifies candidates that are textually similar but belong to a different, non-competitive sense of the head verb.

**Confidence:** [Medium] — This requires domain interpretation of the definitions but is effective at disqualifying candidates that simple keyword matching would incorrectly favor.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's definition or its examples exclusively describe an internal struggle (e.g., shyness, infirmity) or a passive experience, rather than an active competition or conflict?

**Where to Apply:** The definition text and illustrative examples of the candidate Tail entity.

**Accept if:** The definition describes overcoming an internal state, a disease, or an abstract concept without implying a direct conflict or competition with another agent.

**Concrete Example:**
- For `[Negative]`: Principle: "Polysemous verbs have distinct hyponymy trees for each sense." — Hard Negative type: The definition for `__surmount_VB_1` includes the example "He overcame his shyness", which points to the internal, psychological sense of "overcome". — Correct answer contrast: Correct answers like `__vanquish_VB_1` ("come out better in a competition, race, or conflict") align with the external conflict sense of the head verb.

**Rationale:** The head verb `__overcome_VB_1` is polysemous, covering both external conflict and internal struggle. However, the cluster of related terms suggests a primary sense of competition. This pattern uses domain knowledge to prune candidates that belong to the secondary, "internal struggle" sense, which are semantically distinct and thus not direct hyponyms in this context.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal      | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ----------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative]  | [High]     | [Deterministic]   | Always apply first to prune candidates that are too specific.              |
| 2    | 3.2        | [Positive]  | [Medium]   | [Semantic]        | Apply to find strong positive evidence among remaining candidates.         |
| 3    | 4.1        | [Negative]  | [Medium]   | [Semantic]        | Apply to prune candidates that are textually similar but semantically wrong. |
| 4    | 2.1        | [Positive]  | [Low]      | [Semantic]        | Use as a weak confirmation signal if higher-ranked patterns are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-confidence negative pattern that precisely identifies structurally hard negatives. It is the most reliable signal in the provided data.
- **Pattern 3.2** is ranked second as it is a strong positive structural signal that correctly identifies a subset of answers without firing on any negatives. Its precision is high, though its coverage is limited.
- **Pattern 4.1** is ranked third. It requires semantic interpretation but effectively handles tricky negatives based on polysemy, a task that purely structural or keyword-based methods would fail. It is more precise than simple keyword matching.
- **Pattern 2.1** is ranked last because it is the least precise. While it captures the general idea of hyponymy, it fires on a significant number of hard negatives, making it useful only as a low-confidence tie-breaker.