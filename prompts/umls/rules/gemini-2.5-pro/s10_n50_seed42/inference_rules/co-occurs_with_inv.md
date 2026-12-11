# Relation Analysis: `co-occurs_with_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a condition, process, or finding that is known to co-occur with the Tail, which is also a condition, process, or finding. This relation is symmetric, meaning if A co-occurs with B, then B co-occurs with A. The `_inv` suffix indicates that the query `(Head, co-occurs_with_inv, ?Tail)` seeks a `Tail` for which the base relation `(Tail, co-occurs_with, Head)` holds.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Type Matching

**Signal:** [Positive] — This pattern enforces semantic consistency, as phenomena are expected to co-occur with other phenomena of a similar category (e.g., pathologies with pathologies, functions with functions).

**Confidence:** [High] — This appears to be a fundamental organizing principle for this relation in the dataset, effectively separating clusters of concepts.

**Verification Type:** [Semantic] — This requires interpreting entity names to classify them into broad categories like "pathology" or "normal function".

**Verification Query:** Do the Head and Tail entity names suggest they belong to the same broad semantic category (e.g., both are pathologies, or both are normal functions)?

**Where to Look:** The entity names. Look for keywords like "dysfunction", "abnormality", "disease" (indicating pathology) versus "function", "process" (indicating normal function, unless qualified by a pathological term).

**Accept if:** The Head and Tail are both classified as pathologies, OR both are classified as normal functions/processes.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): The Head `cell or molecular dysfunction` is a pathology. The Tail `neoplastic process` is also a pathology. — Hard Negative contrast: For the same Head, the hard negative `biologic function` is a normal function, creating a type mismatch.

**Rationale:** The `co-occurs_with` relation in this biomedical context connects entities of similar types. Pathological conditions co-occur with other pathological conditions, and normal physiological functions co-occur with other normal functions. A mismatch in type (e.g., a pathology co-occurring with a normal function) is unlikely and suggests a different relationship (like `disrupts` or `affects`).

### Pattern 2.2: Mutually Exclusive Terms

**Signal:** [Negative] — This pattern identifies candidates that are definitionally exclusive of the head, making co-occurrence illogical.

**Confidence:** [High] — When applicable, this is a strong logical exclusion. For example, a condition cannot be both congenital and acquired simultaneously.

**Verification Type:** [Semantic] — It requires recognizing antonymous or mutually exclusive concepts within the entity names.

**Verification Query:** Do the names of the Head and Tail contain keywords that are antonyms or represent mutually exclusive states (e.g., 'congenital' vs. 'acquired')?

**Where to Look:** The entity names.

**Accept if:** The Head and Tail names contain a pair of mutually exclusive terms.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`acquired abnormality`): For the query head `congenital abnormality`, the candidate `acquired abnormality` contains an exclusive term. A condition is either present at birth (congenital) or develops later (acquired). — Correct answer contrast: The correct answer `pathologic function` does not create such a definitional conflict with `congenital abnormality`.

**Rationale:** Co-occurrence implies two distinct phenomena happening together. If two terms are mutually exclusive by definition, they cannot co-occur in the same subject at the same time with respect to the same underlying condition. This pattern captures fundamental ontological constraints.

---

## 3. Structural Patterns

### Pattern 3.1: Exclude Existing `co-occurs_with` Edge

**Signal:** [Negative] — The existence of this edge implies the inverse relationship `(Tail, co-occurs_with_inv, Head)` is true, which is different from the queried relationship `(Head, co-occurs_with_inv, Tail)`.

**Confidence:** [High] — This is a strong negative signal based on the formal definition of inverse relations and is consistently observed in the hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an outgoing `co-occurs_with` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The edge `(Head, co-occurs_with, Tail)` is found.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): For the query `(cell or molecular dysfunction, co-occurs_with_inv, ?)`, the Head's dictionary entry shows `- co-occurs_with -> pathologic function`. — Correct answer contrast: For the correct answer `neoplastic process`, the Head's dictionary does not contain the edge `(cell or molecular dysfunction, co-occurs_with, neoplastic process)`.

**Rationale:** The query `(H, co-occurs_with_inv, T)` is searching for cases where `(T, co-occurs_with, H)` is a true (but held-out) fact. If the graph already contains `(H, co-occurs_with, T)`, this implies `(T, co-occurs_with_inv, H)` is the corresponding inverse fact. This makes `T` an incorrect answer for the original query, as it would make the relation point in the wrong direction.

### Pattern 3.2: Exclude Direct Hierarchical Relationship (`isa`)

**Signal:** [Negative] — An `isa` relationship (subclassing) is different from a co-occurrence relationship. One is a type of the other; they don't just happen to appear together.

**Confidence:** [High] — This is a fundamental ontological distinction. If this edge exists, `co-occurs_with` is the wrong relation type.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an `isa` or `isa_inv` edge.

**Verification Query:** Is there a direct `isa` or `isa_inv` edge between the Head and the Tail candidate?

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** An edge `(Head, isa, Tail)` or `(Tail, isa, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): For the query `(congenital abnormality, co-occurs_with_inv, ?)`, the Head's dictionary entry shows `- isa -> anatomical abnormality`. — Correct answer contrast: For the correct answer `pathologic function`, no `isa` link exists with `congenital abnormality`.

**Rationale:** The `co-occurs_with` relation connects two distinct phenomena. If one entity is a superclass of the other (e.g., a `neoplastic process` *is a* `pathologic function`), their relationship is hierarchical, not one of co-occurrence. The presence of an `isa` link indicates the candidate is ontologically too close or broad/narrow to be a co-occurrent peer.

### Pattern 3.3: Shared Co-occurrent Entity (Triangle Closure)

**Signal:** [Positive] — This pattern identifies candidates that are part of the same "co-occurrence cluster" as the head, making a direct link between them more probable.

**Confidence:** [High] — This "triangle closure" pattern is a very strong indicator of association in many graphs, and it holds true in the provided samples.

**Verification Type:** [Deterministic] — This pattern involves checking for a common neighbor connected by specific edge types.

**Verification Query:** Do the Head and the Tail candidate both have a `co-occurs_with` or `co-occurs_with_inv` relationship with a common third entity `M`?

**Where to Check:** The `co-occurs_with` and `co-occurs_with_inv` neighbors of both the Head and the Tail.

**Accept if:** There exists an entity `M` that is a neighbor of both the Head and the Tail via either `co-occurs_with` or `co-occurs_with_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): For the query `(cell or molecular dysfunction, co-occurs_with_inv, ?)`, the Head `cell or molecular dysfunction` has neighbor `- co-occurs_with_inv -> disease or syndrome`. The Tail `neoplastic process` also has neighbor `- co-occurs_with_inv -> disease or syndrome`. They share the common co-occurrent `disease or syndrome`. — Hard Negative contrast: The hard negative `biologic function` has no `co-occurs_with` or `co-occurs_with_inv` neighbors listed in its dictionary, so it cannot share a co-occurrent neighbor with the Head.

**Rationale:** If phenomenon A co-occurs with phenomenon M, and phenomenon B also co-occurs with phenomenon M, it is highly likely that A and B are related and may co-occur themselves. This structural pattern is a proxy for semantic clustering.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Clinical Association

**Signal:** [Positive] — This pattern uses domain knowledge to validate a potential link when structural or simple textual evidence is sparse.

**Confidence:** [Medium] — This relies on external domain knowledge which can be complex and nuanced, but it provides a good fallback for judging the plausibility of a connection.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a general medical or biological perspective, is there a known or plausible association between the Head and Tail phenomena, such as being part of the same syndrome or sharing an underlying biological pathway?

**Where to Apply:** Entity names and definitions, interpreted through the lens of general biomedical knowledge.

**Accept if:** The Head and Tail represent conditions that are known to be clinically or biologically associated, even if not causally.

**Concrete Example:**
- For `[Positive]`: Principle: "Systemic diseases often have manifestations at the cellular or molecular level." — Correct answer type: For a query like `(cell or molecular dysfunction, co-occurs_with_inv, disease or syndrome)`, this is highly plausible. For example, diabetes mellitus (a disease/syndrome) is known to co-occur with insulin signaling pathway dysfunction (a molecular dysfunction). — Hard Negative contrast: A link between `cell or molecular dysfunction` and `environmental effect of humans` is less plausible as a "co-occurrence". The latter is an external cause, not a simultaneous clinical condition.

**Rationale:** This pattern captures the underlying domain logic of co-morbidity and syndromic association that justifies the `co-occurs_with` link. It is useful when the graph is sparse or when novel connections are proposed that are not yet encoded structurally.

### Pattern 4.2: Ontological Category Mismatch

**Signal:** [Negative] — This pattern serves as a sanity check to prune candidates that are semantically and conceptually distant from the head entity.

**Confidence:** [Medium] — This is a strong filter for obviously wrong candidates but may be less effective for subtle cases. Its main role is to prevent nonsensical inferences.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail belong to fundamentally different ontological categories (e.g., a biological process vs. a social or environmental phenomenon) that makes their co-occurrence in a medical context nonsensical?

**Where to Apply:** Entity names and definitions, interpreted through the lens of high-level ontological categories.

**Accept if:** The Tail entity belongs to a domain (e.g., sociology, engineering, mathematics) that is clearly distinct from the Head's biomedical domain.

**Concrete Example:**
- For `[Negative]`: Principle: "In a biomedical ontology, co-occurrence links semantically related concepts like diseases, symptoms, and functions." — Hard Negative type: For a query head like `genetic function`, a candidate like `human caused phenomenon or process` represents a category mismatch. A biological function and a sociological process do not co-occur in the same sense as two diseases. — Correct answer contrast: A candidate like `cell function` is in the same broad category (biological functions) as `genetic function`, making co-occurrence plausible.

**Rationale:** This pattern prevents the model from making absurd connections between unrelated domains. An embedding model might place disparate concepts close together due to spurious text correlations, and this rule uses high-level domain knowledge to invalidate such connections.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always apply first to filter hierarchical relations. |
| 2    | 3.1        | [Negative]            | [High]     | [Deterministic]   | Always apply to filter based on relation directionality. |
| 3    | 2.2        | [Negative]            | [High]     | [Semantic]        | Apply to filter out definitionally exclusive candidates. |
| 4    | 3.3        | [Positive]            | [High]     | [Deterministic]   | Apply to find strong positive structural evidence. |
| 5    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply as the main positive signal based on semantic type. |
| 6    | 4.2        | [Negative]            | [Medium]   | [Semantic]        | Use as a fallback to prune ontologically distant candidates. |
| 7    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | Use as a final check for plausibility if other signals are weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Ranks 1-3 (3.2, 3.1, 2.2):** These are high-precision negative filters. They identify candidates that are incorrect for fundamental logical or ontological reasons (`isa` relationship, wrong directionality, mutual exclusion). Removing these invalid candidates first is most efficient.
- **Rank 4 (3.3):** This is the most precise positive structural pattern (triangle closure). When it fires, it provides very strong evidence for the candidate.
- **Rank 5 (2.1):** This positive semantic pattern has broader coverage than the structural one and captures the core logic of the relation (pathologies co-occur with pathologies, etc.). It's the primary tool for identifying good candidates.
- **Ranks 6-7 (4.2, 4.1):** These general knowledge patterns are ranked last. They serve as fallbacks for cases where the more concrete textual and structural signals are ambiguous or absent, providing a final check on plausibility and semantic coherence.