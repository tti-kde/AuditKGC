# Relation Analysis: `co-occurs_with`

## 1. Basic Properties

**Core Meaning:** The Head entity (a condition, process, or function) is frequently observed alongside the Tail entity (another condition, process, or function) in a medical or biological context. This often reflects an association between phenomena at different levels of biological scale or abstraction.

---

## 2. Textual Patterns

### Pattern 2.1: Incompatible Semantic Type by Name

**Signal:** [Negative] — The relation connects abstract concepts like functions, processes, and conditions; physical objects, substances, and locations are not appropriate candidates.

**Confidence:** [High] — The presence of keywords indicating a physical object, substance, or location is a strong disqualifier, as seen consistently in the hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific keywords in the entity name.

**Verification Query:** Does the Tail entity's name contain keywords such as "device", "food", "substance", "body space", "junction", or "environmental effect"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the disqualifying keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`drug delivery device`): "drug delivery device" — Correct answer contrast: The name of the correct answer `experimental model of disease` refers to an abstract concept, not a physical object.

**Rationale:** The `co-occurs_with` relation in this knowledge graph operates on abstract biological and medical concepts. Entities representing concrete physical objects, substances, or specific locations are outside the semantic scope of this relation and are consistently seen as hard negatives.

---

## 3. Structural Patterns

### Pattern 3.1: Reflexive Relation

**Signal:** [Negative] — An entity cannot co-occur with itself in a meaningful way for this relation type.

**Confidence:** [High] — This is a fundamental logical constraint. A relationship of co-occurrence implies two distinct entities.

**Verification Type:** [Deterministic] — This is a simple string comparison of the Head and Tail entity names.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Check:** The entity identifiers for the Head and the Tail.

**Accept if:** The Head and Tail entities are identical.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): In Sample Case 2, for the query `(disease or syndrome, co-occurs_with, ?)`, `disease or syndrome` itself is listed as a hard negative. — Correct answer contrast: All correct answers, such as `pathologic function`, are distinct entities from the head `disease or syndrome`.

**Rationale:** The relation is irreflexive. An event or condition co-occurs with *another* event or condition. The model suggesting a self-loop is a clear error that can be filtered deterministically.

### Pattern 3.2: Inverse Relation Exists

**Signal:** [Negative] — The data suggests the relation is directional and not symmetric; if the inverse relationship `(Tail, co-occurs_with, Head)` already exists, then `(Head, co-occurs_with, Tail)` is unlikely to be a new, valid fact.

**Confidence:** [High] — In samples where this pattern fires on a hard negative, it's a very strong discriminator, suggesting a specific directionality (e.g., from mechanism to disease) that is being violated.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge in the graph.

**Verification Query:** Does a `co-occurs_with` edge exist from the Tail to the Head? (This is equivalent to checking if a `co-occurs_with_inv` edge exists from the Head to the Tail).

**Where to Check:** The neighbor list of the Tail entity or the existing relations list between the Head and Tail.

**Accept if:** The edge `(Tail, co-occurs_with, Head)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome` for head `neoplastic process`): The sample data shows an existing `co-occurs_with_inv` relation from Head to Tail. This means `(neoplastic process, co-occurs_with_inv, disease or syndrome)` exists, which is equivalent to `(disease or syndrome, co-occurs_with, neoplastic process)`. — Correct answer contrast: For the correct answer `cell or molecular dysfunction`, the sample data does not list a `co-occurs_with_inv` relation with the head `neoplastic process`.

**Rationale:** This pattern captures an implicit directionality in the `co-occurs_with` relation. The fact that `(B, co-occurs_with, A)` is true appears to be evidence against `(A, co-occurs_with, B)` being true. This suggests the relation is not symmetric and may encode a hierarchical or causal flow.

### Pattern 3.3: ISA Hierarchy Link

**Signal:** [Positive] — The `co-occurs_with` relation is often used to link concepts that are also related by an `isa` (subclass) relationship, suggesting one is a type or manifestation of the other.

**Confidence:** [High] — When an `isa` link exists, it provides a strong semantic justification for co-occurrence. A concept and its super-class or sub-class are inherently linked.

**Verification Type:** [Deterministic] — This checks for the existence of an `isa` or `isa_inv` edge between the Head and Tail.

**Verification Query:** Does an `isa` edge exist between the Head and the Tail in either direction?

**Where to Check:** The list of existing relations between the Head and the Tail candidate.

**Accept if:** An `isa` or `isa_inv` edge is present in the list of existing relations.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function` for head `disease or syndrome`): The sample data for this pair lists `isa` as an existing relation, meaning `(disease or syndrome, isa, pathologic function)` exists. — Hard Negative contrast: For the hard negative `injury or poisoning`, no `isa` or `isa_inv` relation is listed with the head `disease or syndrome`.

**Rationale:** This pattern shows that `co-occurs_with` can be a weaker, associative proxy for a stronger, definitional `isa` link. If a disease `isa` pathologic function, it will certainly co-occur with it. This is a highly reliable signal when present.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Consistency

**Signal:** [Positive] — The relation connects concepts within the same broad domain; it links pathological concepts to other pathologies, and physiological functions to other functions.

**Confidence:** [Low] — This is a weak, necessary-but-not-sufficient condition. Most hard negatives are also of the same semantic type, so this pattern has low discriminative power on its own but is useful for ruling out completely unrelated candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and biological knowledge, do the Head and Tail entities belong to the same high-level category (e.g., 'pathology' or 'biological function')?

**Where to Apply:** Entity names and definitions, interpreting them in the context of biomedical ontology. Look for keywords like "disease", "abnormality", "dysfunction" (pathology) versus "function", "process" (physiology).

**Accept if:** Both Head and Tail can be classified into the 'pathology' category, OR both can be classified into the 'biological function' category.

**Concrete Example:**
- For `[Positive]`: Principle: "Pathologies co-occur with other pathologies, and functions co-occur with other functions." — Correct answer type: For a Head like `neoplastic process` (a pathology), a Tail like `cell or molecular dysfunction` (a pathology) is a valid pairing. For a Head like `organism function` (a function), a Tail like `molecular function` (a function) is a valid pairing. — Hard Negative contrast: A candidate like `food` or `drug delivery device` would be rejected for a `disease or syndrome` head because they cross from the 'pathology' domain to the 'substance' or 'object' domain.

**Rationale:** This pattern enforces a basic domain constraint. While not highly discriminative against strong competitors, it serves as a fundamental sanity check and provides a baseline signal when more specific patterns do not apply.

### Pattern 4.2: Biological/Conceptual Scale Hierarchy

**Signal:** [Positive] — The relation often connects phenomena across a hierarchy of scale or composition, linking a macro-level entity (e.g., organism function, disease) to a micro-level constituent or mechanism (e.g., molecular function, cellular dysfunction).

**Confidence:** [Medium] — This pattern requires domain knowledge to assess the relative scale of the concepts, but it provides a strong logical basis for discrimination when applicable, especially in cases where all candidates are of the same semantic type (e.g., all are "functions").

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on biological or medical principles, does the Tail represent a more fundamental, smaller-scale, or constituent component of the Head?

**Where to Apply:** Entity names and definitions, using domain knowledge of biology (organism > organ > tissue > cell > molecule) and pathology (syndrome > sign/symptom > underlying dysfunction).

**Accept if:** The Tail is a plausible micro-level basis for the macro-level Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Complex phenomena co-occur with their simpler, underlying components." — Correct answer type: The pair `(organ or tissue function, co-occurs_with, cell function)` is correct because tissue-level function emerges from the collective function of its constituent cells. — Hard Negative contrast: For the query `(organ or tissue function, co-occurs_with, ?)`, the candidate `physiologic function` is a poor fit because "organ function" is a *type of* "physiologic function" (i.e., at the same or a higher level of abstraction), not a constituent part of it.

**Rationale:** This pattern captures the core reasoning needed to resolve ambiguity in the "function-to-function" and "pathology-to-pathology" pairings. When textual and simple structural signals fail because all candidates are semantically similar, this hierarchical reasoning provides the necessary deeper analysis to select the most plausible underlying component or mechanism.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; filters invalid reflexive candidates.                        |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Always apply; filters candidates with incompatible semantic types by name. |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply; filters candidates that violate the relation's directionality. |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | When a strong, explicit hierarchical link (`isa`) is present in the graph. |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | To discriminate between semantically similar candidates based on scale.    |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a general fallback to ensure basic domain consistency.                   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1-3 (Patterns 3.1, 2.1, 3.2):** These are high-confidence, deterministic negative filters. They are ranked first because they can quickly and reliably prune a large portion of the search space with minimal ambiguity. They address fundamental logical errors (reflexivity), semantic type violations, and observed structural constraints (directionality).
- **Rank 4 (Pattern 3.3):** This is the most reliable positive structural pattern. The existence of an `isa` link is a very strong, explicit signal directly observable in the graph that justifies co-occurrence. It is ranked below the negative filters only because it has lower coverage.
- **Rank 5 (Pattern 4.2):** This semantic pattern is ranked next because it addresses the core challenge of this relation: discriminating between many plausible candidates of the same type. It requires domain reasoning but is more precise than the broader type-consistency check.
- **Rank 6 (Pattern 4.1):** This pattern is ranked last because it has the lowest discriminative power. While it correctly identifies the broad domain of valid candidates, it rarely distinguishes correct answers from hard negatives, making it a weak signal useful only as a final, low-confidence check.