# Relation Analysis: `_hypernym`

## 1. Basic Properties

**Core Meaning:** The Head entity is a specific type, instance, or sub-classification of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Verb Morphological Consistency

**Signal:** `[Positive]` — If the Head is a verb, the Tail is expected to be a verb.

**Confidence:** `[High]` — In linguistic hierarchies, a specific action is almost always a subtype of a more general action.

**Verification Type:** `[Deterministic]` — Can be verified by checking the morphological suffix of the entity names.

**Verification Query:** "Does the Tail entity name end with the `_VB_` suffix if the Head entity name ends with the `_VB_` suffix?"

**Where to Look:** Examine the suffix of the entity names for both Head and Tail.

**Accept if:** The Head entity ends in `_VB_` and the Tail entity also ends in `_VB_`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__sing_VB_2`): "`_VB_2`" — Hard Negative contrast: (Not observed in provided samples for verb-to-verb queries, but a noun would fail this).
- For `[Negative]`: Hard Negative (`__explosion_NN_2`): "`_NN_2`" — Correct answer contrast: In Case 3, `__extravasate_VB_2` (Head) correctly maps to `__explode_VB_2` (Tail), whereas a noun like `__explosion_NN_2` would violate this.

**Rationale:** Grammatical category consistency is a strong indicator of relational validity in lexical knowledge graphs.

---

## 3. Structural Patterns

### Pattern 3.1: Derivational Cluster Co-occurrence

**Signal:** `[Positive]` — Sharing a common derivative provides evidence of semantic proximity.

**Confidence:** `[Medium]` — While strong for verbs, it is not present in all hypernymy relations (e.g., taxonomic ones).

**Verification Type:** `[Deterministic]` — Can be verified by inspecting the neighbors of both entities for the same entity connected via `_derivationally_related_form`.

**Where to Check:** Inspect the `Neighbors` list for both the Head and the Candidate for any shared entity linked by the `_derivationally_related_form` relation.

**Accept if:** The Head and the Tail share at least one neighbor $M$, where $(Head, \text{\_derivationally\_related\_form}, M)$ and $(Tail, \text{\_derivationally\_related\_form}, M)$ both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__kick_VB_3`): `- _derivationally_related_form -> \`\_\_kicking_NN_2\`` — Hard Negative contrast: `__push_VB_1`: `- _derivationally_related_form -> \`\_\_force_NN_2\`` (does not share `__kicking_NN_2`).

**Rationale:** Entities that derive from the same root or concept are semantically clustered, making one a highly probable hypernym of the other.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Taxonomic Rank Subsumption

**Signal:** `[Positive]` — Biological hypernymy must follow the hierarchical containment of taxonomic ranks.

**Confidence:** `[High]` — This is a fundamental principle of biological ontology.

**Verification Type:** `[Semantic]` — Requires interpreting the taxonomic rank implied by the entity's name or description.

**Verification Query:** "Is the Tail entity a higher taxonomic rank (e.g., Class > Order > Family > Genus) than the Head entity?"

**Where to Apply:** Consider the taxonomic rank (Genus, Family, Order, etc.) mentioned in the Head's name or description and compare it to the rank of the Tail.

**Accept if:** The Tail belongs to a taxonomic rank that is a super-category of the Head's rank (e.g., a Genus is a hypernym of a Species).

**Concrete Example:**
- For `[Positive]`: Principle: "Taxonomic ranks are strictly nested, where higher ranks encompass all members of lower ranks." — Correct answer type: "`__trichechus_NN_1` (Genus) $\rightarrow$ `__mammal_genus_NN_1` (Genus category)" or "`__synentognathi_NN_1` (Order) $\rightarrow$ `__animal_order_NN_1` (Order category)". — Hard Negative contrast: A single species cannot be the hypernym of a whole family.

**Rationale:** This pattern captures the logical structure of life sciences that textual or graph signals alone might miss when labels are non-standard.

### Pattern 4.2: Action Semantic Granularity

**Signal:** `[Positive]` — Hypernymy in verbs represents a transition from a specific manner of acting to a core, undifferentiated action.

**Confidence:** `[Medium]` — Highly reliable for movement and vocalization verbs.

**Verification Type:** `[Semantic]` — Requires understanding the nuance of the verb's meaning.

**Verification Query:** "Does the Tail entity represent the fundamental or generic version of the specific action described by the Head?"

**Where to Apply:** Evaluate the semantic "breadth" of the verbs; the Tail should describe a broader class of behavior.

**Accept if:** The Tail verb's definition encompasses the specific conditions or manners described in the Head verb's definition.

**Concrete Example:**
- For `[Positive]`: Principle: "A specific manner of performing an action is a subset of the general action itself." — Correct answer type: "`__warble_VB_1` (singing with trills) $\rightarrow$ `__sing_VB_2` (producing tones)." — Hard Negative contrast: "`__play_VB_7` (performing music) is not a hypernym of warbling, as warbling is specifically a vocal act, not necessarily a musical instrument act."

**Rationale:** This addresses the functional essence of the relation for non-taxonomic entities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Positive] | [Medium] | [Deterministic] | Use first to resolve close semantic relatives (especially verbs). |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | Use to quickly validate verb-to-verb candidates. |
| 3 | 4.1 | [Positive] | [High] | [Semantic] | Primary fallback for all biological/taxonomic queries. |
| 4 | 4.2 | [Positive] | [Medium] | [Semantic] | Use for verbs where structural or morphological signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- [Pattern 3.1 is ranked first because finding a shared derivational neighbor is a high-precision structural "smoking gun" for semantic identity.]
- [Pattern 2.1 is second as it provides a fast, computationally cheap way to filter out mismatched grammatical categories.]
- [Pattern 4.1 is third; while highly reliable in biology, it requires semantic interpretation and is less universally applicable than structural or morphological rules.]
- [Pattern 4.2 is fourth as it is the most interpretive and serves as a final layer of reasoning for abstract actions.]