# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** The Head and Tail entities are words that share a common morphological root, often differing by part of speech (e.g., noun vs. verb) or through affixation (e.g., `steward` -> `stewardship`).

---

## 2. Textual Patterns

### Pattern 2.1: Shared Root Word in Entity Names

**Signal:** [Positive] — This is a direct signal of a morphological relationship, which is the basis of this relation.

**Confidence:** [High] — The presence of a shared linguistic root is the most common and reliable indicator of a derivational relationship.

**Verification Type:** [Deterministic] — This can be checked programmatically using stemming algorithms and string matching.

**Verification Query:** "Does the Head's name share a common linguistic root or stem with the Tail's name?"

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The stemmed primary word in the Head's name matches the stemmed primary word in the Tail's name (e.g., 'grantee' and 'grant' both stem to 'grant').

**Concrete Example:**
- For `[Positive]`: Correct answer (`__grant_VB_2` for head `__grantee_NN_1`): The name `grantee` and `grant` share the common root "grant". — Hard Negative contrast: For head `__grantee_NN_1`, the hard negative `__subsidize_VB_2` does not share a root with "grantee".

**Rationale:** This pattern captures the fundamental nature of derivational forms, where different words are built upon the same base morpheme. It is highly effective for pairs like `(tuner, tune)`, `(prayer, pray)`, and `(serial, series)`.

### Pattern 2.2: Tail Definition Confirms Head

**Signal:** [Positive] — The Tail's definition explicitly mentioning the Head's root word serves as a direct confirmation of the relationship.

**Confidence:** [High] — This pattern is equivalent to a textual entailment, where the definition of one entity validates its connection to another.

**Verification Type:** [Semantic] — It requires identifying the Head's root word within the Tail's definition text, which is a semantic match.

**Verification Query:** "Does the Tail's definition contain a word that is morphologically related to the Head's name?"

**Where to Look:** The Tail's definition text.

**Accept if:** The definition of the Tail entity contains a word that shares the same root/stem as the Head entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__stewardship_NN_1` for head `__steward_NN_3`): The definition of `__stewardship_NN_1` is "the position of **steward**". — Hard Negative contrast: For head `__steward_NN_3`, the hard negative `__custodianship_NN_1` has the definition "the position of custodian", which does not contain the word "steward".

**Rationale:** This pattern is extremely reliable for certain types of derivations, such as nouns representing a position or role (e.g., `-ship`, `-dom`), where the definition explicitly names the base concept.

### Pattern 2.3: Head Definition Confirms Tail

**Signal:** [Positive] — The Head's definition containing the Tail's root word indicates a strong semantic link that often accompanies a derivational one.

**Confidence:** [High] — Similar to the previous pattern, this provides strong textual evidence, often bridging cases where names alone are insufficient (e.g., synonyms).

**Verification Type:** [Semantic] — It requires finding the Tail's root word within the Head's definition, which involves semantic understanding.

**Verification Query:** "Does the Head's definition contain a word that is morphologically related to the Tail's name?"

**Where to Look:** The Head's definition text.

**Accept if:** The definition of the Head entity contains a word that shares the same root/stem as the Tail entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__moderation_NN_4` for head `__soften_VB_5`): The definition of `__soften_VB_5` is "make less severe or harsh; 'He **moderated** his tone when the students burst out in tears'". — Hard Negative contrast: For head `__soften_VB_5`, the root of the hard negative `__weakener_NN_1` ("weaken") does not appear in the head's definition.

**Rationale:** This pattern is crucial for cases where the derivational link is semantic rather than purely lexical (e.g., `soften` and `moderate` are related in meaning). The definition provides the necessary context to confirm the link.

### Pattern 2.4: Semantic Drift Disqualifies

**Signal:** [Negative] — This pattern identifies cases where words share a root but have diverged in meaning, making them incorrect derivations for a specific word sense.

**Confidence:** [Medium] — This is a powerful filter for disambiguation, but it requires careful semantic analysis of definitions and can be subtle.

**Verification Type:** [Semantic] — It requires comparing the semantic context of the Head and Tail definitions to detect a mismatch.

**Verification Query:** "Do the definitions of the Head and Tail, despite sharing a root word, refer to clearly distinct and incompatible concepts?"

**Where to Look:** The definitions of both the Head and Tail entities.

**Accept if:** The Head's definition implies a specific context (e.g., tangible assets, abstract concepts) that is not shared by or is contradicted by the Tail's definition.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__grant_VB_1` for head `__grantee_NN_1`): The head `__grantee_NN_1` is "a recipient of a grant," implying a tangible asset like money or property. The hard negative `__grant_VB_1` is defined as "let have; 'grant permission'", which refers to an abstract allowance. — Correct answer contrast: The correct answer `__grant_VB_2` is defined with "Funds are granted...", which aligns with the tangible asset sense of the head.

**Rationale:** WordNet senses are fine-grained. Even if two words share a root, they are not derivationally related if they belong to completely different semantic fields (e.g., granting permission vs. granting funds). This pattern helps prune these false positives.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relationship

**Signal:** [Positive] — This pattern leverages the fact that the `_derivationally_related_form` relation is typically symmetric in the knowledge graph.

**Confidence:** [High] — If the inverse relationship is already present in the graph, it is almost certain that the forward relationship is also valid.

**Verification Type:** [Deterministic] — This is a direct lookup of an existing edge in the graph.

**Verification Query:** "Does an existing `_derivationally_related_form` edge exist from the Tail to the Head?"

**Where to Check:** The Tail entity's list of outgoing neighbors.

**Accept if:** The Tail has an outgoing `_derivationally_related_form` edge that points to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__run_off_VB_1` for head `__absconder_NN_1`): The entity dictionary for `__run_off_VB_1` shows the edge: `- _derivationally_related_form -> \`\_\_absconder_NN_1\``. — Hard Negative contrast: The dictionary entry for the hard negative `__turn_tail_VB_1` does not contain an outgoing `_derivationally_related_form` edge to `__absconder_NN_1`.

**Rationale:** This is the most precise structural pattern. Its presence is a near-definitive confirmation of the relation, making it an excellent first check.

### Pattern 3.2: Competing Derivation from a Common Source

**Signal:** [Negative] — This pattern identifies "sibling" terms that are both derived from a common source but are not derivationally related to each other.

**Confidence:** [High] — This structure is a very common source of hard negatives, as the entities are semantically close but not directly related. Identifying this pattern is a reliable way to disqualify candidates.

**Verification Type:** [Deterministic] — This involves checking for a specific 2-hop path structure in the graph.

**Verification Query:** "Do the Head and the Tail both have an outgoing `_derivationally_related_form` edge to the same third entity?"

**Where to Check:** The outgoing `_derivationally_related_form` neighbors of both the Head and the Tail.

**Accept if:** There exists an entity `C` such that the graph contains both the edge `(Head, _derivationally_related_form, C)` and the edge `(Tail, _derivationally_related_form, C)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__bolt_NN_7` for head `__absconder_NN_1`): The head `__absconder_NN_1` has an edge `- _derivationally_related_form -> \`\_\_run_off_VB_1\``. The hard negative `__bolt_NN_7` also has an edge `- _derivationally_related_form -> \`\_\_run_off_VB_1\``. — Correct answer contrast: The correct answer `__run_off_VB_1` is the target of the head's edge; it does not share a common outgoing derivational link with the head.

**Rationale:** Two distinct nouns derived from the same verb (e.g., `absconder` and `decampment` from `run_off`) are usually not derivationally related to each other. This pattern effectively identifies and filters these plausible but incorrect "sibling" candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Common Derivational Affixes

**Signal:** [Positive] — This pattern applies general linguistic knowledge about how words are formed in English.

**Confidence:** [Medium] — While common affix patterns (`-er`, `-tion`, `-ship`) are strong indicators, they are heuristics and can have exceptions. The signal is less certain than direct evidence from definitions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Does the relationship between the Head and Tail's names and parts-of-speech follow a standard English derivational affix pattern?"

**Where to Apply:** The entity names and their part-of-speech tags (e.g., `_NN_`, `_VB_`).

**Accept if:** The Head and Tail share a common stem, and their differing suffixes and parts-of-speech correspond to a known derivational rule (e.g., verb + `-er` -> agent noun; noun + `-ship` -> position noun).

**Concrete Example:**
- For `[Positive]`: Principle: "Agent nouns are often formed by adding the suffix '-er' to a verb stem." — Correct answer type: For a head like `__tuner_NN_1` (an agent noun), a derivationally related verb is `__tune_up_VB_2`. The `tuner`/`tune` pair fits this morphological rule. — Hard Negative contrast: A candidate like `__harmonize_VB_2` does not share the `tune` stem with `__tuner_NN_1`, so this morphological rule does not apply, indicating it's likely not the correct derivational source.

**Rationale:** This pattern formalizes the linguistic principles behind the relation. It acts as a valuable heuristic when textual definitions are sparse or when simple root matching is ambiguous, by checking if the transformation between the words is morphologically valid.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; if the symmetric edge exists, the relation is confirmed. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | As a high-precision filter to remove "sibling" entities.                   |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | When the Tail's definition explicitly names the Head's root.               |
| 4    | 2.3        | [Positive] | [High]     | [Semantic]        | When the Head's definition contains the Tail's root, linking related concepts. |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | As a broad, high-coverage check for a shared morphological root.           |
| 6    | 2.4        | [Negative] | [Medium]   | [Semantic]        | To disambiguate senses when roots match but meanings have drifted.         |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback heuristic based on linguistic rules when other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** The symmetric graph edge is the most precise and computationally cheapest signal. It's direct evidence from the KG.
- **Rank 2 (3.2):** This negative structural pattern is highly effective at pruning common, structurally-close hard negatives, significantly improving precision.
- **Rank 3 & 4 (2.2, 2.3):** Definition-based confirmations are extremely strong semantic evidence, almost as good as a direct graph link. They are ranked next for their high precision.
- **Rank 5 (2.1):** Shared root word is the core of the relation but is ranked below definition/structural patterns because simple string/stem matching can be noisy without the context provided by definitions.
- **Rank 6 (2.4):** The semantic drift filter is a refinement on top of the shared root pattern. It applies only after a root match is found, making it a secondary, disambiguating step.
- **Rank 7 (4.1):** The general knowledge pattern on affixes is the most abstract heuristic. It's valuable when other signals are absent but is less reliable than evidence grounded directly in the specific entity's data.