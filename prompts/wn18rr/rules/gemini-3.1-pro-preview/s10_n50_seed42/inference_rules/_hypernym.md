# Relation Analysis: `_hypernym`

## 1. Basic Properties

**Core Meaning:** The Head is a specific instance, subtype, or subordinate concept of the broader category or action represented by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Core Concept Lexical Match

**Signal:** [Positive] — Hyponyms (Heads) frequently use the exact name of their hypernym (Tail) as the core noun or verb in their dictionary definition.

**Confidence:** [High] — This pattern appears in the majority of the samples and strongly links the specific concept to its general category.

**Verification Type:** [Deterministic] — Can be verified by a simple substring match between the Tail's base name and the Head's definition.

**Verification Query:** Does the Head's definition explicitly contain the primary noun or verb that forms the base of the Candidate Tail's entity name (ignoring POS tags and numbers)?

**Where to Look:** Head's definition and Candidate Tail's entity name.

**Accept if:** The base word of the Candidate Tail's name appears verbatim in the Head's definition.

**Concrete Example:**
- Correct answer (`__kick_VB_3`): "kick" — Hard Negative contrast: "push" (from `__push_VB_1`) does not appear in the Head's definition "kick; give a boot to".

**Rationale:** In lexicography and ontology construction, a subordinate concept is typically defined by first stating its superordinate category (the hypernym) and then adding distinguishing features.

### Pattern 2.2: Identity Exclusion

**Signal:** [Negative] — A concept cannot be its own hypernym; the relation is strictly irreflexive.

**Confidence:** [High] — Absolute logical constraint of the `_hypernym` relation.

**Verification Type:** [Deterministic] — Exact string matching of entity names.

**Verification Query:** Is the Candidate Tail's entity name exactly identical to the Head's entity name?

**Where to Look:** Head and Candidate Tail entity names.

**Accept if:** The Candidate Tail's entity name is exactly the same as the Head's entity name.

**Concrete Example:**
- Hard Negative (`__boot_VB_1`): "__boot_VB_1" — Correct answer contrast: "__kick_VB_3" is not identical to the Head entity name.

**Rationale:** Knowledge graph completion models sometimes erroneously predict the Head itself due to high embedding similarity, but self-reference is invalid for hierarchical relations.

### Pattern 2.3: Taxonomic Rank Mismatch

**Signal:** [Negative] — In biological taxonomies, the rank specified in the Head's definition must not conflict with the rank embedded in the Tail's name.

**Confidence:** [High] — Taxonomic ranks (family, order, genus, class) are mutually exclusive hierarchical levels.

**Verification Type:** [Deterministic] — Keyword matching for taxonomic ranks.

**Verification Query:** If the Head's definition explicitly states a taxonomic rank (e.g., "family", "order", "genus"), does the Candidate Tail's entity name contain a different taxonomic rank keyword?

**Where to Look:** Head's definition and Candidate Tail's entity name.

**Accept if:** The Head's definition specifies one taxonomic rank (e.g., "order") but the Candidate Tail's name contains a conflicting rank (e.g., "class").

**Concrete Example:**
- Hard Negative (`__class_NN_7`): "class" — Correct answer contrast: `__animal_order_NN_1` correctly aligns with the "order" rank specified in the Head's definition ("order of fishes").

**Rationale:** A concept defined as an "order" cannot have a hypernym that is explicitly labeled as a "class" in its entity name, as this violates the strict hierarchical structure of the taxonomy.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Derivationally Related Form

**Signal:** [Positive] — Closely related hierarchical concepts often share morphological derivatives in the graph.

**Confidence:** [High] — When present, this structural overlap is a highly precise indicator of a valid semantic relationship.

**Verification Type:** [Deterministic] — Exact match of graph edges.

**Verification Query:** Do the Head and the Candidate Tail share at least one `_derivationally_related_form` neighbor?

**Where to Check:** `_derivationally_related_form` edges of both Head and Candidate Tail.

**Accept if:** There is an exact match between a `_derivationally_related_form` neighbor of the Head and a `_derivationally_related_form` neighbor of the Candidate Tail.

**Concrete Example:**
- Correct answer (`__kick_VB_3`): `- _derivationally_related_form -> \`__kicking_NN_2\`` — Hard Negative contrast: `__push_VB_1` lacks this edge (has `- _derivationally_related_form -> \`__pushing_NN_1\`` instead).

**Rationale:** Verbs and their hypernyms often share the same nominalized forms (e.g., both "boot" and "kick" relate to the noun "kicking").

### Pattern 3.2: Meronym/Holonym Exclusion

**Signal:** [Negative] — An entity that is structurally defined as a part or member of the Head cannot simultaneously be its hypernym.

**Confidence:** [High] — Meronymy (part-whole) and hypernymy (is-a) are distinct, mutually exclusive ontological relations.

**Verification Type:** [Deterministic] — Checking for specific edge types in the neighbor list.

**Verification Query:** Does the Head have a `_member_meronym_inv` or `_part_meronym_inv` edge pointing directly to the Candidate Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Candidate Tail appears in the Head's neighbor list under a meronym/holonym relation.

**Concrete Example:**
- Hard Negative (`__thymelaeales_NN_1`): `- _member_meronym_inv -> \`__thymelaeales_NN_1\`` — Correct answer contrast: The correct answer `__magnoliopsid_family_NN_1` does not appear as a meronym/holonym neighbor of the Head.

**Rationale:** If the graph already explicitly models the Candidate Tail as a meronym (part/member) of the Head, it is structurally disqualified from being its hypernym (parent category).

### Pattern 3.3: Lateral Relation Exclusion

**Signal:** [Negative] — Entities linked by lateral "see also" references are typically siblings or related concepts, not parent-child hierarchical concepts.

**Confidence:** [High] — `_also_see` is used for cross-referencing related but non-hierarchical terms.

**Verification Type:** [Deterministic] — Checking for specific edge types in the neighbor list.

**Verification Query:** Does the Head have an `_also_see` or `_also_see_inv` edge pointing directly to the Candidate Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Candidate Tail appears in the Head's neighbor list under an `_also_see` or `_also_see_inv` relation.

**Concrete Example:**
- Hard Negative (`__take_VB_11`): `- _also_see_inv -> \`__take_VB_11\`` — Correct answer contrast: The correct answer `__take_VB_8` does not appear as an `_also_see` neighbor of the Head.

**Rationale:** The presence of a lateral reference edge explicitly marks the Candidate Tail as a related concept rather than a direct hypernym.

### Pattern 3.4: Shared Lateral Reference

**Signal:** [Positive] — A Head and its true hypernym often point to the same lateral related concepts.

**Confidence:** [Medium] — Less common than shared derivation forms, but provides strong corroborating evidence when present.

**Verification Type:** [Deterministic] — Exact match of graph edges.

**Verification Query:** Do the Head and the Candidate Tail share at least one `_also_see` neighbor?

**Where to Check:** `_also_see` edges of both Head and Candidate Tail.

**Accept if:** There is an exact match between an `_also_see` neighbor of the Head and an `_also_see` neighbor of the Candidate Tail.

**Concrete Example:**
- Correct answer (`__kick_VB_3`): `- _also_see -> \`__throw_out_VB_3\`` — Hard Negative contrast: `__push_VB_1` lacks this shared `_also_see` edge.

**Rationale:** A specific action (booting) and its general category (kicking) often share cross-references to related actions (throwing out) in the ontology.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Subsumption

**Signal:** [Positive] — The core semantic definition of hypernymy requires the Tail to be the immediate, encompassing category of the Head.

**Confidence:** [High] — This is the fundamental domain principle of the `_hypernym` relation.

**Verification Type:** [Semantic] — Requires interpreting the scope and specificity of the definitions.

**Verification Query:** Does the Candidate Tail represent the immediate, most specific broader category or action that logically encompasses the Head, without skipping intermediate taxonomic or conceptual levels?

**Where to Apply:** Head and Candidate Tail definitions.

**Accept if:** The Candidate Tail defines a general class of which the Head is a direct, specific instance, and there is no obvious intermediate category that would be more appropriate.

**Concrete Example:**
- Principle: "A hypernym represents the immediate encompassing category or action." — Correct answer type: "`__tree_NN_1` is the immediate botanical category for `__pride-of-india_NN_1` (a specific tree)." — Hard Negative contrast: "`__woody_plant_NN_1` is too broad (skips the 'tree' level), and `__flowering_tree_NN_1` is a sibling/overlapping category rather than the direct hypernym."

**Rationale:** Knowledge graphs aim to capture the most direct parent in a hierarchy. Distant ancestors (2-hop hypernyms) are technically true but structurally incorrect for a direct `_hypernym` edge.

### Pattern 4.2: Sibling/Overlapping Category Exclusion

**Signal:** [Negative] — Concepts that share a parent or merely overlap in meaning cannot be hypernyms of one another.

**Confidence:** [Medium] — Requires careful semantic distinction between "is-a-type-of" and "is-related-to".

**Verification Type:** [Semantic] — Requires domain knowledge to determine category boundaries.

**Verification Query:** Is the Candidate Tail a sibling category, a specific subtype, or an overlapping concept rather than a strictly broader encompassing category?

**Where to Apply:** Head and Candidate Tail definitions.

**Accept if:** The Candidate Tail represents a concept at the same level of specificity as the Head, or is a specific type that does not encompass all instances of the Head.

**Concrete Example:**
- Principle: "Hypernyms must be strictly broader than their hyponyms, not siblings or overlapping subsets." — Hard Negative type: "`__rosid_dicot_family_NN_1` is a specific clade that does not encompass the entire `__tupelo_family_NN_1`, acting as a sibling or overlapping group." — Correct answer contrast: "`__magnoliopsid_family_NN_1` is the true broader class (dicotyledons) that fully encompasses the Head."

**Rationale:** Embedding models frequently propose sibling nodes as candidates because they appear in similar contexts, but they violate the strict vertical hierarchy required by hypernymy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.2 | [Negative] | [High] | [Deterministic] | Always, as an absolute first-pass filter. |
| 2 | 3.2 | [Negative] | [High] | [Deterministic] | Always, to exclude structurally conflicting relations. |
| 3 | 3.3 | [Negative] | [High] | [Deterministic] | Always, to exclude structurally conflicting relations. |
| 4 | 2.3 | [Negative] | [High] | [Deterministic] | When the Head definition specifies a taxonomic rank. |
| 5 | 3.1 | [Positive] | [High] | [Deterministic] | When `_derivationally_related_form` edges are present. |
| 6 | 3.4 | [Positive] | [Medium] | [Deterministic] | When `_also_see` edges are present. |
| 7 | 2.1 | [Positive] | [High] | [Deterministic] | Always, as the primary textual indicator of hypernymy. |
| 8 | 4.1 | [Positive] | [High] | [Semantic] | When textual/structural signals are absent or to confirm a candidate. |
| 9 | 4.2 | [Negative] | [Medium] | [Semantic] | To break ties between closely related semantic distractors. |

**Priority rationale:**
- **Pattern 2.2** ranks first because self-reference is a logical impossibility for hypernymy and must be immediately disqualified.
- **Patterns 3.2 and 3.3** rank next because explicit graph edges denoting mutually exclusive relations (meronymy, lateral reference) definitively rule out a direct hypernym relationship.
- **Pattern 2.3** is a strict domain constraint for biological entities that reliably eliminates hard negatives.
- **Patterns 3.1 and 3.4** provide highly precise, observable structural evidence of a relationship when they fire.
- **Pattern 2.1** is the most broadly applicable positive signal, capturing the lexicographic standard for defining hyponyms.
- **Patterns 4.1 and 4.2** serve as the semantic foundation and fallback, requiring interpretation but ensuring the logical integrity of the hierarchy when observable signals are ambiguous.