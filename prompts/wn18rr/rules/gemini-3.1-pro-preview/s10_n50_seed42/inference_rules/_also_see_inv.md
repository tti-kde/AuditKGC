# Relation Analysis: `_also_see_inv`

## 1. Basic Properties

**Core Meaning:** The `_also_see_inv` relation indicates that the Candidate entity has an `_also_see` cross-reference pointing to the Head entity, typically linking a specific concept (like a phrasal verb or specialized adjective) back to a more fundamental, broader, or parallel related concept within the same part of speech.

---

## 2. Textual Patterns

### Pattern 2.1: POS Tag Mismatch

**Signal:** [Negative] — WordNet's `_also_see` relation almost exclusively links entities within the same part of speech (e.g., verbs to verbs, adjectives to adjectives).

**Confidence:** [High] — Cross-POS links are extremely rare for this specific relation type.

**Verification Type:** [Deterministic] — Can be verified by a direct string comparison of the POS tags in the entity names.

**Verification Query:** "Does the Candidate have a different Part-of-Speech (POS) tag than the Head entity?"

**Where to Look:** The POS tag embedded in the entity name (e.g., `_VB_`, `_JJ_`, `_RB_`, `_NN_`).

**Accept if:** The POS tag of the Candidate does not match the POS tag of the Head.

**Concrete Example:**
- Hard Negative (`__one_by_one_RB_1`): "_RB_" — Correct answer contrast: "Correct answers (like `__of_import_JJ_1`) share the `_JJ_` tag with the Head `__significant_JJ_1`."

**Rationale:** Because `_also_see` is used to cross-reference related concepts within the same syntactic category, candidates with a different POS tag are structurally invalid.

### Pattern 2.2: Exact Identity Match

**Signal:** [Negative] — WordNet does not use `_also_see` to link an entity to itself.

**Confidence:** [High] — Self-loops are structurally prohibited for this relation.

**Verification Type:** [Deterministic] — Can be verified by an exact string match of the full entity names.

**Verification Query:** "Is the Candidate's entity name exactly identical to the Head's entity name?"

**Where to Look:** The full entity name of both the Head and the Candidate.

**Accept if:** The Candidate name matches the Head name exactly.

**Concrete Example:**
- Hard Negative (`__significant_JJ_1`): "`__significant_JJ_1`" exactly matches the Head. — Correct answer contrast: "Correct answers (like `__of_import_JJ_1`) are distinct entities, as WordNet does not use `_also_see` for self-loops."

**Rationale:** Cross-references must point to a distinct related concept, making identical candidates guaranteed false positives.

### Pattern 2.3: Explicit Lexical Reference in Definition

**Signal:** [Positive] — Specific concepts often explicitly use the base word of their broader cross-reference in their own definition.

**Confidence:** [High] — When a definition explicitly names the core word of another entity, it strongly indicates a direct semantic dependency.

**Verification Type:** [Deterministic] — Can be verified by checking for a literal substring match.

**Verification Query:** "Does the Head's definition explicitly contain the core base word of the Candidate's entity name?"

**Where to Look:** The Head's definition text and the Candidate's entity name (excluding POS tags and numbers).

**Accept if:** The base word of the Candidate's name appears verbatim in the Head's definition.

**Concrete Example:**
- Correct answer (`__irregular_JJ_1`): "irregular" appears verbatim in the Head `__unrhythmical_JJ_1` definition "...irregular in beat or accent" — Hard Negative contrast: "uneven" (from `__uneven_JJ_1`) does not appear in the Head's definition.

**Rationale:** Lexical reuse in definitions is a primary way lexicographers signal that one concept is a specific variation or sub-type of another.

### Pattern 2.4: Definition Semantic Alignment

**Signal:** [Positive] — Related concepts often share synonymous phrases that describe the exact same core property.

**Confidence:** [Medium] — Requires semantic interpretation, but highly reliable when a clear alignment is found.

**Verification Type:** [Semantic] — Requires interpreting synonymous phrases rather than exact string matches.

**Verification Query:** "Does the Candidate's definition express a core semantic concept that is explicitly mentioned as a defining characteristic in the Head's definition?"

**Where to Look:** The definitions of both the Head and the Candidate.

**Accept if:** The Candidate's definition contains synonymous phrases or exact words that align with the Head's definition.

**Concrete Example:**
- Correct answer (`__imitative_JJ_3`): "not genuine" aligns with Head `__unreal_JJ_1` definition "lacking in reality or substance or genuineness" — Hard Negative contrast: `__wrong_JJ_1` definition "not correct; not in conformity with fact or truth" does not align with the specific concept of lacking genuineness.

**Rationale:** `_also_see` links concepts that share a fundamental semantic trait, even if they belong to different synonym rings.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric `_also_see` Relation

**Signal:** [Positive] — The `_also_see` relation is highly symmetric in WordNet; if A points to B, B very often points to A.

**Confidence:** [High] — While not universally symmetric, when the forward edge exists, the inverse edge is almost guaranteed.

**Verification Type:** [Deterministic] — Can be verified by checking for the exact edge in the dictionary.

**Verification Query:** "Does the Head have an `_also_see` edge to the Candidate?"

**Where to Check:** The Head's neighbor list in the Entity Dictionary.

**Accept if:** The Head's dictionary entry contains `- _also_see -> \`Candidate\``.

**Concrete Example:**
- Correct answer (`__of_import_JJ_1`): `- _also_see -> \`__of_import_JJ_1\`` (in `__significant_JJ_1`'s entry) — Hard Negative contrast: `__important_JJ_3` does not appear as an `_also_see` neighbor in `__significant_JJ_1`'s entry.

**Rationale:** Checking `(Head, _also_see, Candidate)` is valid because it is the forward relation, not the held-out inverse relation `(Candidate, _also_see, Head)`. Its presence is the strongest possible indicator of a reciprocal link.

### Pattern 3.2: Shared Derivationally Related Form

**Signal:** [Positive] — Concepts linked by `_also_see` frequently share morphological roots, which manifest as shared `_derivationally_related_form` neighbors.

**Confidence:** [Medium] — Shared morphological roots strongly suggest a relationship, though they can sometimes connect entities that are too distant.

**Verification Type:** [Deterministic] — Can be verified by finding an exact match in the neighbor lists.

**Verification Query:** "Do the Head and Candidate share a `_derivationally_related_form` neighbor?"

**Where to Check:** The neighbor lists of both the Head and the Candidate.

**Accept if:** Both entities have a `- _derivationally_related_form -> \`Shared_Entity\`` edge to the exact same entity.

**Concrete Example:**
- Correct answer (`__of_import_JJ_1`): `- _derivationally_related_form -> \`__importance_NN_1\`` (which is also a neighbor of Head `__significant_JJ_1`) — Hard Negative contrast: `__spotlight_VB_1` has no shared derivationally related forms with the Head.

**Rationale:** Shared derivationally related forms indicate that both concepts stem from the same underlying noun or verb root, making them prime candidates for cross-referencing.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Fundamental Base Concept

**Signal:** [Positive] — WordNet uses `_also_see` to link highly specific or derived concepts (like phrasal verbs) back to their most fundamental, literal base sense.

**Confidence:** [High] — This principle reliably distinguishes the correct base verb from other verbs that share the same word but represent specialized or metaphorical senses.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Does the Candidate represent the most fundamental, primary sense of the shared base word or concept, rather than a specialized or metaphorical sense?"

**Where to Apply:** When the Head and Candidate share a base word (e.g., "take", "shut") or core action concept.

**Accept if:** The Candidate's definition describes the basic, literal, or primary meaning of the concept, which serves as the semantic root for the Head's specific variation.

**Concrete Example:**
- Principle: "WordNet's 'also see' relation often links specific phrasal verbs or derived concepts back to their most primary, literal base sense." — Correct answer type: "`__take_VB_4` represents the fundamental physical action of taking ('get into one's hands'), which is the root of 'take in'." — Hard Negative contrast: "`__take_VB_21` represents a highly specialized sense ('take by force'), which is not the fundamental root concept."

**Rationale:** Lexicographic standards dictate that cross-references from a derived term should point to the most generic, foundational sense of the root word, not to sibling derived senses.

### Pattern 4.2: Parallel or Broader Adjectival Concept

**Signal:** [Positive] — For adjectives, cross-references link highly specific qualities to broader, parallel qualities that help define them.

**Confidence:** [Medium] — Useful for distinguishing between multiple related adjectives when structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Is the Candidate a parallel or slightly broader adjective that provides a natural cross-reference for the Head's specific quality?"

**Where to Apply:** When both entities are adjectives.

**Accept if:** The Candidate describes a general quality that encompasses or closely parallels the specific quality of the Head.

**Concrete Example:**
- Principle: "Adjectival cross-references in WordNet link highly specific qualities to broader, parallel qualities that help define them." — Correct answer type: "`__irregular_JJ_1` is a broader parallel concept that encompasses the specific beat/accent irregularity of `__unrhythmical_JJ_1`." — Hard Negative contrast: "`__illegal_JJ_1` is a completely different domain of irregularity (law) and does not parallel the rhythmic quality."

**Rationale:** Adjectives in WordNet are organized in clusters around focal concepts; `_also_see` bridges these clusters by pointing from a specific satellite concept to a related focal concept.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.2 | [Negative] | [High] | [Deterministic] | Always |
| 2 | 2.1 | [Negative] | [High] | [Deterministic] | Always |
| 3 | 3.1 | [Positive] | [High] | [Deterministic] | When the Head has `_also_see` neighbors |
| 4 | 2.3 | [Positive] | [High] | [Deterministic] | When definitions are available |
| 5 | 3.2 | [Positive] | [Medium] | [Deterministic] | When both entities have derivationally related forms |
| 6 | 2.4 | [Positive] | [Medium] | [Semantic] | When definitions are available |
| 7 | 4.1 | [Positive] | [High] | [Semantic] | When entities share a base word (especially verbs) |
| 8 | 4.2 | [Positive] | [Medium] | [Semantic] | When both entities are adjectives |

**Priority rationale:**
- **Pattern 2.2 and 2.1** are ranked first and second because they are absolute structural constraints of WordNet (no self-loops, no cross-POS `_also_see` links). Any candidate violating these is definitively incorrect.
- **Pattern 3.1** is ranked third because the symmetry of `_also_see` is an overwhelmingly strong signal when present.
- **Pattern 2.3** is ranked fourth because explicit lexical reuse in a definition is a deliberate lexicographic choice indicating a direct link.
- **Pattern 3.2** provides a solid structural fallback when direct edges are missing, though it can occasionally flag closely related but incorrect siblings.
- **Pattern 2.4** requires semantic interpretation but reliably captures the intent of the cross-reference.
- **Patterns 4.1 and 4.2** are ranked at the bottom as they rely on general domain knowledge (lexicographic principles) to resolve cases where explicit textual or structural signals are ambiguous or absent.