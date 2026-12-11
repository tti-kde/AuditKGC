# Relation Analysis: `_also_see_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a concept recommended for consideration alongside the Head entity, often due to semantic similarity or relatedness. Based on the sample data, this relation often connects synonyms, near-synonyms, or contextually related terms that share the same part of speech.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Lemma

**Signal:** [Positive] — This indicates that the Head and Tail are different senses of the same base word, which is a very strong indicator of a "see also" relationship.

**Confidence:** [High] — When two entities share a lemma, they are almost always semantically related. This is a highly precise signal.

**Verification Type:** [Deterministic] — This is a direct string comparison of the entity names, ignoring the sense number suffix.

**Verification Query:** Do the Head and Tail entity names share the same base word (lemma), differing only by the final sense number?

**Where to Look:** The entity names themselves (e.g., `__skim_off_VB_2` and `__skim_off_VB_1`).

**Accept if:** The part of the entity name before the final `_` and number is identical for the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__skim_off_VB_1`): "The lemma 'skim_off' in `__skim_off_VB_1` is identical to the lemma in the Head `__skim_off_VB_2`." — Hard Negative contrast: "The hard negative `__pluck_VB_6` has a different lemma ('pluck') and does not fire this pattern."

**Rationale:** In lexical resources like WordNet, from which this data appears derived, different senses of the same word are explicitly linked. This pattern captures that direct, intentional link.

### Pattern 2.2: Semantic Overlap in Definitions

**Signal:** [Positive] — If the definitions describe similar concepts, it's likely they are related and warrant a "see also" link.

**Confidence:** [Medium] — Semantic similarity is a strong clue, but its interpretation can be subjective, and distant concepts can sometimes share keywords, leading to false positives.

**Verification Type:** [Semantic] — This requires interpreting the meaning of the definitions, not just matching keywords.

**Verification Query:** Do the definitions of the Head and Tail entities describe closely related concepts, attributes, or actions?

**Where to Look:** The full text of the "Description" field for both the Head and Tail entities.

**Accept if:** The definitions describe synonymous, near-synonymous, or otherwise conceptually close ideas.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__kind_JJ_1`): "definition 'having or showing a tender and considerate and helpful nature' is semantically close to the Head `__benignant_JJ_1`'s definition 'pleasant and beneficial in nature or influence'." — Hard Negative contrast: "The hard negative `__polite_JJ_3`'s definition 'not rude; marked by satisfactory... adherence to social usages' focuses on social convention, which is a weaker and more distant semantic link to the Head's intrinsic 'beneficial nature'."

**Rationale:** The `_also_see` relation is fundamentally semantic. This pattern directly evaluates that semantic link using the provided definitions, which is effective when explicit structural links are missing.

### Pattern 2.3: Part-of-Speech Agreement

**Signal:** [Positive] — The data consistently shows that `_also_see_inv` links entities of the same grammatical type (adjective to adjective, verb to verb).

**Confidence:** [Low] — This is a necessary but not sufficient condition. In the provided samples, all candidates (correct and incorrect) share the same part of speech as the head, so this pattern has low discriminative power on its own but serves as a fundamental filter.

**Verification Type:** [Deterministic] — The part-of-speech tag is a discrete, non-ambiguous part of the entity name.

**Verification Query:** Do the Head and Tail entity names contain the same part-of-speech suffix (e.g., `_JJ_`, `_VB_`)?

**Where to Look:** The suffix in the entity names (e.g., the `_JJ_` in `__benignant_JJ_1`).

**Accept if:** The part-of-speech suffix (e.g., `_JJ_`, `_NN_`, `_VB_`, `_RB_`) is identical for the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__kind_JJ_1`): "has the suffix `_JJ_`, which matches the Head `__benignant_JJ_1`." — Hard Negative contrast: "All hard negatives for this query, like `__compassionate_JJ_1`, also have the `_JJ_` suffix. This demonstrates the pattern is a valid check but not highly discriminative, hence the low confidence."

**Rationale:** This pattern captures a strong convention in the data. While it may not distinguish between a correct answer and a hard negative in curated samples, it's a crucial rule for filtering out irrelevant candidates from the wider graph.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `_also_see` Link

**Signal:** [Positive] — The sample data shows that if `(Head, _also_see, Tail)` exists, then `(Head, _also_see_inv, Tail)` is a valid query-answer pair, suggesting a symmetric or co-occurring relationship in this dataset.

**Confidence:** [High] — This is a direct, explicit link in the graph. When present, it is a very reliable indicator. Its coverage is not 100%, which is why other patterns are needed.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between two nodes, which is a binary check.

**Verification Query:** Does an outgoing `_also_see` edge exist from the Head to the Tail candidate?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head's neighbor list contains the entry `_also_see -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__intense_JJ_1`): The Head `__immoderate_JJ_1`'s entry in the dictionary contains the edge `- _also_see -> \`\_\_intense_JJ_1\``. — Hard Negative contrast: For the hard negative `__violent_JJ_1`, the dictionary entry for `__immoderate_JJ_1` shows no `_also_see` edge pointing to it.

**Rationale:** This pattern exploits the observed symmetry/co-occurrence between `_also_see` and `_also_see_inv` in the dataset. It is the most direct structural evidence possible, short of observing the query relation itself.

### Pattern 3.2: Common Neighbor Path

**Signal:** [Negative] — Sharing a neighbor often indicates that the Head and Tail are "siblings" in a semantic cluster, rather than being directly related themselves. This is a classic near-miss scenario for "see also" links.

**Confidence:** [Medium] — This is a good heuristic for pruning graph-structural hard negatives, but it's not foolproof; sometimes genuinely related entities might also share a neighbor for other reasons.

**Verification Type:** [Deterministic] — Checking for a common node in two neighbor lists is a straightforward graph operation.

**Verification Query:** Do the Head and the Tail candidate share any common neighbors in their 1-hop graph, excluding each other?

**Where to Check:** The neighbor lists of the Head and the Tail candidate.

**Accept if:** There exists an entity `Z` (where `Z` is not the Head or Tail) that is a neighbor of both the Head and the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__profound_JJ_1`): Its dictionary entry shows `- _also_see_inv -> \`\_\_scholarly_JJ_1\`` and `- _also_see -> \`\_\_intense_JJ_1\``. The Head `__immoderate_JJ_1` has a neighbor `__intense_JJ_1`. Thus, they share the neighbor `__intense_JJ_1`. — Correct answer contrast: The correct answer `__intense_JJ_1` and the Head `__immoderate_JJ_1` are direct neighbors and do not share a different, third-party neighbor in the provided data.

**Rationale:** This pattern identifies "path-of-length-2" connections (`Head -> Z -> Tail`). These are frequently generated as hard negatives because they are structurally and semantically close to the correct answer, but the direct link is missing. Explicitly penalizing this structure is highly discriminative.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of textual and structural patterns provides sufficient coverage and discrimination for this relation. The deterministic structural and lexical patterns (3.1, 2.1) are highly precise, while the semantic textual pattern (2.2) offers a robust fallback. The negative structural pattern (3.2) effectively handles the common "sibling" hard negatives. General knowledge is not required as the observable signals are strong enough.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest positive signal.                 |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when entities share a lemma but differ in sense; also a top signal.  |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply as a high-priority filter to disqualify "sibling" candidates.        |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | The main fallback pattern when high-confidence deterministic signals fail. |
| 5    | 2.3        | [Positive] | [Low]      | [Deterministic]   | Use as a basic sanity check; candidates failing this are likely invalid.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Direct `_also_see` Link)** is ranked first because it represents an explicit, machine-readable link in the graph that directly corresponds to the target relation in this dataset. It is the most precise signal available.
- **Pattern 2.1 (Shared Lemma)** is ranked second. It is also a high-precision, deterministic signal based on lexical conventions that are fundamental to how this type of knowledge graph is constructed.
- **Pattern 3.2 (Common Neighbor Path)** is ranked third. As a negative pattern, its role is to prune the most difficult incorrect candidates. Placing it high in the priority list ensures that near-misses are identified and down-weighted early.
- **Pattern 2.2 (Semantic Overlap)** is ranked fourth. It is the primary tool for cases where the top deterministic patterns do not fire. Its semantic nature makes it powerful but less precise than the structural/lexical rules, so it is ranked lower.
- **Pattern 2.3 (Part-of-Speech Agreement)** is ranked last. It is a necessary property of a valid answer but provides very little discrimination among the already-strong candidates provided in the samples. Its main role is as a basic filter, not a ranking signal.