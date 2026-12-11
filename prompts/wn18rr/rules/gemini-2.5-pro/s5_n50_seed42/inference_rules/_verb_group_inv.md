# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The Head and Tail are verbs that are semantically very close, often representing synonymous or near-synonymous actions that can be used interchangeably in some contexts.

---

## 2. Textual Patterns

### Pattern 2.1: Part-of-Speech Mismatch

**Signal:** [Negative] — The relation `_verb_group` implies both entities are verbs, so a non-verb candidate is incorrect by definition.

**Confidence:** [High] — This is a fundamental type constraint for this relation. An entity with a non-verb part-of-speech tag cannot be in a verb group.

**Verification Type:** [Deterministic] — The part-of-speech is explicitly encoded in the entity name suffix (e.g., `_VB_` for verb, `_JJ_` for adjective) and is a binary check.

**Verification Query:** Does the Tail entity's name fail to end with a `_VB_` suffix?

**Where to Look:** The suffix of the Tail entity's name.

**Accept if:** The Tail entity name does not contain the substring `_VB_`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__motivational_JJ_1`): The name ends in `_JJ_1`, indicating it is an adjective. — Correct answer contrast: The correct answer for that query, `__propel_VB_2`, ends in `_VB_2`, indicating it is a verb.

**Rationale:** This pattern enforces a strict type constraint inherent to the relation's name and purpose. It is a highly reliable filter for incorrect candidates.

### Pattern 2.2: Definition Cross-Reference

**Signal:** [Positive] — The definition of one verb explicitly mentioning the other is a strong indicator of semantic overlap, as seen in dictionary definitions of synonyms.

**Confidence:** [High] — This is a form of explicit documentation of the relationship within the entity descriptions and is a very reliable signal.

**Verification Type:** [Semantic] — This requires parsing the definition text to find the base form of the other entity's name.

**Verification Query:** Does the Head's definition text contain the Tail's base verb, or does the Tail's definition text contain the Head's base verb?

**Where to Look:** The `Description` field of both the Head and Tail entities.

**Accept if:** The base verb from the Head's name appears in the Tail's definition, or the base verb from the Tail's name appears in the Head's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__split_VB_2`): Its definition, "separate or cut with a tool, such as a sharp instrument; 'cleave the bone'", contains the base verb "cleave" from the Head entity `__cleave_VB_2`. — Hard Negative contrast: The definition for `__hack_VB_1` ("cut with a hacking tool") does not contain the word "cleave".

**Rationale:** When one verb's definition uses another verb to explain its meaning, they are almost always semantically close enough to belong to the same verb group. This pattern was observed in multiple sample cases with different base verbs.

### Pattern 2.3: Shared Base Verb Name

**Signal:** [Positive] — Entities sharing the same base verb (e.g., `poison`) but having different sense numbers (e.g., `_VB_2`, `_VB_4`) are different meanings of the same word, which are often grouped together.

**Confidence:** [Medium] — While this is a strong signal that the verbs are related, it doesn't always distinguish the correct sense from other incorrect senses of the same verb, as seen in the hard negatives.

**Verification Type:** [Deterministic] — This is a direct string comparison of the part of the entity names before the `_VB_` tag.

**Verification Query:** Do the Head and Tail entities share the same base verb name (the string preceding the `_VB_` tag)?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The substring of the Head's name before the `_VB_` tag is identical to the substring of the Tail's name before its `_VB_` tag.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__poison_VB_2`): The base verb "poison" is identical to the base verb of the Head entity `__poison_VB_4`. — Hard Negative contrast: The hard negative `__intoxicate_VB_3` does not share the base verb "poison".

**Rationale:** This pattern effectively identifies different senses of the same verb. While not perfectly precise in selecting the single correct sense among many, it is excellent for identifying a small set of highly probable candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Self-Reference is Invalid

**Signal:** [Negative] — A verb group is a set of distinct but related verbs; an entity cannot be in a group with itself in this dataset's representation.

**Confidence:** [High] — In all sample cases, the head entity itself was listed as a hard negative, indicating this is a rule for the task.

**Verification Type:** [Deterministic] — This is a simple identity check between the head and candidate entity.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Check:** The identifiers of the Head and Tail entities.

**Accept if:** The Tail entity has the same identifier as the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__cleave_VB_2`): This candidate is identical to the head entity of the query (`__cleave_VB_2`, `_verb_group`, ?). — Correct answer contrast: The correct answer `__split_VB_2` is a different entity from the head.

**Rationale:** This is a basic sanity check. The goal is to find *other* members of the verb group, not the verb itself.

### Pattern 3.2: Symmetric `_verb_group` Edge

**Signal:** [Positive] — The `_verb_group` relation appears to be symmetric. If the Tail points back to the Head with the same relation, it confirms they are in the same group.

**Confidence:** [High] — This pattern held for all 5 correct answers in the sample data, making it the most reliable positive structural signal.

**Verification Type:** [Deterministic] — This involves a direct lookup of a specific edge in the Tail's neighbor list.

**Verification Query:** Does the Tail entity have a `_verb_group` edge pointing to the Head entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include a `_verb_group` relation pointing to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__split_VB_2`): Its neighbor list contains the edge `- _verb_group -> \`\_\_cleave_VB_2\``. — Hard Negative contrast: The neighbor list for `__hack_VB_1` does not contain a `_verb_group` edge pointing to `__cleave_VB_2`.

**Rationale:** The existence of a symmetric edge is direct, unambiguous evidence that the KG already considers these two verbs to be in the same group. This is a powerful confirmation signal.

### Pattern 3.3: Shared Hypernym

**Signal:** [Positive] — If two verbs share a direct hypernym, it means they are both specific types of the same general action, making it likely they belong to the same semantic group.

**Confidence:** [Medium] — This signal was highly discriminative in the case where it appeared (Sample 5), but its low coverage across all samples prevents a high confidence rating.

**Verification Type:** [Deterministic] — This is a check for a common neighbor connected by a specific edge type (`_hypernym`).

**Verification Query:** Do the Head and Tail entities share a common neighbor via the `_hypernym` relation?

**Where to Check:** The neighbor lists of the Head and Tail entities, looking for `_hypernym` edges.

**Accept if:** There exists an entity `E` such that both the Head and the Tail have a `_hypernym` edge pointing to `E`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__poison_VB_2`): It has a neighbor `- _hypernym -> \`\_\_kill_VB_1\``. The Head entity (`__poison_VB_4`) also has the neighbor `- _hypernym -> \`\_\_kill_VB_1\``. — Hard Negative contrast: The hard negative `__poison_VB_3` has the neighbor `- _hypernym -> \`\_\_modify_VB_3\``, which is not a hypernym of the Head.

**Rationale:** Sharing an immediate parent in a type hierarchy (`_hypernym`) is a strong indicator of close semantic relationship. While not always present, when it is, it provides good evidence for the `_verb_group` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Interchangeability

**Signal:** [Positive] — The fundamental principle of a verb group is that its members are semantically close enough to be substitutable in some contexts.

**Confidence:** [Medium] — This is the core definition of the relation but requires nuanced linguistic judgment that can be ambiguous. It serves as a good fallback when clearer textual or structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a linguistic perspective, are the actions described by the Head and Tail verbs synonymous or near-synonymous?

**Where to Apply:** The definitions and common usages of the verbs represented by the Head and Tail entities.

**Accept if:** The verb for the Tail can be substituted for the verb for the Head in a plausible sentence without fundamentally changing the sentence's meaning.

**Concrete Example:**
- For `[Positive]`: Principle: "Verbs in a `_verb_group` represent closely related actions." — Correct answer type: The action "to split" (`__split_VB_2`) is a synonym for "to cleave" (`__cleave_VB_2`) in the context of dividing an object with a tool. One could say "cleave the wood" or "split the wood". — Hard Negative contrast: The action "to hack" (`__hack_VB_1`) implies a rough, possibly repeated cutting motion, which is a more specific manner of action and not a direct synonym for the more general "cleave".

**Rationale:** This pattern captures the essential semantic nature of the `_verb_group` relation. It is useful for resolving ambiguity between candidates that are structurally or textually similar but differ in meaning, and it provides a reasoning basis when other patterns don't fire.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are not verbs.            |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out self-referential candidates.              |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | As a primary positive signal; direct evidence of a symmetric relationship. |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | When base verbs differ; explicit textual link is very strong evidence.     |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When available, this is a precise signal of shared semantic parentage.     |
| 6    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | Good for finding other senses of the same verb, but may need other patterns to disambiguate. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback or for confirmation when other signals are weak or absent.   |

**Application order:** Apply patterns top-down. The negative patterns (2.1, 3.1) should be used as initial filters to immediately discard invalid candidates. Among the positive patterns, the high-confidence structural (3.2) and textual (2.2) patterns are the most decisive. The lower-ranked patterns (3.3, 2.3, 4.1) are useful for confirmation or as tie-breakers when the top patterns do not yield a clear answer.

**Priority rationale:**

- **Rank 1 & 2 (2.1, 3.1):** These are high-confidence negative filters that enforce fundamental constraints of the relation (type and non-reflexivity). They should always be applied first to prune the search space.
- **Rank 3 (3.2):** A symmetric edge is the most direct and unambiguous structural evidence possible in the KG. It is ranked highest among positive patterns for its precision.
- **Rank 4 (2.2):** A definition cross-reference is explicit textual proof of a semantic link, making it nearly as reliable as a symmetric edge and highly effective when verbs have different names.
- **Rank 5 (3.3):** A shared hypernym is a strong structural signal of semantic similarity. It is ranked below the top patterns only because of its lower coverage in the samples, not because of lower precision when it fires.
- **Rank 6 (2.3):** Sharing a base verb is a good heuristic but can be noisy, often matching multiple hard negatives that are different senses of the same word. It's better for candidate generation than for final validation.
- **Rank 7 (4.1):** The general knowledge pattern is the most abstract and requires external reasoning. It is ranked last to serve as a fallback when more concrete, KG-observable signals are unavailable.