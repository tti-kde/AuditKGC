# Relation Analysis: `_also_see_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is related to the Tail entity through an `_also_see` relationship (i.e., the Tail points to the Head via `_also_see`).

---

## 2. Textual Patterns

### Pattern 2.1: Part of Speech (POS) Suffix Match

**Signal:** [Positive] — Correct answers almost always share the same linguistic category (part of speech) as the Head.

**Confidence:** [High] — In lexical knowledge graphs, `_also_see` relations typically link words of the same grammatical class (e.g., adjective to adjective).

**Verification Type:** [Deterministic] — The part of speech is explicitly encoded in the entity name suffix (e.g., `_JJ`, `_VB`, `_NN`).

**Verification Query:** Does the Tail entity's name end with the same part-of-speech suffix as the Head entity's name?

**Where to Look:** Examine the alphanumeric suffix following the underscore at the end of both the Head and Tail entity names.

**Accept if:** The suffixes match (e.g., both end in `_JJ` or both end in `_VB`).

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__of_import_JJ_1` for Head `__significant_JJ_1`): "__of_import_JJ_1" — Hard Negative contrast: "__one_by_one_RB_1" (suffix `_RB` does not match `_JJ`).

**Rationale:** This pattern effectively filters out candidates that are grammatically incompatible with the semantic context of the Head.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Derivational Noun Neighbor

**Signal:** [Positive] — Correct answers often share a common neighbor that represents the abstract noun form of their shared semantic concept.

**Confidence:** [Medium] — While frequent in adjective-based queries, this signal may be absent in verb-based queries where derivations are less explicitly linked in the local subgraph.

**Verification Type:** [Deterministic] — This relies on observing specific, verbatim edges in the Entity Dictionary.

**Verification Query:** Does the Candidate (Tail) share a neighbor with the Head that is an entity with a `_NN` (noun) suffix?

**Where to Check:** Compare the list of neighbors for the Head and the Tail in the Entity Dictionary to identify shared entities with `_NN` suffixes.

**Accept if:** There exists at least one entity $E$ such that $(Head, \text{any\_rel}, E)$ and $(Tail, \text{any\_rel}, E)$ are both true, and $E$ ends in `_NN`.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__just_JJ_1` for Head `__just_JJ_3`): `- _also_see -> __just_JJ_1` and `- _also_see_inv -> __justness_NN_2` (Head) / `- _derivationally_related_form -> __justness_NN_2` (Tail) — Hard Negative contrast: "__honourable_JJ_1" (shares `__just_JJ_1` but lacks the specific shared derivational noun link found in the target).

**Rationale:** In thesaurus-like relations, related adjectives are often connected through their shared noun forms (e.g., "just" and "justice").

---

## 4. General Knowledge Patterns

### Pattern 4.1: Thesaurus-Style Semantic Synonymy

**Signal:** [Positive] — The Tail entity is typically a synonym, near-synonym, or a closely related concept within the same narrow semantic domain as the Head.

**Confidence:** [High] — The `_also_see` relation is fundamentally designed to provide lexical alternatives or related topical entries.

**Verification Type:** [Semantic] — Determining synonymy requires linguistic interpretation rather than literal string matching.

**Verification Query:** Is the Tail entity conceptually synonymous with or a member of the same narrow semantic field as the Head?

**Where to Apply:** Consider the definitions provided for both the Head and the Tail. Evaluate whether the core meaning of one encompasses or closely parallels the core meaning of the other.

**Accept if:** The Tail describes a similar quality, action, or state as the Head, even if the phrasing differs (e.g., "significant" vs "of importance").

**Concrete Example:** 
- For `[Positive]`: Principle: "Relational links in thesauri connect words with overlapping semantic boundaries." — Correct answer type: "Words expressing similar intensity or qualitative states (e.g., 'immoderate' and 'intense') satisfy this." — Hard Negative contrast: "Words that are loosely related but belong to different semantic nuances (e.g., 'unreal' vs 'wrong') do not satisfy this."

**Rationale:** This captures the core purpose of the `_also_see` relation, which structural or textual patterns might miss when the entities use completely different vocabularies.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.1 | [Positive] | [High] | [Deterministic] | Use first to prune candidates with incorrect Part of Speech. |
| 2 | 4.1 | [Positive] | [High] | [Semantic] | Use as the primary driver to identify meaningful lexical relationships. |
| 3 | 3.1 | [Positive] | [Medium] | [Deterministic] | Use to confirm candidates that show explicit structural derivation. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a highly efficient, low-cost deterministic filter that immediately eliminates grammatically nonsensical candidates.
- **Pattern 4.1** is ranked second because, while semantic, it captures the actual intent of the relation; it is the most robust way to handle cases where the graph structure is sparse.
- **Pattern 3.1** is ranked third because it is highly precise but has lower coverage (it only works when the graph explicitly contains the derivational noun path).