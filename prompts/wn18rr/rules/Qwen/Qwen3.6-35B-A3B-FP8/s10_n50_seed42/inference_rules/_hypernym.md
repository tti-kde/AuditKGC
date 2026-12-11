# Relation Analysis: `_hypernym`

## 1. Basic Properties

**Core Meaning:** The Head entity is a specific subtype, instantiation, or restricted case of the broader, more general Tail entity. The Tail acts as a superclass that semantically encompasses the defining features of the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Definition Category Subsumption

**Signal:** [Positive] — A definition providing a broad category/class for the Tail strongly supports it as the hypernym of the Head.

**Confidence:** [High] — Consistently observed across biological, physical, and action-based hierarchies in the samples.

**Verification Type:** [Semantic] — Requires interpreting definitional scope and generality rather than exact string matching.

**Verification Query:** Does the Tail entity's definition explicitly name a general class or category that inherently includes the specific type described in the Head entity's definition?

**Where to Look:** Primary noun phrases and descriptive clauses in both entity definitions.

**Accept if:** The Tail definition supplies a generic superordinate term (e.g., "tree", "order", "family", "shape", "action") that the Head definition modifies or restricts with specific attributes (location, morphology, species, or precise mechanism).

**Concrete Example:** Correct answer (`__magnoliopsid_family_NN_1`): "family of flowering plants having two cotyledons..." — This explicitly defines a broad botanical class. Hard Negative contrast (`__thymelaeales_NN_1`): "Myrtaceae; Combretaceae; Elaeagnaceae..." — Defines a coordinate taxonomic order by listing peers, lacking the supertype generality required to cover the Head.

**Rationale:** In taxonomic and lexical hierarchies, direct hypernyms invariably supply the essential genus-differentia that validates the hyponym's existence. Distractors often describe parallel concepts or provide enumerations rather than categorical coverage.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Hypernym Degree Disparity

**Signal:** [Positive] — A substantially higher count of incoming `_hypernym_inv` edges for the Candidate indicates it functions as a central categorical node.

**Confidence:** [High] — Directly observable in the neighbor statistics and consistently distinguishes general categories from specific instances or peers.

**Verification Type:** [Deterministic] — Relies on counting explicit relation occurrences in the graph property logs.

**Verification Query:** Does the Candidate entity exhibit a significantly higher number of outgoing `_hypernym_inv` edges compared to the Head entity?

**Where to Check:** The "Top relations" or neighbor list section in each entity's Graph Property entry.

**Accept if:** Candidate._hypernym_inv_count > Head._hypernym_inv_count by a wide margin (typically an absolute difference > 10 or relative ratio > 3x).

**Concrete Example:** Correct answer (`__mammal_genus_NN_1`): `- _hypernym_inv(249)` in Top relations vs Head (`__trichechus_NN_1`) showing only 1 neighbor total. Hard Negative contrast (`__genus_anoa_NN_1`): Shows `- _member_meronym_inv(1)` and no prominent `_hypernym_inv` list, keeping its inverse degree near 0, failing to demonstrate category aggregation.

**Rationale:** Specific concepts (hyponyms) have few or zero subtypes branching off them, while general concepts (hypernyms) aggregate many subtypes from diverse sources, creating a highly inflated `_hypernym_inv` out-degree for valid candidates.

### Pattern 3.2: Sparse Upward Abstraction Chains

**Signal:** [Positive] — Exactly one outgoing `_hypernym` edge from the Candidate confirms it sits correctly within a linear upward hierarchy rather than a flat web.

**Confidence:** [Medium] — Holds for the majority of canonical taxonomy and verb hierarchies, though some leaf-level abstractions may show zero.

**Verification Type:** [Deterministic] — Counts direct outbound `_hypernym` edges visible in the dictionary.

**Verification Query:** Does the Candidate entity have exactly one (or zero) outgoing `_hypernym` edge pointing toward a higher-abstraction concept?

**Where to Check:** The "Neighbors" list filtered for `_hypernym` directional arrows originating from the Candidate.

**Accept if:** Candidate possesses precisely one `_hypernym` edge (e.g., `- _hypernym -> \`__verbalize_VB_2\``) or lacks one entirely, indicating it is a direct parent in a chain.

**Concrete Example:** Correct answer (`__sing_VB_2`): `- _hypernym -> \`__verbalize_VB_2\`` (1 edge). Hard Negative contrast (`__play_VB_7`): Also has 1 edge (`- _hypernym -> \`__sound_VB_6\``), but when combined with Pattern 3.1's degree disparity check, candidates with massive `_hypernym_inv` inflows are prioritized over peer-level nodes.

**Rationale:** WordNet and structured ontologies model hypernyms as directed acyclic graphs with primarily single-parent chains. Valid candidates preserve this linear upward linkage, whereas poorly generated alternatives often cluster as siblings (0 upward edges) or branch incorrectly.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Hierarchical Abstraction Principle

**Signal:** [Positive] — Candidates representing fundamental ontological categories naturally function as parents to specialized domains.

**Confidence:** [High] — Reflects stable design principles in biological taxonomy, geometry, and verb semantics.

**Verification Type:** [Semantic] — Requires applying domain classification rules to judge if the Candidate acts as a recognized supertype anchor.

**Verification Query:** Is the Candidate entity an established fundamental category in scientific or linguistic classification that typically aggregates multiple specialized instances?

**Where to Apply:** Evaluating whether the Candidate belongs to a canonical ranking system (Linnaean ranks, geometric primitives, core action verbs) versus a descriptive compound term.

**Accept if:** The Candidate corresponds to a named tier in a known hierarchy (e.g., biological orders/families/genera, primary shapes, base motion/action verbs) rather than a niche modification.

**Concrete Example:** Principle: Biological nomenclature enforces strict strata where genera fall under family-tier categories, which fall under orders. Correct answer type: Entities like `__mammal_genus_NN_1` or `__animal_order_NN_1` serve as structural tier anchors. Hard Negative contrast: Peer taxa (e.g., two distinct families within the same order) occupy the same hierarchical plane and do not cross-link via direct hypernym relations, violating the vertical abstraction requirement.

**Rationale:** Taxonomies and lexical networks rely on vertical stratification for information retrieval. Identifying canonical tier-nodes effectively separates true supertypes from lateral peers or irrelevant compounds.

### Pattern 4.2: Ontological Modality Continuity

**Signal:** [Positive] — The Candidate preserves the core modality (static object, abstract concept, or dynamic process) while increasing generality.

**Confidence:** [Medium] — Highly reliable for distinguishing valid hypernyms from mismatched cross-domain embeddings.

**Verification Type:** [Semantic] — Involves matching part-of-speech behavior and event/state ontology across definitions.

**Verification Query:** Does the Candidate entity operate in the same fundamental reality type as the Head, functioning strictly as a generalized version rather than shifting ontological categories?

**Where to Apply:** Comparing whether both entities discuss physical matter/botany/geometry OR verbal events/actions, without crossing into unrelated domains.

**Accept if:** Head and Tail refer to the same fundamental class (e.g., both are plants/trees, both are botanical taxonomic levels, both are movement/collision verbs) while the Tail drops restrictive modifiers present in the Head.

**Concrete Example:** Principle: Direct hypernym links rarely bridge disjoint modalities (e.g., linking a specific tree to an unrelated verb, or a geological formation to a mathematical set). Correct answer type: `__pride-of-india_NN_1` (specific tree) → `__tree_NN_1` (general plant) maintains botanical continuity. Hard Negative contrast: Linking a specific plant species to a coordinate non-living object or an entirely different kingdom breaks the direct inheritance chain required for `_hypernym`.

**Rationale:** Lexical inheritance models (like WordNet) enforce contiguous modality shifts. A valid hypernym strips away specific details (color, location, instrument) but never abandons the fundamental entity type or action paradigm of the hyponym.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | Positive | High | Deterministic | First-pass structural filter; rapidly eliminates peer entities and low-connectivity distractors. |
| 2 | 2.1 | Positive | High | Semantic | Core validation step; checks if Tail's definition logically envelops Head's specific constraints. |
| 3 | 4.1 | Positive | High | Semantic | Fallback/reinforcement when textual signals are concise; relies on canonical taxonomy rules. |
| 4 | 3.2 | Positive | Medium | Deterministic | Secondary structural check; confirms the Candidate sits correctly within an upward abstraction chain. |
| 5 | 4.2 | Positive | Medium | Semantic | Final sanity check; ensures no ontological modality mismatch occurred during candidate generation. |

**Priority rationale:**
- **Pattern 3.1** is ranked first because `_hypernym_inv` degree disparity provides the strongest, most objective, and computationally cheapest discriminator between highly connected category nodes and sparse specific instances.
- **Pattern 2.1** follows as the definitive semantic verifier; graph structure alone cannot guarantee hierarchical correctness without confirming definitional subsumption.
- **Pattern 4.1** adds robust domain grounding, preventing false positives on rare cases where degree counts overlap but taxonomic rank is violated.
- **Patterns 3.2 and 4.2** are ranked lower as confirmatory signals that catch edge cases (missing upward edges in truncated dictionaries, or subtle modality shifts) after the primary filters have narrowed the candidate pool.