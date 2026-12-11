# Relation Analysis: `interacts_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity interacts with the Head entity. This is the inverse of the `interacts_with` relation, meaning we are searching for entities that have an outgoing `interacts_with` edge pointing to the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Specific Group Identifier

**Signal:** [Positive] — This signal is positive because entities that interact in this context are consistently specific types of social or demographic groups, and their names reflect this.

**Confidence:** [Medium] — This pattern has high coverage across correct answers but is not perfectly precise, as it may fire on overly general hard negatives (which are handled by other patterns).

**Verification Type:** [Deterministic] — This is a simple check for a specific suffix in the entity name.

**Verification Query:** Does the Tail entity's name end with the word "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name string ends with " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): "family group" — Hard Negative contrast: The name of the hard negative `therapeutic or preventive procedure` does not end with " group".

**Rationale:** The `interacts_with` relation in this dataset primarily connects different types of social, demographic, or professional groups. The naming convention for these entities consistently uses the suffix "group". This pattern serves as a strong, high-coverage heuristic for identifying plausible candidates.

### Pattern 2.2: General Category Exclusion

**Signal:** [Negative] — This signal is negative because the abstract category "group" is a hypernym, not a peer, and is too general to be a valid interactor with a specific group type.

**Confidence:** [High] — This is a very precise rule that correctly disqualifies a common and difficult-to-distinguish hard negative.

**Verification Type:** [Deterministic] — This is a direct string comparison of the entity's name.

**Verification Query:** Is the Tail entity's name exactly "group"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name is the exact string "group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): "group" — Correct answer contrast: The name of the correct answer `family group` is not "group".

**Rationale:** The `interacts_with` relation connects specific, peer-level group types. The general, abstract entity "group" serves as a parent in the type hierarchy and is not a valid interactor itself in this context. This pattern uses a simple name check to enforce this semantic distinction, disqualifying the overly general candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Sibling `isa` Relationship

**Signal:** [Positive] — This signal is positive because entities that interact are typically peers within the same branch of the ontology's type hierarchy.

**Confidence:** [High] — Sharing a direct parent in the `isa` hierarchy is a very strong indicator of the peer-to-peer relationship required for this type of interaction.

**Verification Type:** [Deterministic] — This pattern involves a straightforward check for a common neighbor across a specific edge type.

**Verification Query:** Do the Head and Tail entities share at least one common neighbor via an outgoing `isa` edge?

**Where to Check:** The outgoing `isa` edges from both the Head and the Tail.

**Accept if:** The set of entities connected to the Head via `isa` has a non-empty intersection with the set of entities connected to the Tail via `isa`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): The Head `patient or disabled group` has `isa -> group`, and the correct answer `family group` also has `isa -> group`. They share the parent `group`. — Hard Negative contrast: The hard negative `therapeutic or preventive procedure` has `isa -> activity`, and does not share the `group` parent with the Head.

**Rationale:** In this ontology, `interacts_with` connects different specific types of social groups. These specific groups are modeled as siblings under a common parent (e.g., `group`) in the `isa` hierarchy. Therefore, finding a shared `isa` parent is strong evidence that the Head and Tail are peers eligible for interaction.

### Pattern 3.2: Disqualify Direct Hypernym (`isa`)

**Signal:** [Negative] — This signal is negative because an entity does not interact with its own parent category in this context; the relationship is hierarchical (`isa`), not peer-to-peer (`interacts_with`).

**Confidence:** [High] — This is a strict ontological rule. If the Tail is a direct parent category of the Head, it cannot also be a peer interactor.

**Verification Type:** [Deterministic] — This is a check for a specific directed edge between the Head and the Tail.

**Verification Query:** Does an `isa` edge exist from the Head to the Tail?

**Where to Check:** The outgoing `isa` edges from the Head entity.

**Accept if:** The Tail entity is a neighbor of the Head via an outgoing `isa` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): The Head `patient or disabled group` has the edge `- isa -> \`group\``, which points to the hard negative candidate. — Correct answer contrast: The Head `patient or disabled group` does not have an `isa` edge pointing to any of the correct answers like `family group`.

**Rationale:** The query `(Head, interacts_with_inv, Tail)` tests the validity of the base triple `(Tail, interacts_with, Head)`. If the Tail is a direct hypernym (parent category) of the Head, as indicated by a `(Head, isa, Tail)` edge, they have a hierarchical relationship. This is mutually exclusive with the peer-level `interacts_with` relationship.

### Pattern 3.3: Asymmetric Interaction

**Signal:** [Negative] — This signal is negative because the sample data shows the `interacts_with` relation is not symmetric; the existence of the forward relation implies the inverse relation is false.

**Confidence:** [High] — This pattern captures a fundamental property of the relation as demonstrated by the hard negatives. If the relation were symmetric, the hard negative `group` would be a correct answer.

**Verification Type:** [Deterministic] — This is a check for a specific existing edge between the Head and the Tail.

**Verification Query:** Does an `interacts_with` edge exist from the Head to the Tail?

**Where to Check:** The outgoing `interacts_with` edges from the Head entity.

**Accept if:** The Tail entity is a neighbor of the Head via an outgoing `interacts_with` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): The entity dictionary for `patient or disabled group` shows the existing edge `- interacts_with -> \`group\``. — Correct answer contrast: No such `interacts_with` edge exists from the Head to any of the correct answers (e.g., `family group`). The edge we are trying to predict is the inverse of this.

**Rationale:** The query `(Head, interacts_with_inv, Tail)` is equivalent to testing `(Tail, interacts_with, Head)`. The hard negative `group` demonstrates that the existence of the forward edge `(Head, interacts_with, Tail)` is a disqualifying condition for the inverse. This indicates the relation is asymmetric, and this pattern enforces that logic.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Consistency

**Signal:** [Positive] — This signal is positive because, from a domain perspective, the `interacts_with` relation is semantically coherent only between entities of the same fundamental type (i.e., groups of people).

**Confidence:** [Low] — This pattern provides a useful semantic check but is less precise than specific structural or textual patterns. It serves as a fallback when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Tail entity represent a social, demographic, or professional group of people, similar to the Head entity?

**Where to Apply:** The entity names and definitions, interpreted through the lens of sociology and ontology.

**Accept if:** The Tail entity can be understood as a collection or classification of people.

**Concrete Example:**
- For `[Positive]`: Principle: "The `interacts_with` relation connects entities of a similar ontological type, in this case, social/demographic groups." — Correct answer type: `professional or occupational group` clearly represents a group of people defined by their work. — Hard Negative contrast: `injury or poisoning` represents a medical condition or event, not a group of people.

**Rationale:** This pattern captures the core semantic constraint of the relation that might not be fully captured by graph structure or naming conventions alone. It ensures that candidates are of the correct ontological type (a social group) to participate in this kind of interaction. It is particularly useful for identifying plausible candidates that may have non-standard names or incomplete structural information.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are direct hypernyms.     |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply to enforce asymmetry and disqualify existing forward relations. |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply to disqualify the overly general "group" entity by name.             |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | The strongest positive signal; use to identify peer entities.              |
| 5    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | A good, broad positive signal based on a consistent naming convention.     |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a semantic fallback when structural/textual signals are ambiguous.  |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.2, 3.3, 2.2) should be applied first to prune the candidate list of definitively incorrect entities. Pattern 3.1 is the most reliable positive signal for identifying correct answers. Patterns 2.1 and 4.1 provide broader, complementary evidence.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** Disqualifying a direct hypernym is a fundamental ontological rule and is extremely precise. It prevents nonsensical `(category, interacts_with, instance)` triples.
- **Rank 2 (Pattern 3.3):** Disqualifying based on asymmetry is a logical rule derived directly from the provided hard negative. It is a very strong and precise disqualifier.
- **Rank 3 (Pattern 2.2):** This is a highly precise, name-based rule that targets the most confusable hard negative (`group`). It's a fast and effective proxy for the hypernym rule.
- **Rank 4 (Pattern 3.1):** This is the most reliable positive pattern. Sharing a direct `isa` parent is the strongest structural evidence of the peer relationship required for this interaction.
- **Rank 5 (Pattern 2.1):** This textual pattern is a good heuristic that captures the same idea as 3.1 but is slightly less reliable, as it can fire on the "group" hard negative (which is filtered by higher-ranked patterns).
- **Rank 6 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the least precise and most subjective. It serves as a valuable semantic check when other, more concrete signals are unavailable or conflicting.