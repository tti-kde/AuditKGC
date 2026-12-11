# Relation Analysis: `_derivationally_related_form`

## 1. Basic Properties

**Core Meaning:** The Head entity is a base linguistic form (e.g., a lemma, root, or stem) from which the Tail entity is morphologically derived (e.g., via affixation or part-of-speech transformation).

---

## 2. Textual Patterns

### Pattern 2.1: Definition-to-Name Semantic Link

**Signal:** `[Positive]` — The core action or concept expressed by the Tail's name is explicitly mentioned within the Head's definition.

**Confidence:** `[High]` — In many linguistic datasets, the definition of a derived term (like an agent or an action) frequently incorporates the literal text of its base component.

**Verification Type:** `[Semantic]` — Requires interpreting whether the semantic essence of the Tail's name is present in the Head's description.

**Verification Query:** "Does the Head's definition contain a phrase or keyword that describes the action or entity named by the Tail?"

**Where to Look:** Compare the text of the Tail's name/definition to the text of the Head's definition.

**Accept if:** The Tail's name is a semantic component of the Head's descriptive text.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__run_off_VB_1`): "run away" — Hard Negative contrast: `__turn_tail_VB_1` (definition of `__absconder_NN_1` mentions "runs away", but does not mention "turning tail").
- For `[Positive]`: Correct answer (`__stewardship_NN_1`): "steward" — Hard Negative contrast: `__custodianship_NN_1` (the definition of `__steward_NN_3` does not mention "custody").

**Rationale:** This pattern captures the conceptual bridge between a base concept and its derivative, even when morphological spelling doesn't match perfectly (e.g., `absconder` $\rightarrow$ `run_off`).

### Pattern 2.2: Morphological Stem Match

**Signal:** `[Positive]` — The Head and Tail share a significant common substring or lexical stem.

**Confidence:** `[High]` — Derivational morphology by definition relies on preserving the stem of the base word.

**Verification Type:** `[Deterministic]` — A substring match can be verified objectively.

**Verification Query:** "Does the Tail's name contain the primary lexical root found in the Head's name?"

**Where to Look:** Examine the substrings of the Head's name and the Tail's name.

**Accept if:** There is a non-trivial overlapping string that constitutes the core of the word.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__stewardship_NN_1`): "steward" — Hard Negative contrast: `__wardenship_NN_1` (does not share the "steward" stem).
- For `[Positive]`: Correct answer (`__grant_VB_2`): "grant" — Hard Negative contrast: `__subsidize_VB_2` (does not share the "grant" stem).

**Rationale:** This is the most direct indicator of morphological derivation.

---

## 3. Structural Patterns

N/A

---

## 4. General Knowledge Patterns

### Pattern 4.1: Lexical Category Transformation

**Signal:** `[Positive]` — The Head and Tail typically belong to different part-of-speech (POS) categories (e.g., Noun to Verb, Verb to Noun, or Adjective to Noun).

**Confidence:** `[Medium]` — While common, some derivations remain within the same category (e.g., Noun to Noun in `steward` $\rightarrow$ `stewardship`).

**Verification Type:** `[Semantic]` — Identifying POS requires domain reasoning about word classes.

**Verification Query:** "Is the Tail a different grammatical part of speech (e.g., Noun, Verb, Adjective) than the Head, or is it a significantly more complex inflectional form?"

**Where to Apply:** Consider the entity suffixes (e.g., `_NN_` for Noun, `_VB_` for Verb, `_JJ_` for Adjective) and the semantic roles.

**Accept if:** The derivation represents a functional shift in grammar (e.g., turning an action into a person, or a property into a state).

**Concrete Example:** 
- For `[Positive]`: Principle: "Derivation often involves changing the grammatical function of a word" — Correct answer type: `__serial_JJ_3` (Adjective) $\rightarrow$ `__series_NN_1` (Noun). — Hard Negative contrast: `__serialism_NN_1` (While also a noun, it is a distinct technical discipline rather than a direct grammatical descendant of the adjective in general usage).

**Rationale:** Provides a fallback when textual matches are absent but the semantic relationship follows standard linguistic rules of derivation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.2 | [Positive] | High | [Deterministic] | Use first; if a clear stem match exists, it is the most reliable indicator. |
| 2 | 2.1 | [Positive] | High | [Semantic] | Use when stems differ but the definition of the Head clearly describes the Tail. |
| 3 | 4.1 | [Positive] | Medium | [Semantic] | Use as a fallback when no textual or structural evidence is obvious. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- Pattern 2.2 is ranked first because morphological identity is the defining characteristic of derivation and is highly precise.
- Pattern 2.1 is ranked second because it covers cases where the relationship is semantic rather than purely orthographic (e.g., `absconder` $\rightarrow$ `run off`).
- Pattern 4.1 is ranked third because while linguistically sound, POS shifts occur frequently in unrelated entities (e.g., many unrelated nouns and verbs exist), making it the least discriminative.