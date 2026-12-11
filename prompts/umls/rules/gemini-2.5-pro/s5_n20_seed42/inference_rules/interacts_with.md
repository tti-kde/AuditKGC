# Relation Analysis: `interacts_with`

## 1. Basic Properties

**Core Meaning:** The Head entity has a direct, reciprocal or non-reciprocal, effect or association with the Tail entity, where this interaction can be biological (e.g., between organisms), biochemical (e.g., between molecules), or social (e.g., between groups).

---

## 2. Textual Patterns

### Pattern 2.1: Self-Interaction is Negative

**Signal:** [Negative] — An entity cannot interact with itself in the context of this relation; such a link would be uninformative.

**Confidence:** [High] — This is a logical constraint. The provided samples confirm that self-pairs are treated as hard negatives.

**Verification Type:** [Deterministic] — This is a simple string comparison of entity names.

**Verification Query:** Is the Head entity name identical to the Tail entity name?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The name of the Head entity is the same as the name of the Tail entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`family group`): The query is `(family group, interacts_with, family group)`. The Head and Tail are identical. — Correct answer contrast: For the correct answer `age group`, the name is different from `family group`.

**Rationale:** The `interacts_with` relation describes a relationship between two distinct entities. An entity interacting with itself is either a nonsensical or a trivial statement that is not captured by this relation.

### Pattern 2.2: Social Group Interaction

**Signal:** [Positive] — For social interactions, both the Head and Tail entities are explicitly named as types of "groups".

**Confidence:** [High] — In the provided social interaction sample, this pattern perfectly separates correct answers from non-group-related hard negatives.

**Verification Type:** [Deterministic] — The pattern relies on a simple substring match in the entity names.

**Verification Query:** Does the Head entity's name contain the word "group", and does the Tail entity's name also contain the word "group"?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The substring "group" is present in both the Head's name and the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): The head `family group` contains "group" and the tail `patient or disabled group` contains "group". — Hard Negative contrast: For the query `(family group, interacts_with, ?)`, the hard negative `therapeutic or preventive procedure` does not contain the word "group".

**Rationale:** This pattern identifies a specific subtype of interaction (social) which follows a consistent naming convention. When the head is a "group", other "groups" are strong candidates for interaction, while entities that are not groups are unlikely to be correct.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Inverse Interaction is Negative

**Signal:** [Negative] — The existence of an `interacts_with_inv` edge from Head to Tail suggests the symmetric interaction is already defined in the opposite direction, and the KG avoids storing redundant symmetric pairs.

**Confidence:** [High] — This pattern correctly identifies numerous hard negatives across multiple sample cases, indicating it's a strong rule in this dataset's structure.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the Head's neighbor list.

**Verification Query:** Does the Head entity have an outgoing `interacts_with_inv` edge to the Tail entity?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `interacts_with_inv -> [Tail]`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biologically active substance`): In the query `(vitamin, interacts_with, ?)`, `biologically active substance` is a hard negative. The dictionary for `vitamin` shows: `- interacts_with_inv -> \`\_\_biologically active substance\`` — Correct answer contrast: For the correct answer `receptor`, the `vitamin` dictionary has no `interacts_with_inv -> \`\_\_receptor\`` edge.

**Rationale:** The data suggests that if `(Tail, interacts_with, Head)` exists (represented as `(Head, interacts_with_inv, Tail)`), then `(Head, interacts_with, Tail)` is not considered a valid new fact to add. This implies the relation is treated as symmetric, and only one of the two directional edges is stored.

### Pattern 3.2: Direct Hypernym (`isa`) is Negative

**Signal:** [Negative] — An entity does not typically "interact with" its own broader category; this is a hierarchical relationship, not an interaction.

**Confidence:** [Medium] — This is a strong heuristic for organisms and groups, but may be less reliable for chemical substances where a substance can interact with a broader chemical class it belongs to (e.g., a specific hormone interacting with chemicals in general).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isa` edge.

**Verification Query:** Does the Head entity have an outgoing `isa` edge to the Tail entity?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `isa -> [Tail]`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): In the query `(family group, interacts_with, ?)`, `group` is a hard negative. While the `family group` dictionary is not provided, the analogous entity `patient or disabled group` has the edge: `- isa -> \`\_\_group\`` — Correct answer contrast: For the correct answer `age group`, there is no `isa` link from `family group`; they are sibling concepts.

**Rationale:** The `interacts_with` relation captures a peer-to-peer relationship, whereas `isa` captures a hierarchical parent-child relationship. The samples show that proposing a hypernym as the tail of an interaction is consistently incorrect.

### Pattern 3.3: Shared Neighborhood Signature

**Signal:** [Positive] — Entities that interact are likely to be part of the same conceptual domain and thus will have similar types of relationships with other entities in the graph.

**Confidence:** [Medium] — This is a strong heuristic for distinguishing between broad domains (e.g., social vs. chemical), but less discriminative for entities within the same domain, which often have high overlap even for hard negatives.

**Verification Type:** [Semantic] — It requires comparing two sets of relation types and interpreting the degree of overlap.

**Verification Query:** Do the Head and Tail entities have a similar set of top relation types in their graph neighborhoods?

**Where to Check:** The "Top relations" listed in the "Graph Property" section for both the Head and Tail entities.

**Accept if:** The set of top 5 relation types for the Head and the Tail have at least 3 types in common.

**Concrete Example:**
- For `[Positive]`: Correct answer (`lipid` -> `enzyme`): `lipid`'s top relations are {`interacts_with`, `affects`, `causes`, `produces_inv`, `interacts_with_inv`}. `enzyme`'s top relations are {`produces_inv`, `complicates`, `affects`, `interacts_with_inv`, `disrupts`}. The overlap is {`produces_inv`, `affects`, `interacts_with_inv`}, which is a strong match. — Hard Negative contrast: For `family group` -> `therapeutic or preventive procedure`, `family group`'s relations are {`performs`, `occurs_in_inv`, `uses`, `produces`, `exhibits`} and `therapeutic or preventive procedure`'s are {`affects`, `complicates`, `treats`, `result_of_inv`, `associated_with`}. There is no overlap.

**Rationale:** This pattern operationalizes the idea of semantic similarity. If two entities are governed by the same kinds of processes and relationships (e.g., they both `affect`, `disrupt`, and `complicate` biological functions), they are more likely to interact with each other than with an entity from a completely different structural context.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Comparable Granularity Principle

**Signal:** [Positive] — Interactions are most meaningful between entities at a similar level of specificity or abstraction.

**Confidence:** [Medium] — This is a good general principle for reasoning about relationships, but "granularity" can be subjective. It serves as a useful fallback when explicit structural links like `isa` are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a domain perspective, are the Head and Tail entities peers in a conceptual hierarchy, rather than one being a broad category for the other?

**Where to Apply:** The conceptual meaning of the entity names.

**Accept if:** The Head and Tail represent concepts of similar specificity (e.g., two different classes of animals, two different types of molecules).

**Concrete Example:**
- For `[Positive]`: Principle: "Meaningful interactions occur between entities of comparable conceptual specificity." — Correct answer type: `(bird, interacts_with, fish)`. In biology, both 'bird' and 'fish' are classes of animals, representing a similar level of granularity in the Linnaean taxonomy. — Hard Negative contrast: `(bird, interacts_with, animal)`. 'Animal' is a kingdom, a much higher and more abstract level of classification than the class 'bird'. This interaction is too general to be informative.

**Rationale:** This pattern generalizes the negative hypernym rule (3.2). It provides a positive signal for "peer" entities and helps avoid relations that are logically true but uninformative due to a mismatch in abstraction levels. It is especially useful when formal `isa` links are not present in the graph.

### Pattern 4.2: Domain Consistency

**Signal:** [Positive] — An interaction can only happen between entities that exist in the same general domain (e.g., biology, chemistry, sociology).

**Confidence:** [High] — This is a fundamental constraint on what constitutes a plausible interaction. While not highly discriminative against the provided hard negatives (which are already in-domain), it's a critical prerequisite for any valid candidate.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail entities belong to the same high-level knowledge domain?

**Where to Apply:** The entity names and definitions, to determine if they are both organisms, both chemical substances, or both social groups.

**Accept if:** The Head and Tail can both be classified into the same broad category: Organism, Chemical/Substance, or Social Group.

**Concrete Example:**
- For `[Positive]`: Principle: "Interactions occur within a consistent knowledge domain." — Correct answer type: `(lipid, interacts_with, enzyme)`. Both are concepts from biochemistry. — Hard Negative contrast: A hypothetical candidate `(lipid, interacts_with, age group)` would be invalid because it mixes a biochemical entity with a sociological one.

**Rationale:** This pattern acts as a powerful filter to ensure semantic coherence. It prevents the model from proposing nonsensical relationships between entities from completely different fields of knowledge, which is a necessary first step before more fine-grained analysis can be applied.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Deterministic     | Always apply first; self-interaction is never a valid answer.              |
| 2    | 3.1        | Negative | High       | Deterministic     | Apply early to prune candidates where the inverse interaction already exists. |
| 3    | 3.2        | Negative | Medium     | Deterministic     | Apply to prune hypernym candidates, especially for non-chemical entities.  |
| 4    | 2.2        | Positive | High       | Deterministic     | When the head is a social group, this is a high-precision positive signal. |
| 5    | 4.2        | Positive | High       | Semantic          | As a fundamental check that Head and Tail belong to the same domain.       |
| 6    | 3.3        | Positive | Medium     | Semantic          | To confirm domain consistency by checking for similar structural roles.    |
| 7    | 4.1        | Positive | Medium     | Semantic          | As a general heuristic when other signals are weak or absent.              |

**Application order:** Apply patterns top-down. The high-precision, deterministic negative patterns (2.1, 3.1, 3.2) should be used first to eliminate invalid candidates. The high-precision positive pattern for social groups (2.2) should be applied next in its specific context. The semantic patterns (4.2, 3.3, 4.1) should then be used to score the remaining candidates, starting with the fundamental domain check (4.2) and moving to more nuanced heuristics about structural similarity and conceptual granularity.

**Priority rationale:**

- **Rank 1-3 (Negative Filters):** Patterns 2.1, 3.1, and 3.2 are ranked highest because they are deterministic, high-confidence negative filters. They can quickly and reliably prune a large number of incorrect candidates (self-loops, redundant symmetric edges, and hypernyms) with very low risk of false positives.
- **Rank 4 (Niche Positive):** Pattern 2.2 is a high-precision deterministic rule for a specific subclass of interactions (social groups). It is ranked highly because when it applies, it is very reliable.
- **Rank 5-7 (Semantic Heuristics):** The remaining patterns are semantic and serve as scoring heuristics rather than absolute filters.
    - Pattern 4.2 (Domain Consistency) is the most fundamental check and serves as a gateway for further consideration.
    - Pattern 3.3 (Shared Neighborhood) is ranked next as it provides concrete, graph-based evidence for domain consistency.
    - Pattern 4.1 (Comparable Granularity) is ranked last as it is the most abstract heuristic, providing a useful fallback when more concrete structural evidence is unavailable or ambiguous.