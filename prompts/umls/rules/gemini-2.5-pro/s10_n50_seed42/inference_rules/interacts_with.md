# Relation Analysis: `interacts_with`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity have a reciprocal effect on or connection with each other, which can be biological (e.g., organism-organism), chemical (e.g., substance-substance), or social (e.g., group-group).

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Category Mismatch

**Signal:** [Negative] — This pattern identifies pairs of entities from fundamentally different domains that are unlikely to interact in the context of this knowledge graph (e.g., a chemical interacting with a social group).

**Confidence:** [High] — The samples consistently show that interactions occur between entities of the same broad category (Organisms, Chemicals, Groups). A mismatch is a strong negative signal.

**Verification Type:** [Semantic] — This requires interpreting entity names to classify them into broad categories, which is not a simple keyword match.

**Verification Query:** Does the Head entity belong to one major semantic category (Organism, Chemical/Substance, Group) while the Tail entity belongs to a different one?

**Where to Look:** The entity names. The categories are defined as:
- **Organisms**: `organism`, `animal`, `plant`, `fungus`, `bacterium`, `virus`, `archaeon`, `amphibian`, `bird`, `fish`, `human`, `invertebrate`, `mammal`, `reptile`, `vertebrate`, `rickettsia or chlamydia`.
- **Chemicals/Substances**: `chemical`, `substance`, `acid`, `protein`, `lipid`, `carbohydrate`, `hormone`, `enzyme`, `vitamin`, `antibiotic`, `receptor`, `eicosanoid`, `steroid`, `ion`, `isotope`, `pharmacologic`, `neuroreactive`, `biologically active`, `immunologic factor`, `material`.
- **Groups**: `group`, `population group`, `family group`, `age group`, `patient or disabled group`, `professional or occupational group`.
- **Other**: `tissue`, `body part`, `regulation or law`, `diagnostic procedure`, etc.

**Accept if:** The Head is in one category (e.g., Organism) and the Tail is in a different category (e.g., Chemical) or in the "Other" category.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`regulation or law`): The head `population group` is a "Group", while the candidate `regulation or law` is an "Other" (Intellectual Product). This is a category mismatch. — Correct answer contrast: The correct answer `age group` for the same query is also a "Group", so there is no mismatch.

**Rationale:** The `interacts_with` relation is partitioned by semantic domain. Organisms interact with other organisms, chemicals with other chemicals, and groups with other groups. Cross-domain interactions are not represented by this relation in the dataset.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Relation Exists

**Signal:** [Negative] — The presence of an `interacts_with_inv` edge from Head to Tail implies that the symmetric relationship `(Tail, interacts_with, Head)` is already in the graph, making the queried edge `(Head, interacts_with, Tail)` redundant and likely incorrect in this dataset.

**Confidence:** [High] — This is a strong, deterministic signal for exclusion. In multiple sample cases, hard negatives are characterized by the presence of this inverse edge.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between two nodes.

**Verification Query:** Does an `interacts_with_inv` edge exist from the Head to the Tail entity?

**Where to Check:** The Head entity's neighbor list in the graph.

**Accept if:** The Head's neighbor list contains the entry `- interacts_with_inv -> \`\_\_Tail_entity\``.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biologically active substance`): For the query `(immunologic factor, interacts_with, ?)`, the `immunologic factor` dictionary contains the edge `- interacts_with_inv -> \`\_\_biologically active substance\``. — Correct answer contrast: For the correct answer `receptor`, the `immunologic factor` dictionary does not contain the edge `- interacts_with_inv -> \`\_\_receptor\``.

**Rationale:** This pattern indicates that the interaction is already captured in the opposite direction. Knowledge graphs often store symmetric relations in only one canonical direction to avoid redundancy. Predicting the inverse is therefore incorrect.

### Pattern 3.2: Hierarchical Proximity (via `isa`)

**Signal:** [Positive] — This pattern suggests that the two entities are closely related in the type hierarchy, which is often a precondition for interaction.

**Confidence:** [Medium] — This is a good positive indicator that often holds for correct pairs, but it is not perfectly discriminative on its own, as some hard negatives can also be hierarchically close. It is best used after negative filters have been applied.

**Verification Type:** [Deterministic] — This involves checking for the presence of `isa` edges, which is a straightforward graph lookup.

**Verification Query:** Is the Tail a direct hyponym of the Head, is the Head a direct hyponym of the Tail, or do the Head and Tail share a common immediate parent entity via `isa` edges?

**Where to Check:** The `isa` and `isa_inv` edges for both the Head and Tail entities.

**Accept if:** An `isa` edge exists between Head and Tail (in either direction), OR there exists an entity `X` such that both Head and Tail have an `isa` edge pointing to `X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human`): For the query `(reptile, interacts_with, ?)`, the `reptile` dictionary shows `- isa -> \`\_\_animal\`` and the `human` dictionary shows `- isa -> \`\_\_animal\``. They share a common hypernym. — Hard Negative contrast: The hard negative `plant` for the query `(animal, interacts_with, ?)` shares a more distant hypernym (`organism`) but not an immediate one in the same way that `fish` (`- isa -> \`\_\_animal\``) does, indicating this signal is stronger for closer relatives.

**Rationale:** Entities that interact are often of a similar kind. This similarity is frequently captured in the knowledge graph's ontology as a parent-child (`isa`) or sibling (shared parent) relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Animal-Plant Interaction Exclusion

**Signal:** [Negative] — This pattern captures a specific modeling choice in the dataset where interactions between animals and plants (e.g., herbivory) appear to be excluded.

**Confidence:** [Medium] — This is a specialized rule derived from observing a specific hard negative (`plant` for `animal`) that is not excluded by other patterns. Its applicability may be limited to organism interactions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Head an animal and the Tail a plant?

**Where to Apply:** Entity names, when the Head is an animal type (e.g., `animal`, `mammal`, `reptile`) and the Tail is a plant type.

**Accept if:** The Head entity represents an animal and the Tail entity represents a plant.

**Concrete Example:**
- For `[Negative]`: Principle: "The `interacts_with` relation in this dataset appears to model animal-animal and animal-microbe interactions, but not animal-plant interactions." — Hard Negative type: The candidate `plant` is a plant, which violates the unstated scope of the relation when the head is `animal`. — Correct answer contrast: Correct answers like `fish` or `reptile` are also animals, fitting the expected interaction scope.

**Rationale:** While animals interacting with plants is a fact of biology, knowledge graphs often have a specific scope. The samples suggest this KG's `interacts_with` relation between organisms is focused on animal-animal or animal-microbe relationships, making animal-plant pairs incorrect within this specific context. This pattern provides a necessary domain-specific override when general textual/structural signals are insufficient.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to exclude redundant, inverse relationships.              |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply to exclude pairs from incompatible semantic domains (e.g., Group/Chemical). |
| 3    | 4.1        | [Negative] | [Medium]   | [Semantic]        | As a specific filter for organism interactions, to exclude animal-plant pairs. |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to remaining candidates to find those with close ontological proximity. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.1, 4.1) should be used as strong filters to prune the candidate list. The positive pattern (3.2) should then be used to score and rank the surviving candidates. A candidate that fires a negative pattern should be strongly disfavored, regardless of whether it fires a positive pattern.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-precision rule based on graph structure that identifies redundant facts.
- **Pattern 2.1** is ranked second. It is a high-confidence semantic filter that removes a large number of impossible candidates based on fundamental type differences, acting as a crucial coarse-grained filter.
- **Pattern 4.1** is ranked third as it addresses a specific, observed exception within a single semantic category (Organisms) that the broader patterns miss. It is more specialized and thus ranked below the more general filters.
- **Pattern 3.2** is ranked last. As a positive signal, it is useful for identifying promising candidates among those that have not been filtered out, but it is less precise than the negative filters and can sometimes fire for hard negatives, making it better for ranking than for absolute filtering.