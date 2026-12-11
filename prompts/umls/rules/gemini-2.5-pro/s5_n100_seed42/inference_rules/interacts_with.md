# Relation Analysis: `interacts_with`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity have a direct, often peer-level, relationship or effect on each other, which can be biological (e.g., between organisms), chemical (e.g., between substances), or social (e.g., between groups).

---

## 2. Textual Patterns

### Pattern 2.1: Group Suffix Match

**Signal:** [Positive] — This pattern identifies a strong naming convention within the social domain, where interacting entities are explicitly labeled as "group".

**Confidence:** [High] — When the Head is a social group, this pattern is very reliable for identifying other valid social group entities.

**Verification Type:** [Deterministic] — This is a simple substring search on the entity name.

**Verification Query:** Does the Head entity's name contain the word "group" and does the Tail entity's name also contain the word "group"?

**Where to Look:** The literal string of the Head and Tail entity names.

**Accept if:** The substring "group" is present in the name of the Head entity AND in the name of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group` for head `family group`): The name "patient or disabled group" contains the word "group", matching the head "family group". — Hard Negative contrast: The name `research activity` does not contain the word "group".

**Rationale:** In the context of social entities, the `interacts_with` relation connects entities of the same type. The naming convention of including "group" provides a highly precise, deterministic signal for identifying these peer entities and filtering out candidates from other domains like "activity" or "event".

---

## 3. Structural Patterns

### Pattern 3.1: Existing Inverse Interaction

**Signal:** [Negative] — The existence of the inverse edge suggests an asymmetric relationship where the forward interaction being queried is specifically not present in the graph.

**Confidence:** [High] — The sample data consistently shows that if `(Tail, interacts_with, Head)` exists, then `(Head, interacts_with, Tail)` is a hard negative, making this a very reliable filter.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an `interacts_with` edge exist from the Tail to the Head?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The edge `(Tail, interacts_with, Head)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`vertebrate` for head `bird`): The `vertebrate` entity dictionary shows the edge `- interacts_with -> \`bird\``. — Correct answer contrast: The entity dictionary for `fish` does not show an edge `- interacts_with -> \`bird\``.

**Rationale:** The graph seems to model `interacts_with` as a directed relation, even if it's conceptually symmetric in some cases. The presence of an explicit inverse edge `(Tail, interacts_with, Head)` without the corresponding forward edge `(Head, interacts_with, Tail)` is treated as a strong signal that the forward edge is invalid. This pattern captures this dataset-specific modeling choice.

### Pattern 3.2: Disallow Hypernym Interaction

**Signal:** [Negative] — This pattern prevents inferring an interaction between an entity and its own direct category, which is usually a modeling error.

**Confidence:** [High] — The `interacts_with` relation connects peers. A relationship with a hypernym is already captured by `isa`, making `interacts_with` redundant and incorrect. This is a strong structural constraint.

**Verification Type:** [Deterministic] — This is a direct check for an `isa` edge between the Head and Tail.

**Verification Query:** Is the Tail a direct hypernym of the Head?

**Where to Check:** The Head entity's neighbor list for an `isa` edge pointing to the Tail.

**Accept if:** The edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group` for head `family group`): The `family group` entity dictionary shows the edge `- isa -> \`group\``. — Correct answer contrast: The `family group` entity does not have an `isa` edge to the correct answer `patient or disabled group`.

**Rationale:** The `isa` relation establishes a hierarchical "is a type of" link. The `interacts_with` relation is meant for non-hierarchical, peer-to-peer relationships. Therefore, if an entity `isa` candidate, they do not also `interact_with` it; the `isa` link is the more specific and correct relationship.

### Pattern 3.3: Shared Hypernym

**Signal:** [Positive] — This pattern establishes that the Head and Tail belong to the same broad semantic category, which is a precondition for interaction.

**Confidence:** [Medium] — While essential for establishing compatibility, many hard negatives also share a hypernym, so this pattern provides moderate, not high, discrimination.

**Verification Type:** [Semantic] — Identifying the most relevant shared hypernym (e.g., `organism` vs. `entity`) requires semantic interpretation.

**Verification Query:** Do the Head and Tail share a common, non-trivial hypernym via an `isa` path?

**Where to Check:** The `isa` relations listed in the dictionary entries for both the Head and the Tail.

**Accept if:** There exists an entity `P` (e.g., `organism`, `chemical`, `group`) such that both Head and Tail have an `isa` relationship to `P`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`fish` for head `bird`): The `bird` entry shows `- isa -> \`animal\`` and the `fish` entry also shows `- isa -> \`animal\``. — Hard Negative contrast: For the query `(family group, interacts_with, ?)`, the hard negative `research activity` has an `isa -> activity` link, which does not match the `isa -> group` link for `family group`.

**Rationale:** Interactions typically occur between entities of the same fundamental type (organisms with organisms, chemicals with chemicals). A shared hypernym is a strong structural indicator of this type compatibility, effectively partitioning the graph into interaction-compatible domains.

### Pattern 3.4: Similar Relational Signature

**Signal:** [Positive] — This pattern suggests that entities that can interact often play similar roles in the graph, as defined by their connection patterns.

**Confidence:** [Medium] — This is a good heuristic for semantic similarity, but the signal can be noisy. It is more reliable for distinguishing between broad categories than within them.

**Verification Type:** [Semantic] — Comparing the "similarity" of two sets of relations is an act of interpretation.

**Verification Query:** Do the Head and Tail have a similar distribution of relation types in their 1-hop neighborhoods?

**Where to Check:** The `Top relations` listed in the `Graph Property` section of the Head and Tail entity dictionary entries.

**Accept if:** The set of top relation types and their counts are similar for both the Head and the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`fish` for head `bird`): `bird`'s top relations are `affects_inv, interacts_with_inv, process_of_inv, part_of_inv`. `fish`'s top relations are `affects_inv, process_of_inv, part_of_inv, interacts_with_inv`. The signatures are almost identical. — Hard Negative contrast: `family group`'s top relations are `performs, occurs_in_inv, uses, produces`, while hard negative `research activity`'s are `measures, associated_with, performs_inv, location_of_inv`. These signatures are distinctly different.

**Rationale:** Entities that can interact often have similar causal or structural roles within their domain. This is reflected in the graph structure by them having edges of similar types. This pattern identifies candidates that are "structurally alike" to the head, making an interaction more plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Scale and Category Consistency

**Signal:** [Positive] — This pattern enforces a common-sense constraint that interactions happen between entities of a comparable nature or scale.

**Confidence:** [Medium] — This is a strong ontological principle that helps distinguish `interacts_with` from other relations like `contains` or `affects`, but requires domain knowledge to apply correctly.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail entities exist at a similar level of organization or scale (e.g., molecular, organismal, social)?

**Where to Apply:** Entity names and descriptions, interpreted through an ontological framework (e.g., molecule, cell, organism, population, social group).

**Accept if:** The Head and Tail belong to the same general ontological category or level of scale.

**Concrete Example:**
- For `[Positive]`: Principle: "The `interacts_with` relation connects entities at a similar level of abstraction or physical scale." — Correct answer type: `(lipid, interacts_with, enzyme)`. A lipid is a biomolecule and an enzyme is a protein (biomolecule). They are both at the molecular scale and can plausibly interact. — Hard Negative contrast: A hypothetical pair `(lipid, interacts_with, bird)` would be a mismatch of scale. A lipid is a molecule, while a bird is a macroscopic organism. The relationship between them is more likely `part_of` or `metabolic_process_of`, not a peer-level interaction.

**Rationale:** This domain principle provides a crucial sanity check. It prevents the model from inferring plausible but incorrect relationships by ensuring that the candidates are not just semantically related but are also peers at the same level of abstraction. This helps distinguish `interacts_with` from hierarchical or cross-scale relations.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter candidates with an existing inverse relation. |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply to filter candidates that are direct hypernyms of the head.   |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When head entity is a social group, to find other social groups.           |
| 4    | 3.3        | [Positive] | [Medium]   | [Semantic]        | As a primary filter to ensure Head and Tail are in a compatible domain.    |
| 5    | 3.4        | [Positive] | [Medium]   | [Semantic]        | To refine candidate list by matching structural roles within the graph.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback/confirmation to ensure ontological consistency of scale.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** This is a high-precision, deterministic negative filter based on an explicit structural cue in the data. It is the most reliable way to eliminate a specific class of hard negatives.
- **Rank 2 (Pattern 3.2):** This is another high-precision, deterministic negative filter that enforces a fundamental ontological rule (`interacts_with` is not `isa`). It is extremely reliable for pruning invalid candidates.
- **Rank 3 (Pattern 2.1):** While limited to one domain, this textual pattern is deterministic and highly precise where it applies. It is ranked high because of its reliability, despite its narrow coverage.
- **Rank 4 (Pattern 3.3):** This is the most fundamental positive pattern, establishing basic type compatibility. It has high coverage and is a necessary (but not sufficient) condition for most valid interactions.
- **Rank 5 (Pattern 3.4):** This pattern refines the type-matching of 3.3 by comparing structural roles. It is more nuanced and thus ranked lower, serving to score candidates that have already passed the basic hypernym check.
- **Rank 6 (Pattern 4.1):** This general knowledge pattern is ranked last as it is the most abstract. It acts as a final semantic sanity check, ensuring the proposed interaction is plausible from an ontological perspective, which is especially useful when structural signals are ambiguous.