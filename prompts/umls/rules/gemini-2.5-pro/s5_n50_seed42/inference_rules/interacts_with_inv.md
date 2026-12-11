# Relation Analysis: `interacts_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an entity that interacts with the Head entity. This is the inverse of the `interacts_with` relation, so if `(Tail, interacts_with, Head)` is true, then `(Head, interacts_with_inv, Tail)` is also true.

---

## 2. Textual Patterns

### Pattern 2.1: Broad Category Match

**Signal:** [Positive] — Interactions are overwhelmingly documented between entities of the same general ontological category (e.g., organisms interact with other organisms, chemicals with other chemicals).

**Confidence:** [High] — This is a strong prerequisite for the relation. Candidates from different categories are almost always incorrect.

**Verification Type:** [Semantic] — This requires interpreting the entity names and definitions to determine their high-level category, which is not a simple keyword match.

**Verification Query:** Do the Head and Tail entities belong to the same broad ontological category (e.g., 'Organism', 'Chemical', 'Social Group') based on their names and definitions?

**Where to Look:** Entity names and descriptions.

**Accept if:** The Head and Tail can be classified into the same high-level category.

**Concrete Example:**
- For `[Positive]`: Correct answer (`fungus` for query head `mammal`): "A fungus (plural: fungi or funguses) is any member of the group of eukaryotic organisms..." — Hard Negative contrast: The hard negative `behavior` for the same query has a description ("Behavior... is the range of actions and mannerisms...") that places it in an 'Activity' category, not 'Organism'.

**Rationale:** The `interacts_with` relation connects entities within specific domains. A chemical is unlikely to interact with a social group in the same way it interacts with another chemical. This pattern acts as a powerful filter to eliminate candidates from incompatible domains.

---

## 3. Structural Patterns

### Pattern 3.1: Negative Signal from Forward Interaction

**Signal:** [Negative] — The existence of a forward `interacts_with` edge from Head to Tail, without a corresponding inverse edge in the dataset, implies the interaction is directional and not symmetric.

**Confidence:** [High] — This is a strong indicator that the inverse relationship being queried for does not hold. It directly contradicts the premise of a symmetric or reverse interaction.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an `interacts_with` edge exist from the Head to the Tail entity?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge `interacts_with -> \`Tail\`` is found for the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`human` for query head `mammal`): The `mammal` entity dictionary contains the edge `- interacts_with -> \`human\``. — Correct answer contrast: For the correct answer `fungus`, the `mammal` entity dictionary does not contain the edge `- interacts_with -> \`fungus\``.

**Rationale:** If the graph already contains `(Head, interacts_with, Tail)`, then `(Head, interacts_with_inv, Tail)` would imply `(Tail, interacts_with, Head)`. If this symmetry were true, it would likely be encoded. Its absence, coupled with the presence of the forward edge, is strong evidence against the inverse relationship.

### Pattern 3.2: Shared Hypernym

**Signal:** [Positive] — Entities that interact often share a common parent in a type hierarchy (e.g., two different vertebrates, two different chemicals), confirming they belong to the same category.

**Confidence:** [Medium] — This is a good confirmation of the 'Broad Category Match' (Pattern 2.1) but is not sufficient on its own, as many hard negatives also share a hypernym with the head.

**Verification Type:** [Deterministic] — This pattern checks for a specific shared neighbor via the `isa` relation.

**Verification Query:** Do the Head and the Tail have at least one common entity in their `isa` neighbor lists?

**Where to Check:** The `isa` edges for both the Head and Tail entities in the Entity Dictionary.

**Accept if:** The set of entities pointed to by the Head's `isa` relations has a non-empty intersection with the set for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`fish` for query head `mammal`): The `mammal` dictionary has `- isa -> \`organism\`` and the `fish` dictionary also has `- isa -> \`organism\``. — Hard Negative contrast: The hard negative `behavior` has `- isa -> \`activity\``, which does not overlap with the `isa` neighbors of `mammal`.

**Rationale:** This pattern structurally enforces the semantic idea that interacting entities are of a similar kind. It's more reliable than pure text matching for determining category and serves as a good filter.

### Pattern 3.3: Negative Signal from Subclass Relationship

**Signal:** [Negative] — An entity does not typically "interact with" its own subclass in this knowledge graph's semantics; this relationship is one of classification (`isa`), not interaction.

**Confidence:** [Medium] — While based on limited examples, this reflects a common ontological principle. It's a useful heuristic for pruning taxonomically-related but incorrect candidates.

**Verification Type:** [Deterministic] — This is a direct check for an `isa` edge between the candidate and the head.

**Verification Query:** Does an `isa` edge exist from the Tail to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge `isa -> \`Head\`` is found for the Tail entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`human` for query head `mammal`): The `human` entity dictionary contains the edge `- isa -> \`mammal\``. — Correct answer contrast: For the correct answer `fish`, the `fish` entity dictionary does not contain an `isa` edge pointing to `mammal`.

**Rationale:** The `interacts_with` relation captures processes like predation, symbiosis, or chemical reactions between distinct entities. The `isa` relation captures "type of" relationships. Conflating the two is an error. If a candidate is a subclass of the head, their relationship is taxonomic, not interactive.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Fundamental vs. Functional Chemical Category

**Signal:** [Positive] — In chemistry and biology, interactions are often defined between fundamental structural classes of molecules. Candidates representing these broad classes are more likely to be correct than candidates representing functional or highly specific subclasses.

**Confidence:** [Low] — This pattern requires significant domain knowledge to apply and is only useful as a tie-breaker in the chemical domain when structural and textual signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a chemical domain perspective, does the Tail represent a fundamental, broad structural class of substance (like protein, lipid, carbohydrate) rather than a functional or composite category (like enzyme, vitamin)?

**Where to Apply:** Entity names and definitions, evaluated against general chemical/biological domain knowledge.

**Accept if:** The Tail entity is a foundational structural category of chemicals or biomolecules.

**Concrete Example:**
- For `[Positive]`: Principle: "Interactions are often defined between foundational chemical classes." — Correct answer type: `carbohydrate` and `amino acid peptide or protein` are names for fundamental, structurally-defined classes of biomolecules. — Hard Negative contrast: `enzyme` is a functional subclass of proteins, and `vitamin` is a functional category defined by biological need, not a single, unified structural class. These are less likely to be general interactors with `element ion or isotope`.

**Rationale:** This pattern helps resolve ambiguity in cases like Sample 1, where all candidates are chemicals and have similar graph structures. It captures the domain expert's intuition that general interactions are stated between general categories, while more specific interactions would be stated if a functional subclass were the intended partner.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first. A strong disqualifier for asymmetric interactions.     |
| 2    | 3.3        | Negative | Medium     | Deterministic     | Apply as a high-precision filter to remove taxonomically-related non-answers. |
| 3    | 2.1        | Positive | High       | Semantic          | Apply as a primary filter to ensure candidates are in a compatible domain. |
| 4    | 3.2        | Positive | Medium     | Deterministic     | Use to confirm category match and provide positive evidence among plausible candidates. |
| 5    | 4.1        | Positive | Low        | Semantic          | Use as a tie-breaker for chemical entities when other patterns are inconclusive. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 3.3) should be used first to prune the candidate list decisively. Then, the broad category check (2.1) and its structural confirmation (3.2) should be used to validate the plausibility of the remaining candidates. The General Knowledge pattern (4.1) is a last resort for specific, ambiguous cases.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a direct, structural contradiction to the queried relation with very high precision.
- **Pattern 3.3** is ranked second as another high-precision negative filter based on a clear ontological distinction between interaction and classification.
- **Pattern 2.1** is ranked third because it is a necessary condition for the relation to hold. While it has lower precision than the negative patterns for fine-grained ranking, it is essential for eliminating large groups of incorrect candidates.
- **Pattern 3.2** is ranked fourth as it provides concrete, positive structural evidence that reinforces the semantic signal from Pattern 2.1.
- **Pattern 4.1** is ranked last because it is highly specialized, requires external domain knowledge, and has the lowest confidence. It serves as a fallback when more direct, graph-observable signals are insufficient.