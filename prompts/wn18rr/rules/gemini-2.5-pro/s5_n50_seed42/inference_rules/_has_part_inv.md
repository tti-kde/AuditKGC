# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a part of the Tail; the Tail is a whole entity that contains the Head as a component, sub-region, or member.

---

## 2. Textual Patterns

### Pattern 2.1: Head's Definition Mentions Tail

**Signal:** [Positive] — The Head's definition explicitly places it within the context of the Tail, which is a very strong indicator of a part-whole relationship.

**Confidence:** [High] — This is a direct statement of the relationship, often using prepositions like "in", "of", or "on".

**Verification Type:** [Semantic] — It requires matching the name or concept of the Tail entity to a phrase in the Head's definition, which may not be a literal string match (e.g., acronyms).

**Verification Query:** Does the Head's definition contain a noun phrase that refers to the Tail entity?

**Where to Look:** The full text of the Head's description.

**Accept if:** A phrase in the Head's description semantically matches the Tail's name or a known alias.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__yemen_NN_1`): The definition for Head `__mukalla_NN_1` is "a port in southern **Yemen** on the Gulf of Aden to the east of Aden". — Hard Negative contrast: The name of the hard negative `__saudi_arabia_NN_1` does not appear in the Head's definition.

**Rationale:** This pattern captures explicitly stated geographical, organizational, or conceptual containment. For `(Head, _has_part_inv, Tail)`, the Head is the part, so its definition will often locate it relative to the whole (the Tail).

### Pattern 2.2: Tail's Definition Mentions Head

**Signal:** [Positive] — The Tail's definition explicitly lists the Head as one of its components, which is a very strong indicator of a part-whole relationship.

**Confidence:** [High] — This is a direct statement of composition from the perspective of the "whole" entity.

**Verification Type:** [Semantic] — It requires matching the name or concept of the Head entity to a phrase in the Tail's definition.

**Verification Query:** Does the Tail's definition contain a noun phrase that refers to the Head entity?

**Where to Look:** The full text of the Tail's description.

**Accept if:** A phrase in the Tail's description semantically matches the Head's name or a known alias.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__m-theory_NN_1`): The definition for Tail `__m-theory_NN_1` is "(particle physics) a theory that involves an eleven-dimensional universe ... and to which all the **string theories** belong". The Head is `__string_theory_NN_1`. — Hard Negative contrast: The definition of the hard negative `__particle_physics_NN_1` does not mention "string theory" as a component.

**Rationale:** This pattern captures cases where the "whole" (Tail) is defined by its constituent "parts" (including the Head). This is common for theories, systems, or collections.

### Pattern 2.3: Reflexive Negative

**Signal:** [Negative] — This pattern fires if the candidate is the same entity as the head, which is logically invalid for a part-whole relationship.

**Confidence:** [High] — An entity cannot be a part of itself. This is a universally applicable exclusion rule.

**Verification Type:** [Deterministic] — This is a simple string comparison of entity identifiers.

**Verification Query:** Is the Head entity the same as the Tail entity?

**Where to Look:** The names of the Head and Tail entities.

**Accept if:** The Head's entity name is identical to the Tail's entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__gestapo_NN_1`): For the query `(__gestapo_NN_1, _has_part_inv, ?)`, the candidate `__gestapo_NN_1` is identical to the head. — Correct answer contrast: The correct answer `__ss_NN_2` has a different name from the head.

**Rationale:** The `_has_part` relation is irreflexive. Therefore, `(X, _has_part_inv, X)` can never be true. This pattern provides a simple, high-precision filter to remove invalid candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Hypernym of Head

**Signal:** [Negative] — This pattern identifies when the Tail is a superclass of the Head (is-a relationship), which is ontologically distinct from and usually mutually exclusive with a part-whole relationship.

**Confidence:** [High] — If the Tail is a hypernym of the Head, it represents a classification, not a physical or conceptual container. A specific theory is an *instance* of a "theoretical account", not a *part* of it.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the graph.

**Verification Query:** Does a `_hypernym` edge exist from the Head to the Tail?

**Where to Check:** The Head's outgoing edges.

**Accept if:** The graph contains the edge `(Head, _hypernym, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__theoretical_account_NN_1`): For the query `(__string_theory_NN_1, _has_part_inv, ?)`, the Head's dictionary shows `- _hypernym -> \`\_\_theoretical_account_NN_1\``. — Correct answer contrast: No `_hypernym` edge exists from the head `__string_theory_NN_1` to the correct answer `__m-theory_NN_1`.

**Rationale:** This pattern prevents confusion between the "is-a" (`_hypernym`) and "part-of" (`_has_part`) hierarchies. They represent different axes of knowledge organization.

### Pattern 3.2: Shared Hypernym

**Signal:** [Positive] — If the Head and Tail share a common hypernym, it implies they are the same "kind" of entity (e.g., both are government agencies, both are theories), which is common in part-whole relationships where a component is of the same type as the whole.

**Confidence:** [Medium] — This signal correctly identifies type compatibility but is not sufficient on its own, as it also fires for "sibling" entities (e.g., two different agencies within the same department). It is a useful but not definitive piece of evidence.

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path in the graph.

**Verification Query:** Do the Head and the Tail share a common neighbor via an outgoing `_hypernym` edge?

**Where to Check:** The outgoing `_hypernym` edges from both the Head and the Tail.

**Accept if:** There exists an entity Z such that the graph contains both `(Head, _hypernym, Z)` and `(Tail, _hypernym, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__usn_NN_1`): For query `(__nawcwpns_NN_1, _has_part_inv, ?)`, the head `__nawcwpns_NN_1` has `- _hypernym -> \`\_\_office_NN_2\`` and the tail `__usn_NN_1` also has `- _hypernym -> \`\_\_office_NN_2\``. — Hard Negative contrast: The hard negative `__navy_NN_1` has a different hypernym: `- _hypernym -> \`\_\_service_NN_6\``.

**Rationale:** This structural pattern suggests that the Head and Tail exist within the same local ontology, making a part-whole relationship more plausible than if they were entirely different types of things.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Scale and Type Consistency

**Signal:** [Positive] — This pattern leverages domain knowledge to check if the Tail is of a type and scale that can logically contain the Head.

**Confidence:** [Medium] — This relies on general world knowledge about how entities are composed, which is powerful but can be ambiguous. It is most useful when textual and structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the entity types, is the Tail a larger system, organization, or region that could plausibly contain the Head as a component?

**Where to Apply:** The names and definitions of the Head and Tail, interpreted through the lens of common-sense or domain-specific partonomies (e.g., geographical, organizational, conceptual).

**Accept if:** The Tail represents a larger-scale entity of a type that is known to be composed of parts like the Head (e.g., a country contains cities, a department contains agencies, a unified theory contains component theories).

**Concrete Example:**
- For `[Positive]`: Principle: "An organization can be a part of a larger, containing organization." — Correct answer type: For a Head like `__gestapo_NN_1` (a secret police force), a correct Tail like `__ss_NN_2` (a larger paramilitary organization) is a valid container. — Hard Negative contrast: A hard negative like `__nazism_NN_1` is an ideology, not an organization, and thus cannot contain a police force as a structural part.

**Rationale:** This pattern enforces the fundamental logic of meronymy (part-whole relationships). It helps filter out candidates that are categorically incorrect (e.g., an abstract concept cannot contain a physical object as a part) when such type constraints are not explicitly captured in the graph's `_hypernym` structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to reject invalid reflexive candidates.                 |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply early to reject candidates that are hypernyms, not wholes.           |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Primary positive signal when the Head's definition contains the Tail.      |
| 4    | 2.2        | [Positive] | [High]     | [Semantic]        | Primary positive signal when the Tail's definition contains the Head.      |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a positive signal when Head and Tail are of the same "type".        |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Fallback when other signals are absent; checks for logical type/scale fit. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (2.3, 3.1):** These are high-confidence, deterministic negative filters that eliminate logically impossible candidates (reflexive or is-a relationships). Applying them first is most efficient.
- **Rank 3 & 4 (2.1, 2.2):** These textual patterns provide direct, explicit evidence of the part-whole relationship from entity definitions. They are the most reliable positive signals.
- **Rank 5 (3.2):** The shared hypernym pattern is a useful structural heuristic for type compatibility but is less precise than direct textual evidence, as it can match siblings as well as parents. It's a good secondary signal.
- **Rank 6 (4.1):** The general knowledge pattern is the most abstract and serves as a final check on plausibility. It is ranked last because it relies on reasoning outside the KG and is less precise than observable textual or structural evidence.