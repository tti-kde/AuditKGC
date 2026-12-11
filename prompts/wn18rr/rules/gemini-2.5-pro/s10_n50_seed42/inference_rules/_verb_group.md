# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The Head and Tail are verbs with very similar or related meanings, often forming a semantic cluster of synonyms, near-synonyms, or different aspects of the same core action (such as transitive/intransitive pairs).

---

## 2. Textual Patterns

### Pattern 2.1: Shared Lemma

**Signal:** [Positive] — This is a strong positive signal as different senses of the same verb are prime candidates for being grouped.

**Confidence:** [High] — This is a very reliable and frequently observed pattern among correct answers.

**Verification Type:** [Deterministic] — This is a simple string comparison of the base verb names.

**Verification Query:** Does the Tail's entity name share the same base word (lemma) as the Head's entity name, ignoring the `_VB_X` suffix?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The part of the entity name before the `_VB_` suffix is identical for the Head and the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__suppurate_VB_1`): For head `__suppurate_VB_2`, the base name "suppurate" is identical. — Hard Negative contrast: The hard negative `__cauterize_VB_1` has a different base name ("cauterize").

**Rationale:** Verbs with the same lemma but different sense numbers (e.g., `drive_VB_1`, `drive_VB_13`) often represent closely related meanings, such as different nuances of the same action or transitive vs. intransitive uses. This is a core organizing principle for verb groups.

### Pattern 2.2: Definition Synonymy

**Signal:** [Positive] — When lemmas differ, synonymy in definitions is the primary indicator of a shared semantic group.

**Confidence:** [Medium] — This pattern is effective but requires semantic interpretation, which can be ambiguous.

**Verification Type:** [Semantic] — This requires understanding the meaning of the definitions, not just matching keywords.

**Verification Query:** Does the Head's definition contain a key phrase that is synonymous with a key phrase in the Tail's definition?

**Where to Look:** The full text of the Head and Tail entity definitions.

**Accept if:** A core action or concept described in the Head's definition is semantically equivalent to a core action or concept in the Tail's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__tote_up_VB_1`): For head `__add_together_VB_2` ("make an addition by combining numbers"), the tail's definition is "determine the sum of". The concept "make an addition" is synonymous with "determine the sum". — Hard Negative contrast: For the same query, the hard negative `__aggregate_VB_1` ("amount in the aggregate to") describes a resulting state rather than the action of summing, making it a less direct synonym.

**Rationale:** The `_verb_group` relation connects verbs with closely related meanings. If their definitions describe synonymous actions, they are strong candidates for being in the same group, even if their lemmas are different.

### Pattern 2.3: Domain Mismatch in Definitions

**Signal:** [Negative] — This pattern identifies a reason to disqualify a candidate based on contextual incompatibility.

**Confidence:** [Medium] — Identifying "domain" can be subjective, but clear cases provide a strong negative signal.

**Verification Type:** [Semantic] — This requires interpreting the context and examples provided in the definitions.

**Verification Query:** Do the definitions of the Head and Tail imply distinct and incompatible domains of application?

**Where to Look:** Entity definitions, especially the example usage phrases provided in quotes.

**Accept if:** The context or example usage in the Head's definition belongs to a specific domain (e.g., weaponry, medicine, mathematics) that is clearly different from the domain implied by the Tail's definition.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__cover_VB_19`): For head `__cover_VB_9` ("hold within range of an aimed firearm"), the hard negative's definition "spread over a surface to conceal or protect" and example "This paint covers well" implies a physical coating domain, which is incompatible with the weaponry domain of the head. — Correct answer contrast: The correct answer `__extend_VB_3` ("span an interval of distance, space or time") is abstract and domain-neutral, making it compatible with the head's meaning of a firearm's range spanning a distance.

**Rationale:** Verbs in the same `_verb_group` should be applicable in similar contexts. A clear domain mismatch indicates they are not closely related in meaning, even if they share a word (like "cover").

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal `_verb_group` Edge

**Signal:** [Positive] — This is strong confirmation of a symmetric relationship that is characteristic of this relation type.

**Confidence:** [High] — This is one of the most reliable indicators, as it shows the relationship is already encoded in the graph.

**Verification Type:** [Deterministic] — It is a direct lookup for a specific edge in the graph.

**Verification Query:** Does the Tail have an existing `_verb_group` edge pointing back to the Head?

**Where to Check:** The Tail's neighbor list in the entity dictionary.

**Accept if:** The Tail's neighbor list contains the entry `_verb_group -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__extend_VB_3`): For head `__cover_VB_9`, the candidate `__extend_VB_3`'s entity dictionary entry includes `- _verb_group -> \`\_\_cover_VB_9\``. — Hard Negative contrast: For the same query, the hard negative `__spread_over_VB_1` does not have a `_verb_group` edge pointing to `__cover_VB_9`.

**Rationale:** The `_verb_group` relation is largely symmetric. The existence of the reverse edge is a very strong indicator that the forward edge is also correct, effectively confirming a pre-existing grouping.

### Pattern 3.2: Shared Derivationally Related Forms

**Signal:** [Positive] — Shared derived forms indicate a shared core meaning, which is the basis of a verb group.

**Confidence:** [High] — This is a strong and frequently observed structural signal of semantic relatedness.

**Verification Type:** [Deterministic] — This involves checking for common entities in two neighbor lists.

**Verification Query:** Do the Head and Tail share one or more neighbors via the `_derivationally_related_form` relation?

**Where to Check:** The neighbor lists of both the Head and the Tail for `_derivationally_related_form` edges.

**Accept if:** There is at least one entity that appears as a neighbor to both the Head and the Tail via a `_derivationally_related_form` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__tote_up_VB_1`): For head `__add_together_VB_2`, the head has a neighbor `- _derivationally_related_form -> \`\_\_adder_NN_2\``. The candidate `__tote_up_VB_1` also has the neighbor `- _derivationally_related_form -> \`\_\_adder_NN_2\``. — Hard Negative contrast: For the same query, the hard negative `__aggregate_VB_1`'s only derivational neighbor is `__totality_NN_3`, which is not shared with `__add_together_VB_2`.

**Rationale:** Verbs that are semantically close enough to be in the same `_verb_group` often share the same set of derived nouns and adjectives (e.g., `drive` and `ride` both relate to `ride_NN_1`). A high degree of overlap in these neighbors is a strong positive signal.

### Pattern 3.3: Pre-existing Non-`_verb_group` Relation

**Signal:** [Negative] — The existence of a more specific relation often precludes the peer-grouping `_verb_group` relation.

**Confidence:** [High] — This is a strong disqualifier based on the principle of relational specificity in a knowledge graph.

**Verification Type:** [Deterministic] — This is a direct edge lookup for specific relation types.

**Verification Query:** Does a direct relationship of type `_hypernym`, `_hypernym_inv`, or `_also_see` already exist between the Head and the Tail?

**Where to Check:** The Head's neighbor list in the entity dictionary.

**Accept if:** The Head's neighbors include the Tail via an edge that is `_hypernym`, `_hypernym_inv`, or `_also_see`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__drive_VB_14`): For head `__drive_VB_1`, the head's entity dictionary entry shows the neighbor `- _hypernym_inv -> \`\_\_drive_VB_14\``. The existence of this hierarchical relation is evidence against the peer-level `_verb_group` relation. — Correct answer contrast: For the same query, the correct answer `__drive_VB_13` has a `_verb_group` relation with the head, not a `_hypernym_inv` relation.

**Rationale:** A well-structured knowledge graph uses the most specific relation available. If a hierarchical (`_hypernym`) or referential (`_also_see`) link already exists, it is considered the primary relationship. The `_verb_group` relation is for clustering peers, so if two verbs are already in a parent/child relationship, they do not also get a peer relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Causative/Inchoative or Transitive/Intransitive Pairing

**Signal:** [Positive] — This linguistic principle is a common reason for grouping verbs and explains the semantic connection.

**Confidence:** [Medium] — This is a powerful semantic pattern when identifiable, but requires careful interpretation of definitions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their definitions, do the Head and Tail form a causative/inchoative or transitive/intransitive pair?

**Where to Apply:** Entity definitions. Look for one verb describing an action being done *to* something, and the other describing the state or process of that action happening on its own.

**Accept if:** One verb's definition can be paraphrased as "to cause X to happen" (transitive/causative) and the other's can be paraphrased as "the process of X happening" (intransitive/inchoative).

**Concrete Example:**
- For `[Positive]`: Principle: "Verbs are often grouped if one is the causative form of the other (e.g., 'to fell a tree' vs. 'the tree falls')." — Correct answer type: For `(__meliorate_VB_1`, `_verb_group`, `__meliorate_VB_2`), the head `__meliorate_VB_1` is defined as "to make better" (causative), while the tail `__meliorate_VB_2` is defined as "get better" (inchoative). This pairing is a strong reason for them to be in the same verb group. — Hard Negative contrast: For the same query, a hard negative like `__break_VB_14` ("surpass in excellence") does not form a causative/inchoative pair with "to make better"; it describes a different, though related, concept of improvement.

**Rationale:** This pattern captures a fundamental linguistic principle of verb semantics that is a primary reason for creating verb groups in a lexicon like WordNet. It provides a semantic grounding for the relationship that explains *why* two verbs are related, especially when other signals are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | First, as a high-precision filter to disqualify candidates with other relations. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | As a primary confirmation; if a reciprocal edge exists, it's a near-certain match. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When lemmas are shared; a very strong and easy-to-check positive signal.       |
| 4    | 3.2        | [Positive] | [High]     | [Deterministic]   | When candidates share derived forms; a strong indicator of shared core meaning.    |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When lemmas differ, to find synonymous meanings in definitions.            |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a specific form of semantic analysis, looking for causative/inchoative pairs. |
| 7    | 2.3        | [Negative] | [Medium]   | [Semantic]        | As a final check to disqualify candidates based on clear domain mismatches.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.3):** This is the highest-precision negative filter. If a more specific relation like `_hypernym` exists, the `_verb_group` relation is incorrect by definition of the graph's structure. It should be checked first to eliminate invalid candidates.
- **Rank 2 (3.1):** This is the most confident positive pattern. A reciprocal edge is explicit proof that the graph considers these entities to be peers.
- **Rank 3 (2.1):** Shared lemma is almost as strong as a reciprocal edge. It's a highly deterministic and precise textual signal that points to different senses of the same verb.
- **Rank 4 (3.2):** Shared derivational forms provide strong structural evidence of a shared semantic core. It's a highly reliable pattern that covers many cases where lemmas might differ.
- **Rank 5 (2.2):** Definition synonymy is the core semantic pattern for cases not covered by shared lemmas. It's ranked below the deterministic patterns because it requires interpretation, making it slightly less precise.
- **Rank 6 (4.1):** This is a specialized version of Pattern 2.2, providing a specific linguistic principle. It's useful for confirming semantic similarity but is less broadly applicable than general synonymy.
- **Rank 7 (2.3):** This negative semantic filter is useful for catching subtle mismatches but is ranked last because it's the most subjective and the positive patterns are generally sufficient. It acts as a safety net.