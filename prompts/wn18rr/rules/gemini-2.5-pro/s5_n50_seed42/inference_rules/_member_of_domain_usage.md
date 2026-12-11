# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Tail is a word or phrase whose usage is characteristic of, or classified by, the domain specified by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Explicitly Mentions Tail

**Signal:** [Positive] — The Head's definition provides explicit, curated examples, which are highly reliable.

**Confidence:** [High] — This is the strongest form of evidence, as it's a direct statement of the relationship within the entity's own description.

**Verification Type:** [Deterministic] — This is a direct string or token match within the Head's definition text.

**Verification Query:** Does the Head's definition text contain the Tail's entity name, typically as an example in a list or a descriptive clause?

**Where to Look:** The full definition text of the Head entity.

**Accept if:** The Tail's name appears verbatim (often in single quotes) within the Head's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__brunch_NN_1`): The definition of the Head `__portmanteau_word_NN_1` is "a new word formed by joining two others and combining their meanings; `smog' is a blend of `smoke' and `fog'"; "`motel' is a portmanteau word made by combining `motor' and `hotel'"; "`brunch' is a..." — Hard Negative contrast: The definition of `__portmanteau_word_NN_1` does not contain the string "motel_room".

**Rationale:** When a concept's definition includes examples, those examples are canonical instances. This pattern captures these explicitly provided instances.

### Pattern 2.2: Tail Definition Contains Matching Usage Note

**Signal:** [Positive] — The Tail's definition explicitly categorizes itself in a way that matches the Head's category.

**Confidence:** [High] — This is a form of self-identification where the Tail entity's description aligns perfectly with the Head's classification.

**Verification Type:** [Semantic] — It requires matching the concept of the usage note (e.g., "superlative") to the concept of the Head entity.

**Verification Query:** Does the Tail's definition begin with a parenthetical note or descriptive phrase that semantically matches the Head entity?

**Where to Look:** The beginning of the Tail's definition text.

**Accept if:** The Tail's definition contains a usage note like `(superlative of...)`, `(ethnic slur)`, or `obscene terms for...` that corresponds to the Head's meaning.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__best_JJ_1`): The definition for this Tail is "(superlative of `good')...". The note "superlative" directly matches the Head `__superlative_NN_1`. — Hard Negative contrast: The definition for `__superior_JJ_1` is "of high or superior quality or performance...", which lacks a "superlative" usage note.

**Rationale:** Many entities representing specific terms are defined with a usage label. When this label matches the Head category, it confirms the relationship. This is especially effective for linguistic and usage-based categories.

### Pattern 2.3: Tail is a Linguistic Unit

**Signal:** [Positive] — This pattern enforces the core semantic of the relation: the Tail must be a term or expression, not a person, place, or abstract concept.

**Confidence:** [Medium] — While a good heuristic, the phrasing of definitions can be ambiguous, making it a softer signal than an explicit usage note.

**Verification Type:** [Semantic] — It requires interpreting the definition to determine if it describes a linguistic object or something else.

**Verification Query:** Does the Tail's definition describe a word, term, phrase, or expression, rather than a person, object, place, or abstract concept?

**Where to Look:** The Tail's definition text.

**Accept if:** The definition contains phrases like "term for", "word for", "name for", "expression", or otherwise indicates it is describing a linguistic unit.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__darky_NN_1`): The definition is "(ethnic slur) offensive term for Black people". The phrase "term for" clearly indicates it is a linguistic unit. — Hard Negative contrast: The definition for `__ethnic_minority_NN_1` is "a group that has different national or cultural traditions...". This describes a group of people, not a term.

**Rationale:** This pattern captures the fundamental type constraint on the Tail entity. The domain of usage applies to terms, so if the Tail is not a term, the relation cannot hold.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Hyponym of the Head

**Signal:** [Negative] — A hyponym of a category is a sub-category, not a member of the category.

**Confidence:** [High] — This is a strong structural exclusion based on ontological principles. The `_member_of` relation is distinct from the `_hypernym` (is-a) relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `_hypernym` edge pointing to the Head?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains an entry `_hypernym -> Head`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__bawdy_NN_1`): `- _hypernym -> \`\_\_vulgarism_NN_1\`` — The Tail is a hyponym (a sub-type) of the Head `__vulgarism_NN_1`, not an instance of it.
- Correct answer contrast: The correct answer `__shit_NN_2` is not a hyponym of `__vulgarism_NN_1`; its hypernym is `__rot_NN_3`.

**Rationale:** This pattern correctly distinguishes between class membership (the target relation) and subclass relationships (`_hypernym`). A word can be an instance of a vulgarism, but a sub-category like "bawdy" is not an instance.

### Pattern 3.2: Competing Regional Relation Exists

**Signal:** [Negative] — The existence of a `_member_of_domain_region` relation implies the term is a regionalism native to that area, which appears to be mutually exclusive with the `_member_of_domain_usage` relation in the sample data.

**Confidence:** [High] — In the provided data, these two relations are used to mark different kinds of regional associations, and their co-occurrence for the same Head-Tail pair is treated as incorrect.

**Verification Type:** [Deterministic] — This checks for a specific edge between the Head and Tail.

**Verification Query:** Does a `_member_of_domain_region` edge already exist from the Head to the Tail?

**Where to Check:** The Head's outgoing edges or the Tail's incoming edges.

**Accept if:** An edge `(Head, _member_of_domain_region, Tail)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__saveloy_NN_1`): The entity `__saveloy_NN_1` has the neighbor `- _member_of_domain_region_inv -> \`\_\_united_kingdom_of_great_britain_and_northern_ireland_NN_1\``, which implies the disqualifying edge `(__united_kingdom_..., _member_of_domain_region, __saveloy_NN_1)` exists.
- Correct answer contrast: The correct answer `__fries_NN_1` does not have a `_member_of_domain_region_inv` edge from the Head `__united_kingdom_...`.

**Rationale:** The knowledge graph curators seem to use `_member_of_domain_region` for terms native to a region and `_member_of_domain_usage` for terms with noteworthy usage (e.g., Americanisms in the UK). This pattern leverages that observed distinction.

### Pattern 3.3: Shared Domain Category via Inverse Relation

**Signal:** [Positive] — If a candidate Tail is already known to be a member of a related usage domain, it is more likely to be a member of the current query domain.

**Confidence:** [Medium] — This relies on a 2-hop path and a semantic similarity check between the two domains, making it less direct than other patterns.

**Verification Type:** [Semantic] — It requires finding an edge and then semantically comparing the source of that edge (`X`) with the current query Head.

**Verification Query:** Does the Tail have an incoming `_member_of_domain_usage` edge from another entity `X`, where `X` is semantically related (e.g., a synonym or hypernym) to the current Head?

**Where to Check:** The Tail's neighbor list for `_member_of_domain_usage_inv` edges.

**Accept if:** The Tail has a neighbor `X` via `_member_of_domain_usage_inv`, and `X` is semantically close to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__chink_NN_1`): For the query `(__ethnic_slur_NN_1, ..., ?)`, the Tail has the neighbor `- _member_of_domain_usage_inv -> \`\_\_disparagement_NN_1\``. The domain `__disparagement_NN_1` is a broader category that encompasses the query Head `__ethnic_slur_NN_1`.
- Hard Negative contrast: The hard negative `__ethnic_minority_NN_1` has no `_member_of_domain_usage_inv` edges, so it is not known to be a member of any related usage domain.

**Rationale:** This pattern captures the idea that terms belonging to one specific usage category (e.g., `ethnic_slur`) often also belong to a more general one (e.g., `disparagement`). The presence of the general relation provides evidence for the specific one.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Class-Instance Relationship

**Signal:** [Positive] — This pattern captures the core ontological meaning of the relation for most cases: the Tail is an instance of the class defined by the Head.

**Confidence:** [Medium] — This requires external, real-world knowledge to verify the classification, which can be subjective and is not directly encoded in the graph data.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a general linguistic or ontological perspective, is the Tail entity a specific instance or example of the class described by the Head entity?

**Where to Apply:** The conceptual meaning of the Head and Tail entities, especially when the Head is a linguistic or logical category.

**Accept if:** The Tail can be logically classified as a member of the Head's category based on common knowledge.

**Concrete Example:**
- For `[Positive]`: Principle: "A superlative is a form of an adjective or adverb expressing the highest degree of a quality." — Correct answer type: For the Head `__superlative_NN_1`, a Tail like `__best_JJ_1` is the superlative form of 'good', making it a canonical instance of the class. — Hard Negative contrast: A Tail like `__superior_JJ_1` is a comparative adjective, not a superlative. An expert would not classify it as an instance of the 'superlative' class.

**Rationale:** This pattern provides a fallback when textual and structural signals are weak. It formalizes the intuitive check of whether the candidate "makes sense" as an example of the Head category, which is crucial for distinguishing between closely related concepts (e.g., comparative vs. superlative).

### Pattern 4.2: Regional Language Variation

**Signal:** [Positive] — This pattern addresses the specific case where the Head is a region, relying on sociolinguistic knowledge about dialects.

**Confidence:** [Low] — This requires nuanced knowledge of language variation (e.g., British vs. American English) that is highly specific and not always clear-cut.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** When the Head is a geographical region, is the Tail a term known to have a specific or distinct usage within that region's dialect?

**Where to Apply:** The Head and Tail entities, when the Head is a geographical region like `__united_kingdom_...`.

**Accept if:** The Tail is a term whose usage is noteworthy in the context of the Head region's dialect (e.g., it is a native regionalism, or a non-native term like an Americanism used in the UK).

**Concrete Example:**
- For `[Positive]`: Principle: "British and American English have different words for some common items." — Correct answer type: For the Head `__united_kingdom_...`, the Tail `__fries_NN_1` is an American term for what are called 'chips' in the UK. Its usage is a known point of lexical variation, making it a valid candidate. — Hard Negative contrast: `__home_fries_NN_1` is also an American term, but its contrast with a specific UK equivalent is less prominent, making it a less likely candidate for inclusion in the KG for this specific relation.

**Rationale:** This pattern explains the otherwise confusing case where the domain is a region. It moves beyond simple "is this term used here?" to "is the *usage* of this term in this region noteworthy?". It's a necessary but low-confidence tool for handling these specific queries.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always; provides definitive evidence from the Head's own definition.       |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | Always; provides definitive evidence from the Tail's self-description.     |
| 3    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always; strong structural rule to disqualify sub-categories.               |
| 4    | 3.2        | [Negative] | [High]     | [Deterministic]   | When Head is a region; strong rule to disqualify competing relations.      |
| 5    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Always; enforces the basic type constraint that the Tail must be a term.   |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | When Tail has `_member_of_domain_usage_inv` edges; finds supporting evidence. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback when KG signals are inconclusive; checks core class membership. |
| 8    | 4.2        | [Positive] | [Low]      | [Semantic]        | As a last resort when the Head is a region and other signals are absent.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-2 (2.1, 2.2):** These are the highest precision patterns, finding direct, explicit textual evidence of the relationship in the entity definitions. They are the most reliable signals.
- **Rank 3-4 (3.1, 3.2):** These are high-confidence, deterministic negative patterns. They are ranked highly because they can definitively and efficiently prune incorrect candidates based on clear structural rules.
- **Rank 5 (2.3):** This pattern enforces a fundamental semantic constraint. It is ranked below the most deterministic patterns but above more complex reasoning, as it's a crucial and broadly applicable filter.
- **Rank 6 (3.3):** This structural pattern is useful but requires a 2-hop path and semantic reasoning, making it less precise and more computationally intensive than the patterns above it.
- **Rank 7-8 (4.1, 4.2):** These General Knowledge patterns are ranked last as they rely on external knowledge not present in the graph. They are essential for resolving ambiguity when KG-native signals are sparse or absent but are less reliable and objective than patterns grounded in the data itself. Pattern 4.1 is more general and thus ranked above the highly specific and lower-confidence 4.2.