# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Head is a category describing a specific context of language use (e.g., a linguistic type, style, or pejorative class), and the Tail is a specific word or phrase that is an instance of that usage.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Cites Tail as Example

**Signal:** [Positive] — The definition of the domain category explicitly lists the candidate term as an example, which is the strongest possible textual evidence.

**Confidence:** [High] — This is a direct, explicit statement of the relationship.

**Verification Type:** [Deterministic] — This pattern relies on a literal string match of the Tail's name within the Head's definition text.

**Verification Query:** Does the Head entity's definition text contain the Tail entity's name as an example of the concept?

**Where to Look:** The full definition text of the Head entity.

**Accept if:** The Head's definition contains a phrase that explicitly names the Tail entity, often within quotation marks or as part of a list of examples.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__brunch_NN_1`): The definition of the Head `__portmanteau_word_NN_1` is "a new word formed by joining two others and combining their meanings; ... `motel' is a portmanteau word made by combining `motor' and `hotel'"; "`brunch' is a..." — Hard Negative contrast: The definition of `__portmanteau_word_NN_1` does not mention the hard negative `__motel_room_NN_1`.

**Rationale:** When the definition of a category provides examples, those examples are by definition members of that category. This pattern directly captures the explicit enumeration of instances.

### Pattern 2.2: Tail Definition Contains Usage Label

**Signal:** [Positive] — The candidate term's own definition includes a label (e.g., "ethnic slur", "superlative") that directly matches the category defined by the Head entity.

**Confidence:** [High] — This indicates that the lexicographer who defined the Tail term classified it in a way that is consistent with the Head category.

**Verification Type:** [Semantic] — This requires matching the concept of the Head (e.g., `__superlative_NN_1`) with a descriptive phrase in the Tail's definition (e.g., "(superlative of...)").

**Verification Query:** Does the Tail entity's definition begin with or contain a parenthetical or descriptive phrase that names or describes the Head entity's category?

**Where to Look:** The definition text of the Tail entity, especially at the beginning or in parentheses.

**Accept if:** The Tail's definition contains a phrase that semantically matches the Head's name or concept.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__best_JJ_1`): "(superlative of `good') having the most positive qualities..." — The Head is `__superlative_NN_1`, and the definition explicitly labels the term as a superlative. — Hard Negative contrast: The definition for `__superior_JJ_1` ("of high or superior quality or performance...") does not contain the label "superlative".

**Rationale:** Many dictionary definitions for specialized terms begin with a usage or domain label. This pattern leverages that explicit annotation to confirm the relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Negative: Category Mismatch via Hypernym

**Signal:** [Negative] — This pattern fires when the candidate is a sub-category of the Head, not an instance, indicating a mismatch in the expected relationship type.

**Confidence:** [High] — A hypernym relationship between the Tail and Head indicates a class-subclass structure, which is distinct from the class-instance structure of `_member_of_domain_usage`.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Tail, _hypernym, Head)` exist in the graph?

**Where to Check:** The neighbor list of the Tail candidate for an outgoing `_hypernym` edge pointing to the Head.

**Accept if:** The Tail has an outgoing `_hypernym` edge to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__bawdy_NN_1`): `- _hypernym -> \`\_\_vulgarism_NN_1\`` — This shows that `bawdy` is a hypernym of `vulgarism` (in this dataset's modeling), making it a category, not an instance of a vulgarism in the context of the query `(__vulgarism_NN_1, ..., __bawdy_NN_1)`. — Correct answer contrast: The correct answer `__shit_NN_2` does not have a `_hypernym` edge to `__vulgarism_NN_1`.

**Rationale:** The `_member_of_domain_usage` relation connects a category to an instance. If the candidate is a sub-category (indicated by a `_hypernym` link to the head), it is not an instance and should be disqualified.

### Pattern 3.2: Negative: Competing Regional Relation

**Signal:** [Negative] — This pattern fires if the candidate is already linked to the Head via the more specific `_member_of_domain_region` relation, suggesting it should not also be linked by the more general `_member_of_domain_usage`.

**Confidence:** [High] — The existence of a more specific relation often precludes a more general one between the same two entities, especially when the Head is a geographical region.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, _member_of_domain_region, Tail)` exist in the graph?

**Where to Check:** The neighbor list of the Head for an outgoing `_member_of_domain_region` edge pointing to the Tail candidate.

**Accept if:** The Head has an outgoing `_member_of_domain_region` edge to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__saveloy_NN_1`): The Head `__united_kingdom_of_great_britain_and_northern_ireland_NN_1` has the edge `- _member_of_domain_region -> \`\_\_saveloy_NN_1\``. — Correct answer contrast: The correct answer `__zebra_crossing_NN_1` is not in the `_member_of_domain_region` list for the UK entity.

**Rationale:** The dataset appears to distinguish between terms that are regionalisms (`_member_of_domain_region`) and other types of usage. If a term is already marked as a regionalism for a given Head, it is treated as a distinct relationship and is not duplicated under `_member_of_domain_usage`.

### Pattern 3.3: Candidate is a Known Usage Term

**Signal:** [Positive] — The candidate has been identified as a member of *some* usage domain, making it the right kind of entity to be a Tail for this relation.

**Confidence:** [Medium] — This pattern indicates the candidate is of the correct type, which is a good heuristic, but it doesn't guarantee it belongs to the *specific* domain in the query.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type on the candidate entity.

**Verification Query:** Does the Tail candidate have at least one incoming `_member_of_domain_usage_inv` edge from any entity?

**Where to Check:** The neighbor list of the Tail candidate.

**Accept if:** The candidate's neighbor list contains one or more `_member_of_domain_usage_inv` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__best_JJ_1`): `- _member_of_domain_usage_inv(1)` — Hard Negative contrast: The hard negative `__superior_JJ_1` has no `_member_of_domain_usage_inv` edges in its neighbor list.

**Rationale:** This pattern acts as a type filter. Entities that can be members of a usage domain are often marked as such for other domains. The presence of this edge type suggests the candidate is a "term" rather than a "concept" or "category," which is the expected type for a Tail in this relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Category, not an Instance

**Signal:** [Negative] — This pattern provides evidence against a candidate if general knowledge suggests the candidate itself represents a category of terms, rather than a specific instance of a term.

**Confidence:** [Medium] — This requires semantic interpretation of the candidate's role, which can be ambiguous. However, it's effective for pruning candidates that are clearly other categories.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, does the Tail entity represent an abstract class of words or concepts, rather than a single, specific word or concept?

**Where to Apply:** The name and definition of the Tail candidate.

**Accept if:** The Tail's definition describes a genre, style, or class of terms (e.g., "lewd or obscene talk or writing"), rather than being the term itself.

**Concrete Example:**
- For `[Negative]`: Principle: "The `_member_of_domain_usage` relation connects a category to an instance, not a category to a sub-category." — Hard Negative type: For the query `(__vulgarism_NN_1, ..., ?)`, the candidate `__bawdy_NN_1` ("lewd or obscene talk or writing") represents a style or genre, which is another category, not a specific vulgar word. — Correct answer contrast: A correct answer like `__shit_NN_2` is a specific word that can be classified as a vulgarism.

**Rationale:** This pattern formalizes the core meaning of the relation: it must connect a class to an instance. When textual and structural signals are ambiguous, this domain principle can distinguish between a specific term (a valid Tail) and another category of terms (an invalid Tail).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | When the Head's definition explicitly lists examples.                      |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | When the Tail's definition contains a usage label (e.g., "ethnic slur").   |
| 3    | 3.1        | [Negative] | [High]     | [Deterministic]   | When a candidate is a sub-category of the Head (`Tail -_hypernym-> Head`).  |
| 4    | 3.2        | [Negative] | [High]     | [Deterministic]   | When a candidate already has a `_member_of_domain_region` link to the Head. |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | As a general filter; check if the candidate is a known "usage term".       |
| 6    | 4.1        | [Negative] | [Medium]   | [Semantic]        | When a candidate's definition suggests it's a category, not an instance.   |

**Application order:** Apply patterns top-down. The high-confidence textual and negative structural patterns (1-4) are the most decisive. If they fire, their signal should be trusted. Pattern 3.3 is a good general heuristic to score candidates. Pattern 4.1 is a semantic fallback to resolve ambiguity when other patterns don't apply.

**Priority rationale:**

- **Rank 1 (2.1):** Highest precision. An explicit citation in the definition is ground truth.
- **Rank 2 (2.2):** Nearly as precise as 2.1. An explicit label in the Tail's own definition is strong, direct evidence.
- **Rank 3 (3.1) & 4 (3.2):** High-precision negative patterns are extremely valuable for pruning incorrect candidates. They identify clear structural disqualifications (category mismatch and competing relation) and are ranked highly.
- **Rank 5 (3.3):** A useful positive heuristic with broad coverage. It correctly identifies the *type* of entity we are looking for, but is less precise than the patterns above, so it is ranked lower.
- **Rank 6 (4.1):** A semantic fallback. It requires interpretation and is less definitive than the structural or explicit textual patterns, so it is used to handle ambiguous cases that slip through the higher-ranked filters.