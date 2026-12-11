# Relation Analysis: `hasGender_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person or group that has the gender specified by the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Matching Gendered Language in Description

**Signal:** [Positive] — The presence of pronouns or gendered nouns in the Tail's description that match the Head's gender is strong direct evidence.

**Confidence:** [High] — Entity descriptions are often written with correct pronouns and gendered terms (e.g., actor/actress), making this a very reliable signal.

**Verification Type:** [Semantic] — This requires recognizing a set of gender-associated words, not just a single string match.

**Verification Query:** Does the Tail's description contain pronouns (e.g., he/she, his/her) or gendered nouns (e.g., actor/actress, man/woman, father/mother) that are consistent with the gender of the Head entity?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The Head is `female` and the Tail's definition contains words like "she", "her", "actress", "woman", "mother", "duchess", "sisters". OR The Head is `male` and the Tail's definition contains words like "he", "his", "him", "actor", "man", "father", "playwright".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Frances Grey, Duchess of Suffolk`): "Frances Grey, Duchess of Suffolk was a noblewoman and mother of Lady Jane Grey... She was a key figure..." — Hard Negative contrast: The hard negative `Kabir Bedi`'s description contains "actor" and "He", which are male-gendered terms, contradicting the `female` query.

**Rationale:** An entity's description frequently uses gendered language to refer to the entity. When this language aligns with the gender specified in the query's Head, it provides strong confirmation.

### Pattern 2.2: Mismatched Gendered Language in Description

**Signal:** [Negative] — The presence of pronouns or gendered nouns that contradict the Head's gender is strong evidence against the candidate.

**Confidence:** [High] — Finding language for the opposite gender is a definitive disqualifier, assuming the description is accurate.

**Verification Type:** [Semantic] — This requires recognizing a set of gender-associated words that conflict with the query.

**Verification Query:** Does the Tail's description contain pronouns (e.g., he/she, his/her) or gendered nouns (e.g., actor/actress, man/woman) that contradict the gender of the Head entity?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The Head is `female` and the Tail's definition contains words like "he", "his", "him", "actor", "man", "father". OR The Head is `male` and the Tail's definition contains words like "she", "her", "actress", "woman", "mother".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Kabir Bedi`): "Kabir Bedi is an Indian film and television actor... He has appeared in numerous films..." — Correct answer contrast: For the query `(female, hasGender_inv, ?)`, no correct answer like `Mary Boland` ("...an Irish actress...") has male-gendered language in its description.

**Rationale:** This pattern acts as a strong veto. If the query is for female entities and a candidate's description explicitly uses male pronouns or nouns, the candidate is almost certainly incorrect.

---

## 3. Structural Patterns

### Pattern 3.1: Existence of `hasGender` Relation

**Signal:** [Positive] — An entity that has an outgoing `hasGender` relation is, by definition, the type of entity that can be an answer to a `hasGender_inv` query.

**Confidence:** [High] — In the provided data, the presence of a `hasGender` edge on a candidate entity is a perfect discriminator between correct answers and the hard negatives, suggesting it's a key structural marker for this domain.

**Verification Type:** [Deterministic] — This is a simple check for the existence of a specific edge type originating from the candidate entity.

**Verification Query:** Does the Tail entity have an outgoing edge of type `hasGender` listed in its graph properties?

**Where to Check:** The `Graph Property` section of the Tail entity's dictionary entry.

**Accept if:** The `Graph Property` for the Tail entity includes `hasGender(N)` where N is greater than 0.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Aparna Sen`): "Graph Property: Unique neighbors: 7 | Top relations: hasWonPrize(3), actedIn(3), hasGender(1), wasBornIn(1)" — Hard Negative contrast: The entity dictionary entry for the hard negative `Sammi Cheng` does not list a `hasGender` relation in its graph properties.

**Rationale:** The `hasGender_inv` relation connects a gender to an entity that possesses that gender. Therefore, any valid Tail candidate must be an entity that can have a gender, which is structurally represented by the existence of an outgoing `hasGender` edge. This pattern captures that fundamental structural prerequisite.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Gender-Indicative First Name

**Signal:** [Positive] — A first name that is strongly associated with a specific gender in common knowledge is a useful heuristic.

**Confidence:** [Medium] — This is a strong signal but not perfect, as names can be unisex, culturally specific, or used unconventionally. It is less reliable than explicit textual or structural evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires external knowledge of anthroponymy.

**Verification Query:** Based on general cultural knowledge, is the Tail's first name commonly associated with the gender specified by the Head entity?

**Where to Apply:** The name of the Tail entity.

**Accept if:** The Head is `female` and the Tail's first name is a common female name (e.g., Mary, Joanna, Carolina, Elizabeth). OR The Head is `male` and the Tail's first name is a common male name (e.g., Robert, Albert, James, William).

**Concrete Example:**
- For `[Positive]`: Principle: "In many Western and other cultures, first names are strongly gender-specific." — Correct answer type: "For the query `(female, hasGender_inv, ?)`, a candidate named `Maria Haukaas Mittet` is a strong candidate because 'Maria' is a widely recognized female name." — Hard Negative contrast: "For the same query, a candidate named `Albert Duro` would be a weak candidate because 'Albert' is a widely recognized male name."

**Rationale:** This pattern leverages common world knowledge about names to infer gender when more direct evidence from descriptions or graph structure is unavailable or ambiguous. It serves as a valuable fallback mechanism.

### Pattern 4.2: Entity is a Person or Group

**Signal:** [Positive] — The `hasGender` relation applies to people or groups of people, so identifying the candidate as such is a necessary (but not sufficient) condition.

**Confidence:** [Low] — This is a basic ontological check. While it correctly filters out non-person entities (locations, objects), it does not discriminate between candidates that are all people, as seen in the sample hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires reasoning about the type of entity.

**Verification Query:** Based on its name and description, is the Tail entity a person, a fictional character, or a group of people?

**Where to Apply:** The Tail entity's name and description.

**Accept if:** The entity's name follows a `Firstname Lastname` pattern, or its description identifies it with a human profession (e.g., "actor", "musician", "author") or a group type (e.g., "band", "duo").

**Concrete Example:**
- For `[Positive]`: Principle: "The `hasGender` attribute is semantically restricted to sentient beings, typically humans or human-like characters in a knowledge graph." — Correct answer type: "Entities like `Mary Boland` (an actress) and `Robert Bly` (a poet) are people and thus can have a gender." — Hard Negative contrast: "An entity like `Eiffel Tower` or `Microsoft` is an object or organization, not a person, and therefore cannot have a gender."

**Rationale:** This pattern establishes that the candidate entity is of the correct ontological type to possess a gender. It's a fundamental check that precedes more specific gender identification, useful for pruning obviously incorrect candidate types.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 2.2        | [Negative]            | [High]     | [Semantic]        | Always apply first as a strong veto. |
| 2    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply as the primary positive textual signal. |
| 3    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Apply as the primary structural signal. |
| 4    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use when textual/structural signals are absent. |
| 5    | 4.2        | [Positive]            | [Low]      | [Semantic]        | Use as a basic ontological sanity check. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because it is a high-confidence negative filter. A direct contradiction in the description is the strongest possible signal to reject a candidate.
- **Pattern 2.1** is ranked second as it is the most precise positive signal. It confirms not only that the entity can have a gender, but that it has the *specific* gender required by the query.
- **Pattern 3.1** is ranked third. It is highly effective on this dataset, confirming the entity is of the right type to have a gender. It is ranked below the textual patterns because they are more specific (confirming the *correct* gender), whereas this pattern only confirms the *capacity* to have a gender.
- **Pattern 4.1** is ranked fourth. It uses general knowledge about names as a heuristic. This is less reliable than direct evidence from the graph (text or structure) but more specific than a simple type check.
- **Pattern 4.2** is ranked last. It provides the most general and least discriminative signal among the patterns, serving as a basic check that the candidate is a person/group, which is a prerequisite for all other patterns.