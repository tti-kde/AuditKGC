# Relation Analysis: `_member_of_domain_usage_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is an instance or example of the domain of usage represented by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Domain Keyword in Definition

**Signal:** [Positive] — The presence of a keyword like "(trademark)" or "(trade name)" in the Head's definition is explicit, curated evidence of its classification.

**Confidence:** [High] — This is a direct, unambiguous textual signal that strongly correlates with the correct Tail category.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of specific substrings.

**Verification Query:** Does the Head's definition contain a keyword in parentheses, such as "(trademark)" or "(trade name)", that corresponds to the Tail's name?

**Where to Look:** The beginning of the Head entity's definition string, specifically looking for parenthetical notes.

**Accept if:** The Head's definition contains a substring like "(trademark)" or "(trade name)".

**Concrete Example:**
- For `[Positive]`: Correct answer (`__ipod_NN_1`): "(trademark) a pocket-sized device used to play music files" — The definition contains the keyword "(trademark)", which directly points to the correct Tail `__trademark_NN_2`.
- For `[Positive]`: Correct answer (`__enkaid_NN_1`): "antiarrhythmic drug (trade name Enkaid) used to treat..." — The definition contains the keyword phrase "(trade name...", which directly points to the correct Tail `__trade_name_NN_1`.
- Hard Negative contrast: For the query on `__ipod_NN_1`, hard negatives like `__acronym_NN_1` or `__vernacular_NN_1` are not mentioned in the Head's definition.

**Rationale:** Entity definitions are often written to include explicit metadata about the entity's status. A parenthetical note like "(trademark)" or "(trade name)" is a very strong and reliable indicator of the entity's domain classification.

### Pattern 2.2: Semantic Category Match

**Signal:** [Positive] — This pattern captures the core meaning of the relation when explicit keywords are absent.

**Confidence:** [Medium] — This requires semantic interpretation of definitions, which is less precise than a keyword match but necessary for cases not covered by Pattern 2.1.

**Verification Type:** [Semantic] — It requires understanding the meaning of the Head and Tail definitions, not just string matching.

**Verification Query:** Does the Head entity, as described by its name and definition, represent a clear example of the category described by the Tail's definition?

**Where to Look:** The definitions of both the Head and the candidate Tail.

**Accept if:** The concept described by the Head is a plausible instance of the class defined by the Tail (e.g., an old-fashioned word is an instance of an "archaism").

**Concrete Example:**
- For `[Positive]`: Correct answer (`__horary_JJ_1`): The Head is defined as "relating to the hours". The word "horary" is uncommon in modern English, making it an example of an archaism. The Tail `__archaism_NN_1` is defined as "the use of an archaic expression". The Head fits the Tail's definition.
- Hard Negative contrast: For the query on `__horary_JJ_1`, the hard negative `__synecdoche_NN_1` is defined as "substituting a more inclusive term for a less inclusive one or vice versa". The word "horary" is not an example of this rhetorical device.

**Rationale:** When explicit textual markers are not present, the underlying semantic relationship is the next best signal. This pattern formalizes checking if the Head is a logical member of the class defined by the Tail.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Hypernym Relationship

**Signal:** [Negative] — This pattern identifies a competing relationship that makes the `_member_of_domain_usage_inv` relation highly unlikely.

**Confidence:** [High] — An entity is typically either a subtype of another (hypernymy) or an example of its usage domain, but not both simultaneously. This is a strong exclusion criterion.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge in the graph.

**Verification Query:** Does a `_hypernym` edge exist from the Head to the candidate Tail?

**Where to Check:** The Head's list of outgoing edges.

**Accept if:** The graph contains the edge `(Head, _hypernym, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__antiarrhythmic_medication_NN_1`): For the query on `__enkaid_NN_1`, the dictionary for `__enkaid_NN_1` shows the edge `- _hypernym -> \`\_\_antiarrhythmic_medication_NN_1\``. The existence of this edge disqualifies the candidate.
- Correct answer contrast: The correct answer `__trade_name_NN_1` does not have a `_hypernym` relationship with the head `__enkaid_NN_1`.

**Rationale:** The `_hypernym` relation ("is a type of") and `_member_of_domain_usage` relation ("is an example of usage") represent different classification axes. If one exists, the other is usually incorrect. This pattern reliably prunes candidates that are taxonomic parents of the Head.

### Pattern 3.2: Co-hyponym Relationship

**Signal:** [Negative] — This pattern identifies candidates that are peers or "siblings" of the Head in a taxonomy, making them unlikely to be a usage category for the Head.

**Confidence:** [High] — Like direct hypernymy, a shared parent in a taxonomy suggests a peer relationship, which is distinct from and typically exclusive of the instance-category relationship.

**Verification Type:** [Deterministic] — This involves checking for a specific 2-hop path structure.

**Verification Query:** Do the Head and the candidate Tail both have an outgoing `_hypernym` edge to the exact same entity?

**Where to Check:** The outgoing `_hypernym` edges from both the Head and the candidate Tail.

**Accept if:** There exists an entity `Z` such that the edges `(Head, _hypernym, Z)` and `(Tail, _hypernym, Z)` both exist.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__metharbital_NN_1`): In the query for `__phensuximide_NN_1`, the Head `__phensuximide_NN_1` has the edge `- _hypernym -> \`\_\_antiepileptic_drug_NN_1\``. The hard negative candidate `__metharbital_NN_1` also has the edge `- _hypernym -> \`\_\_antiepileptic_drug_NN_1\``. They are co-hyponyms, which disqualifies the candidate.
- Correct answer contrast: The correct answer `__trade_name_NN_1` does not share a hypernym with the head `__phensuximide_NN_1`.

**Rationale:** Co-hyponyms exist at the same level of a "is-a-type-of" hierarchy. It is highly improbable that one peer would also serve as a usage category for another. This pattern effectively rules out such structurally-related but incorrect candidates.

### Pattern 3.3: Tail is a Hub for `_member_of_domain_usage`

**Signal:** [Positive] — A correct Tail for this inverse relation must be a source node for the base relation `_member_of_domain_usage`, and these source nodes are typically hubs with many outgoing edges.

**Confidence:** [High] — This is a fundamental structural property of the relation. A candidate that is not a hub for this relation type is almost certainly incorrect.

**Verification Type:** [Deterministic] — This pattern involves counting the number of outgoing edges of a specific type from the candidate Tail.

**Verification Query:** Does the candidate Tail have numerous (e.g., more than 5) outgoing `_member_of_domain_usage` edges?

**Where to Check:** The candidate Tail's list of outgoing edges.

**Accept if:** The count of `_member_of_domain_usage` edges originating from the candidate Tail is high.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__trade_name_NN_1`): Its dictionary entry shows it is the source of 229 `_member_of_domain_usage` edges, such as `- _member_of_domain_usage -> \`\_\_celecoxib_NN_1\``.
- Hard Negative contrast: For the query on `__enkaid_NN_1`, the hard negative `__dopa_NN_1` has zero outgoing `_member_of_domain_usage` edges.

**Rationale:** The Tail in a `(Head, _member_of_domain_usage_inv, Tail)` triple is the domain category. By their nature, domain categories have multiple members. Therefore, a valid Tail must be a source of many `_member_of_domain_usage` edges. This is a powerful filter for identifying plausible candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Specificity Matching

**Signal:** [Positive] — This pattern provides a heuristic for choosing the best candidate when multiple plausible domain categories are available.

**Confidence:** [Low] — This is a tie-breaking rule applied after other patterns. Its reliability depends on a nuanced understanding of the domain, and it is less objective than other patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic or commercial knowledge, is the candidate Tail the most specific and appropriate category for the Head, especially when compared to other candidates that also seem plausible?

**Where to Apply:** Apply this reasoning when comparing multiple candidate Tails that all pass the structural filter (Pattern 3.3) and are general usage categories.

**Accept if:** The candidate Tail provides a more precise classification for the Head than other competing candidates.

**Concrete Example:**
- For `[Positive]`: Principle: "Choose the most specific applicable category."
- Correct answer type: For the Head `__break_VB_28` (used as in "things are breaking well"), the Tail `__colloquialism_NN_1` (informal speech) is a more specific and accurate description than a broader category like `__vernacular_NN_1` (language of a group).
- Hard Negative contrast: While the usage of "break" could be part of a vernacular, "colloquialism" is a more direct and fitting classification for this specific type of informal expression, making it the better choice.

**Rationale:** Structural patterns can identify multiple plausible domain categories (e.g., `colloquialism`, `vernacular`, `trope`). When this happens, general knowledge about the relative specificity of these categories is needed to make the final, most accurate choice. This pattern acts as a tie-breaker by favoring the most precise description.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first; strongest positive signal. |
| 2    | 3.1        | [Negative]            | [High]     | [Deterministic]   | Always apply; strongest exclusion rule. |
| 3    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply; strong exclusion for peer entities. |
| 4    | 3.3        | [Positive]            | [High]     | [Deterministic]   | Primary filter to identify plausible candidates. |
| 5    | 2.2        | [Positive]            | [Medium]   | [Semantic]        | When explicit keywords (2.1) are absent. |
| 6    | 4.1        | [Positive]            | [Low]      | [Semantic]        | As a final tie-breaker among strong candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** An explicit textual keyword is the most precise and unambiguous evidence available. It is ranked first due to its extremely high precision.
- **Rank 2 & 3 (Patterns 3.1, 3.2):** These are high-confidence, deterministic exclusion rules based on competing structural relationships. They are ranked high to quickly eliminate clearly incorrect candidates.
- **Rank 4 (Pattern 3.3):** This structural pattern is a powerful positive filter and a near-necessary condition for a correct answer. It effectively identifies the small set of plausible candidates from the entire graph.
- **Rank 5 (Pattern 2.2):** This semantic pattern is the main inference logic for cases that lack the explicit keyword from 2.1. It is ranked below the more deterministic patterns.
- **Rank 6 (Pattern 4.1):** This general knowledge pattern is ranked last as it is a heuristic for tie-breaking among the good candidates identified by other patterns. It has the lowest standalone precision and is meant as a final step in reasoning.