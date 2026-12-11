# Relation Analysis: `_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a hyponym (a more specific concept, subtype, or instance) of the Head entity, meaning the Tail inherits all properties of the Head while adding distinguishing features.

---

## 2. Textual Patterns

### Pattern 2.1: POS Tag Mismatch

**Signal:** [Negative] — Taxonomic relations strictly require the hypernym and hyponym to belong to the same syntactic category.

**Confidence:** [High] — A noun cannot be a hyponym of a verb or adjective; violating this breaks the fundamental ontology of the knowledge graph.

**Verification Type:** [Deterministic] — POS tags are explicitly encoded as suffixes in the entity names.

**Verification Query:** Does the Candidate Tail have a different Part-of-Speech (POS) tag suffix (e.g., `_NN`, `_VB`, `_JJ`) than the Head entity?

**Where to Look:** The entity names of the Head and Candidate Tail.

**Accept if:** The POS tag suffix in the Candidate Tail's name does not match the POS tag suffix in the Head's name.

**Concrete Example:**
- Hard Negative (`__accordant_JJ_1`): "_JJ" — Correct answer contrast: "Correct answers like `__conformity_NN_1` do not trigger this because they share the `_NN` tag with the Head `__correspondence_NN_2`."

**Rationale:** WordNet-style knowledge graphs enforce strict POS boundaries for taxonomic relations. Any candidate with a mismatched POS tag is structurally invalid for a hypernym/hyponym relationship.

### Pattern 2.2: Head Name in Tail Definition

**Signal:** [Positive] — Hyponym definitions frequently use the hypernym's name as the genus term to establish the taxonomic category.

**Confidence:** [High] — Explicitly naming the hypernym category in the definition is a very strong and direct indicator of a hyponym.

**Verification Type:** [Deterministic] — Requires a direct substring match of the core word.

**Verification Query:** Does the Candidate Tail's definition explicitly contain the core noun or verb from the Head's entity name?

**Where to Look:** The Head's entity name (excluding POS and sense tags) and the Candidate Tail's definition.

**Accept if:** The core word of the Head's name appears verbatim in the Tail's definition.

**Concrete Example:**
- Correct answer (`__occupation_NN_3`): "any activity that occupies a person's attention" — Hard Negative contrast: "The condition does not fire on Hard Negatives like `__procedure_NN_2` because its definition ('a process or series of acts') lacks the core word 'activity' from the Head `__activity_NN_1`."

**Rationale:** Lexicographic standards dictate that a good definition for a specific concept (hyponym) begins by stating its broader category (hypernym). When this lexical overlap occurs, it is highly reliable.

### Pattern 2.3: Definition Genus Phrase Match

**Signal:** [Positive] — Hyponyms often elaborate on the hypernym by reusing its exact defining phrase and adding specific constraints.

**Confidence:** [Medium] — Definitions may use synonyms instead of exact phrases, but when they match verbatim, it is a highly reliable signal.

**Verification Type:** [Semantic] — Requires identifying the core genus phrase and matching its meaning or exact wording.

**Verification Query:** Does the Candidate Tail's definition reuse a defining genus phrase or exact synonym from the Head's definition?

**Where to Look:** The definitions of the Head and Candidate Tail.

**Accept if:** The Tail's definition contains a multi-word phrase or a highly specific core concept that directly mirrors the Head's definition.

**Concrete Example:**
- Correct answer (`__receive_VB_1`): "come into possession of" — Hard Negative contrast: "The condition does not fire on Hard Negatives like `__take_over_VB_4` because its definition ('take on as one's own the expenses') does not contain the core genus phrase 'come into possession of' found in the Head `__get_VB_1`."

**Rationale:** When the Tail's name doesn't explicitly contain the Head's name, the definitional text often copies the Head's definition to ensure semantic continuity down the taxonomic tree.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Derivationally Related Form

**Signal:** [Positive] — Taxonomically related concepts often share morphological roots or derivationally related forms in the graph.

**Confidence:** [Medium] — While strong when present, it can occasionally fire on closely related siblings, but it heavily favors correct hyponyms.

**Verification Type:** [Deterministic] — Checks for exact edge overlap in the graph.

**Verification Query:** Does the Candidate Tail share a `_derivationally_related_form` neighbor with the Head?

**Where to Check:** The `_derivationally_related_form` edges of both the Head and the Candidate Tail in the Entity Dictionary.

**Accept if:** The Candidate Tail has a `_derivationally_related_form` edge to an entity that also appears as a `_derivationally_related_form` neighbor of the Head.

**Concrete Example:**
- Correct answer (`__obliteration_NN_2`): `- _derivationally_related_form -> \`__wipe_out_VB_5\`` — Hard Negative contrast: "The structural feature is absent for Hard Negatives like `__fragmentation_NN_2`, which only has `- _derivationally_related_form -> \`__fragmentize_VB_1\``, not overlapping with the Head `__wipeout_NN_1`'s neighbors."

**Rationale:** Concepts in a direct parent-child relationship often share morphological derivatives (e.g., both "wipeout" and "obliteration" relate to the verb "wipe out"), creating a structural bridge in the graph.

### Pattern 3.2: Sibling Distractor via Shared Hypernym

**Signal:** [Negative] — Entities that share the exact same hypernym are siblings, not parent-child, making the Candidate a distractor for the `_hypernym_inv` relation.

**Confidence:** [High] — In a strict taxonomy, a direct child does not typically share the exact same direct hypernym as its parent.

**Verification Type:** [Deterministic] — Checks for exact edge overlap in the graph.

**Verification Query:** Does the Candidate Tail share a `_hypernym` edge to the exact same entity as the Head?

**Where to Check:** The `_hypernym` edges of both the Head and the Candidate Tail in the Entity Dictionary.

**Accept if:** The Candidate Tail and the Head both have a `_hypernym` edge pointing to the identical target entity.

**Concrete Example:**
- Hard Negative (`__rip_VB_4`): `- _hypernym -> \`__snipe_VB_3\`` — Correct answer contrast: "This structural feature is absent in correct answers like `__vituperate_VB_1`, which do not share a direct `_hypernym` edge with the Head `__shout_VB_4` (which also points to `__snipe_VB_3`)."

**Rationale:** Graph embedding models frequently confuse siblings (co-hyponyms) with children (hyponyms) because they appear in similar structural contexts. Identifying a shared hypernym explicitly flags the candidate as a sibling distractor.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Argument Structure Preservation for Verbs

**Signal:** [Negative] — A verb cannot be a hyponym of another verb if it fundamentally alters the semantic roles (e.g., agent vs. patient) of the action.

**Confidence:** [High] — Verbs in a taxonomic hierarchy must preserve the core directionality and participant roles of the action.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** For verb entities, does the Candidate Tail reverse or fundamentally alter the core argument structure (e.g., agent, patient, experiencer) of the Head verb?

**Where to Apply:** The definitions of verb entities, focusing on who is performing the action and who/what is receiving it.

**Accept if:** The Candidate Tail describes an action where the subject or object plays a fundamentally different semantic role than they do in the Head verb's definition.

**Concrete Example:**
- Principle: "A verb hyponym must preserve the semantic roles of the hypernym's subject and object." — Hard Negative type: "Hard Negative entities like `__sense_VB_1` (perceive by a physical sensation) trigger this disqualifying condition by reversing the argument structure of `__cause_to_be_perceived_VB_1`, making the subject the perceiver rather than the source." — Correct answer contrast: "Genuine answer entities like `__smell_VB_2` (emit an odor) do not trigger this condition because they preserve the argument structure where the subject is the source of the perception."

**Rationale:** Semantic role reversal is a common failure mode for automated systems that detect topical similarity but miss directional semantics. This domain principle strictly filters out such false positives.

### Pattern 4.2: Taxonomic "Is-A" Subsumption

**Signal:** [Positive] — The fundamental domain principle of `_hypernym_inv` is that the Tail must be a strict subtype of the Head.

**Confidence:** [High] — This is the definitional requirement of the relation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Candidate Tail represent a specific subtype that strictly satisfies the "is-a" relationship with the Head category, inheriting all its core properties?

**Where to Apply:** The conceptual relationship between the Head and Tail entities, based on their definitions and general knowledge.

**Accept if:** The Candidate Tail can be naturally phrased as "A [Tail] is a specific kind of [Head]" without violating any semantic constraints of the Head.

**Concrete Example:**
- Principle: "A hyponym must inherit all properties of its hypernym while adding specific distinguishing features." — Correct answer type: "Genuine answer entities like `__purchase_VB_1` satisfy this condition because purchasing is a specific method of getting (coming into possession)." — Hard Negative contrast: "Typical Hard Negative entities like `__take_over_VB_4` (assume responsibility) do not satisfy this condition because they involve a transfer of burden rather than strictly 'coming into possession of something concrete or abstract'."

**Rationale:** When textual and structural signals are sparse, applying the strict ontological "is-a" test is the most reliable way to distinguish true hyponyms from merely related concepts (like meronyms or topical associates).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.1 | [Negative] | [High] | [Deterministic] | Apply first to immediately filter out candidates with mismatched POS tags. |
| 2 | 3.2 | [Negative] | [High] | [Deterministic] | Apply second to eliminate sibling distractors that share the same hypernym. |
| 3 | 2.2 | [Positive] | [High] | [Deterministic] | Apply to identify candidates that explicitly name the Head in their definition. |
| 4 | 2.3 | [Positive] | [Medium] | [Semantic] | Apply when the Head's name is absent, but its defining genus phrase is reused. |
| 5 | 3.1 | [Positive] | [Medium] | [Deterministic] | Apply to find structural corroboration via shared morphological derivatives. |
| 6 | 4.1 | [Negative] | [High] | [Semantic] | Apply to verb candidates to ensure semantic roles are not reversed. |
| 7 | 4.2 | [Positive] | [High] | [Semantic] | Apply as a final fallback to validate the strict "is-a" taxonomic relationship. |

**Priority rationale:**
- **Pattern 2.1** and **Pattern 3.2** are ranked highest because they are deterministic, high-confidence negative filters that instantly disqualify structurally impossible candidates (POS mismatches and siblings).
- **Pattern 2.2** is the strongest positive signal, as explicit lexical overlap in definitions is the gold standard for lexicographic hyponymy.
- **Pattern 2.3** and **Pattern 3.1** provide secondary positive signals when direct lexical overlap is missing, relying on semantic phrasing and graph morphology.
- **Pattern 4.1** and **Pattern 4.2** (General Knowledge) are placed at the bottom to serve as semantic validation and fallback reasoning when observable KG signals are ambiguous or absent.