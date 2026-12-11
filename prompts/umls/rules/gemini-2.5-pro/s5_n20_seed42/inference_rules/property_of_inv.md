# Relation Analysis: `property_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity represents a class of properties or attributes that the Head entity can possess. This is the inverse of `property_of`, so if `(Head, property_of_inv, Tail)` is true, it means `(Tail, property_of, Head)` also holds.

---

## 2. Textual Patterns

### Pattern 2.1: Head Name as Tail Prefix

**Signal:** [Positive] — This indicates a strong, explicit naming convention linking an attribute type directly to the entity type it describes.

**Confidence:** [High] — When this pattern occurs, it is a very precise and intentional signal.

**Verification Type:** [Deterministic] — This is a simple string prefix match.

**Verification Query:** Does the Tail's name consist of the Head's name followed by a space and the word "attribute"?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Tail's name is exactly `"{Head's name} attribute"`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`group attribute`): For the query `(group, property_of_inv, ?)`, the Tail name "group attribute" is formed by taking the Head name "group" and appending " attribute". — Hard Negative contrast: For the same query, the hard negative `intellectual product` does not follow this naming pattern.

**Rationale:** This naming convention is a deliberate schema design choice to create a one-to-one mapping between a class of entities and its specific attribute type. It is one of the strongest possible textual signals.

### Pattern 2.2: Tail Name Suffix "attribute"

**Signal:** [Positive] — This indicates that the Tail entity is explicitly an attribute type, which is a prerequisite for this relation.

**Confidence:** [High] — All correct answers are attribute types, and this pattern effectively filters out candidates that are objects, events, or other concepts.

**Verification Type:** [Deterministic] — This is a simple string suffix match.

**Verification Query:** Does the Tail's name end with the word "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with the substring " attribute".

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism attribute`): The name "organism attribute" ends with " attribute". This is true for all correct answers across the samples (`group attribute`, `clinical attribute`). — Hard Negative contrast: For the query `(invertebrate, property_of_inv, ?)`, hard negatives like `language` and `carbohydrate sequence` do not have names ending in " attribute".

**Rationale:** The `property_of_inv` relation requires the Tail to be a property type. Entity names ending in "attribute" make this explicit. This pattern serves as a powerful filter for identifying valid candidate types.

---

## 3. Structural Patterns

### Pattern 3.1: Direct `property_of` Edge

**Signal:** [Positive] — This directly confirms the inverse relationship.

**Confidence:** [High] — The existence of the `(Tail, property_of, Head)` edge is the definition of the `(Head, property_of_inv, Tail)` relation.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does the Tail have an outgoing `property_of` edge that points to the Head?

**Where to Check:** The Tail's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains the entry `property_of -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical attribute`): For the query `(mammal, property_of_inv, ?)`, the dictionary entry for `clinical attribute` contains the edge `- property_of -> \`mammal\``. — Hard Negative contrast: For the same query, the hard negative `organism attribute` does not have a `property_of -> \`mammal\`` edge in its dictionary entry.

**Rationale:** This pattern is the most direct and reliable evidence possible, as it verifies the ground-truth definition of the inverse relation. If this edge is present, the candidate is almost certainly correct.

### Pattern 3.2: Shared `property_of` Target Superclass

**Signal:** [Positive] — This suggests the Tail's scope of application includes the Head's ontological category.

**Confidence:** [Medium] — This is a strong indicator for inference but relies on the assumption that if a property applies to members of a class, it applies to other members of that class.

**Verification Type:** [Semantic] — It requires identifying an ontological relationship (e.g., sibling or parent class) between the Head and the targets of the Tail's `property_of` edges.

**Verification Query:** Does the Tail have outgoing `property_of` edges to entities that are ontologically related to the Head (e.g., are in the same biological kingdom, or are both types of social groups)?

**Where to Check:** The Tail's `property_of` outgoing edges and the general type of the Head entity.

**Accept if:** The Tail has `property_of -> X` edges, where `X` is an entity of the same general type as the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism attribute`): For a query with Head `invertebrate` (where the direct edge might be missing), the Tail `organism attribute` has edges like `- property_of -> \`vertebrate\`` and `- property_of -> \`bacterium\``. Since `invertebrate`, `vertebrate`, and `bacterium` are all types of organisms, this suggests `organism attribute` is a valid property type for `invertebrate`. — Hard Negative contrast: For the query `(group, ..., ?)`, the hard negative `daily or recreational activity` has no `property_of` edges at all, so this pattern does not fire.

**Rationale:** This pattern allows for inference when a direct edge is missing. If an attribute type (Tail) is known to apply to several entities in a category (e.g., `vertebrate`, `bacterium`), it is very likely to apply to another entity in the same category (e.g., `invertebrate`).

### Pattern 3.3: Competing Relation

**Signal:** [Negative] — The existence of a different, explicit relationship between the Head and Tail makes the `property_of_inv` relation less likely.

**Confidence:** [Medium] — While entities can have multiple relationships, a primary functional link (like `performs` or `produces`) often precludes a simple property relationship.

**Verification Type:** [Deterministic] — This is a check for any direct edge between the Head and Tail.

**Verification Query:** Does any edge exist between the Head and the Tail (in either direction), other than `property_of_inv` or its inverse `property_of`?

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** An edge `(Head, R, Tail)` or `(Tail, R, Head)` exists, where `R` is not `property_of_inv` or `property_of`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`intellectual product`): For the query `(group, property_of_inv, ?)`, the hard negative `intellectual product` is connected to `group` via other relations. Its dictionary entry shows `- produces_inv -> \`group\`` and `- uses_inv -> \`group\``. — Correct answer contrast: For the same query, the correct answer `group attribute` has no other direct relations listed with `group` in the provided data.

**Rationale:** Entities are often linked by a primary relationship. If a different, explicit relationship (e.g., `produces`, `uses`, `performs`) already connects the Head and Tail, it suggests they are related as actors, products, or activities, not as an object and its property type.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Mismatch

**Signal:** [Negative] — This enforces the fundamental semantic constraint that a property cannot be a concrete object, event, or system.

**Confidence:** [High] — This is a strong ontological rule. An entity cannot simultaneously be an abstract property and a concrete thing or action.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity a concrete object, organism, group, event, or system, rather than an abstract attribute or quality?

**Where to Apply:** The Tail's name and definition, to determine its fundamental ontological type.

**Accept if:** The Tail represents a concrete entity, an action, an event, or a system.

**Concrete Example:**
- For `[Negative]`: Principle: "A property of something must be an abstract quality or characteristic, not another concrete thing, an event, or a system." — Hard Negative type: For the query `(group, ..., ?)`, the hard negative `daily or recreational activity` is a type of event. An activity is something a group *does* (`performs`), not a property it *has*. — Correct answer contrast: The correct answer `group attribute` is explicitly an abstract class of attributes, not a concrete entity or event.

**Rationale:** This pattern filters out candidates that are semantically incompatible with being a "property". It is especially useful for rejecting candidates that might have misleading textual or structural similarities but are fundamentally the wrong type of thing.

### Pattern 4.2: Scope of Applicability Matching

**Signal:** [Positive] — This refines candidate selection by ensuring the attribute's domain matches the entity's domain.

**Confidence:** [Medium] — This requires nuanced domain understanding and can be ambiguous, but is crucial for resolving conflicts between similar candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the semantic scope of the Tail attribute type (e.g., 'clinical', 'organism', 'group') appropriately match the domain of the Head entity?

**Where to Apply:** The prefix of the Tail's name (e.g., "clinical", "organism") and general knowledge about the Head entity's domain (e.g., biology, medicine, sociology).

**Accept if:** The domain implied by the Tail's name is a logical and specific fit for the Head entity's type.

**Concrete Example:**
- For `[Positive]`: Principle: "The type of attribute should match the domain of the object it describes; for example, biological entities have biological attributes, clinical entities have clinical attributes." — Correct answer type: For `(mammal, ..., clinical attribute)`, the Head `mammal` is a biological category that includes humans, the primary subject of clinical practice. Therefore, `clinical attribute` is a highly relevant scope. — Hard Negative contrast: For `(invertebrate, ..., ?)`, `clinical attribute` is a less appropriate scope than `organism attribute`, as `invertebrate` is a very broad, non-medical biological classification.

**Rationale:** This pattern provides a crucial tie-breaker when multiple plausible "attribute" candidates exist. It prioritizes the candidate whose semantic scope is most relevant to the Head entity, reflecting a key aspect of real-world reasoning about properties.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is ground-truth verification.                     |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a specific `"{Head} attribute"` naming convention exists.             |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | As a strong filter to eliminate ontologically invalid candidates (e.g., non-attributes). |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | As a general filter to identify candidates that are explicitly attributes. |
| 5    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | To down-rank candidates that have a different primary relationship with the Head. |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | To infer relationships by checking if the attribute applies to similar entities. |
| 7    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a final tie-breaker between valid attribute types based on scope relevance. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** This is the highest precision pattern as it directly verifies the definition of the inverse relation.
- **Rank 2 (2.1):** This textual pattern is nearly as precise as a direct edge check due to its explicit and unambiguous naming convention.
- **Rank 3 (4.1):** This negative ontological filter is ranked high because it removes fundamentally incorrect candidate types with high confidence, pruning the search space effectively.
- **Rank 4 (2.2):** This is a broader, but still highly reliable, positive filter based on a naming convention that identifies the correct class of candidates.
- **Rank 5 (3.3):** This negative structural pattern is useful for identifying competing relationships, but is ranked lower than ontological filters because multiple relationships can sometimes coexist.
- **Rank 6 (3.2):** This is the primary inference pattern for when direct evidence is missing. It is powerful but less precise than direct checks or strong filters.
- **Rank 7 (4.2):** This pattern is ranked last as it is the most subjective, requiring nuanced domain knowledge. It is best used as a final tie-breaker when more concrete signals are ambiguous.