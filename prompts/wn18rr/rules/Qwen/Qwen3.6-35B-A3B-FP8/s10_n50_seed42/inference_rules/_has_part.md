# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a macroscopic whole, system, or aggregate, while the Tail entity represents its intrinsic constituent, component, or sub-element.

---

## 2. Textual Patterns

### Pattern 2.1: Definitional Cross-Referencing

**Signal:** [Positive] — Detects verbatim lexical bridges where the Head explicitly names or describes the Tail as a component.

**Confidence:** [High] — Direct definitional cross-referencing is a hallmark of curated lexical resources for part-whole relations.

**Verification Type:** [Deterministic] — Relies on strict substring/token matching between fixed fields.

**Verification Query:** Does the Head's description explicitly contain the Tail entity's name or its core descriptive keywords?

**Where to Look:** Head's `Description` field matched against Tail's `Name` and `Description`.

**Accept if:** The Head's description contains the Tail's base name or a direct phrase identifying it as a component. Firing fires `(+)`; absence yields `(+)` for exclusion.

**Concrete Example:** 
- Correct answer (`__mastoidal_NN_1`): `"process of the temporal bone"` — Hard Negative contrast: Hard Negative (`__occipital_protuberance_NN_1`) references `"occipital bone"`, failing to match the Head's `"temporal bone"` root.

**Rationale:** Curated KBs frequently define holonyms by enumerating their component parts, creating direct textual anchors that reliably survive across different domain queries.

### Pattern 2.2: Nominal Root & Numeric Variant Alignment

**Signal:** [Positive] — Identifies part-whole links formed by splitting a single concept into distinct synsets distinguished only by numeric suffixes.

**Confidence:** [Medium] — Highly effective for botanical, mechanical, and zoological synsets; less predictive for purely structural or geographic compositions.

**Verification Type:** [Deterministic] — Validates identifier morphological structure character-by-character.

**Verification Query:** Does the Candidate's entity identifier share the exact root stem of the Head's identifier, differing only in a trailing numeric suffix?

**Where to Look:** The raw entity names (e.g., `__<root>_NN_<number>`).

**Accept if:** The Tail's base name matches the Head's base name exactly, indicating a split-synset meronymy relationship. Firing fires `(+)`; absence yields `(+)` for exclusion.

**Concrete Example:** 
- Correct answer (`__wintergreen_NN_3`): `"__wintergreen_NN_3"` — Hard Negative contrast: Hard Negative (`__blueberry_NN_2`) uses root `"__blueberry"`, failing the root-matching condition against Head `"__wintergreen_NN_2"`.

**Rationale:** Lexical databases often assign meronyms to identically-named but numerically distinct synsets (e.g., plant organism vs. fruit/product). Tracking numeric shifts catches these semantic splits.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Contextual Container via Inverse Meronymy

**Signal:** [Positive] — Highlights candidates grounded by the same jurisdictional, geographic, or categorical container as the Head.

**Confidence:** [Medium] — Strong for spatial and organizational parts; structurally silent for purely functional/mechanical components.

**Verification Type:** [Deterministic] — Computes set intersection of specific relation types in neighbor lists.

**Verification Query:** Do the Head and Candidate share at least one common neighbor connected via the `_has_part_inv` relation?

**Where to Check:** Compare the `_has_part_inv` neighbor lists of the Head and Candidate in the Entity Dictionary.

**Accept if:** The intersection of `_has_part_inv` neighbors between Head and Candidate is non-empty (size ≥ 1). Firing fires `(+)`; absence yields `(+)` for exclusion.

**Concrete Example:** 
- Correct answer (`__rodhos_NN_1`): `- _has_part_inv -> \`\_\_hellenic_republic\_NN\_1\`` — Hard Negative contrast: Hard Negative (`__lesbian_NN_2`) shows no `_has_part_inv` edges (neighbors are `_hypernym` and `_member_meronym_inv` only), resulting in an empty intersection.

**Rationale:** Geographic and governmental meronyms are structurally clustered under shared administrative containers. Overlapping inverse-part edges serve as a robust proxy for regional part-whole grouping.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Holonym-Meronym Functional Dependency

**Signal:** [Positive] — Asserts that genuine parts exhibit intrinsic functional subordination to the whole, whereas hard negatives often represent peer-level items.

**Confidence:** [High] — Aligns with universal ontological principles of part-whole dependency across mechanical, anatomical, and geographical domains.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity categorically a structural component, ingredient, or sub-system whose primary identity and utility are derived from its integration into the Head?

**Where to Apply:** Evaluate the definitional semantics of the Head and Candidate to assess functional subordination and operational necessity.

**Accept if:** The Candidate is described as a necessary internal element or sub-category that exclusively or predominantly operates within the context of the Head. Firing fires `(+)`; absence yields `(+)` for exclusion.

**Concrete Example:** 
- Principle: `"Meronyms derive their systemic significance from the Holonym's operational framework."` — Correct answer type: `__chuck_NN_3` (holding device) functions specifically to `"center a workpiece in a lathe"`; its mechanical purpose is wholly dependent on mounting inside `__lathe_NN_1`. — Hard Negative contrast: `__jaw_NN_3` is a generic tool component used interchangeably in pliers, vises, and wrenches; it lacks exclusive functional reliance on the lathe system, making it a peer-level distractor.

**Rationale:** Captures the inherent ontological asymmetry of `_has_part`: genuine parts are functionally subordinate and context-bound, while hard negatives frequently mimic the correct answer's superordinate class without possessing the same compositional dependency.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.1 | Positive | High | Deterministic | Primary discriminator; apply to all queries first to catch verbatim definition matches. |
| 2 | 2.2 | Positive | Medium | Deterministic | Supplementary filter for split-synset relations (biology, mechanics); applies when 2.1 fails. |
| 3 | 3.1 | Positive | Medium | Deterministic | Apply for geographic, political, or organizational queries to validate shared container context. |
| 4 | 4.1 | Positive | High | Semantic | Fallback/confirmation layer; resolve ambiguity when textual/structural signals are sparse or conflicting. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**
- Pattern 2.1 ranks first because definitional cross-referencing provides the most direct, high-precision signal available in the provided corpus (firing cleanly on temporal bone/mastoidal, wintergreen/shrub, etc.).
- Pattern 2.2 ranks second as it efficiently resolves numerical synset splits common in biological/mechanical domains, though it does not generalize to topological parts.
- Pattern 3.1 is ranked third because it only activates for entities sharing inverse-part neighbors (predominantly geographic/regional); it is silent but non-disqualifying for mechanical/functional parts.
- Pattern 4.1 sits at the bottom as a semantic fallback. It relies on expert-domain interpretation of functional dependency and is reserved for cases where surface-level KG signals are absent or ambiguous.