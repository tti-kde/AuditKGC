# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The Head entity belongs to the same semantic or lexical verb group as the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Morphological Stem Similarity

**Signal:** [Positive] — Verbs within the same group often share the same linguistic root or stem.

**Confidence:** [Medium] — While many groups consist of morphological variants (e.g., `suppurate` $\rightarrow$ `suppurate`), many others are purely semantic synonyms with different roots (e.g., `add together` $\rightarrow$ `tote up`).

**Verification Type:** [Deterministic] — This can be checked by comparing the character substrings of the entities before the `_VB_#` suffix.

**Verification Query:** Does the Head's name and the Tail's name share a significant common substring before their respective `_VB_` markers?

**Where to Look:** Examine the entity names, specifically the portion preceding the `_VB_` suffix.

**Accept if:** The Head and Tail share a common verbal root.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__suppurate_VB_1`): "suppurate" — Hard Negative contrast: `__cauterize_VB_1`: "cauterize" (no shared root with `suppurate`).

**Rationale:** Lexical variations of the same verb (e.g., different meanings of "drive" or "give") are frequently grouped together using the same base word.

---

## 3. Structural Patterns

### Pattern 3.1: Direct Verb Group Membership

**Signal:** [Positive] — The Tail is explicitly connected to the Head via a `_verb_group` edge.

**Confidence:** [High] — In all provided successful completions, the Tail is a direct one-hop neighbor of the Head via this specific relation.

**Verification Type:** [Deterministic] — This is a binary check of the graph adjacency list.

**Verification Query:** Does the Head entity have a `_verb_group` edge leading directly to the Tail entity?

**Where to Check:** Examine the neighbor list of the Head entity in the Entity Dictionary.

**Accept if:** The edge `_verb_group -> [Tail]` exists in the Head's neighbor list.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__drive_VB_1`): `- _verb_group -> __drive_VB_13` — Hard Negative contrast: `__drive_VB_14`: (does not contain `- _verb_group -> __drive_VB_14` in its neighbors; it only has hypernym relations).

**Rationale:** The `_verb_group` relation is defined by these explicit edges; the presence of the edge is the most reliable indicator of membership in this dataset.

### Pattern 3.2: Non-Identity Constraint

**Signal:** [Negative] — A verb cannot belong to a group consisting solely of itself.

**Confidence:** [High] — This is a standard requirement for knowledge graph completion to prevent trivial self-loops.

**Verification Type:** [Deterministic] — A direct comparison of two entity strings.

**Verification Query:** Is the Tail entity different from the Head entity?

**Where to Look:** Compare the full string name of the Head and the Tail.

**Accept if:** The Tail is NOT the same entity as the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__suppurate_VB_2`): "suppurate" (matches Head) — Correct answer contrast: `__suppurate_VB_1`: "suppurate" (distinct entity due to different sense index).

**Rationale:** In automated KG completion, predicting the Head as its own Tail is a common failure mode that provides no new information.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Functional Synonymy

**Signal:** [Positive] — Members of a verb group represent different ways to describe the same action or undergo the same process.

**Confidence:** [Medium] — While highly accurate for semantic groups, it is difficult to verify without natural language processing.

**Verification Type:** [Semantic] — Requires interpreting the meaning of the verbs.

**Verification Query:** Do the Head and Tail describe conceptually similar actions or events?

**Where to Apply:** Consider the definitions of both entities and determine if they share a core functional purpose (e.g., "to total" vs "to add up").

**Accept if:** The two verbs are either synonyms, phrasal variants of each other, or different lexical realizations of the same semantic concept.

**Concrete Example:**
- For `[Positive]`: Principle: "Verbs in a group share a core semantic concept." — Correct answer type: "To 'tote up' and to 'add together' both describe the act of summation." — Hard Negative contrast: "To 'average out' describes a different mathematical process (finding a mean) than simple summation."

**Rationale:** This pattern captures the underlying reason for the relation's existence, covering cases where textual and structural signals fail (e.g., when verbs are synonyms but share no common root or edges in a sparse subgraph).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Positive] | [High] | [Deterministic] | Primary discriminator: if the edge exists, the candidate is valid. |
| 2 | 3.2 | [Negative] | [High] | [Deterministic] | Immediate filter to exclude trivial self-prediction. |
| 3 | 2.1 | [Positive] | [Medium] | [Deterministic] | Use to corroborate candidates when the structure is ambiguous. |
| 4 | 4.1 | [Positive] | [Medium] | [Semantic] | Fallback for cases with no morphological or structural similarity. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the existence of an explicit `_verb_group` edge is the ground truth for this relation in the KG.
- **Pattern 3.2** is ranked second as a vital logical constraint to prune incorrect identity predictions.
- **Pattern 2.1** is ranked third because while name similarity is common, it is not universal (e.g., `add together` vs `tote up`), so it cannot be the primary driver.
- **Pattern 4.1** is ranked last because semantic reasoning is computationally expensive and less precise than observing direct graph edges, but it is necessary for resolving cases where names and edges do not match.