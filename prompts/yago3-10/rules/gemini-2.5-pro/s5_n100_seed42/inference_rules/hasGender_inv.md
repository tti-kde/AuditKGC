# Relation Analysis: `hasGender_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (e.g., `male`, `female`) represents the gender of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Textual Gender Contradiction

**Signal:** [Negative] — The presence of words that contradict the Head's gender is a strong reason to disqualify a candidate.

**Confidence:** [High] — A person's biography is unlikely to contain pronouns or gendered titles that are incorrect.

**Verification Type:** [Semantic] — This requires recognizing a list of gendered words, which is a semantic task.

**Verification Query:** If the Head is 'female', does the Tail's definition contain strongly masculine-coded words (e.g., 'he', 'his', 'him', 'actor', 'man', 'men', 'father', 'son', 'playwright')? If the Head is 'male', does the Tail's definition contain strongly feminine-coded words (e.g., 'she', 'her', 'actress', 'woman', 'women', 'mother', 'daughter', 'widow', 'Duchess', 'sisters')?

**Where to Look:** The Tail entity's full description text.

**Accept if:** A word is found in the Tail's description that contradicts the gender of the Head entity.

**Concrete Example:**
- Hard Negative (`Kabir Bedi` for head `female`): "Kabir Bedi is an Indian film and television **actor** known for **his** work in Bollywood, Hollywood, and Italian cinema." — Correct answer contrast: The description for `Aparna Sen` contains "actress" and "her", which align with the 'female' gender.

**Rationale:** The presence of pronouns or gendered nouns/titles that explicitly contradict the gender of the Head entity is a definitive signal for exclusion. This is the most reliable way to filter out incorrect candidates based on textual evidence.

### Pattern 2.2: Textual Gender Agreement

**Signal:** [Positive] — The presence of words that align with the Head's gender is a strong indicator that the candidate is correct.

**Confidence:** [High] — Explicit mentions of gender via pronouns or titles in a biography are the most direct textual evidence available.

**Verification Type:** [Semantic] — This requires recognizing a list of gendered words, which is a semantic task.

**Verification Query:** If the Head is 'female', does the Tail's definition contain strongly feminine-coded words (e.g., 'she', 'her', 'actress', 'woman', 'women', 'mother', 'daughter', 'widow', 'Duchess', 'sisters')? If the Head is 'male', does the Tail's definition contain strongly masculine-coded words (e.g., 'he', 'his', 'him', 'actor', 'man', 'men', 'father', 'son', 'playwright')?

**Where to Look:** The Tail entity's full description text.

**Accept if:** A word is found in the Tail's description that aligns with the gender of the Head entity.

**Concrete Example:**
- Correct answer (`Carolina Morace` for head `female`): "Carolina Morace is a former Italian professional soccer player and coach, known for **her** successful career in **women's** soccer and **her** pioneering efforts in advancing the sport for women." — Hard Negative contrast: The description for `Kabir Bedi` (a hard negative for `female`) contains "his" and "actor", which contradict the 'female' gender.

**Rationale:** This pattern identifies direct, explicit evidence of a candidate's gender from its description. While some hard negatives may also fire this pattern (if they are unobserved true facts), its absence in the presence of a contradictory signal (Pattern 2.1) is a strong negative indicator, and its presence is a strong positive one.

---

## 3. Structural Patterns

### Pattern 3.1: Personhood Indicator Edges

**Signal:** [Positive] — The presence of these edges suggests the candidate is a person, which is a prerequisite for having a gender.

**Confidence:** [Low] — This pattern confirms the entity is of the correct type (a person), but provides no information about their specific gender. It's a basic sanity check.

**Verification Type:** [Deterministic] — This involves checking for the existence of specific edge types.

**Verification Query:** Does the Tail have any outgoing edges of types commonly associated with people, such as `actedIn`, `playsFor`, `isMarriedTo`, `hasChild`, `directed`, or `wasBornIn`?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** The Tail has at least one edge of any of the specified types.

**Concrete Example:**
- Correct answer (`Aparna Sen`): `- actedIn -> \`Immaan Dharam\`` — Hard Negative contrast: A non-person entity like a city (`Kolkata`) or a concept would not have these types of edges. This pattern helps filter out invalid entity types.

**Rationale:** The `hasGender` relation applies almost exclusively to people (or groups of people). The presence of edges indicating personal life events or careers (`actedIn`, `playsFor`, `isMarriedTo`, etc.) strongly suggests the candidate is a person. This pattern helps filter out non-person candidates but does not help determine the specific gender.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Gendered Naming Convention in Groups

**Signal:** [Positive] — The name of a group can explicitly state the gender of its members.

**Confidence:** [Medium] — This is a reliable signal when it applies, but it is only relevant for a subset of entities (groups) and relies on common language understanding.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name contain a common gender-specific word that implies the gender of its members (e.g., 'boys', 'men' for male; 'girls', 'women', 'sisters' for female)?

**Where to Apply:** The Tail entity name, particularly when the entity is described as a 'group', 'band', or 'duo'.

**Accept if:** The name contains a word that, by general knowledge, indicates the gender corresponding to the Head.

**Concrete Example:**
- Principle: "The names of musical or social groups sometimes explicitly state the gender of the members."
- Correct answer type: `Newsboys` is a correct answer for `male`. The name contains "boys", a clear masculine indicator, which is useful as its description is gender-neutral.
- Hard Negative contrast: A group with a gender-neutral name like `U2` or `The Beatles` would not fire this pattern.

**Rationale:** This pattern captures gender information encoded directly in an entity's name. It is particularly valuable when descriptions or structural information are missing or ambiguous, as is the case for some groups in the knowledge graph.

### Pattern 4.2: Common First Name Gender

**Signal:** [Positive] — A person's first name is a very common and often reliable indicator of their gender.

**Confidence:** [Medium] — While highly effective for common names within a culture, it can be less reliable for unisex names, cross-cultural names, or names that are not widely known.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the first name of the Tail entity typically associated with the gender of the Head entity?

**Where to Apply:** The first word of the Tail entity's name, assuming it is a person's name.

**Accept if:** The first name is commonly understood to belong to the gender specified by the Head.

**Concrete Example:**
- Principle: "In many cultures, personal first names are strongly gender-specific."
- Correct answer type: For Head `female`, a candidate like `Mary Boland` is a strong match because "Mary" is a classic female name. For Head `male`, `Albert Duro` is a strong match because "Albert" is a classic male name.
- Hard Negative contrast: For Head `female`, a candidate like `Kabir Bedi` is a poor match because "Kabir" is a male name. For Head `male`, `Brigitte Lin` is a poor match because "Brigitte" is a female name.

**Rationale:** This pattern leverages common knowledge about the gendering of first names to infer an entity's gender. It serves as an excellent signal when a description is missing, short, or gender-neutral, providing evidence that is independent of the KG's stored text.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Semantic          | Always apply first; a contradiction is a strong disqualifier.              |
| 2    | 2.2        | Positive | High       | Semantic          | Apply as the primary positive signal if description is available.          |
| 3    | 4.2        | Positive | Medium     | Semantic          | Apply when description is absent/ambiguous, or to corroborate Pattern 2.2. |
| 4    | 4.1        | Positive | Medium     | Semantic          | Apply for entities that appear to be groups.                               |
| 5    | 3.1        | Positive | Low        | Deterministic     | Apply as a basic check to ensure the candidate is a person-like entity.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is the most precise. A textual contradiction in a biography is a near-certain sign of an incorrect candidate.
- **Pattern 2.2** is ranked second as it provides the strongest positive evidence directly from the knowledge graph's own data (the entity description).
- **Pattern 4.2** is ranked third because it is a powerful signal based on general knowledge (first names) that works well when descriptions are unavailable or uninformative. It is slightly less reliable than direct textual evidence from the description.
- **Pattern 4.1** is ranked fourth as it is a specialized version of a naming convention pattern that applies well to groups, a specific but recurring entity type for this relation.
- **Pattern 3.1** is ranked last because it has the lowest precision. It only confirms that an entity is likely a person, which is a necessary but insufficient condition for determining gender. It helps filter out completely irrelevant entity types (like locations or organizations) but does not discriminate between correct and incorrect genders.