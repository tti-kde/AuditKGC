# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The `_verb_group` relation links verb senses that are semantically very close, often representing different nuances of the same core action or concept, similar to a synonym set (synset).

---

## 2. Textual Patterns

### Pattern 2.1: Non-Verb Part-of-Speech

**Signal:** [Negative] — This is a strong disqualifier because the relation `_verb_group` is explicitly for grouping verbs.

**Confidence:** [High] — The entity naming convention (`_POS_`) is a reliable type indicator, and this relation's name implies a strict type constraint.

**Verification Type:** [Deterministic] — The part-of-speech tag is an explicit, non-ambiguous part of the entity name.

**Verification Query:** Does the Tail's entity name contain a part-of-speech tag other than `_VB_`?

**Where to Look:** The suffix of the entity name (e.g., `_JJ_`, `_NN_`).

**Accept if:** The Tail's entity name contains a part-of-speech tag that is not `_VB_`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__motivational_JJ_1`): The entity name ends in `_JJ_1`, indicating it is an adjective. — Correct answer contrast: All correct answers, such as `__propel_VB_2`, have names ending in `_VB_` followed by a number, indicating they are verbs.

**Rationale:** The relation `_verb_group` by its name and observed usage exclusively connects verb entities. Any candidate that is not a verb is fundamentally of the wrong type.

### Pattern 2.2: Shared Base Verb Lemma

**Signal:** [Positive] — Different senses of the same verb are very likely to be grouped together.

**Confidence:** [High] — This indicates the Head and Tail are different senses of the exact same word, making them prime candidates for a verb group.

**Verification Type:** [Deterministic] — This is a direct string comparison of the word part of the entity names.

**Verification Query:** Do the Head and Tail entity names share the same base word (lemma) before the `_VB_` tag?

**Where to Look:** The part of the entity name between the `__` prefix and the `_VB_` suffix.

**Accept if:** The base word (lemma) of the Head and Tail entity names are identical.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__poison_VB_2` for head `__poison_VB_4`): The base word "poison" is identical in both `__poison_VB_4` and `__poison_VB_2`. — Hard Negative contrast: The hard negative `__intoxicate_VB_3` has a different base word, "intoxicate".

**Rationale:** This pattern identifies pairs of entities that represent different senses or usages of the same lexical verb, which is a primary function of verb grouping in resources like WordNet.

### Pattern 2.3: Lemma in Example Sentence

**Signal:** [Positive] — The inclusion of the Head's lemma in the Tail's example sentence is an explicit cross-reference used in lexical resources.

**Confidence:** [High] — This is a deliberate annotation signal indicating a close relationship, akin to a direct citation.

**Verification Type:** [Deterministic] — This pattern involves a simple string search within the definition text.

**Verification Query:** Does the Tail's definition contain an example sentence (in single quotes) that uses the Head's base verb lemma?

**Where to Look:** The quoted example sentences within the Tail's description.

**Accept if:** A quoted string in the Tail's description contains the exact base word (lemma) of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__split_VB_2` for head `__cleave_VB_2`): The definition of `__split_VB_2` is "separate or cut with a tool, such as a sharp instrument; '**cleave** the bone'". The example sentence explicitly uses the head's lemma "cleave". — Hard Negative contrast: The definition for `__hack_VB_1` ("cut with a hacking tool") does not mention "cleave".

**Rationale:** This pattern exploits a common lexicographic practice where definitions of closely related words or senses refer to each other in their examples to clarify nuances. It is a very strong and precise signal of semantic proximity.

### Pattern 2.4: Semantic Overlap in Definitions

**Signal:** [Positive] — Synonymous or highly related concepts in the definitions indicate that the two verbs describe similar actions or states.

**Confidence:** [Medium] — This is a strong indicator, but requires semantic interpretation and is less precise than a direct lexical match.

**Verification Type:** [Semantic] — It requires understanding the meaning of the definitions, not just matching keywords.

**Verification Query:** Do the definitions of the Head and Tail describe highly similar actions or concepts?

**Where to Look:** The full text of the Head and Tail entity descriptions.

**Accept if:** The core action or state described in the Head's definition is synonymous or a specific instance of the action described in the Tail's definition (or vice-versa).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__begin_VB_6` for head `__start_VB_2`): The Head's definition is "set in motion, cause to start", and the Tail's is "have a beginning, of a temporal event". Both clearly refer to the concept of inception. — Hard Negative contrast: The hard negative `__conclude_VB_4` has the definition "come to a close", which describes the opposite concept (termination).

**Rationale:** This pattern captures the fundamental nature of the `_verb_group` relation: grouping verbs by semantic similarity. It serves as a robust fallback when more deterministic textual or structural signals are absent.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric `_verb_group` Relation

**Signal:** [Positive] — The relation is consistently observed to be symmetric, so a back-link is definitive proof.

**Confidence:** [High] — This is the strongest possible structural signal. If the Tail links back to the Head with the same relation, they are part of a confirmed pair.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Tail have a `_verb_group` edge pointing back to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbor list contains the entry `- _verb_group -> \`\_\_Head\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__propel_VB_2` for head `__move_VB_11`): The Entity Dictionary entry for `__propel_VB_2` contains the line `- _verb_group -> \`\_\_move_VB_11\``. — Hard Negative contrast: The hard negative `__strike_VB_2` is a neighbor of `__propel_VB_2` but does not have a `_verb_group` edge pointing to `__move_VB_11`.

**Rationale:** The consistent symmetry of the `_verb_group` relation across all samples indicates it represents an unordered group or cluster. A reciprocal link is therefore confirmatory.

### Pattern 3.2: Shared Hypernym

**Signal:** [Positive] — Sharing an immediate parent in a type hierarchy means both verbs belong to the same specific semantic class.

**Confidence:** [Medium] — This is a strong indicator of closeness, but not all members of a verb group will share the same hypernym, and not all verbs with the same hypernym are in the same verb group.

**Verification Type:** [Deterministic] — This involves checking for a common neighbor connected by a specific edge type (`_hypernym`).

**Verification Query:** Do the Head and Tail share a common neighbor via the `_hypernym` relation?

**Where to Check:** The `_hypernym` edges for both the Head and the Tail.

**Accept if:** There exists an entity `E` such that the Head has an edge `_hypernym -> E` and the Tail also has an edge `_hypernym -> E`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__poison_VB_2` for head `__poison_VB_4`): The dictionary shows `__poison_VB_4` has `- _hypernym -> \`\_\_kill_VB_1\`` and `__poison_VB_2` also has `- _hypernym -> \`\_\_kill_VB_1\``. — Hard Negative contrast: The hard negative `__poison_VB_3` has `- _hypernym -> \`\_\_modify_VB_3\``, which is not shared with the Head.

**Rationale:** Verbs that are specializations of the same immediate concept (their shared hypernym) are very likely to be semantically close enough to be grouped together.

### Pattern 3.3: Shared Derivationally Related Noun

**Signal:** [Positive] — If two different verbs can be nominalized to the same noun, they often describe actions that are conceptually very close.

**Confidence:** [Medium] — This is a good indicator of a shared conceptual basis, but its absence is not a strong negative signal.

**Verification Type:** [Deterministic] — This is a check for a common neighbor connected via the `_derivationally_related_form` edge.

**Verification Query:** Do the Head and Tail share a common neighbor via the `_derivationally_related_form` relation, where the common neighbor is a noun?

**Where to Check:** The `_derivationally_related_form` edges for both the Head and the Tail.

**Accept if:** There exists an entity `E` with `_NN_` in its name, such that the Head has an edge `_derivationally_related_form -> E` and the Tail also has an edge `_derivationally_related_form -> E`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__split_VB_2` for head `__cleave_VB_2`): `__cleave_VB_2` has `- _derivationally_related_form -> \`\_\_cleft_NN_1\`` and `__split_VB_2` also has `- _derivationally_related_form -> \`\_\_cleft_NN_1\``. — Hard Negative contrast: The hard negative `__rive_VB_1` has no common neighbors with `__cleave_VB_2`.

**Rationale:** Verbs that describe actions resulting in the same nominal state or object (e.g., both "cleaving" and "splitting" can create a "cleft") are often semantically interchangeable in certain contexts, making them candidates for a verb group.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Conceptual Synonymy

**Signal:** [Positive] — This pattern captures the core linguistic purpose of a verb group, which is to cluster synonyms and near-synonyms.

**Confidence:** [Low] — This is a fallback for when other signals are absent. It is powerful but subjective and requires broad world knowledge about language.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic knowledge, are the concepts described by the Head and Tail definitions near-synonyms or facets of the same abstract idea?

**Where to Apply:** The definitions of the Head and Tail entities, interpreted through the lens of general linguistic knowledge.

**Accept if:** The actions or states described are largely interchangeable in a general sense (e.g., both describe a form of motivation, inception, or separation).

**Concrete Example:**
- For `[Positive]`: Principle: "Verbs in a verb group often represent different facets of a single abstract concept." — Correct answer type: For the pair (`__move_VB_11`, `__propel_VB_2`), the definitions "arouse sympathy or compassion in" and "give an incentive for action" both fall under the abstract concept of 'motivating' or 'causing an emotional/cognitive response leading to action'. — Hard Negative contrast: A typical hard negative like `__work_VB_15` ("have and exert influence or effect") is related but conceptually broader and not a near-synonym for arousing a specific emotion like sympathy.

**Rationale:** This pattern allows for inference based on a deep semantic understanding of language, which is essential for a linguistic relation like `_verb_group`. It is particularly useful for cases like (`__move_VB_11`, `__propel_VB_2`) where direct textual and structural signals in the provided data are sparse, but the semantic connection is clear to a human.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first; a symmetric link is the most definitive positive signal. |
| 2    | 2.1        | Negative | High       | Deterministic     | Always apply as a filter; immediately disqualifies wrong-type candidates.  |
| 3    | 2.3        | Positive | High       | Deterministic     | Apply when definitions are available; an explicit cross-reference is gold. |
| 4    | 2.2        | Positive | High       | Deterministic     | Apply when lemmas differ; a shared lemma is a very strong signal.          |
| 5    | 3.2        | Positive | Medium     | Deterministic     | Good structural signal when present; confirms semantic category.           |
| 6    | 3.3        | Positive | Medium     | Deterministic     | Good structural signal; confirms shared conceptual outcome.                |
| 7    | 2.4        | Positive | Medium     | Semantic          | Apply when deterministic signals are absent; broad semantic check.         |
| 8    | 4.1        | Positive | Low        | Semantic          | Fallback for complex cases requiring human-like linguistic reasoning.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** The symmetric `_verb_group` link is the most reliable signal. It represents a pre-existing, confirmed relationship in the graph.
- **Rank 2 (2.1):** The negative POS filter is ranked high because it is a simple, 100% reliable way to prune a large portion of incorrect candidates with minimal effort.
- **Rank 3 & 4 (2.3, 2.2):** These high-confidence, deterministic textual patterns (lemma in example, shared lemma) are ranked next. They are extremely precise indicators of a close semantic relationship explicitly encoded in the data.
- **Rank 5 & 6 (3.2, 3.3):** The structural patterns for shared hypernyms and derivations are strong indicators of semantic proximity but are less direct than a symmetric link or explicit textual reference. They are ranked below the highest-confidence textual patterns.
- **Rank 7 (2.4):** Semantic overlap in definitions is a powerful but less precise pattern than the deterministic ones. It has broader coverage but higher potential for ambiguity.
- **Rank 8 (4.1):** The General Knowledge pattern is the final fallback, used when the more concrete, data-driven signals are insufficient. It has the widest applicability but the lowest precision and highest subjectivity.