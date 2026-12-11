# Relation Analysis: `_also_see_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is linked to the Tail entity via the inverse of the "also see" relation, indicating that the Tail entity semantically overlaps with, functions as a near-synonym to, or belongs to the same definitional cross-reference set as the Head entity (i.e., `Tail → also_see → Head` holds in the base graph).

---

## 2. Textual Patterns

### Pattern 2.1: Grammatical Category Alignment

**Signal:** [Positive] — Candidates sharing the exact same grammatical part-of-speech strongly indicate lexical equivalence.

**Confidence:** [High] — WordNet `_also_see` relations strictly preserve syntactic category; mismatched POS definitively rules out a valid cross-reference.

**Verification Type:** [Deterministic] — Binary outcome based on exact string matching of the entity ID suffix.

**Verification Query:** Does the Candidate's entity identifier share the identical part-of-speech suffix as the Head?

**Where to Look:** The final alphabetic segment of the entity ID (e.g., `_JJ_`, `_VB_`, `_NN_`).

**Accept if:** The Candidate's ID ends with the exact same POS tag suffix as the Head entity (e.g., both end in `_JJ_` or both in `_VB_`).

**Concrete Example:** Correct answer (`__take_VB_4`): Ends in `_VB_`, matching Head `__take_in_VB_8`'s `_VB_` suffix. — Hard Negative contrast: While several Hard Negatives in the test set also match POS, any candidate ending in a different tag (e.g., `_NN_` vs `_VB_`) would fail this deterministic check immediately.

**Rationale:** Ensures syntactic compatibility before deeper semantic evaluation. In lexical databases, `_also_see` exclusively links items of identical grammatical function.

### Pattern 2.2: Definitional Core Concept Overlap

**Signal:** [Positive] — Overlapping key phrases in definitions indicate the entities occupy the same semantic slot.

**Confidence:** [Medium] — Requires interpretation of paraphrased definitions; absence of literal string matches does not imply false, as synonyms may use different wording for the same concept.

**Verification Type:** [Semantic] — Requires evaluating whether two descriptions denote the same underlying action, state, or quality.

**Verification Query:** Do the Head's description and the Candidate's description reference the same core action, state, or quality using overlapping or directly substitutable terminology?

**Where to Look:** Entity definitions/descriptions.

**Accept if:** Both descriptions contain overlapping key phrases denoting the same fundamental property (e.g., intensity, closure, moral alignment, or developmental stage).

**Concrete Example:** Correct answer (`__intense_JJ_1`): Definition states `"possessing or displaying a distinctive feature to a heightened degree"`, aligning with Head `__immoderate_JJ_1`'s `"beyond reasonable limits"`. — Hard Negative contrast: `__sexy_JJ_1` describes `"marked by or tending to arouse sexual desire or interest"`, lacking conceptual overlap with the Head's domain of magnitude/extremity.

**Rationale:** `_also_see` in WordNet bridges lemmas defined by the same core predicate. Semantic alignment of the definitional core reliably surfaces true synonyms or near-synonyms.

---

## 3. Structural Patterns

### Pattern 3.1: Direct Reverse Cross-Reference Edge

**Signal:** [Positive] — An explicit back-link via the base relation provides definitive graph-level confirmation.

**Confidence:** [High] — Directly observable edge presence yields a binary truth value; structurally unambiguous.

**Verification Type:** [Deterministic] — Binary outcome based on exact neighbor list inspection.

**Verification Query:** Does the Candidate's dictionary entry explicitly list the Head entity under its `_also_see` or `_also_see_inv` neighbor relations?

**Where to Check:** The `Neighbors` section of the Candidate's Entity Dictionary entry.

**Accept if:** The Candidate's neighbor list contains `- _also_see -> \`\_Head_Name\`` or `- _also_see_inv -> \`\_Head_Name\``.

**Concrete Example:** Correct answer (`__intense_JJ_1`): Explicitly lists `- _also_see_inv -> \`\_\_immoderate\_JJ\_1\`` (the Head). — Hard Negative contrast: `__profound_JJ_1` lists `- _also_see -> \|\|__intense\_JJ\_1\|\|`, which points to a different neighbor entirely, not establishing a direct link to the Head.

**Rationale:** Leverages the bidirectional nature of synonym cross-references. When present, this edge is the strongest possible structural signal for `_also_see_inv`.

### Pattern 3.2: Shared Derivational Morphological Family

**Signal:** [Positive] — Sharing `_derivationally_related_form` neighbors indicates the entities belong to the same lexical derivation tree.

**Confidence:** [Medium] — Highly indicative of lexical proximity, though distinct lemmas in the same derivational family may occasionally diverge semantically.

**Verification Type:** [Deterministic] — Binary outcome based on set intersection of neighbor lists.

**Verification Query:** Is there at least one entity connected via `_derivationally_related_form` to both the Head and the Candidate?

**Where to Check:** Intersection of `_derivationally_related_form` edges in both Head and Candidate dictionary entries.

**Accept if:** The intersection of Head's and Candidate's `_derivationally_related_form` neighbor lists contains at least one common entity ID.

**Concrete Example:** Correct answer (`__just_JJ_1`): Shares the derivational form `- _derivationally_related_form -> \|\|__justness\_NN\_2\|\|` with Head `__just_JJ_3`. — Hard Negative contrast: `__straight_JJ_6` has no shared `- _derivationally_related_form` targets with `__just_JJ_3`.

**Rationale:** WordNet groups closely related lemmas under shared derivational stems. Co-occurrence of derivational forms strongly predicts cross-reference eligibility in `_also_see`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Lexical Substitutability in Synonym Sets

**Signal:** [Positive] — Candidates that function as standard lexical variants for the exact same sense satisfy the semantic requirement of the relation.

**Confidence:** [High] — Domain-specific naming conventions in lexicographical databases strictly enforce interchangeability for `_also_see` links.

**Verification Type:** [Semantic] — Requires interpreting entity definitions and applying linguistic substitution tests beyond literal text matching.

**Verification Query:** Can the Candidate plausibly substitute for the Head in the Head's primary definitional context without altering the core conceptual meaning?

**Where to Apply:** Compare the semantic scope and functional usage described in both entities' definitions.

**Accept if:** The Candidate represents a standard lexical variant, nuance shift, or categorical peer for the exact same definitional slot as the Head, rather than a tangentially related or metaphorical extension.

**Concrete Example:** Principle: `_also_see` links lemmas occupying the same semantic slot in cross-reference lists. — Correct answer type: `__shut_VB_1` (`"move so that an opening or passage is obstructed; make shut"`) acts as a direct semantic counterpart to Head `__shut_in_VB_1` (`"surround completely"`), both fulfilling the core conceptual slot of enclosure/closure. — Hard Negative contrast: `__lock_VB_1` (`"fasten with a latch"`) introduces a specific mechanical constraint not implied by the broader `__shut_in_VB_1` definition, making it a specialized hyponym rather than a direct cross-referenced peer.

**Rationale:** General lexicographical principles dictate that `_also_see` targets are interchangeable at the lemma level. This pattern captures valid pairs where direct graph edges or morphological ties are sparse, relying instead on established synonym clustering norms.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **3.1** | [Positive] | High | Deterministic | Primary filter: Check if Candidate's dictionary explicitly links back to Head via `_also_see`/`_also_see_inv`. |
| 2 | **3.2** | [Positive] | Medium | Deterministic | Secondary structural filter: Check for shared `_derivationally_related_form` neighbors. |
| 3 | **2.1** | [Positive] | High | Deterministic | Mandatory pre-check: Verify exact POS suffix match between Head and Candidate. |
| 4 | **2.2** | [Positive] | Medium | Semantic | Content filter: Evaluate definitional keyword overlap and core concept alignment. |
| 5 | **4.1** | [Positive] | High | Semantic | Fallback/Discriminator: Apply lexical substitutability reasoning when KG-observable signals are ambiguous or absent. |

**Priority rationale:**
- Pattern 3.1 is ranked first because the existence of a direct reverse cross-reference edge is the ground-truth structural signature of `_also_see_inv` in this dataset, yielding perfect precision when present.
- Pattern 3.2 ranks second due to its deterministic nature and strong predictive power for lexical closeness, even when direct `_also_see` edges are missing.
- Pattern 2.1 (POS Match) is mandatory early-stage validation; while not discriminative enough alone (as many HNs share POS), it eliminates syntactically invalid candidates instantly.
- Pattern 2.2 handles cases where graph edges are unobserved but definitions clearly mirror each other.
- Pattern 4.1 serves as the expert-domain fallback, capturing subtle synonym distinctions that surface text/graph signals might miss, particularly for complex phrasal verbs or nuanced adjectives.