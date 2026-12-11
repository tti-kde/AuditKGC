# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a specific linguistic, regional, or stylistic usage domain (e.g., trademark, plural form, colloquialism, portmanteau), and the Tail entity is a word, phrase, or concept that canonically belongs to that usage domain.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Usage Marker in Definition

**Signal:** `[Positive]` — WordNet definitions frequently include parenthetical notes or explicit keywords to denote a word's usage domain.

**Confidence:** `[High]` — When a definition explicitly states the usage domain (e.g., "trademark", "usually plural"), it is a near-certain indicator of the `_member_of_domain_usage` relation.

**Verification Type:** `[Deterministic]` — It relies on a direct substring match of the domain name or its standard synonyms.

**Verification Query:** Does the Tail's definition contain a parenthetical usage note or explicit keyword that directly matches the Head's domain name or its direct synonyms (e.g., "(trademark)", "(usually plural)", "(informal)", "street name", "combinations", "intensifier")?

**Where to Look:** Tail's definition.

**Accept if:** The definition contains a literal string match or direct morphological variant of the Head's core concept.

**Concrete Example:**
- Correct answer (`__interest_group_NN_1`): "(usually plural) a social group whose members control some field of activity" — Hard Negative contrast: `__pyjama_NN_2` ("loose-fitting nightclothes worn for sleeping or lounging; have a jacket top and trousers") lacks the "(usually plural)" marker.

**Rationale:** Lexicographic datasets like WordNet systematically use standardized parenthetical tags or introductory phrases in definitions to mark specialized usage domains.

### Pattern 2.2: Semantic Description of Domain Mechanism

**Signal:** `[Positive]` — Some usage domains (like portmanteaus or synecdoche) are defined by a specific linguistic mechanism, which is often described directly in the Tail's definition rather than using the domain's formal name.

**Confidence:** `[Medium]` — It requires semantic interpretation of the definition to recognize the mechanism, which is less explicit than a direct domain marker.

**Verification Type:** `[Semantic]` — Requires interpreting whether the definition describes the linguistic mechanism of the Head domain.

**Verification Query:** Does the Tail's definition explicitly describe the linguistic or rhetorical mechanism that defines the Head's domain (e.g., describing a combination of two words for a portmanteau, or describing a part representing a whole for synecdoche)?

**Where to Look:** Tail's definition.

**Accept if:** The definition describes the exact mechanism of the usage domain without necessarily using the domain's exact name.

**Concrete Example:**
- Correct answer (`__brunch_NN_1`): "combination breakfast and lunch" — Hard Negative contrast: `__occupancy_rate_NN_1` ("the percentage of all rental units...") does not describe a combination of words.

**Rationale:** For complex linguistic concepts where a simple tag is insufficient or uncommon, the definition itself serves as the explanation of how the word fulfills the domain's criteria.

---

## 3. Structural Patterns

N/A

---

## 4. General Knowledge Patterns

### Pattern 4.1: Linguistic Domain Classification

**Signal:** `[Positive]` — The relation fundamentally categorizes words into linguistic or usage domains based on real-world language conventions.

**Confidence:** `[High]` — General linguistic knowledge accurately dictates which words are trademarks, portmanteaus, colloquialisms, or plural-only forms, even if the dataset's definition is sparse.

**Verification Type:** `[Semantic]` — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity canonically recognized in linguistics or general knowledge as an instance of the usage domain specified by the Head (e.g., is it a registered trademark, a recognized portmanteau, or a standard plural-only form)?

**Where to Apply:** Head entity (the usage domain) and Tail entity (the candidate word).

**Accept if:** General domain knowledge confirms that the Tail belongs to the Head's specific linguistic or usage category.

**Concrete Example:**
- Principle: "The relation identifies words that belong to specific linguistic usage categories such as trademarks, portmanteaus, or plural forms." — Correct answer type: "`__brunch_NN_1` is a classic portmanteau word (breakfast + lunch), satisfying the domain `__portmanteau_word_NN_1`." — Hard Negative contrast: "`__occupancy_rate_NN_1` is a standard compound noun, not a portmanteau, so it does not belong to this usage domain."

**Rationale:** Because this relation maps meta-linguistic categories to vocabulary, standard linguistic classification rules and real-world trademark registries provide a highly reliable ground truth when explicit textual markers are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.1 | `[Positive]` | `[High]` | `[Deterministic]` | Apply first to all candidates. A direct lexical marker in the definition is the strongest and most common signal in lexicographic datasets. |
| 2 | 2.2 | `[Positive]` | `[Medium]` | `[Semantic]` | Apply when Pattern 2.1 fails, specifically for complex linguistic domains (e.g., synecdoche, portmanteau) where the definition describes the mechanism rather than naming the domain. |
| 3 | 4.1 | `[Positive]` | `[High]` | `[Semantic]` | Apply as a fallback when textual definitions are sparse or lack explicit markers, relying on external linguistic knowledge to validate the candidate's usage domain. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- Pattern 2.1 is ranked first because explicit lexicographic tags (like "(trademark)" or "(usually plural)") are intentionally placed in definitions to denote this exact relationship, making them highly precise and easy to extract.
- Pattern 2.2 is ranked second as it captures the same lexicographic intent but requires semantic interpretation of the definition's phrasing.
- Pattern 4.1 is ranked third as a general knowledge fallback for cases where the dataset's definitions are incomplete or lack standardized formatting, ensuring robust coverage based on real-world linguistic facts.