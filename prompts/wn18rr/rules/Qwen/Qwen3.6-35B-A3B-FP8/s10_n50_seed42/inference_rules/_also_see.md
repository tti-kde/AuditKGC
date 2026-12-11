# Relation Analysis: `_also_see`

## 1. Basic Properties

**Core Meaning:** Links lexically related concepts, typically near-synonyms or co-expressive terms, indicating they share overlapping semantic fields or usage contexts and should be considered together for comprehension.

---

## 2. Textual Patterns

### Pattern 2.1: Core Descriptive Keyword Overlap

**Signal:** [Positive] — Firing (overlapping evaluative/thematic keywords) strongly suggests the candidate belongs to the same lexical family as the head.

**Confidence:** [Medium] — Definitions in lexical databases prioritize precise polysemy distinctions, so keyword matches may be partial rather than exhaustive.

**Verification Type:** [Deterministic] — Can be verified by scanning both entity descriptions for shared thematic nouns or adjectives.

**Verification Query:** Do the Head and Tail definitions both contain overlapping thematic keywords or noun phrases describing the same core quality or domain?

**Where to Look:** The description text field of both the Head and Candidate entities.

**Accept if:** A direct comparison reveals shared evaluative or categorical vocabulary (e.g., both mention "law/rule," "courage/honor," "belief/fact," or "genuineness/reality").

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__contemptible_JJ_1`): `"deserving of contempt"` shares core evaluative semantics with Head (`__ignoble_JJ_1`): `"lacking nobility in character"`. — Hard Negative contrast: `__green_algae_NN_1`: `"algae that are clear green in color"` describes botanical taxonomy, completely diverging from the moral/character judgment implied by the Head.

**Rationale:** The `_also_see` relation groups synonyms and near-synonyms; therefore, their glosses naturally preserve shared semantic primitives even when their precise nuances differ.

---

## 3. Structural Patterns

### Pattern 3.1: Reciprocal Lexical Link

**Signal:** [Positive] — Firing confirms a bidirectional synonym relationship, which is the structural hallmark of this relation type.

**Confidence:** [High] — Near-synonymy is inherently symmetric in lexical ontologies; absence of the reverse edge strongly implies a directional or taxonomic relationship instead.

**Verification Type:** [Deterministic] — Binary check of edge existence in the candidate's neighbor list.

**Verification Query:** Does the Candidate have an outgoing `_also_see` edge pointing directly to the Head?

**Where to Check:** The Candidate's neighbor list under the `_also_see` relation type.

**Accept if:** An explicit `- _also_see -> \`\_\_Head_Name\`` line appears in the Candidate's dictionary entry.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__illegitimate_JJ_2`): `- _also_see_inv -> __illegal_JJ_1` (equivalent to `- _also_see -> __illegal_JJ_1` from Candidate perspective). — Hard Negative contrast: `__untypical_JJ_1` dictionary entry lists no `_also_see` edge targeting the Head; its single neighbor is `_member_meronym_inv`.

**Rationale:** `_also_see` functions as a mutual lexical pointer. Candidates that only receive attention from the Head (unidirectional) are typically hyponyms, derivatives, or tangentially related terms, not true `also_see` peers.

### Pattern 3.2: Clustered Peer Targets

**Signal:** [Positive] — Firing indicates the candidate operates within the same semantic micro-cluster as the head, reinforcing synonym classification.

**Confidence:** [High] — Near-synonyms consistently map to identical third-party concepts (co-hyponyms or related attributes), forming tight structural triangles.

**Verification Type:** [Deterministic] — Requires computing the set intersection of `_also_see` out-neighbors for both entities.

**Verification Query:** Is there any entity Y such that the Head has an `_also_see` edge to Y AND the Candidate has an `_also_see` edge to Y?

**Where to Check:** Intersection of `_also_see` out-neighbor lists for both Head and Candidate.

**Accept if:** At least one common target entity Y exists in both `_also_see` neighbor lists.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__false_JJ_1`): `- _also_see -> __insincere_JJ_1` directly overlaps with Head (`__imitative_JJ_3`)'s `- _also_see -> __insincere_JJ_1`. — Hard Negative contrast: `__impious_JJ_1` dictionary entry shows `- _also_see -> __secular_JJ_3` and `__wicked_JJ_1`; neither entity appears in the Head's `_also_see` list.

**Rationale:** True near-synonyms behave identically across their relational footprint. They attach to the same web of associated concepts, whereas distractors typically branch into independent conceptual clusters.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Evaluative Predicate Alignment

**Signal:** [Positive] — Firing supports the candidate if both entities function as evaluative predicates within the same conceptual domain (moral, legal, quantitative, or qualitative assessment).

**Confidence:** [Medium] — While `also_see` occasionally bridges pragmatic verbs and adjectives, its highest precision occurs within aligned evaluative categories.

**Verification Type:** [Semantic] — Requires interpreting the functional role and definitional context of both entities beyond surface matching.

**Verification Query:** Are both the Head and Tail primarily used as evaluative predicates (describing moral/legal quality, potency, or state) rather than concrete physical objects, neutral taxonomy, or purely mechanical actions?

**Where to Apply:** Consider the syntactic distribution, definitional framing, and conceptual category of the entities involved.

**Accept if:** Domain knowledge indicates both words serve as descriptive modifiers or agentive predicates that judge quality, legality, force, or truthfulness, rather than naming physical entities or denoting neutral procedural steps.

**Concrete Example:** 
- Principle: `_also_see` predominantly connects terms that share pragmatic connotation and usage register (e.g., moral failing ↔ moral failing, potency ↔ potency, arrival/achievement ↔ achievement). — Correct answer type: `__double_cross_VB_1` ("betray by double-dealing") aligns with Head `__thwart_VB_1` ("hinder or prevent") as deliberate obstructive strategies. — Hard Negative contrast: `__dash_VB_4` ("destroy or break") describes forceful physical or abstract destruction without the intentional strategic opposition nuance, and `__surface_VB_1` ("come to the surface") denotes physical emergence rather than competitive or deceptive progression.

**Rationale:** Lexical near-synonyms share not just denotation but connotation and pragmatic function. Patterns that rely purely on topology miss this nuanced alignment; grounding the relation in domain pragmatics filters out structural doppelgängers and taxonomic cousins.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
|------|------------|--------|------------|-------------------|---------------|
| 1 | 3.1 | Positive | High | Deterministic | Primary filter: instantly validates bidirectional synonym claims; fails on unidirectional/taxonomic distractors. |
| 2 | 3.2 | Positive | High | Deterministic | Secondary validation: confirms micro-cluster membership; catches cases where direct reverse edges are sparse due to graph sparsity. |
| 3 | 2.1 | Positive | Medium | Deterministic | Gloss comparison: applies when graph signals are missing; relies on explicit definitional overlap. |
| 4 | 4.1 | Positive | Medium | Semantic | Fallback/contextual reasoning: resolves ambiguous cases where structural/textual signals conflict or are absent by leveraging pragmatic domain knowledge. |

**Application order:** Apply patterns top-down. First, verify the structural reciprocity (3.1); if present, proceed to cluster overlap (3.2) for confirmation. If structural edges are unavailable or noisy, fall back to gloss keyword overlap (2.1). Use pragmatic alignment (4.1) only when KG-observable signals are inconclusive, as semantic interpretation introduces higher ambiguity.

**Priority rationale:**
- **Pattern 3.1** is ranked first because near-synonymy in this ontology is strictly bidirectional. Its deterministic nature and high contrastive power (present in nearly all correct answers, absent in hard negatives) make it the most precise gatekeeper.
- **Pattern 3.2** ranks second due to its high reliability in dense lexical subgraphs; it leverages topological clustering to reinforce 3.1 without relying on direct query-edge observation.
- **Pattern 2.1** ranks third because gloss overlap can be fragmented by polysemy markers or stylistic variations, requiring careful manual or lexical matching.
- **Pattern 4.1** ranks fourth as a domain-knowledge safety net. While valuable for resolving ambiguous graph structures, it requires interpretive judgment and cannot override hard structural mismatches.