# Relation Analysis: `assesses_effect_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a procedure or method used to determine the impact or influence of the Tail entity.

---

## 2. Textual Patterns

N/A

**Rationale:** The names and descriptions of candidate entities are not sufficiently discriminative. Both correct answers and hard negatives are types of chemicals, substances, or biological functions (e.g., `antibiotic` vs. `lipid`, `molecular function` vs. `genetic function`). Simple keyword matching on names or definitions fails to distinguish between them, as they belong to the same semantic categories and share similar descriptive language. The core signal for this relation is structural and semantic, not lexical.

---

## 3. Structural Patterns

### Pattern 3.1: Assessed by a Known Sub-Procedure

**Signal:** [Positive] — This pattern suggests the assessment is inherited up a procedural hierarchy, which is a strong logical inference.

**Confidence:** [High] — This pattern represents a specific compositional relationship (`Y` is a method for `Head`, and `Y` assesses `Tail`), making it a strong predictor when the structure exists.

**Verification Type:** [Deterministic] — This pattern relies on the explicit existence of a two-hop path in the graph, which is a binary check.

**Verification Query:** Does the Tail candidate have an incoming `assesses_effect_of` edge from any entity `Y` which, in turn, has an outgoing `method_of` edge to the Head entity?

**Where to Check:** Check the neighbors of the Tail candidate for an `assesses_effect_of_inv` edge to an intermediate entity `Y`. Then, check the neighbors of `Y` for a `method_of` edge to the Head.

**Accept if:** A path `Head <- method_of <- Y -> assesses_effect_of -> Tail` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `laboratory procedure` has a `method_of -> \`diagnostic procedure\`` edge, and `antibiotic` has an `assesses_effect_of_inv -> \`laboratory procedure\`` edge. This completes the path for the query `(diagnostic procedure, assesses_effect_of, antibiotic)`. — Hard Negative contrast: For the hard negative `element ion or isotope`, there is no `assesses_effect_of_inv` edge from `laboratory procedure`, so the path does not exist.

**Rationale:** This pattern identifies that the effect of the Tail is assessed by a more specific procedure (`Y`) which is a known method for the general procedure (`Head`). This hierarchical evidence is a strong indicator. This pattern is particularly effective for heads like `diagnostic procedure` that have more specific `method_of` children like `laboratory procedure`.

### Pattern 3.2: Known to be Assessed by a Procedure

**Signal:** [Positive] — If a candidate is known to be the object of an assessment procedure elsewhere in the graph, it is a plausible candidate for the current query.

**Confidence:** [Medium] — This pattern confirms the candidate is of the correct "type" to be assessed, but it doesn't guarantee its relevance to the *specific* Head procedure in the query.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge type connected to the candidate.

**Verification Query:** Does the Tail candidate have an incoming `assesses_effect_of` edge from any other entity in the graph?

**Where to Check:** The Tail candidate's neighbor list for any `assesses_effect_of_inv` edges.

**Accept if:** The Tail candidate has at least one `assesses_effect_of_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`carbohydrate`): `- assesses_effect_of_inv -> \`laboratory procedure\`` — Hard Negative contrast: The hard negative `genetic function` (from Sample 2) has no `assesses_effect_of_inv` edges in its neighbor list, indicating it's not typically an object of this relation.

**Rationale:** This pattern acts as a strong type filter. Entities whose effects are assessed are a specific class of nodes in the graph. Verifying that a candidate belongs to this class is a good positive signal, even if the assessing procedure is not the specific Head in the query. It effectively filters out entities that are never assessed.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Diagnostic Intervention vs. Fundamental Component

**Signal:** [Positive] — This pattern uses domain knowledge to distinguish between external agents relevant to diagnosis and fundamental components whose levels are merely measured.

**Confidence:** [Medium] — This relies on a semantic interpretation of the entity's role in a biomedical context, which is reliable but less absolute than a structural pattern.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail candidate an external agent, intervention, or pathological process whose effect is clinically diagnosed, rather than a fundamental biological component whose baseline level is simply measured as a biomarker?

**Where to Apply:** Apply when the Head is a clinical procedure like `diagnostic procedure`. Consider the Tail's typical role in medicine.

**Accept if:** The Tail is typically considered an external agent (e.g., drug, poison, material) or a distinct process, not a standard, essential building block of a healthy system.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures assess the effects of interventions or pathological changes, not the effects of baseline components." — Correct answer type: `antibiotic` is an external agent introduced to the body to create an effect. `indicator reagent or diagnostic aid` is an external tool used for diagnosis. — Hard Negative contrast: `lipid` and `vitamin` are fundamental components of the body. A diagnostic procedure measures their *levels* as biomarkers for disease, but does not "assess the effect of" the lipid itself in a clinical context. That is a basic research question.

**Rationale:** This pattern captures the crucial semantic distinction between clinical diagnosis and basic research. A `diagnostic procedure` is concerned with the effects of things that cause or treat a condition. A `laboratory procedure` (as in basic research) can assess the effect of anything, including fundamental components like lipids or enzymes. This explains why `lipid` is a hard negative for `diagnostic procedure` but a correct answer for `laboratory procedure`.

### Pattern 4.2: Appropriate Granularity of Function

**Signal:** [Positive] — This pattern ensures the Tail function is at a level of abstraction that can be plausibly studied by the Head procedure.

**Confidence:** [Low] — The concept of "granularity" is subjective, but it provides a useful heuristic for discriminating between similar "function" entities.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail candidate a specific, concrete function (e.g., molecular, cellular) that can be directly observed by a procedure, rather than a high-level, systemic function that is an emergent property of many smaller functions?

**Where to Apply:** Apply when the Tail is a "function" type entity and the Head is a specific procedure (e.g., `laboratory procedure`).

**Accept if:** The Tail describes a function at a molecular, cellular, or tissue-specific level.

**Concrete Example:**
- For `[Positive]`: Principle: "Laboratory procedures directly measure concrete, lower-level functions rather than abstract, high-level ones." — Correct answer type: `molecular function` and `cell function` are concrete processes that can be observed and measured in a lab setting. — Hard Negative contrast: `physiologic function` and `genetic function` are very broad, high-level concepts. A lab procedure assesses a specific molecular function *as part of* investigating genetic or physiologic function, but it does not assess the entire high-level function directly.

**Rationale:** This pattern addresses the ambiguity between different "function" entities. A specific `laboratory procedure`, especially one described for pathology, operates at a certain level of biological organization. It can directly assess what happens at the molecular or cellular level, making tails like `molecular function` good candidates. Higher-level concepts like `physiologic function` are too abstract to be assessed by a single procedure, making them less likely candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | --------------------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | When the Head is part of a `method_of` hierarchy (e.g., `diagnostic procedure`).                          |
| 2    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | Always, as a strong indicator of candidate suitability.                                                     |
| 3    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | When the Head is a clinical procedure, to distinguish interventions from fundamental components.           |
| 4    | 4.2        | [Positive]            | [Low]      | [Semantic]        | When candidates are "function" types, to filter by granularity.                                           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it represents a direct, logical inference based on a specific hierarchical structure in the graph. When it applies, its precision is very high.
- **Pattern 3.2 is ranked second** as it is a highly effective structural filter that confirms the candidate is the correct "type" of entity for this relation. It has broader coverage than 3.1 but is less specific to the query Head.
- **Pattern 4.1 is ranked third** because it is the most critical pattern for resolving the ambiguity between the sample cases. It requires semantic reasoning but provides the necessary domain context that structural patterns alone lack, explaining why an entity can be a correct answer for one procedure but not another.
- **Pattern 4.2 is ranked last** as it is a more subtle semantic filter that applies to a subset of candidates (functions). It is useful for fine-grained distinctions but has lower confidence and applicability than the other patterns.