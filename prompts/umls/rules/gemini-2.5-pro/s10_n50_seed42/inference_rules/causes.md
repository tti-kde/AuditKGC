# Relation Analysis: `causes`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a substance, device, or organism, brings about or is the etiological agent for the Tail entity, which is an adverse health condition, disease, or dysfunction.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Procedure or Normal Function

**Signal:** [Negative] — An effect (Tail) in a causal relationship of this type must be a state or pathological process, not an action (like a procedure) or a normal physiological state.

**Confidence:** [High] — This is a fundamental type mismatch. Procedures act on or measure things, and normal functions are baseline states; neither are pathological outcomes caused by an agent in this context.

**Verification Type:** [Semantic] — This requires interpreting the meaning of the entity's name and definition to classify it as a procedure or normal function.

**Verification Query:** Does the Tail's name or definition describe it as a diagnostic/laboratory procedure or a normal biological/mental function?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains keywords like "procedure", "test", or "technique", or its definition describes an action of analysis, measurement, diagnosis, or a normal, non-pathological process (e.g., "acquiring knowledge").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): The name contains "procedure" and the definition states it is the "process of determining which disease or condition explains a person's symptoms". — Correct answer contrast: `pathologic function` is not a procedure; the term "pathologic" explicitly marks it as an abnormal state, so this negative pattern does not fire.

**Rationale:** This pattern effectively filters out a large class of incorrect candidates that are thematically related but have the wrong ontological type. A substance might be *used in* a `laboratory procedure`, but it does not *cause* the procedure itself.

---

## 3. Structural Patterns

### Pattern 3.1: Causal Type Chain

**Signal:** [Positive] — This pattern confirms that the Tail is a condition known to be caused by the general *type* of entity the Head belongs to, providing strong evidence for a specific causal link.

**Confidence:** [High] — This is a classic and highly reliable structural inference pattern (`Head -> isa -> Type <- causes_inv <- Tail`), explicitly connecting the specific Head to the general causal factors of the Tail.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, well-defined edges in the graph.

**Verification Query:** Does the Tail have a `causes_inv` edge to an entity `T`, for which the Head has an `isa` edge to the same entity `T`?

**Where to Check:** The 1-hop neighbors of both the Head (for `isa` edges) and the Tail (for `causes_inv` edges).

**Accept if:** A common entity `T` exists such that the edge `(Head, isa, T)` and the edge `(Tail, causes_inv, T)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`acquired abnormality` for head `medical device`): `medical device`: `- isa -> \`manufactured object\`` and `acquired abnormality`: `- causes_inv -> \`manufactured object\``. The common type `manufactured object` completes the path. — Hard Negative contrast: `laboratory procedure` has no outgoing `causes_inv` edges, so this path cannot be formed.

**Rationale:** This pattern leverages the ontology's type hierarchy (`isa`) to generalize from a specific instance (Head) to a class of causes that are known to produce the effect (Tail). Its presence is a strong positive signal.

### Pattern 3.2: Procedure-Agent Mismatch

**Signal:** [Negative] — This pattern identifies when the Tail is a procedure that acts upon the Head, which is contrary to the Head causing the Tail.

**Confidence:** [High] — This indicates a reversed or non-causal relationship. A procedure that measures, analyzes, or assesses a substance is not *caused* by that substance in an etiological sense.

**Verification Type:** [Deterministic] — This pattern checks for specific edges that represent a procedural action on the Head.

**Verification Query:** Does the Tail have an outgoing `measures`, `assesses_effect_of`, or `analyzes` edge pointing to the Head?

**Where to Check:** The existing relations between the Head and Tail. Since we check for `(Tail, rel, Head)`, we look for `rel_inv` edges on the Head's neighbor list.

**Accept if:** An edge like `(Tail, measures, Head)`, `(Tail, assesses_effect_of, Head)`, or `(Tail, analyzes, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure` for head `hazardous or poisonous substance`): The `hazardous or poisonous substance` entity dictionary shows `- assesses_effect_of_inv -> \`diagnostic procedure\`` and `- measures_inv -> \`diagnostic procedure\``. This confirms the existence of `(diagnostic procedure, assesses_effect_of, hazardous or poisonous substance)` and `(diagnostic procedure, measures, hazardous or poisonous substance)`. — Correct answer contrast: `pathologic function` does not have these types of procedural edges pointing to `hazardous or poisonous substance`.

**Rationale:** This is a powerful and precise negative pattern that uses structural evidence to identify when a candidate is an action performed on the Head, rather than an effect caused by it.

### Pattern 3.3: Co-occurrence with `affects` or `complicates`

**Signal:** [Positive] — If the Head is already known to adversely affect or complicate the Tail, a direct causal link is more plausible.

**Confidence:** [Medium] — This indicates a strong correlation, but it is not definitive proof of causation. In some sample cases (e.g., Sample 3, `neoplastic process`), a candidate with this property is a hard negative. It's a good heuristic but not a perfect predictor.

**Verification Type:** [Deterministic] — This pattern checks for the presence of a specific, existing edge between the Head and the Tail.

**Verification Query:** Does an `affects` or `complicates` edge already exist from the Head to the Tail?

**Where to Check:** The list of existing relations for a given Head-Tail pair in the sample data, or the Head's neighbor list for outgoing `affects` or `complicates` edges to the Tail.

**Accept if:** The edge `(Head, affects, Tail)` or `(Head, complicates, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pathologic function` for head `hazardous or poisonous substance`): The sample data for this pair explicitly lists `Existing relations with Head: [affects, complicates]`. — Hard Negative contrast: For the hard negative `congenital abnormality` in the same query, the sample data shows no existing relations.

**Rationale:** The relations `affects` and `complicates` represent adverse interactions that are semantically close to `causes`. While not as strong as `causes`, their presence provides supporting evidence that a causal relationship might exist.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Acquired vs. Congenital Plausibility

**Signal:** [Negative] — This pattern provides a domain-specific reason to disfavor `congenital abnormality` as an outcome for agents that typically act post-natally.

**Confidence:** [Low] — This is a heuristic based on typical etiology. Exceptions are well-known (e.g., teratogenic substances causing birth defects), so this rule is not absolute but can serve as a useful tie-breaker.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head an external chemical or substance, and is the Tail `congenital abnormality`?

**Where to Apply:** This reasoning applies when comparing `congenital abnormality` with other pathological outcomes (like `acquired abnormality`) as potential tails for heads that are external agents like chemicals, poisons, or drugs.

**Accept if:** The Head entity is a type of external substance or chemical, and the Tail entity is `congenital abnormality`.

**Concrete Example:**
- For `[Negative]`: Principle: "Exposure to external substances during a lifetime typically causes acquired, not congenital, conditions." — Hard Negative type: The pair `(hazardous or poisonous substance, causes, congenital abnormality)` is disfavored because poisons typically cause acquired injury, not birth defects (unless specified as a teratogen). — Correct answer contrast: The pair `(hazardous or poisonous substance, causes, acquired abnormality)` is a more plausible default causal link for a poison.

**Rationale:** This pattern captures a subtle piece of medical reasoning. While not universally true, the distinction between acquired and congenital conditions is fundamental. This heuristic helps discriminate between two otherwise very similar candidate types (`acquired abnormality` vs. `congenital abnormality`), which appear as correct and hard negative answers for the same queries.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | High       | Deterministic     | Always apply first; strong structural evidence of a non-causal relationship. |
| 2    | 3.1        | [Positive] | High       | Deterministic     | Always apply; a very reliable structural inference path for causation.       |
| 3    | 2.1        | [Negative] | High       | Semantic          | Always apply; strong semantic filter to remove entire classes of candidates. |
| 4    | 3.3        | [Positive] | Medium     | Deterministic     | As supporting evidence when higher-ranked patterns are inconclusive.         |
| 5    | 4.1        | [Negative] | Low        | Semantic          | As a tie-breaker, especially when choosing between acquired vs. congenital.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 is ranked first** because it identifies a direct structural contradiction to the `causes` relation. If a candidate measures the head, it cannot be caused by it. This is the highest-precision negative signal.
- **Pattern 3.1 is ranked second** as it is the most reliable positive structural pattern, confirming a specific instance of a generalized causal rule encoded in the graph.
- **Pattern 2.1 is ranked third** because it provides a high-confidence semantic exclusion that is broader than Pattern 3.2. It correctly identifies and removes candidates that are ontologically incorrect, like procedures or normal functions.
- **Pattern 3.3 is ranked fourth** as a medium-confidence positive signal. It's useful for increasing confidence but is ranked lower because `affects` is a weaker claim than `causes`, and the signal is not perfectly predictive.
- **Pattern 4.1 is ranked last** because it is a low-confidence heuristic. It is valuable for making fine-grained distinctions between very similar candidates (e.g., `acquired` vs. `congenital` abnormality) but should only be used when stronger signals are not available.