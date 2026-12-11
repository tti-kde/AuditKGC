# Relation Analysis: `_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a broader concept or category (a hypernym), and the Tail is a more specific instance or type of that concept (a hyponym).

---

## 2. Textual Patterns

### Pattern 2.1: Part-of-Speech Mismatch

**Signal:** [Negative] — This is a strong negative signal because the `_hypernym` relation typically connects entities of the same grammatical type (e.g., noun to noun, verb to verb).

**Confidence:** [High] — The part-of-speech is encoded in the entity names (`_NN_` for noun, `_VB_` for verb) and is a rigid constraint for this ontological relation.

**Verification Type:** [Deterministic] — This is a direct check of suffixes in the entity names, which are consistently formatted.

**Verification Query:** Does the part-of-speech tag (e.g., `_NN_`, `_VB_`) in the Head's entity name differ from the tag in the Tail's entity name?

**Where to Look:** The suffix of the Head and Tail entity names (e.g., `__rent_VB_2`, `__sublet_NN_1`).

**Accept if:** The part-of-speech tag in the Head's name does not match the tag in the Tail's name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__sublet_NN_1`): The entity name `__sublet_NN_1` contains the tag `_NN_` (noun). — Correct answer contrast: The Head `__rent_VB_2` has the tag `_VB_` (verb), and the correct answer `__sublet_VB_1` also has the tag `_VB_`, indicating a POS match.

**Rationale:** A hyponym (Tail) must be a "type of" its hypernym (Head). A noun cannot be a "type of" a verb, so a mismatch in part-of-speech makes the relationship invalid.

### Pattern 2.2: Hyponym Definition Match

**Signal:** [Positive] — This is the primary positive signal, as it directly verifies the "is-a-type-of" relationship from the entity definitions.

**Confidence:** [High] — When present, this signal is very reliable. The definition of a hyponym often explicitly references its hypernym category.

**Verification Type:** [Semantic] — This requires interpreting the definitions to see if the Tail's description is a specific case of the Head's description, not just a literal string match.

**Verification Query:** Does the Tail's definition describe it as a specific type, instance, or method of the concept described in the Head's name or definition?

**Where to Look:** The full text of the Head's and Tail's definitions and names.

**Accept if:** The Tail's definition contains phrases like "a unit of [X]", "a type of [X]", or otherwise describes an action or object that is a clear specialization of the Head's concept.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__ampere_NN_2`): "the basic unit of electric current adopted under the Systeme International d'Unites" — Hard Negative contrast: The Head is `__current_unit_NN_1`. The Tail's definition explicitly identifies it as a "unit of electric current". The hard negative `__coulomb_NN_1` is defined as "a unit of electrical charge", which is a different physical quantity.

**Rationale:** This pattern captures the core semantic meaning of the `_hypernym` relation. If the Tail's definition places it within the category defined by the Head, it is very likely a correct hyponym.

---

## 3. Structural Patterns

### Pattern 3.1: `_also_see` Relation Exists

**Signal:** [Negative] — An `_also_see` link suggests the entities are related peers or alternatives, not hierarchically organized as a hypernym and hyponym.

**Confidence:** [High] — This structural link explicitly denotes a non-hierarchical relationship, making it a strong disqualifier for a hypernymy link.

**Verification Type:** [Deterministic] — The presence of an `_also_see` or `_also_see_inv` edge is a binary, observable fact in the graph.

**Verification Query:** Does an `_also_see` or `_also_see_inv` edge exist between the Head and the Tail?

**Where to Check:** The neighbor list of the Head and Tail entities.

**Accept if:** An edge with the relation type `_also_see` or `_also_see_inv` connects the Head and the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__rent_out_VB_1`): The entity dictionary for `__rent_VB_2` shows the edge `- _also_see -> \`\_\_rent_out_VB_1\``. — Correct answer contrast: The correct answer `__sublet_VB_1` does not have an `_also_see` relationship with the head `__rent_VB_2`.

**Rationale:** The `_also_see` relation is used to link concepts that are related but distinct, and should be considered alongside each other. This is contrary to the parent-child nature of a hypernym relationship.

### Pattern 3.2: Shared Derivational Neighbor

**Signal:** [Negative] — This pattern suggests the Head and Tail are related concepts, perhaps synonyms or closely related actions/objects, but not in a direct hierarchical relationship.

**Confidence:** [High] — In the provided samples, this pattern consistently identifies hard negatives, suggesting that sharing a derivational form places entities at a similar conceptual level.

**Verification Type:** [Deterministic] — This involves checking for a specific shared neighbor via a specific edge type, which is a clear structural query.

**Verification Query:** Do the Head and the Tail both have an outgoing `_derivationally_related_form` edge to the same entity?

**Where to Check:** The neighbor lists of the Head and Tail for outgoing `_derivationally_related_form` edges.

**Accept if:** There exists an entity `X` such that both `(Head, _derivationally_related_form, X)` and `(Tail, _derivationally_related_form, X)` are present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__pay_off_VB_2`): The head `__settle_VB_14` has the edge `- _derivationally_related_form -> \`\_\_settlement_NN_7\``. The hard negative `__pay_off_VB_2` also has the edge `- _derivationally_related_form -> \`\_\_settlement_NN_7\``. — Correct answer contrast: The correct answers `__pay_off_VB_4` and `__pay_VB_11` do not share this neighbor with the head.

**Rationale:** Entities that derive from the same noun (e.g., multiple verbs related to "settlement") are often alternative actions rather than one being a subtype of the other. This structure indicates a "sibling" or "cousin" relationship, not a parent-child one.

### Pattern 3.3: Co-Hyponym Structure

**Signal:** [Negative] — If the Head and Tail are both hyponyms of (or closely related to) a common third entity, they are siblings in the hierarchy, not parent and child.

**Confidence:** [High] — This is a classic structural pattern for ruling out direct hypernymy. Siblings in a taxonomy are mutually exclusive as parent/child.

**Verification Type:** [Deterministic] — This pattern checks for specific paths from the Head and Tail to a common ancestor node.

**Verification Query:** Does the Tail have a `_hypernym` edge to an entity `X` which is also a neighbor of the Head (via `_hypernym`, `_verb_group`, or a similar relation)?

**Where to Check:** The neighbor lists of the Head and Tail.

**Accept if:** The Tail has an edge `(_hypernym -> X)` and the Head has an edge `({_hypernym | _verb_group} -> X)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__blow_VB_18`): The hard negative has the edge `- _hypernym -> \`\_\_unwrap_VB_2\``. The head `__get_out_VB_6` has the edge `- _verb_group -> \`\_\_unwrap_VB_2\``. — Correct answer contrast: The correct answer `__leak_out_VB_1` does not share a common ancestor-like entity with the head in this manner.

**Rationale:** This structure places the Head and Tail at the same level in the hierarchy, as children of the common entity `X`. Therefore, the Head cannot be the hypernym of the Tail.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Principle

**Signal:** [Positive] — This signal supports a candidate that is a logically more specific concept than the head, which is the fundamental rule of hyponymy.

**Confidence:** [Medium] — This requires domain knowledge and can be subjective, but it's a crucial reasoning step when textual or structural signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the concept represented by the Tail a specific subtype or instance of the general category represented by the Head?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of domain knowledge (e.g., linguistics, science, game rules).

**Accept if:** The Tail represents a concept that is unambiguously a more specific version of the Head's concept.

**Concrete Example:**
- For `[Positive]`: Principle: "A hyponym is a word of more specific meaning than a general or superordinate term applicable to it." — Correct answer type: In Sample 3, `__declare_VB_6` ("designate a trump suit") is a specific action within a card game, which fits the Head `__play_VB_15` ("put (a card or piece) into play during a game"). — Hard Negative contrast: The hard negative `__putt_VB_2` ("hit a putt") is a specific action in golf, which is a different domain and not a subtype of the Head's concept, which is contextualized to card games or similar strategic games.

**Rationale:** This pattern serves as a semantic fallback to enforce the core logic of the `_hypernym` relation. It helps disambiguate candidates that are related to the head but are not true hyponyms, such as co-hyponyms from a different domain or concepts that are too broad.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a POS mismatch is a strong disqualifier.               |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter; `_also_see` indicates a peer relationship. |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter; shared derivational neighbors are not hierarchical. |
| 4    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter; co-hyponyms are siblings, not parent-child. |
| 5    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply to remaining candidates; this is the strongest positive signal.        |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or for confirmation when other signals are weak/ambiguous. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.1, 3.1, 3.2, 3.3) should be used first to aggressively prune the list of candidates. For any candidates that remain, the strong positive textual pattern (2.2) should be used to identify the most likely correct answers. The general knowledge pattern (4.1) serves as a final semantic check to ensure the proposed relationship is logical.

**Priority rationale:**

- **Rank 1-4 (Negative Filters):** Patterns 2.1, 3.1, 3.2, and 3.3 are ranked highest because they are deterministic structural or naming-convention checks that have very high precision for identifying incorrect candidates. Applying these first significantly reduces the search space.
- **Rank 5 (Pattern 2.2):** This is the most powerful positive pattern, directly checking for semantic evidence of the hyponym relationship in the definitions. It is ranked after the negative filters to operate on a smaller, higher-quality set of candidates.
- **Rank 6 (Pattern 4.1):** This general knowledge pattern is ranked last because it is less precise and more subjective than KG-observable signals. It is best used as a fallback to reason about candidates when the more concrete patterns do not provide a clear answer.