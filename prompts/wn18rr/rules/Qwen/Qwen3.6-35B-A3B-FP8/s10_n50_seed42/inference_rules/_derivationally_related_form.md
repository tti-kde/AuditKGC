# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** Links two lexical items (lemmas) that share a common etymological root or morphological base, typically mapping between complementary syntactic categories such as verbs, nouns, and adjectives (e.g., action ↔ agent, state ↔ attribute).

---

## 2. Textual Patterns

### Pattern 2.1: Shared Lexical Stem

**Signal:** `[Positive]` — Presence of a shared morphological root strongly indicates a derivational linkage.

**Confidence:** `[High]` — The majority of verified samples in the dictionary preserve the derivational root verbatim in entity names.

**Verification Type:** `[Deterministic]` — String overlap is exact, binary, and observable without interpretation.

**Verification Query:** Does the Head's entity name contain a substantive lexical stem that also appears in the Candidate's entity name?

**Where to Look:** The alphanumeric portion of the entity names (between the leading `__` and the trailing `_POS` tag), specifically focusing on core content words.

**Accept if:** A clear morphological root or derivational base (e.g., "report", "grant", "tune", "prayer", "serial") is found identically in both the Head and Candidate names.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__grantee_NN_1`): "grant" — Hard Negative contrast: (`__subsidize_VB_2`): completely different lexical root with no substring overlap.

**Rationale:** Derivational relations inherently connect words built from the same etymological base. When the knowledge graph retains these roots in node identifiers (common in UKWOL/WordNet-derived datasets), substring matching serves as a highly precise surface filter.

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal Derivational Edge

**Signal:** `[Positive]` — Finding a bidirectional link confirms the mutual nature of derivational relationships.

**Confidence:** `[High]` — All examined correct candidates in the samples explicitly link back to the Head, reflecting the symmetric property of the relation in the source lexicon.

**Verification Type:** `[Deterministic]` — Binary graph traversal outcome.

**Verification Query:** Does the Candidate's dictionary entry contain a `_derivationally_related_form` edge pointing directly to the Head entity?

**Where to Check:** The `_derivationally_related_form` neighbor list of the Candidate entity in the Entity Dictionary.

**Accept if:** The exact Head entity ID is listed as a target of a `_derivationally_related_form` edge originating from the Candidate.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__x-raying_NN_1`): `- _derivationally_related_form -> __x-ray_VB_2` — Hard Negative contrast (`__ct_NN_2`): `- _hypernym -> __x-raying_NN_1` (lacks any `_derivationally_related_form` edge to the Head).

**Rationale:** In WordNet and related lexical KGs, `_derivationally_related_form` is constructed as a mutual or symmetric relation. Validating that the edge exists in the reverse direction effectively isolates true derivational pairs from spurious co-occurrences or embedding artifacts that may rank highly but lack explicit KG backing.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Syntactic Category Mapping

**Signal:** `[Positive]` — Alignment with standard derivational POS pairing rules supports the relation, especially when textual stems differ.

**Confidence:** `[Medium]` — Strongly applicable to 80-90% of cases, though rare NN↔NN or cross-domain derivational links exist in specialized lexicons.

**Verification Type:** `[Semantic]` — Requires interpreting entity types, definitions, and linguistic morphology conventions beyond literal text matching.

**Verification Query:** Does the Head-Candidate pair follow conventional derivational syntactic mappings (e.g., NN↔VB, JJ↔NN, or Role↔Action)?

**Where to Apply:** POS tags embedded in entity names (`NN`, `VB`, `JJ`) combined with definition semantics describing processes, states, agents, or attributes.

**Accept if:** The Head and Candidate represent complementary grammatical categories typical of derivational families (e.g., Agent/Instrument ↔ Action, or State/Attribute ↔ Abstract Noun), consistent with standard English word-formation rules.

**Concrete Example:** 
- For `[Positive]`: Principle: English derivational morphology systematically bridges complementary syntactic categories (e.g., nominalizing a verb into an agent or process). Correct answer types like `__tuner_NN_1` (Agent) ↔ `__tune_up_VB_2` (Action) or `__prayer_NN_2` (Abstract State) ↔ `__pray_VB_1` (Process) perfectly illustrate this. Hard Negative contrast: Candidates that remain rigidly locked within the same syntactic role (e.g., comparing two distinct medical imaging nouns) or pair conceptually unrelated domains typically fail genuine derivational criteria, regardless of surface vector similarity.

**Rationale:** When morphological stems diverge due to synonym grouping or cross-reference linking in the source lexicon (e.g., `__soften_VB_5` ↔ `__moderation_NN_4`), the underlying grammatical transformation remains a stable discriminator. Genuine derivational pairs consistently reflect a shift in syntactic category or conceptual framing inherent to the derivation process itself.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | `[Positive]` | High | Deterministic | Primary validation step. Checks KG structure for explicit bidirectional derivational links. Highest precision. |
| 2 | 2.1 | `[Positive]` | High | Deterministic | Fast surface-level filter. Scans entity names for shared lexical stems. Excellent coverage for standard derivations. |
| 3 | 4.1 | `[Positive]` | Medium | Semantic | Fallback/confirmation step. Applies when stem overlap is absent or ambiguous, relying on POS mapping principles. |

**Priority rationale:**
- **Pattern 3.1** is ranked first because KG-observable reciprocity provides the most rigorous, dataset-grounded proof. It eliminates candidates that rely solely on latent space proximity without explicit lexical grounding.
- **Pattern 2.1** is ranked second as a highly efficient pre-filter. When present, it drastically reduces search space with zero false positives in the current samples.
- **Pattern 4.1** is ranked third because it handles edge cases where the KG relies on synonym-driven derivational chains (bypassing direct stem matches) or complex cross-category links. It adds robustness but requires higher interpretive overhead.