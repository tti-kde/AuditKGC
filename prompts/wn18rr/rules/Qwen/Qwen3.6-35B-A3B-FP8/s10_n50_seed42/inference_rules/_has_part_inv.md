# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a constituent part, sub-region, subdivision, or specialized component of the Tail (Candidate) entity.

---

## 2. Textual Patterns

### Pattern 2.1: Lexical Root Overlap

**Signal:** [Positive] — Sharing a core lexical root strongly implies a direct compositional or locational part-whole link between the two named entities.

**Confidence:** [High] — Direct morphological overlap is a frequent and highly reliable indicator of intrinsic relationships in WordNet-derived KGs.

**Verification Type:** [Deterministic] — Can be verified by simple string matching of entity names without interpretation.

**Verification Query:** Does the Candidate entity name share a significant consecutive lexical root or compound segment (≥2 meaningful words/morphemes) with the Head entity name?

**Where to Look:** The raw entity identifiers (e.g., `__entity_name_NN_1`) of both the Head and the Candidate.

**Accept if:** The names share ≥2 connected morphemes or a clear keyword root (e.g., "falls", "telephone", "cinnamon").

**Concrete Example:** 
- Correct answer (`__niagara_falls_NN_1`): "[shares 'falls' root with `__horseshoe_falls_NN_1`]" — Hard Negative contrast: "[contains 'quebec' which has zero lexical overlap with `__horseshoe_falls_NN_1`]"

**Rationale:** Part-to-whole relations frequently preserve naming continuity, especially for geographic features, technical subsystems, and product-source pairs, making lexical overlap a potent initial filter.

### Pattern 2.2: Definition Scope Marker

**Signal:** [Positive] — Definitions containing collective or aggregate nouns indicate that the Candidate acts as a conceptual container for subdivisions like the Head.

**Confidence:** [Medium] — Definitions vary in precision across datasets; some correct answers may use descriptive language rather than explicit collective terms.

**Verification Type:** [Semantic] — Requires interpreting whether a noun phrase denotes an aggregate capable of containing the Head.

**Verification Query:** Does the Candidate's definition contain a collective or hierarchical noun (e.g., 'system', 'layer', 'division', 'group', 'aggregate') that semantically encompasses the specific nature of the Head?

**Where to Look:** The definition text of the Candidate entity.

**Accept if:** The definition explicitly describes a higher-level category, structural layer, or grouping mechanism rather than a singular isolated object.

**Concrete Example:** 
- Correct answer (`__geological_era_NN_1`): "[definition contains 'major division of geological time' and 'divided into two or more periods']" — Hard Negative contrast: "[definition reads 'the period from about 5,400 million years ago until the present', describing a chronological boundary rather than a dividing aggregate]"

**Rationale:** True superordinates define themselves by how they partition or contain their constituents, whereas peers or unrelated entities typically describe isolated properties or specific instances.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Categorical Neighbor

**Signal:** [Positive] — Sharing a common hypernym or instance-hypernym node places both entities within the same immediate semantic category, strongly supporting their meronymic connection.

**Confidence:** [High] — Common categorical ancestors are highly predictive of part-whole links in structured lexicons and provide a direct graph-theoretic signal.

**Verification Type:** [Deterministic] — Can be verified by intersecting the neighbor lists of both entities via `_hypernym` or `_instance_hypernym` edges.

**Verification Query:** Does the graph contain a node that connects to both the Head and the Candidate via `_hypernym` or `_instance_hypernym` relations?

**Where to Check:** The neighbor lists of the Head and Candidate, specifically looking for overlapping entries reached through `_hypernym` or `_instance_hypernym` edges.

**Accept if:** There is at least one common neighbor node reachable via these specific relation types from both entities.

**Concrete Example:** 
- Correct answer (`__hydrosphere_NN_1`): `- _has_part -> \`\_\_water_NN_2\`` — Head (`__sea_NN_1`): `- _hypernym -> \`\_\_water_NN_2\`` — Hard Negative contrast: "[dictionary for `__lithosphere_NN_1` lists `__earth's_crust_NN_1` and `__surface_NN_3` as neighbors, failing to intersect with `__sea_NN_1`'s categorical ancestors]"

**Rationale:** Parts and their wholes invariably trace back to the same fundamental categorical classification, providing a robust structural anchor independent of direct inference-time edges.

### Pattern 3.2: Candidate's Part Cluster Homogeneity

**Signal:** [Positive] — If a Candidate's other known parts closely resemble the Head in domain and granularity, it strongly predicts a missing part-whole link.

**Confidence:** [Medium] — Relies on observing the distribution of the Candidate's other outbound edges, which may be sparse or unevenly distributed in partial training graphs.

**Verification Type:** [Semantic] — Requires assessing whether the observed part-cluster semantically aligns with the Head's domain based on observed neighbors.

**Verification Query:** Do the majority of the Candidate's observed `_has_part` neighbors belong to the same functional domain or subclass as the Head entity?

**Where to Check:** The `_has_part` edges originating from the Candidate entity.

**Accept if:** The Candidate's outgoing part-edges form a cohesive cluster that semantically matches the Head's type (e.g., all biological organelles, all administrative divisions, all communication hardware).

**Concrete Example:** 
- Correct answer (`__years_NN_1`): `[_has_part edges to __mid-eighties_NN_1, __seventies_NN_2, __sixties_NN_2]` — Head: `__nineties_NN_3` belongs to the exact same temporal/age-domain cluster. — Hard Negative contrast: "[dictionary for `__usa_NN_1` lists a highly heterogeneous mix of states, cities, and rivers under `_has_part`, lacking the tight domain cohesion required to predict `__horseshoe_falls_NN_1`]"

**Rationale:** Entities act as coherent aggregates; their constituents are rarely random. Observing a homogeneous set of parts for a Candidate significantly boosts the likelihood that a new part belongs to the same cluster.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Container Principle

**Signal:** [Positive] — Standard taxonomic conventions dictate that components, subdivisions, or mechanisms fundamentally reside within or function as integral segments of larger systems or regions.

**Confidence:** [High] — This principle holds universally across ontological models (biology, geography, engineering, chronology) and provides a baseline validity check.

**Verification Type:** [Semantic] — Requires applying domain-specific part-whole reasoning beyond literal text or graph structure.

**Verification Query:** Based on general domain knowledge, does the Head entity represent a specialized component or sub-region that structurally and functionally resides within the Candidate?

**Where to Apply:** Conceptual mapping between the entity types implied by their names/definitions.

**Accept if:** The Head fits the canonical role of a 'part' (subdivision, mechanism, ingredient, organism unit) while the Candidate fits the canonical role of a 'whole' (system, territory, organism, collection).

**Concrete Example:** 
- Principle: "[Standard ontological conventions mandate that specific subdivisions or mechanisms structurally reside within broader organizational frameworks.]" — Correct answer type: "[Entities like `__virginia_NN_1` or `__nucleus_NN_1` function as genuine containers for localized parts.]" — Hard Negative contrast: "[Typical hard negatives like `__melanesia_NN_1` or `__chromosome_NN_1` represent peer-level categories or unrelated components that lack inherent container capacity for the Head.]"

**Rationale:** This pattern captures the underlying logical constraint of `_has_part_inv` when surface-level signals are insufficient. It enforces that the Tail must possess genuine container capacity for the Head.

### Pattern 4.2: Functional Compositioality Rule

**Signal:** [Positive] — A valid part-whole pairing requires that the Head performs a distinct, specialized role that contributes to the overall operation or composition of the Candidate.

**Confidence:** [Medium] — Holds well for engineered and biological systems; slightly less rigid for purely geographic subdivisions where boundaries are historically or politically arbitrary.

**Verification Type:** [Semantic] — Requires evaluating the purpose or contribution of the Head relative to the Candidate's macro-function.

**Verification Query:** Does the functional definition of the Head imply it executes a specific sub-task or constitutes a defining material layer within the broader scope of the Candidate?

**Where to Apply:** Cross-referencing the functional descriptions of both entities.

**Accept if:** The Head's definition highlights a localized mechanism, material component, or sub-duration that logically feeds into or occupies space within the Candidate's defined purpose.

**Concrete Example:** 
- Principle: "[Valid part-whole pairings require the Head to execute a specialized sub-role or constitute a defining material layer within the Candidate's macro-function.]" — Correct answer type: "[E.g., `__telephone_exchange_NN_1` provides necessary line-connectivity functionality essential to `__telephone_system_NN_1`.]" — Hard Negative contrast: "[Incorrect predictions like `__power_system_NN_1` or `__paleozoic_era_NN_1` exhibit no definitional synergy or operational dependency with the respective Heads.]"

**Rationale:** While Structural Patterns check for graph clustering, this rule verifies conceptual dependency, ensuring the predicted pair makes functional sense in isolation and reduces false positives from loosely related categories.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                                                   |
| :--- | :--------- | :-------------------- | :--------- | :---------------- | :---------------------------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive]            | [Medium]   | [Semantic]        | Apply first when Candidate has observable `_has_part` neighbors; strongest discriminator for cluster coherence. |
| 2    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Apply second for quick graph-level validation via shared hypernyms.                             |
| 3    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Apply third for rapid lexical filtering; highly precise for named part-whole pairs.             |
| 4    | 4.1        | [Positive]            | [High]     | [Semantic]        | Use as fallback when graph/textual signals are absent; enforces basic ontological validity.      |
| 5    | 2.2        | [Positive]            | [Medium]   | [Semantic]        | Refine selection using definition scope markers when others yield ambiguous results.            |
| 6    | 4.2        | [Positive]            | [Medium]   | [Semantic]        | Final confirmation step for functional/compositional logic gaps.                                |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- **Pattern 3.2** is ranked first because observed structural clustering (Candidate's other parts matching the Head's domain) provides the most direct empirical evidence for part-whole cohesion in incomplete graphs. It leverages available edges to infer missing ones reliably.
- **Pattern 3.1** follows closely due to its deterministic nature and high reliability in linking categorically adjacent entities via shared hypernyms.
- **Pattern 2.1** ranks third as lexical overlap is extremely fast to compute and highly accurate for specific proper-noun mappings, though slightly less universal than structural signals.
- **Patterns 4.1, 2.2, and 4.2** are ordered by reliance on external knowledge versus text, strictly following the Evidence Priority principle (KG structural signals > Textual signals > General Knowledge). 4.1 precedes 4.2 as ontological containment is a stricter, more universal prerequisite than functional contribution.