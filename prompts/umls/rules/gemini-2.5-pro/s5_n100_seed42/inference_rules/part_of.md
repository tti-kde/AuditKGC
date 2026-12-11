# Relation Analysis: `part_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a physical or conceptual component of the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Organism

**Signal:** [Positive] — This pattern identifies the correct *category* of the Tail entity for a large class of Head entities.

**Confidence:** [Medium] — This is a strong heuristic for identifying the correct class of entity, but it does not distinguish between members of that class (e.g., between different organisms).

**Verification Type:** [Semantic] — This requires interpreting the Tail's name and description to determine if it represents a whole organism.

**Verification Query:** Does the Tail's name or description identify it as an organism, life form, animal, plant, or microorganism?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's description contains keywords like "organism", "animal", "plant", "bacterium", "virus", "fungus", or the entity is a known biological taxon.

**Concrete Example:**
- For `[Positive]`: Correct answer (`animal`): "Animals are multicellular eukaryotic organisms that form the biological kingdom Animalia." — Hard Negative contrast: For the query `(tissue, part_of, ?)`, the hard negative `body part organ or organ component` is described as a "sex organ", which is a component of an organism, not the whole organism itself.

**Rationale:** For Head entities that are anatomical structures (like `tissue`) or properties/conditions (like `abnormality`), the whole to which they belong (`part_of`) is typically a complete organism. This pattern filters out candidates that are other parts or concepts.

---

## 3. Structural Patterns

### Pattern 3.1: `consists_of` Proxy Relation

**Signal:** [Positive] — The relation `consists_of` is a strong semantic proxy for the inverse of `part_of`.

**Confidence:** [High] — This pattern is based on a direct, semantically equivalent structural relationship that is highly discriminative when present.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have a `consists_of` edge pointing to the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, consists_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component`): `- consists_of -> \`body substance\`` — Hard Negative contrast: The hard negative `cell` for the query `(body substance, part_of, ?)` does not have a `consists_of -> \`body substance\`` edge. Its entry shows `produces -> \`body substance\`` and `contains -> \`body substance\``, which are different relationships.

**Rationale:** The relationship "Y consists of X" is logically equivalent to "X is part of Y". Finding the `(Tail, consists_of, Head)` triple is very strong evidence for the `(Head, part_of, Tail)` relation, as seen in Sample 3 where it perfectly identifies the correct answer.

### Pattern 3.2: Tail is an Organism (Structural Check)

**Signal:** [Positive] — This pattern enforces a strong type constraint where parts or properties must belong to a whole organism.

**Confidence:** [High] — This is a reliable filter for rejecting candidates of the wrong type, especially when the Head is an anatomical part or a biological condition.

**Verification Type:** [Deterministic] — This involves checking for the existence of specific `isa` edges in the graph hierarchy.

**Verification Query:** Is the Tail the entity `organism`, or does it have an `isa` edge pointing to `organism` (possibly through a chain like `isa -> animal`)?

**Where to Check:** The Tail entity's outgoing `isa` edges and its own name.

**Accept if:** The Tail is `organism` or an `(Tail, isa, Z)` edge exists where `Z` is `organism` or a known superclass of organisms like `animal`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`animal`): `- isa -> \`organism\`` — Hard Negative contrast: For the query `(tissue, part_of, ?)`, the hard negative `body part organ or organ component` has `- isa -> \`anatomical structure\``, not `organism`.

**Rationale:** Many `part_of` relations in this domain describe the composition of organisms. This pattern correctly identifies that for a Head like `tissue`, the Tail must be a type of organism, and correctly rejects other anatomical structures that are at the same or lower level of organization.

### Pattern 3.3: `location_of` Exclusion

**Signal:** [Negative] — This pattern identifies candidates that have a different, more specific relationship (`location_of`) with the Head, making `part_of` less likely.

**Confidence:** [High] — When an entity is described as the *location* of something, it is typically not also described as being *composed of* that thing. The presence of this edge is a strong disqualifier.

**Verification Type:** [Deterministic] — This is a direct check for a specific disqualifying edge in the graph.

**Verification Query:** Does the Tail have a `location_of` edge pointing to the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, location_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell`): `- location_of -> \`acquired abnormality\`` — Correct answer contrast: For the query `(acquired abnormality, part_of, ?)`, correct answers like `reptile` do not have a `location_of -> \`acquired abnormality\`` edge.

**Rationale:** The graph distinguishes between compositional relationships (`part_of`) and spatial ones (`location_of`). An abnormality can be *located in* a `cell`, but it is considered a `part_of` the whole `organism`. Finding a `location_of` edge is strong evidence that `part_of` is the incorrect relation for that candidate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Preference

**Signal:** [Negative] — This pattern disfavors candidates that are overly general superclasses of other, more specific, plausible candidates.

**Confidence:** [Low] — This is a heuristic for ranking or tie-breaking rather than a definitive rule. A general statement can still be true, but ontologies often prefer the most specific assertion.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a high-level biological category (like `animal` or `vertebrate`) that serves as a superclass for many other, more specific organisms that are also plausible answers?

**Where to Apply:** The `isa` hierarchy. Examine the Tail's `isa_inv` edges to see if it is a parent to many other candidates.

**Accept if:** The Tail is a broad category (e.g., `animal`, `organism`, `vertebrate`) and has `isa_inv` edges pointing to other entities that are also correct or plausible candidates for the same query.

**Concrete Example:**
- For `[Negative]`: Principle: "Ontologies prefer assertions at the most specific level possible." — Hard Negative type: In Sample 1, `(anatomical abnormality, part_of, ?)`, `animal` is a hard negative. It is a superclass (`isa_inv`) of many correct answers like `amphibian`, `bird`, and `reptile`. The relation is likely asserted on the more specific children, making the general parent redundant or less preferred. — Correct answer contrast: A specific entity like `reptile` is not a broad superclass for other candidates and represents a more precise assertion.

**Rationale:** This pattern captures a common principle in ontology design: assert facts at the most specific level. While an abnormality is technically `part_of` an `animal`, it is more informative to link it to `reptile` or `mammal`. This heuristic helps explain why general terms sometimes appear as hard negatives when specific terms are correct.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head is a substance/component and Tail is a composite structure.       |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | When a candidate has a `location_of` link to the Head.                     |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | When Head is a part/property and the Tail's category needs verification.   |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Fallback for 3.2 when `isa` links are sparse; uses textual descriptions.     |
| 5    | 4.1        | [Negative] | [Low]      | [Semantic]        | To disambiguate or rank multiple valid organism candidates by specificity. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because `consists_of` is a near-perfect semantic proxy for the inverse of `part_of`, offering extremely high precision when it applies.
- **Pattern 3.3** is ranked second because it is a high-confidence negative filter. The presence of a `location_of` relation is a strong signal that `part_of` is incorrect, effectively pruning bad candidates.
- **Pattern 3.2** is ranked third. It is a high-confidence positive filter that correctly identifies the required *category* for the tail in many cases (i.e., it must be an organism), which is a fundamental constraint for this relation.
- **Pattern 2.1** is ranked fourth as a semantic fallback for 3.2. It achieves the same goal but relies on NLP over text, which is generally less precise than a structural `isa` check.
- **Pattern 4.1** is ranked last. It is a lower-confidence heuristic used for tie-breaking among candidates that have already passed the primary filters. It addresses subtle modeling preferences in the KG rather than hard logical constraints.