# Relation Analysis: `_member_meronym_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a larger group, class, or taxonomic category that contains the Head entity as a member or subcategory.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail Name

**Signal:** [Positive] — The Head's definition explicitly naming the Tail's core taxonomic group is a direct statement of membership.

**Confidence:** [High] — Definitions in this dataset frequently state the exact parent genus or family of an organism.

**Verification Type:** [Deterministic] — Requires a direct substring match of the Tail's core name within the Head's definition.

**Verification Query:** Does the Head's definition explicitly mention the core taxonomic name of the Candidate Tail?

**Where to Look:** Head's definition and Candidate Tail's entity name.

**Accept if:** The Head's definition contains the core name of the Tail (ignoring prefixes like "genus_" or "family_").

**Concrete Example:** Correct answer (`__genus_galium_NN_1`): "any of several plants of the genus Galium" — Hard Negative contrast: "genus Campanula is not mentioned in the Head's definition" (for `__genus_campanula_NN_1`).

**Rationale:** Taxonomic definitions typically define a species or subgroup by explicitly naming its immediate parent group.

### Pattern 2.2: Tail Definition Mentions Head Name

**Signal:** [Positive] — The Tail's definition explicitly listing the Head as a member is a direct confirmation of the relationship.

**Confidence:** [High] — When a higher-level category lists its most prominent members, it is highly reliable evidence of membership.

**Verification Type:** [Deterministic] — Requires a direct substring match of the Head's core name within the Tail's definition.

**Verification Query:** Does the Candidate Tail's definition explicitly mention the core name of the Head entity?

**Where to Look:** Candidate Tail's definition and Head's entity name.

**Accept if:** The Tail's definition contains the core name of the Head.

**Concrete Example:** Correct answer (`__tetraonidae_NN_1`): "grouse" — Hard Negative contrast: "sandgrouses" (for `__pteroclididae_NN_1`, which does not mention the exact word "grouse" as a standalone bird type for the Head `__grouse_NN_2`).

**Rationale:** Broad taxonomic categories often define themselves by listing their most well-known constituent members.

### Pattern 2.3: Shared Examples in Definitions

**Signal:** [Positive] — When both entities list the exact same common organisms in their definitions, it strongly implies they are hierarchically related groups covering the same domain.

**Confidence:** [High] — Sharing multiple specific examples is highly discriminative against unrelated taxonomic groups.

**Verification Type:** [Semantic] — Requires comparing the lists of examples in both definitions for semantic overlap.

**Verification Query:** Do the definitions of the Head and Candidate Tail share specific examples of organisms they contain?

**Where to Look:** Definitions of both Head and Candidate Tail.

**Accept if:** Both definitions list at least one identical common name of an organism they include.

**Concrete Example:** Correct answer (`__subclass_malacostraca_NN_1`): "crabs; lobsters; shrimps" — Hard Negative contrast: "spiders; scorpions; horseshoe crabs" (for `__superclass_chelicerata_NN_1`, which shares no examples with the Head's definition "lobsters; crayfish; crabs; shrimps; prawns").

**Rationale:** A parent group and its subgroup will naturally encompass the same specific organisms, leading to overlapping examples in their dictionary definitions.

### Pattern 2.4: Head Name Contains Tail Name

**Signal:** [Positive] — Binomial nomenclature and taxonomic naming conventions often embed the parent genus name directly into the species name.

**Confidence:** [High] — A shared core name between a specific entity and a broader group is a near-certain indicator of membership.

**Verification Type:** [Deterministic] — Requires a direct substring match between the entity names.

**Verification Query:** Does the Head's entity name contain the Candidate Tail's core name as a prefix or distinct word?

**Where to Look:** Head and Candidate Tail entity names.

**Accept if:** The Head's name starts with or contains the core taxonomic name of the Tail.

**Concrete Example:** Correct answer (`__mobula_NN_1`): "`__mobula_hypostoma_NN_1`" — Hard Negative contrast: "`__genus_dasyatis_NN_1` does not appear in the Head's name."

**Rationale:** In biological taxonomy, species are named using their genus as the first word (e.g., *Mobula hypostoma* belongs to genus *Mobula*).

---

## 3. Structural Patterns

### Pattern 3.1: Shared Hyponym/Member

**Signal:** [Positive] — If the Tail contains a member that is a specific subtype (hyponym) of the Head, it structurally confirms the hierarchical relationship.

**Confidence:** [Medium] — Reliable when present, but often sparse due to dataset incompleteness.

**Verification Type:** [Deterministic] — Checks for an exact shared entity across specific edge types.

**Verification Query:** Does the Candidate Tail have a `_member_meronym` edge to an entity that appears as a `_hypernym_inv` (hyponym) of the Head?

**Where to Check:** Candidate Tail's `_member_meronym` edges and Head's `_hypernym_inv` edges.

**Accept if:** There is an entity `X` such that Tail has `_member_meronym -> X` and Head has `_hypernym_inv -> X`.

**Concrete Example:** Correct answer (`__physalis_NN_1`): `- _member_meronym -> \`__purple_ground_cherry_NN_2\`` — Hard Negative contrast: `__solanum_NN_1` does not have a `_member_meronym` edge to `__purple_ground_cherry_NN_2` (quote its dictionary entry: `- _member_meronym -> \`__nightshade_NN_1\``).

**Rationale:** If a specific organism is a hyponym of the Head (e.g., a specific ground cherry is a type of husk tomato) and is also a member of the Tail genus, it bridges the Head and Tail structurally.

### Pattern 3.2: Shared Hypernym

**Signal:** [Positive] — Sharing a hypernym indicates that both entities belong to the same broad biological classification, which is a prerequisite for a parent-child relationship.

**Confidence:** [Low] — Many sibling taxa (Hard Negatives) also share the same hypernym, making this a weak signal useful only for secondary confirmation.

**Verification Type:** [Deterministic] — Checks for an exact match in the `_hypernym` edge targets.

**Verification Query:** Does the Candidate Tail share a `_hypernym` edge with the Head?

**Where to Check:** `_hypernym` edges of both Head and Candidate Tail.

**Accept if:** Both Head and Candidate Tail have a `_hypernym` edge to the exact same entity.

**Concrete Example:** Correct answer (`__lily_family_NN_1`): `- _hypernym -> \`__liliid_monocot_family_NN_1\`` — Hard Negative contrast: `__order_liliales_NN_1` does not share this hypernym (quote its dictionary entry: `- _hypernym -> \`__plant_order_NN_1\``).

**Rationale:** Entities in the same broad taxonomic category (e.g., two families within the same order) often share a hypernym, providing a weak but useful signal of domain relevance.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Taxonomic Rank Hierarchy

**Signal:** [Positive] — Biological taxonomy follows a strict hierarchy (Species < Genus < Family < Order < Class < Phylum). The Tail must be a higher rank than the Head.

**Confidence:** [High] — This biological principle is universally true for taxonomic relationships.

**Verification Type:** [Semantic] — Requires domain knowledge of biological taxonomy applied to entity names and definitions.

**Verification Query:** Is the Candidate Tail a higher taxonomic rank than the Head (e.g., Family > Genus, Class > Order), or a valid parent group for the Head's common name?

**Where to Apply:** Domain knowledge of biological taxonomy applied to entity names and definitions.

**Accept if:** The Candidate Tail represents a taxonomic group that is strictly broader/higher than the Head.

**Concrete Example:** Principle: "In biological taxonomy, an order is a member of a class or subclass, not another order or a lower rank." — Correct answer type: "A subclass (`__subclass_malacostraca_NN_1`) correctly acts as the higher taxonomic rank for an order (`__order_decapoda_NN_1`)." — Hard Negative contrast: "Another order (`__order_decapoda_NN_1`) or a parallel class (`__insecta_NN_1`) cannot be the parent taxon for an order."

**Rationale:** The `_member_meronym_inv` relation in a biological context strictly maps to moving up the taxonomic hierarchy.

### Pattern 4.2: Taxonomic Rank Mismatch

**Signal:** [Negative] — A taxonomic group cannot be a member of another group at the same or lower rank.

**Confidence:** [High] — Violations of taxonomic hierarchy are definitive proof of an incorrect candidate.

**Verification Type:** [Semantic] — Requires interpreting the taxonomic rank prefixes in entity names.

**Verification Query:** Does the Candidate Tail represent a taxonomic rank that is equal to or lower than the Head's taxonomic rank?

**Where to Apply:** Entity names indicating taxonomic rank (e.g., `__genus_`, `__family_`, `__order_`).

**Accept if:** The Head and Candidate Tail share the same rank prefix, or the Tail's rank is lower than the Head's rank.

**Concrete Example:** Principle: "Taxonomic hierarchy is strictly nested; a group cannot be a member of another group at the same or lower rank." — Hard Negative type: "`__genus_daubentonia_NN_1` is at the same rank (genus) as the Head `__genus_daubentonia_NN_1`, so it cannot be its parent group." — Correct answer contrast: "The correct answer `__family_daubentoniidae_NN_1` is a family, which is a higher rank than genus."

**Rationale:** Hard Negatives often include sibling taxa (same rank) or the exact same entity, which are biologically impossible as parent groups.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply |
| ---- | ---------- | ---------- | ---------- | ----------------- | ------------- |
| 1    | 4.2        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out biologically impossible candidates (same or lower rank). |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when the Head's definition explicitly names its parent group. |
| 3    | 2.4        | [Positive] | [High]     | [Deterministic]   | Apply when the Head's name follows binomial nomenclature (contains the genus). |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | Apply when the Tail's definition explicitly lists its prominent members. |
| 5    | 2.3        | [Positive] | [High]     | [Semantic]        | Apply when both definitions list specific examples of organisms. |
| 6    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Apply when structural hyponym/member overlap is observable in the graph. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback to ensure the Tail is a valid higher taxonomic rank. |
| 8    | 3.2        | [Positive] | [Low]      | [Deterministic]   | Apply only as a weak secondary confirmation when other signals are ambiguous. |

**Priority rationale:**
- **Pattern 4.2** is ranked first because it provides an absolute, domain-grounded rule to eliminate impossible candidates (e.g., an order cannot be a member of an order).
- **Patterns 2.1, 2.4, and 2.2** follow as the strongest positive indicators, directly extracting explicit membership statements from definitions and naming conventions.
- **Pattern 2.3** is highly precise but requires richer definitions, placing it just below direct mentions.
- **Pattern 3.1** provides structural confirmation but is ranked lower due to graph sparsity.
- **Patterns 4.1 and 3.2** serve as general domain and structural fallbacks when explicit textual links are missing.