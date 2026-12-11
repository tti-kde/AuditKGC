# Relation Analysis: `_also_see`

## 1. Basic Properties

**Core Meaning:** The Head $\rightarrow$ Tail relationship indicates that the Tail is a semantically related concept, a synonym, or a relevant topical reference for the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Morphological Suffix Match

**Signal:** [Positive] — Correct answers frequently share the same part-of-speech (POS) tag as the Head, reflecting the relation's role in connecting similar linguistic categories.

**Confidence:** [High] — In linguistic knowledge graphs, "see also" links typically connect entities within the same grammatical category (e.g., adjective to adjective).

**Verification Type:** [Deterministic] — Determining the suffix (e.g., `_JJ_`, `_VB_`, `_NN_`) is a literal string match.

**Verification Query:** "Does the Tail entity name end with the same morphological suffix (e.g., `_JJ_`, `_VB_`, `_NN_`) as the Head entity name?"

**Where to Look:** Examine the suffix following the last underscore in both the Head and Tail entity names.

**Accept if:** The substring following the final underscore in the Head is identical to the substring following the final underscore in the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__illegal_JJ_1`): "Suffix `_JJ_` matches `__irregular_JJ_1`'s suffix `_JJ_`" — Hard Negative contrast: "`__green_algae_NN_1` has suffix `_NN_`, which does not match `_JJ_`"
- For `[Negative]`: Hard Negative (`__green_algae_NN_1`): "Suffix `_NN_`" — Correct answer contrast: "Correct answers like `__illegitimate_JJ_2` match the `_JJ_` suffix."

**Rationale:** Linguistic relations like synonymy or topical association are highly sensitive to part-of-speech; linking a verb to a noun using `_also_see` is much less common than linking a verb to another verb.

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal Linkage

**Signal:** [Positive] — The existence of a reciprocal relationship (`_also_see_inv`) strongly supports the existence of the `_also_see` link.

**Confidence:** [High] — In many thesaurus-style graphs, the `_also_see` relation is modeled symmetrically.

**Verification Type:** [Deterministic] — This checks for the literal existence of an edge in the Entity Dictionary.

**Verification Query:** "Does the Candidate have a `_also_see_inv` edge pointing to the Head?"

**Where to Check:** Locate the Candidate in the Entity Dictionary and examine its `Neighbors` list for a `_also_see_inv` edge where the target is the Head.

**Accept if:** The Candidate's neighbor list contains `- _also_see_inv -> \`\_\_head_entity\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__insensible_JJ_1`): "- _also_see_inv -> `__insensitive_JJ_2`" (where Head is `__insensitive_JJ_2`) — Hard Negative contrast: "A hard negative would lack this explicit reciprocal edge in its dictionary entry."
- For `[Negative]`: Hard Negative (`__uncreative_JJ_1`): "No `_also_see_inv` edge to `__insensitive_JJ_2` exists" — Correct answer contrast: "The correct answer `__insensible_JJ_1` explicitly lists the reciprocal edge."

**Rationale:** While the relation is defined as directed, the underlying semantic truth is often symmetric; finding the inverse edge is the strongest structural evidence for the forward edge.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Conceptual Domain Alignment

**Signal:** [Positive] — The Head and Tail belong to the same semantic domain or conceptual class (e.g., both are moral attributes, both are physical sensations, or both are movements).

**Confidence:** [Medium] — While highly reliable, semantic similarity can occasionally be broad or tangential.

**Verification Type:** [Semantic] — Requires interpreting the definitions to determine if they share a conceptual category.

**Verification Query:** "Do the descriptions of the Head and the Tail describe the same type of abstract or concrete concept (e.g., both describing human character, both describing physical actions, or both describing legal status)?"

**Where to Apply:** Compare the core meaning in the `Description` fields of both the Head and the Tail.

**Accept if:** The definitions of both entities describe properties or actions within the same ontological domain (e.g., "morality," "physical motion," "efficiency").

**Concrete Example:**
- For `[Positive]`: Principle: "Entities connected via `_also_see` should share a semantic domain." — Correct answer type: "`__come_up_VB_3` (movement/arrival) and `__uprise_VB_5` (movement/rising) share the domain of motion/occurrence." — Hard Negative contrast: "`__come_up_VB_3` (motion) and `__pull_off_VB_3` (achievement/success) belong to different conceptual domains."
- For `[Negative]`: Principle: "Semantic mismatch disqualifies a candidate." — Hard Negative type: "`__thwart_VB_1` (hindrance) and `__cozen_VB_3` (deception) may appear related, but represent different core concepts of interaction." — Correct answer contrast: "`__thwart_VB_1` and `__double_cross_VB_1` are both conceptually aligned with obstruction/interference."

**Rationale:** This pattern captures the essence of the "see also" relation, which is intended to broaden a user's context within a specific topic rather than jumping to unrelated concepts.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Positive] | [High] | [Deterministic] | Use first; if a reciprocal edge exists, the link is almost certainly correct. |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | Use to filter candidates; if the POS tag doesn't match, the candidate is likely incorrect. |
| 3 | 4.1 | [Positive] | [Medium] | [Semantic] | Use as a fallback to confirm semantic coherence when structural/textual signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- Pattern 3.1 is ranked first because structural reciprocity in a knowledge graph is the most unambiguous indicator of a bidirectional semantic link.
- Pattern 2.1 is ranked second because morphological consistency (POS matching) is a highly reliable and computationally inexpensive linguistic constraint for this relation.
- Pattern 4.1 is ranked third because semantic reasoning is more prone to ambiguity and requires interpretation, making it best suited as a final validation step.