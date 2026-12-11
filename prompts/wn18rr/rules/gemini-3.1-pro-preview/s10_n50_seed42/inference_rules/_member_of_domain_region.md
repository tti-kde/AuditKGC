# Relation Analysis: `_member_of_domain_region`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a cultural concept, historical event, regional term, or organization) originates from, physically occurred in, or is exclusively associated with the Head entity (a geographical region or political domain).

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Mention of Head Region in Tail Definition

**Signal:** [Positive] — Explicit textual attribution to the region is a strong indicator of domain membership.

**Confidence:** [High] — Definitions in this dataset are highly precise; if a region is named, the entity belongs to it.

**Verification Type:** [Semantic] — Requires matching demonyms (e.g., "British" for UK, "Greek" for Hellenic Republic) to the Head entity.

**Verification Query:** Does the Tail's definition explicitly mention the Head entity's name, its common geographical name, or its demonym?

**Where to Look:** Tail definition.

**Accept if:** The definition contains the name of the region, country, or its demonym (e.g., "Peru", "Peruvian", "Greece", "Greek", "Britain", "British", "England", "Malaysia", "Nepal").

**Concrete Example:**
- Correct answer (`__tupac_amaru_revolutionary_movement_NN_1`): "a Marxist-Leninist terrorist organization in Peru; was formed in 1983 to overthrow the Peruvian government" — Hard Negative contrast: `__nestor_paz_zamora_commission_NN_1` mentions "Bolivia", not Peru.

**Rationale:** WordNet definitions often explicitly state the geographical or cultural origin of regional terms, organizations, and events.

### Pattern 2.2: Parenthetical Region/Context Marker

**Signal:** [Positive] — Parenthetical markers are a formalized convention in this dataset for denoting domain constraints.

**Confidence:** [High] — This is a structural convention of the dictionary glosses.

**Verification Type:** [Deterministic] — Can be verified by checking the first few words of the definition for a bracketed string.

**Verification Query:** Does the Tail's definition begin with a parenthetical phrase that explicitly names the Head region, its demonym, or a closely associated historical context?

**Where to Look:** The very beginning of the Tail's definition.

**Accept if:** The definition starts with a `(...)` block containing the region or context (e.g., `(ancient Greece)`, `(British)`, `(England)`, `(in India and Malaysia)`, `(Middle Ages)`, `(antiquity)`).

**Concrete Example:**
- Correct answer (`__godown_NN_1`): "(in India and Malaysia) a warehouse" — Hard Negative contrast: `__indonesian_NN_2` does not have a parenthetical marker for Malaysia at the start of its definition.

**Rationale:** In WordNet-derived datasets, regional and domain constraints are frequently formalized as parenthetical markers at the very beginning of the gloss.

### Pattern 2.3: Explicit Mention of Disqualifying Region

**Signal:** [Negative] — Explicit attribution to a different region disqualifies the entity from the queried region.

**Confidence:** [High] — Entities rarely belong to multiple disjoint sovereign regions unless explicitly stated.

**Verification Type:** [Semantic] — Requires recognizing that the mentioned location is geographically distinct from the Head.

**Verification Query:** Does the Tail's definition explicitly attribute the entity to a specific country, region, or nationality that is distinct from and not a part of the Head region?

**Where to Look:** Tail definition.

**Accept if:** The definition explicitly names a different country, state, or nationality as the location or origin of the entity.

**Concrete Example:**
- Hard Negative (`__world_tamil_movement_NN_1`): "a terrorist organization in Sri Lanka" — Correct answer contrast: `__al-ma'unah_NN_1` explicitly mentions "in Malaysia", matching the Head, rather than a foreign country.

**Rationale:** If the definition explicitly locates the entity in a different sovereign nation or distinct geographic region, it cannot be a member of the queried domain region.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Domain Region Assignment

**Signal:** [Negative] — An existing edge to a different region indicates the entity belongs elsewhere.

**Confidence:** [High] — Most domain-specific entities (like battles or local organizations) belong to exactly one region.

**Verification Type:** [Deterministic] — Relies on the presence of a specific edge type.

**Verification Query:** Does the Candidate Tail have a `_member_of_domain_region_inv` edge to an entity other than the Head?

**Where to Check:** Candidate Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Candidate Tail has a `- _member_of_domain_region_inv ->` edge to any entity.

**Concrete Example:**
- Hard Negative (`__st_mihiel_NN_1`): `- _member_of_domain_region_inv -> \`__french_republic_NN_1\`` — Correct answer contrast: `__ypres_NN_3` has no visible `_member_of_domain_region_inv` edge in its dictionary entry, as its only such edge (to Belgium) is held out.

**Rationale:** Because the edge to the Head is held out during inference, any visible `_member_of_domain_region_inv` edge points to a different region. For single-region entities, this confirms they belong to a different domain.

### Pattern 3.2: Existing Meronymy Relation

**Signal:** [Negative] — Meronymy is used for demographic inhabitants, which are mutually exclusive with domain concepts.

**Confidence:** [High] — This reflects a strict ontological distinction in the dataset.

**Verification Type:** [Deterministic] — Relies on the presence of a specific edge type.

**Verification Query:** Does the Candidate Tail have a `_member_meronym_inv` edge to the Head entity?

**Where to Check:** Candidate Tail's neighbor list.

**Accept if:** The Candidate Tail has a `- _member_meronym_inv ->` edge pointing to the Head entity.

**Concrete Example:**
- Hard Negative (`__nepali_NN_1`): `- _member_meronym_inv -> \`__nepal_NN_1\`` — Correct answer contrast: `__hinduism_NN_1` does not have this edge; it is a domain concept, not a demographic meronym.

**Rationale:** In WordNet, standard demonyms and inhabitants are linked via `_member_meronym`. If this edge exists, the entity is already fully defined as a demographic part, and the `_member_of_domain_region` relation is not used.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographical / Historical Containment

**Signal:** [Positive] — Real-world geography dictates domain membership for historical events and organizations.

**Confidence:** [High] — The dataset accurately reflects real-world geography and history.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** According to general geographical or historical knowledge, is the Tail entity (e.g., a battle, organization, or cultural concept) physically located in, originating from, or exclusively associated with the Head region?

**Where to Apply:** Apply to the Tail's definition and general knowledge about the Tail's real-world location or cultural origin.

**Accept if:** The Tail entity is historically or geographically situated within the Head entity.

**Concrete Example:**
- Principle: "Events, organizations, and cultural terms are members of the domain/region where they physically occurred or originated." — Correct answer type: "Battles like Ypres and Waterloo physically took place in the territory of Belgium, satisfying the regional membership." — Hard Negative contrast: "The Battle of Verdun took place in France, not Belgium, so it does not belong to the Belgian domain despite being a similar World War I battle."

**Rationale:** The `_member_of_domain_region` relation fundamentally encodes geographical and cultural belonging. When textual and structural signals are incomplete, domain knowledge about the real-world location of the entity perfectly discriminates correct answers from hard negatives of the same type.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.2 | [Positive] | [High] | [Deterministic] | Apply first; parenthetical markers are explicit dataset conventions. |
| 2 | 2.1 | [Positive] | [High] | [Semantic] | Apply second; explicit textual mentions of the region are highly reliable. |
| 3 | 2.3 | [Negative] | [High] | [Semantic] | Apply third; explicit disqualifying mentions override structural ambiguity. |
| 4 | 3.1 | [Negative] | [High] | [Deterministic] | Apply fourth; structural assignment to another region is a strong disqualifier, but must be ranked below 2.1/2.2 to allow multi-region entities (like "godown" or "prefecture") to be accepted. |
| 5 | 3.2 | [Negative] | [High] | [Deterministic] | Apply fifth; perfectly distinguishes demonyms from domain concepts. |
| 6 | 4.1 | [Positive] | [High] | [Semantic] | Apply last; serves as a fallback for entities (like battles) that lack explicit textual or structural signals. |

**Priority rationale:**
- **Pattern 2.2 and 2.1** are ranked highest because they capture explicit, dataset-specific textual conventions that guarantee domain membership, even for entities that belong to multiple regions.
- **Pattern 2.3** follows closely as a definitive textual disqualifier.
- **Pattern 3.1** is a highly reliable structural negative, but it must be ranked below the positive textual patterns to prevent false rejections of multi-region entities (e.g., a concept shared by France and the Roman Empire).
- **Pattern 3.2** resolves ontological confusion between inhabitants and domain concepts.
- **Pattern 4.1** is placed at the bottom as a robust general knowledge fallback for cases where the dataset provides sparse textual or structural clues (e.g., historical battles).