```markdown
# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a constituent part, member, or sub-region of the Tail entity (the whole).

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail

**Signal:** [Positive] — The definition of a part often explicitly names the larger whole to which it belongs.

**Confidence:** [High] — When a definition explicitly grounds an entity within a specific larger system or region, it is a highly reliable indicator of a part-whole relationship.

**Verification Type:** [Deterministic] — Can be verified by a simple substring match of the Tail's core name within the Head's definition.

**Verification Query:** "Does the Head's definition contain the core name of the Candidate Tail (ignoring POS tags and sense numbers)?"

**Where to Look:** Head's definition and Candidate Tail's entity name.

**Accept if:** The core name of the Candidate Tail appears as a substring in the Head's definition.

**Concrete Example:**
- Correct answer (`__virginia_NN_1`): "a large valley between the Allegheny Mountains and the Blue Ridge Mountains in northern Virginia; site of numerous battles during the American Civil War" — Hard Negative contrast: "wv" (West Virginia) does not appear in the definition.

**Rationale:** Lexicographers naturally define specialized components or localized geographical features by referencing the universally known whole that contains them.

### Pattern 2.2: Tail Definition Mentions Head

**Signal:** [Positive] — The definition of a composite whole often lists its primary or defining constituent parts.

**Confidence:** [High] — If the whole's definition explicitly calls out the part by name, the meronymic relationship is central to its identity.

**Verification Type:** [Deterministic] — Can be verified by a simple substring match of the Head's core name within the Tail's definition.

**Verification Query:** "Does the Candidate Tail's definition contain the core name of the Head entity (ignoring POS tags and sense numbers)?"

**Where to Look:** Candidate Tail's definition and Head's entity name.

**Accept if:** The core name of the Head entity (or its plural form) appears as a substring in the Candidate Tail's definition.

**Concrete Example:**
- Correct answer (`__geological_era_NN_1`): "a major division of geological time; an era is usually divided into two or more periods" — Hard Negative contrast: "period" does not appear in the definition of `__mesozoic_era_NN_1` ("from 230 million to 63 million years ago").

**Rationale:** Wholes that are defined by their composition (like geological eras, biological systems, or archipelagos) frequently enumerate their parts in their dictionary definitions.

### Pattern 2.3: Entity Name Overlap

**Signal:** [Positive] — Parts and wholes within the same domain often share a core descriptive noun in their nomenclature.

**Confidence:** [Medium] — While shared naming indicates a strong semantic relationship, it can sometimes trigger on siblings or related concepts rather than strict part-whole pairs.

**Verification Type:** [Deterministic] — Can be verified by checking for shared words in the entity names.

**Verification Query:** "Do the Head and Candidate Tail share a significant core word in their entity names (excluding generic suffixes like _NN_1)?"

**Where to Look:** Head entity name and Candidate Tail entity name.

**Accept if:** The Head and Candidate Tail share a specific, non-generic noun or adjective in their names.

**Concrete Example:**
- Correct answer (`__telephone_system_NN_1`): shares "telephone" with Head `__telephone_exchange_NN_1` — Hard Negative contrast: `__power_system_NN_1` does not share "telephone".

**Rationale:** In technical, biological, and systemic domains, naming conventions frequently reuse the domain's core identifier across both the macro-system and its micro-components.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Contains Head's Hypernym

**Signal:** [Positive] — A whole often contains the broader ontological category to which the specific part belongs.

**Confidence:** [High] — This pattern perfectly captures the structural ontology of meronymy, where the whole is composed of generic substances or categories that the specific part instantiates.

**Verification Type:** [Deterministic] — Relies on exact matching of graph edges.

**Verification Query:** "Does the Candidate Tail have a `_has_part` edge to an entity that is a `_hypernym` of the Head?"

**Where to Check:** The Head's `_hypernym` edges and the Candidate Tail's `_has_part` edges.

**Accept if:** The Head has a `- _hypernym -> \`X\`` edge, and the Candidate Tail has a `- _has_part -> \`X\`` edge.

**Concrete Example:**
- Correct answer (`__hydrosphere_NN_1`): `- _has_part -> \`__water_NN_2\`` (where Head `__sea_NN_1` has `- _hypernym -> \`__water_NN_2\``) — Hard Negative contrast: `__ocean_NN_1` lacks this `_has_part` edge (it has `- _hypernym -> \`__water_NN_2\`` instead).

**Rationale:** If a system contains a general substance or component type (e.g., water), it logically contains the specific instances of that substance (e.g., a sea).

### Pattern 3.2: Sibling Part Naming Convention

**Signal:** [Positive] — Wholes typically contain multiple parts of the same type, and these sibling parts often share a morphological naming convention with the Head.

**Confidence:** [Medium] — A strong indicator of the correct whole, though it requires the whole to have other parts explicitly listed in the graph.

**Verification Type:** [Semantic] — Requires identifying morphological similarities (like shared noun heads or suffixes) rather than exact edge matches.

**Verification Query:** "Does the Candidate Tail have a `_has_part` edge to an entity whose name shares a significant morphological component (e.g., a noun head) with the Head's name?"

**Where to Check:** The Candidate Tail's `_has_part` edges and the Head's entity name.

**Accept if:** The Candidate Tail has a `_has_part` edge to an entity whose name shares a core word or significant morphological root with the Head's name.

**Concrete Example:**
- Correct answer (`__niagara_falls_NN_1`): `- _has_part -> \`__american_falls_NN_1\`` (shares "falls" with Head `__horseshoe_falls_NN_1`) — Hard Negative contrast: `__canada_NN_1` has `_has_part` edges to entities like `__british_columbia_NN_1`, none of which share "falls".

**Rationale:** Identifying that a candidate whole contains other parts that look linguistically identical to the query part confirms that the candidate is the correct type of container.

### Pattern 3.3: Shared Hypernym Category

**Signal:** [Positive] — In certain domains (like geography or time), the part and the whole belong to the same broad ontological category.

**Confidence:** [Medium] — Useful for narrowing down candidates to the correct domain, though it does not distinguish between the whole and sibling parts.

**Verification Type:** [Deterministic] — Relies on exact matching of hypernym edges.

**Verification Query:** "Do the Head and Candidate Tail share a direct `_hypernym` or `_instance_hypernym` edge to the same entity?"

**Where to Check:** The `_hypernym` and `_instance_hypernym` edges of both the Head and the Candidate Tail.

**Accept if:** Both the Head and the Candidate Tail have a `_hypernym` or `_instance_hypernym` edge pointing to the exact same entity.

**Concrete Example:**
- Correct answer (`__niagara_falls_NN_1`): `- _instance_hypernym -> \`__waterfall_NN_1\`` (where Head `__horseshoe_falls_NN_1` also has `- _instance_hypernym -> \`__waterfall_NN_1\``) — Hard Negative contrast: `__canada_NN_1` lacks this edge (it has `- _instance_hypernym -> \`__north_american_nation_NN_1\``).

**Rationale:** Parts and wholes often share a fundamental nature (e.g., both are waterfalls, both are geological time periods), which helps filter out candidates from entirely different ontological branches.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Meronymic Category Match

**Signal:** [Positive] — Domain knowledge dictates specific containment hierarchies (e.g., geographical boundaries, biological structures).

**Confidence:** [High] — Grounded domain facts about physical or conceptual containment are definitive when graph signals are sparse.

**Verification Type:** [Semantic]

**Verification Query:** "Is the Head entity a known component, member, or sub-region of the Candidate Tail according to domain knowledge?"

**Where to Apply:** Apply to all entities, using domain knowledge of geography, biology, systems, or time.

**Accept if:** The Head is a specific geographical feature, biological part, or conceptual unit that is universally recognized as being contained within or forming a part of the Candidate Tail.

**Concrete Example:**
- Principle: "A geographical feature or region is a part of the larger administrative or geographical entity that encompasses it."
- Correct answer type: "`__virginia_NN_1` is the US state that geographically contains the Shenandoah Valley."
- Hard Negative contrast: "`__wv_NN_1` (West Virginia) is a neighboring state, but the Shenandoah Valley is primarily located in Virginia, making it a related but incorrect whole."

**Rationale:** When textual definitions and structural edges are incomplete, real-world knowledge of spatial, biological, or systemic hierarchies provides the ultimate ground truth for meronymy.

### Pattern 4.2: Type Incompatibility

**Signal:** [Negative] — Certain ontological types cannot logically contain others.

**Confidence:** [High] — A strict violation of category logic is a definitive disqualifier.

**Verification Type:** [Semantic]

**Verification Query:** "Are the Head and Candidate Tail of fundamentally incompatible ontological types such that one cannot be a part of the other?"

**Where to Apply:** Apply when the Candidate Tail represents a disjoint category from what could logically contain the Head.

**Accept if:** The Candidate Tail is of a type that cannot logically contain the Head as a part (e.g., a city cannot contain a massive geological waterfall system).

**Concrete Example:**
- Principle: "A part-whole relationship requires the whole to be of a compatible or broader ontological category than the part."
- Hard Negative type: "`__niagara_falls_NN_2` is a city, which cannot contain the Horseshoe Falls (a massive geological waterfall) as a physical part in the same way the waterfall system `__niagara_falls_NN_1` does."
- Correct answer contrast: "`__niagara_falls_NN_1` is the waterfall system itself, which logically contains the Horseshoe Falls as a component."

**Rationale:** Hard negatives often include entities that share a name or a close association with the Head but belong to a completely different ontological class (e.g., a city vs. a natural feature), making containment impossible.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal    | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------- | ---------- | ----------------- | ------------- |
| 1    | 2.1        | [Positive]| [High]     | [Deterministic]   | Always |
| 2    | 2.2        | [Positive]| [High]     | [Deterministic]   | Always |
| 3    | 3.1        | [Positive]| [High]     | [Deterministic]   | When Head has `_hypernym` edges |
| 4    | 4.2        | [Negative]| [High]     | [Semantic]        | When evaluating structurally adjacent Hard Negatives |
| 5    | 3.2        | [Positive]| [Medium]   | [Semantic]        | When Candidate Tail has `_has_part` edges |
| 6    | 2.3        | [Positive]| [Medium]   | [Deterministic]   | When entity names are descriptive |
| 7    | 3.3        | [Positive]| [Medium]   | [Deterministic]   | When both entities have hypernym edges |
| 8    | 4.1        | [Positive]| [High]     | [Semantic]        | As a fallback when KG signals are sparse |

**Priority rationale:**
- **Patterns 2.1 and 2.2** are ranked highest because explicit textual declarations of containment in dictionary definitions are the most direct and reliable evidence available.
- **Pattern 3.1** follows closely as it perfectly captures the ontological structure of meronymy (the whole contains the category of the part).
- **Pattern 4.2** is a crucial high-precision negative filter to eliminate structurally adjacent but ontologically incompatible candidates (e.g., cities vs. natural features).
- **Patterns 3.2, 2.3, and 3.3** provide medium-confidence positive signals based on naming conventions and shared categories, useful for candidate generation and corroboration.
- **Pattern 4.1** serves as the ultimate semantic fallback, relying on external domain knowledge when the graph and text are insufficient to resolve the relationship.
```