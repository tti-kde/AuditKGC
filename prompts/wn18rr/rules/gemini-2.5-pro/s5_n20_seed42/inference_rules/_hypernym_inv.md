# Relation Analysis: `_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a hyponym (a more specific instance or subtype) of the Head, which is its hypernym (a more general category). The query `(Head, _hypernym_inv, ?)` asks "What are the hyponyms of the Head?".

---

## 2. Textual Patterns

### Pattern 2.1: POS Tag Mismatch

**Signal:** [Negative] — A mismatch in the Part-of-Speech (POS) tag indicates a fundamental category error, making a hypernym relationship highly unlikely.

**Confidence:** [High] — This is a deterministic check based on naming conventions that reliably separates entities into grammatical categories like nouns, verbs, etc. A hyponym should belong to the same broad category as its hypernym.

**Verification Type:** [Deterministic] — The pattern checks for an exact mismatch between the POS tags (e.g., `_NN_` vs `_VB_`) in the entity names.

**Verification Query:** Do the Part-of-Speech tags in the names of the Head and the Tail entity differ?

**Where to Look:** The `_XX_` portion of the entity names (e.g., `__rent_VB_2`, `__sublet_NN_1`).

**Accept if:** The POS tag in the Head's name does not match the POS tag in the Tail's name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__sublet_NN_1`): The entity name `__sublet_NN_1` contains the tag `_NN_` (noun). — Correct answer contrast: The Head entity `__rent_VB_2` contains the tag `_VB_` (verb). The correct answer `__sublet_VB_1` also has the tag `_VB_`, matching the Head.

**Rationale:** Hypernymy is a relationship between concepts of the same fundamental type. An action (verb) cannot be a specific type of an object (noun). This pattern reliably filters out candidates from incorrect grammatical categories.

### Pattern 2.2: Definitional Subsumption

**Signal:** [Positive] — The definition of a hyponym (Tail) should describe it as a type of its hypernym (Head), often by using the Head's name or a close synonym.

**Confidence:** [Medium] — This is a strong semantic signal, but it relies on the quality of definitions and can be missed if different phrasing is used. It is not always present, but when it is, it's good evidence.

**Verification Type:** [Semantic] — This pattern requires interpreting the definition text to see if it conceptually subordinates the Tail to the Head.

**Verification Query:** Does the Tail's definition contain a noun phrase or descriptive clause that matches or is synonymous with the Head's name or core concept?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's definition explicitly categorizes it as a type of the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__ampere_NN_2`): "the basic unit of electric current adopted under the Systeme International d'Unites" — Hard Negative contrast: The Head is `__current_unit_NN_1`. The definition of the correct answer contains the phrase "unit of electric current", which directly corresponds to the Head. The hard negative `__coulomb_NN_1` is defined as "a unit of electrical charge", which is a different physical quantity.

**Rationale:** This pattern directly tests the core meaning of hypernymy. A specific concept's definition will almost always reference the general category it belongs to.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing `_also_see` Link

**Signal:** [Negative] — The `_also_see` relation connects coordinate terms or peers, which is mutually exclusive with the hierarchical `_hypernym` relationship.

**Confidence:** [High] — This is a deterministic check for a contradictory relationship. If two entities are explicitly marked as peers, one cannot be a subtype of the other.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific edge type (`_also_see` or `_also_see_inv`) between the Head and Tail.

**Verification Query:** Does an `_also_see` or `_also_see_inv` edge exist between the Head and the Tail?

**Where to Check:** The neighbor list of the Head and Tail entities.

**Accept if:** An edge of type `_also_see` or `_also_see_inv` connects the Head and the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__rent_out_VB_1`): The Head `__rent_VB_2` has the neighbor `- _also_see -> \`\_\_rent_out_VB_1\``. — Correct answer contrast: The correct answer `__sublet_VB_1` has no such direct link to the Head `__rent_VB_2`.

**Rationale:** The graph ontology uses `_also_see` to link related concepts that are not hierarchically ordered. The presence of this link is strong evidence that a `_hypernym` link is incorrect.

### Pattern 3.2: Shared Immediate Neighbor

**Signal:** [Negative] — When two entities share a common neighbor, they are often "siblings" (coordinate terms) in the graph structure, not parent and child.

**Confidence:** [High] — This structural arrangement strongly suggests a non-hierarchical relationship. In the sample data, this pattern reliably identifies hard negatives.

**Verification Type:** [Deterministic] — This involves a simple comparison of the neighbor lists for the Head and Tail entities.

**Verification Query:** Do the Head and the Tail have at least one neighbor in common, regardless of the connecting relation type?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The set of neighbors for the Head and the set of neighbors for the Tail have a non-empty intersection.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__pay_off_VB_2`): Has neighbor `- _derivationally_related_form -> \`\_\_settlement_NN_7\``. — Correct answer contrast: The Head `__settle_VB_14` also has the neighbor `- _derivationally_related_form -> \`\_\_settlement_NN_7\``. The correct answers `__pay_off_VB_4` and `__pay_VB_11` do not share any neighbors with the Head.

**Rationale:** Sharing a neighbor, especially via relations like `_derivationally_related_form` or a shared hypernym, places entities at the same level in a conceptual hierarchy. This makes it highly unlikely that one is a hyponym of the other.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Principle

**Signal:** [Positive] — This pattern captures the fundamental definition of hypernymy: a hyponym is a specific kind of its hypernym.

**Confidence:** [Low] — While this is the core principle of the relation, it requires external world knowledge and semantic reasoning, which can be ambiguous and difficult to automate reliably. It serves as a fallback when other signals are weak.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From general knowledge, is the concept represented by the Tail a more specific type, method, or instance of the general concept represented by the Head?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of domain knowledge (e.g., linguistics, science, game rules).

**Accept if:** The Tail represents a clear subtype of the Head. For actions (verbs), the Tail is a specific way of performing the Head's action. For objects (nouns), the Tail is a specific kind of the Head's object category.

**Concrete Example:**
- For `[Positive]`: Principle: "Subletting" is a specific type of "renting". — Correct answer type: In Sample 2, the correct answer `__sublet_VB_1` ("to lease or rent... to another person") is a specific method of carrying out the action of the Head `__rent_VB_2` ("grant use or occupation of..."). — Hard Negative contrast: A hard negative like `__take_VB_31` ("engage for service under a term of contract") describes the other side of the rental transaction (becoming the tenant), not a more specific way of being the landlord.

**Rationale:** This pattern formalizes the essential, common-sense understanding of the `_hypernym` relation. It is necessary for cases where simple textual or structural cues are insufficient, such as distinguishing between multiple plausible-seeming actions within the same domain (e.g., different moves in a game).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a POS mismatch is a strong disqualifier.               |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply early; an `_also_see` link indicates a peer, not hierarchical, relation. |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply early; shared neighbors strongly suggest a non-hierarchical relationship. |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Apply to candidates that pass the negative filters to find positive evidence.  |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback or for confirmation when other signals are weak/ambiguous. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.1, 3.1, 3.2) should be used as initial filters to prune the candidate list. Any candidate that fires one of these patterns should be strongly disfavored. For the remaining candidates, the positive textual pattern (2.2) should be used to find strong evidence for the relationship. The general knowledge pattern (4.1) serves as a final check, especially in cases where textual and structural signals are sparse.

**Priority rationale:**

- **Rank 1-3 (Negative Filters):** Patterns 2.1, 3.1, and 3.2 are ranked highest because they are deterministic, high-confidence negative filters. They can quickly and reliably eliminate incorrect candidates based on clear structural or categorical contradictions, making the subsequent search more efficient and accurate.
- **Rank 4 (Primary Positive Signal):** Pattern 2.2 is the most reliable positive signal that is directly observable in the data. It is ranked below the negative filters because semantic matching is inherently less precise than deterministic structural checks, but it is the best tool for identifying correct answers among the plausible candidates.
- **Rank 5 (Semantic Fallback):** Pattern 4.1 is ranked last because it relies on general knowledge outside the graph, making it the least precise and hardest to automate. It is essential for resolving ambiguity but should only be used when more concrete signals are unavailable.