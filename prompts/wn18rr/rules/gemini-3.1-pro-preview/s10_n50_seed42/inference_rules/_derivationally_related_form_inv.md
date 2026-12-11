# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** The Head and Tail are words that share a morphological root and are derivationally related, typically representing the same core semantic concept transformed into a different grammatical function (e.g., noun to verb) or state.

---

## 2. Textual Patterns

### Pattern 2.1: Definition Cross-Reference

**Signal:** [Positive] — Explicit use of one entity's base word in the other's definition strongly indicates a morphological and semantic derivation.

**Confidence:** [High] — Lexicographers frequently use the exact derivationally related root word to define the transformed concept, making this a highly reliable signature.

**Verification Type:** [Deterministic] — Can be verified by a simple string match between the entity name and the definition text.

**Verification Query:** Does the definition of the Candidate contain the core base word of the Head entity name, or does the Head's definition contain the core base word of the Candidate entity name?

**Where to Look:** The core word of the entity names (excluding `__`, POS tags like `_NN`, and sense numbers) and the full definition text of both entities.

**Accept if:** The exact core word (or its standard inflection) of one entity appears explicitly in the definition text of the other entity.

**Concrete Example:**
- Correct answer (`__run_off_VB_1`): "the accountant absconded with the cash" — Hard Negative contrast: `__turn_tail_VB_1` definition ("flee; take to one's heels; cut and run; "If you see this man, run!"; "The burglars escaped before the police showed up"") does not contain the Head's core word "abscond".

**Rationale:** Derivationally related forms are semantically intertwined, and definitions naturally rely on the root verb to define the derived noun (or vice versa) to capture the exact meaning.

### Pattern 2.2: Entity Name Substring Match

**Signal:** [Positive] — Sharing a morphological stem in the entity name is a primary indicator of a derivational relationship.

**Confidence:** [Medium] — While true for many valid pairs, it also fires on morphological siblings (which share the stem but are not directly related), requiring structural patterns to filter out false positives.

**Verification Type:** [Deterministic] — Based on direct substring matching of the entity names.

**Verification Query:** Does the core word of the Head entity name appear as a substring in the Candidate entity name, or vice versa?

**Where to Look:** The core words of the Head and Candidate entity names (excluding `__`, POS tags, and sense numbers).

**Accept if:** The base word of one entity name is entirely contained within the base word of the other entity name.

**Concrete Example:**
- Correct answer (`__x-raying_NN_1`): "x-raying" contains the Head's core word "x-ray" — Hard Negative contrast: `__ct_NN_2` does not contain "x-ray".

**Rationale:** Derivation typically involves adding affixes to a base stem, meaning the shorter root word will naturally appear as a substring in the derived word's name.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Existence

**Signal:** [Positive] — The presence of the inverse edge in the graph is definitive proof of the relationship.

**Confidence:** [High] — WordNet's derivational relations are inherently symmetric; if the Candidate points back to the Head, the relationship is guaranteed.

**Verification Type:** [Deterministic] — Relies on exact edge matching in the provided dictionary.

**Verification Query:** Does the Candidate have a `_derivationally_related_form` edge pointing back to the Head entity?

**Where to Check:** The "Neighbors" list in the Candidate's Entity Dictionary entry.

**Accept if:** The Candidate's dictionary entry explicitly lists a `_derivationally_related_form` edge to the Head entity.

**Concrete Example:**
- Correct answer (`__run_off_VB_1`): `- _derivationally_related_form -> \`__absconder_NN_1\`` — Hard Negative contrast: `__turn_tail_VB_1` does not have this edge in its dictionary entry.

**Rationale:** Because derivational morphology is a two-way relationship between words, the graph often contains the inverse edge even if the forward edge is the target of the prediction task.

### Pattern 3.2: Sibling Exclusion

**Signal:** [Negative] — Sharing a neighbor typically indicates the entities are morphological siblings rather than parent-child in the derivational tree.

**Confidence:** [High] — In WordNet, words derived from the same root (siblings) are linked to the root but rarely to each other, making shared neighbors a strong disqualifier for a direct relationship.

**Verification Type:** [Deterministic] — Based on the presence of common neighbors in the graph.

**Verification Query:** Do the Head and Candidate share any common neighbors in the graph?

**Where to Check:** The "Common Neighbors" list in the Candidate's evaluation block, and the corresponding edges in the Entity Dictionary.

**Accept if:** The Candidate and the Head share one or more common neighbors.

**Concrete Example:**
- Hard Negative (`__bolt_NN_7`): `- _derivationally_related_form -> \`__run_off_VB_1\`` (which is also a neighbor of the Head `__absconder_NN_1`) — Correct answer contrast: `__run_off_VB_1` does not share any neighbors with `__absconder_NN_1` (Common Neighbor Overlap is 0).

**Rationale:** Graph-structural hard negatives are often entities that are one hop too far (siblings). If A and B both derive from C, they share C as a neighbor but are not directly derivationally related to each other.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Core Preservation

**Signal:** [Positive] — Derivational relations preserve the core meaning while changing the grammatical role.

**Confidence:** [Medium] — Useful for disambiguating between multiple candidates that share the same morphological root but represent different senses.

**Verification Type:** [Semantic] — Requires interpreting the definitions to ensure the exact semantic context is maintained.

**Verification Query:** Does the Candidate represent the exact same underlying concept as the Head, merely transformed into a different grammatical role or state, without introducing new semantic constraints?

**Where to Apply:** The definitions of the Head and Candidate, focusing on the specific sense or context described.

**Accept if:** The Candidate's definition describes an action, state, or result that directly corresponds to the specific sense of the Head, rather than a different meaning of the same word.

**Concrete Example:**
- Principle: "Derivationally related forms must preserve the exact semantic core of the root word, changing only its grammatical function." — Correct answer type: `__grant_VB_2` ("give as judged due") perfectly matches the semantic core of `__grantee_NN_1` ("a recipient of a grant"). — Hard Negative contrast: `__grant_VB_1` ("let have; grant permission") shifts the semantic core to abstract permission rather than monetary/property transfer, breaking the direct derivational link to "grantee".

**Rationale:** Words often have multiple senses (polysemy). A morphological match is not enough; the specific semantic sense must align perfectly for the derivational relationship to hold between those specific synsets.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Positive] | [High] | [Deterministic] | Apply first. If the inverse edge exists, the relationship is guaranteed. |
| 2 | 3.2 | [Negative] | [High] | [Deterministic] | Apply second to immediately disqualify morphological siblings that share neighbors with the Head. |
| 3 | 2.1 | [Positive] | [High] | [Deterministic] | Apply third to find explicit textual evidence of derivation in the definitions. |
| 4 | 2.2 | [Positive] | [Medium] | [Deterministic] | Apply fourth as a baseline morphological filter when definitions lack explicit cross-references. |
| 5 | 4.1 | [Positive] | [Medium] | [Semantic] | Apply last to disambiguate between multiple candidates that share a root word but represent different polysemous senses. |

**Priority rationale:**
- **Pattern 3.1** is ranked first because it relies on exact graph evidence of the symmetric relationship, offering near-perfect precision when present.
- **Pattern 3.2** is ranked second because it is an incredibly reliable negative filter that eliminates the most common structural trap (siblings).
- **Pattern 2.1** is ranked third as the strongest textual signal, directly capturing the lexicographical practice of defining derived words using their roots.
- **Pattern 2.2** is ranked fourth because while morphological overlap is necessary, it is not sufficient on its own without the structural filters applied above it.
- **Pattern 4.1** is ranked last as a semantic tie-breaker for complex cases involving polysemy, where deterministic string matching falls short.