# Relation Analysis: `hasGender_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a gender (e.g., `male`, `female`), and the Tail is an entity (typically a person or group) that possesses the gender specified by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Corroborating Gendered Language in Description

**Signal:** [Positive] — The presence of gendered pronouns or nouns matching the Head entity in the Tail's description is strong evidence for the relationship.

**Confidence:** [High] — An entity's description is a primary source for its attributes, and pronouns like "he"/"she" or nouns like "actress"/"actor" are explicit gender markers.

**Verification Type:** [Semantic] — This requires interpreting natural language for gendered terms, which goes beyond simple string matching.

**Verification Query:** Does the Tail's description contain gender-specific pronouns (e.g., "he", "his") or nouns (e.g., "actor", "king") that are consistent with the gender specified by the Head entity?

**Where to Look:** The full text of the Tail's description.

**Accept if:** The description contains words like "she", "her", "actress", "woman", "duchess", "queen", "daughter", "sisters" for a `female` Head, or "he", "his", "actor", "man", "duke", "king", "son", "boys" for a `male` Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Aparna Sen` for Head `female`): "Aparna Sen is an acclaimed Indian filmmaker, screenwriter, and actress known for **her** work in Bengali and Hindi cinema." — Hard Negative contrast: The hard negative `Kabir Bedi`'s description contains "his", which contradicts the Head `female`.

**Rationale:** This pattern directly verifies the Tail's gender using explicit textual evidence from its definition. It is highly reliable when such language is present.

### Pattern 2.2: Contradictory Gendered Language in Description

**Signal:** [Negative] — The presence of gendered language that contradicts the Head entity is a strong disqualifier.

**Confidence:** [High] — An entity is extremely unlikely to have a gender that contradicts the explicit pronouns used in its own description.

**Verification Type:** [Semantic] — This requires interpreting natural language to identify a gendered term that conflicts with the Head.

**Verification Query:** Does the Tail's description contain gender-specific pronouns (e.g., "he", "his") or nouns (e.g., "actor", "king") that contradict the gender specified by the Head entity?

**Where to Look:** The full text of the Tail's description.

**Accept if:** For a `female` Head, the description contains words like "he", "his", "actor", "man". For a `male` Head, the description contains words like "she", "her", "actress", "woman".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Kabir Bedi` for Head `female`): "Kabir Bedi is an Indian film and television actor known for **his** work in Bollywood, Hollywood, and Italian cinema." — Correct answer contrast: The description for a correct answer like `Aparna Sen` contains "her", which is consistent with the Head `female`.

**Rationale:** This pattern identifies clear contradictions. If an entity is described with "his", it cannot have the gender `female`. This is a highly precise exclusion rule.

---

## 3. Structural Patterns

N/A

**Rationale:** The Head entities (`male`, `female`) are high-degree nodes with only incoming `hasGender_inv` edges and no other structural context, so patterns based on shared neighbors are not possible. The most logical structural pattern—checking for a pre-existing, conflicting `hasGender` edge on a candidate—cannot be verified with the provided sample data, as these edges are part of the held-out test set and not visible in the dictionary for hard negatives. Therefore, no reliable structural patterns can be extracted from the samples.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Gender Association of Names and Titles

**Signal:** [Positive] — Many personal names and titles are strongly associated with a specific gender, providing a useful signal when textual descriptions are ambiguous or unavailable.

**Confidence:** [Medium] — While many names are strongly gendered (e.g., Mary, Robert), some are unisex or culturally specific, reducing universal reliability. Titles (e.g., Duchess, Duke) are more reliable but less common.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common cultural naming conventions, is the Tail entity's first name or any included title strongly associated with the gender specified by the Head?

**Where to Apply:** The Tail entity's name string.

**Accept if:** The Tail's name contains a first name (e.g., "Joanna", "Albert") or a title (e.g., "Duchess", "Baroness") that is conventionally understood to belong to the gender specified by the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "In many cultures, first names and aristocratic titles are gender-specific." — Correct answer type: For the query `(female, hasGender_inv, ?)`, a candidate like `Mary Boland` is a strong match because "Mary" is a conventional female name. Similarly, `Frances Grey, Duchess of Suffolk` is a strong match due to the title "Duchess". — Hard Negative contrast: A candidate like `Albert Duro` would be a poor match for `female` because "Albert" is a conventional male name.

**Rationale:** This pattern leverages common knowledge about names and titles to infer gender. It serves as a valuable heuristic when more explicit evidence (like pronouns in a description) is absent.

### Pattern 4.2: Entity Type Filter

**Signal:** [Negative] — The `hasGender` relation is semantically restricted to people, personified groups, or characters. Entities that fall outside this type cannot have a gender.

**Confidence:** [High] — This is a fundamental ontological constraint. A city, a historical event, or an abstract concept does not have a gender.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail entity an inanimate object, a location, or an abstract concept that cannot possess a gender?

**Where to Apply:** The Tail entity's name and description, interpreted with general world knowledge.

**Accept if:** The Tail is identified as a type of entity that is not a person, animal, or personified group (e.g., it is a city, country, organization, or event).

**Concrete Example:**
- For `[Negative]`: Principle: "The property of gender is applicable only to certain entity types, primarily animate beings or anthropomorphized entities." — Hard Negative type: A candidate like `London` (a city) or `World War II` (an event) would be rejected because these entity types do not have gender. — Correct answer contrast: All correct answers are people (e.g., `Aparna Sen`, an "actress") or personified groups (e.g., `Newsboys`, a "rock band"), which are valid types for this relation.

**Rationale:** This pattern acts as a crucial sanity check to filter out semantically invalid candidates. While the provided hard negatives are all people, a real-world system might propose candidates of incorrect types, which this pattern would effectively prune.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Negative | High       | Semantic          | Always apply first; a direct contradiction in the description is definitive. |
| 2    | 4.2        | Negative | High       | Semantic          | Apply as a fundamental filter; rejects candidates of an invalid type.      |
| 3    | 2.1        | Positive | High       | Semantic          | Apply when no contradiction is found; strong positive evidence from text.  |
| 4    | 4.1        | Positive | Medium     | Semantic          | Use as a fallback when descriptions lack explicit gendered language.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2):** This pattern has the highest precision. An explicit textual contradiction (e.g., description uses "his" for a `female` query) is the strongest possible negative signal and should override all other patterns.
- **Rank 2 (Pattern 4.2):** This is a fundamental type-checking filter. An entity must be a person or group to have a gender. This is a high-confidence negative pattern that removes nonsensical candidates before more nuanced analysis.
- **Rank 3 (Pattern 2.1):** This is the strongest positive signal, based on explicit, corroborating evidence from the entity's description. It is ranked below the negative patterns because exclusion is typically a more certain operation than inclusion.
- **Rank 4 (Pattern 4.1):** This pattern relies on general knowledge about names, which is less reliable than explicit pronouns in a description. It is a valuable heuristic but should only be used when stronger textual evidence is unavailable.