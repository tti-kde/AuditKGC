# Relation Analysis: `hasGender`

## 1. Basic Properties

**Core Meaning:** The Head entity, a person, has the gender specified by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Invalid Tail Entity Type

**Signal:** [Negative] — This pattern identifies and disqualifies candidates that are not valid gender types, such as people, places, or organizations.

**Confidence:** [High] — The range of the `hasGender` relation is strictly limited to gender concepts. Any candidate outside this set is incorrect.

**Verification Type:** [Deterministic] — This is a simple string comparison against a fixed set of valid tail entity names.

**Verification Query:** Is the Tail entity's name something other than 'male' or 'female'?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail entity's name is not 'male' and not 'female'.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Henry I the Bearded`): The entity name "Henry I the Bearded" is not in the valid set ['male', 'female']. — Correct answer contrast: The name of the correct answer (`male`) is 'male', so this negative pattern does not fire.

**Rationale:** This pattern enforces a fundamental type constraint on the tail of the relation. The `hasGender` relation can only point to a gender concept, and in this dataset, the only such concepts are `male` and `female`. This single pattern effectively prunes the vast majority of incorrect candidates.

### Pattern 2.2: Male Pronoun in Head's Definition

**Signal:** [Positive] — The presence of male pronouns in the description of the Head entity is strong evidence that its gender is male.

**Confidence:** [High] — Pronouns like 'he', 'his', and 'him' are explicit and unambiguous linguistic markers of male gender.

**Verification Type:** [Semantic] — Recognizing these words as gendered pronouns requires semantic understanding, even if the check itself is for specific strings.

**Verification Query:** Does the Head's definition contain any of the words 'he', 'his', or 'him'?

**Where to Look:** The Head entity's definition text.

**Accept if:** The Head's definition contains at least one of the following case-insensitive words: "he", "his", "him".

**Concrete Example:**
- For `[Positive]`: Correct answer (`male` for head `Bolesław I the Tall`): "Bolesław I the Tall was a Duke of Poland in the 12th century, known for **his** military prowess..." — Hard Negative contrast: The primary hard negative is `female`. The presence of "his" provides direct evidence for `male` over `female`.

**Rationale:** Descriptions of people frequently use gendered pronouns. When present, they are one of the most reliable indicators of an individual's gender, allowing for a clear choice between the `male` and `female` candidates.

### Pattern 2.3: Male-Specific Title in Head's Definition

**Signal:** [Positive] — The presence of a male-specific title or role (e.g., 'King', 'Duke') in the Head's description indicates the entity is male.

**Confidence:** [High] — Titles like 'King' and 'Duke' are, by definition, male-specific and serve as a reliable proxy for gender.

**Verification Type:** [Semantic] — This pattern requires knowing that certain titles or roles are gender-specific.

**Verification Query:** Does the Head's definition contain a male-specific title such as 'King' or 'Duke'?

**Where to Look:** The Head entity's definition text.

**Accept if:** The Head's definition contains words like "King", "Duke", "father", or other explicitly male roles.

**Concrete Example:**
- For `[Positive]`: Correct answer (`male` for head `Henry I the Bearded`): "**Henry I the Bearded** was a **Duke** of Silesia and **King** of Poland..." — Hard Negative contrast: The hard negative `female` is contrasted by the presence of these male-only titles in the Head's description.

**Rationale:** Certain social, familial, or noble titles are strictly gendered. Identifying these in an entity's description provides strong, direct evidence for its gender, complementing the pronoun-based pattern.

---

## 3. Structural Patterns

### Pattern 3.1: Familial Path to a Male Entity

**Signal:** [Positive] — If the Head is a parent or child of another entity already known to be male, it increases the likelihood that the Head is also male.

**Confidence:** [Medium] — This is a logical inference (e.g., a father of a son is male), but its applicability is limited to cases where familial relationships and the gender of the relative are both present in the graph.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure in the graph.

**Verification Query:** Does the Head have a `hasChild` or `hasChild_inv` (is child of) edge to another entity which, in turn, has a `hasGender` edge to `male`?

**Where to Check:** The 1-hop and 2-hop neighborhood of the Head entity.

**Accept if:** There exists a path `(Head) -[hasChild|hasChild_inv]-> (Entity X)` AND a path `(Entity X) -[hasGender]-> (male)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`male` for head `Bolesław I the Tall`): The head has an edge `- hasChild -> \`Henry I the Bearded\``. The entity `Henry I the Bearded` has an edge `- hasGender -> \`male\``. — Hard Negative contrast: This specific path structure terminates at `male`, not `female` or any other hard negative, making it a positive signal for the `male` candidate.

**Rationale:** This pattern leverages transitive reasoning through familial relationships. For example, if entity A is the child of entity B, and entity B is male (i.e., is a father), it provides contextual evidence that entity A is also likely to be male (a son). While not universally true, it's a useful structural heuristic in graphs with rich family trees.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Gendered First Name

**Signal:** [Positive] — Many first names are strongly associated with a particular gender across various cultures.

**Confidence:** [Medium] — This is a powerful heuristic but is not universally reliable due to unisex names, cultural variations, and names that are not widely known. It serves as a good fallback when definitions are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires external knowledge about the typical gender associated with names.

**Verification Query:** Is the first word of the Head entity's name a common male name according to general knowledge?

**Where to Apply:** The first name of the Head entity. This is particularly useful when the entity's description is missing or gender-neutral.

**Accept if:** The Head entity's first name (e.g., "Steve", "Daniel", "Pavel") is culturally understood to be a male name.

**Concrete Example:**
- For `[Positive]`: Principle: "First names are often strong, though not perfect, indicators of gender." — Correct answer type: For the query `(Steve McGavin, hasGender, ?)`, the name "Steve" is overwhelmingly male, which strongly supports the candidate `male`. — Hard Negative contrast: For the candidate `female`, the name "Steve" is strong counter-evidence. For non-person candidates like `Elko County, Nevada`, this pattern is inapplicable.

**Rationale:** This pattern provides a robust signal when other evidence is lacking. For `Steve McGavin`, the description is gender-neutral ("...seasoned financial advisor..."), making the name "Steve" the primary piece of evidence. This pattern captures common-sense reasoning that is not present in the graph structure or definition text.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Deterministic     | Always apply first to eliminate any candidate that is not 'male' or 'female'. |
| 2    | 2.2        | Positive | High       | Semantic          | To decide between 'male' and 'female' when the Head's definition is available. |
| 3    | 2.3        | Positive | High       | Semantic          | As a strong alternative to Pattern 2.2, using titles instead of pronouns.      |
| 4    | 4.1        | Positive | Medium     | Semantic          | When definitions are missing, sparse, or gender-neutral (e.g., for 'Steve McGavin'). |
| 5    | 3.1        | Positive | Medium     | Deterministic     | As a structural confirmation when familial links are present in the graph.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it is a deterministic, high-confidence filter that enforces a fundamental type constraint on the relation's tail. It immediately prunes the search space by eliminating all invalid candidate types.
- **Pattern 2.2** is ranked second as it looks for the most explicit textual evidence (pronouns) within the Head's definition to distinguish between the remaining valid candidates (`male` and `female`).
- **Pattern 2.3** is ranked third. It is very similar in power to 2.2 but relies on a vocabulary of titles which may be slightly less comprehensive than the set of basic pronouns.
- **Pattern 4.1** is ranked fourth as a general knowledge fallback. It is highly effective when direct textual evidence is absent but is ranked below direct KG evidence because it relies on external knowledge and can be ambiguous with unisex or cross-cultural names.
- **Pattern 3.1** is ranked last. While a valid logical inference, it is the least direct signal, depending on the presence of specific other relations (`hasChild`, `hasChild_inv`) in the graph, making its coverage lower than the other patterns.