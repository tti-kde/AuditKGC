# Relation Analysis: `uses_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an actor (a group, organization, or procedure) that makes use of the Head entity, which is typically a tool, substance, device, or conceptual product. This is the inverse of the `uses` relation, so `(Tail, uses, Head)` is the underlying fact.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Tail Produces Head

**Signal:** [Positive] — An entity (like a group or organization) that produces a conceptual product or object is very often a user of it as well.

**Confidence:** [High] — This pattern is frequently observed in correct answers where the Tail is a group/organization and the Head is a conceptual product, indicating a strong correlation.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does the Head have a `produces_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list for a `produces_inv` edge.

**Accept if:** An edge `(Head, produces_inv, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group`): In the query `(classification, uses_inv, ?)`, the `classification` entity dictionary shows `- produces_inv -> family group`. — Hard Negative contrast: In Sample 2, `(manufactured object, uses_inv, ?)`, the correct answer `therapeutic or preventive procedure` does not have a `produces_inv` link from `manufactured object`, showing this pattern is a strong positive signal when present but does not cover all cases.

**Rationale:** The act of producing a concept, law, or classification implies a deep familiarity and subsequent use by the producing group. This structural shortcut often co-occurs with the `uses` relation.

### Pattern 3.2: Tail Analyzes Head

**Signal:** [Positive] — A procedure that measures, analyzes, or assesses the effect of a substance is, by definition, "using" that substance as part of the procedure.

**Confidence:** [High] — This is a very strong semantic link that is highly precise. If a procedure analyzes a substance, it is using it.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edges in the graph.

**Verification Query:** Does the Head have an edge of type `measures_inv`, `analyzes_inv`, or `assesses_effect_of_inv` pointing to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** An edge `(Head, R, Tail)` exists, where R is one of `measures_inv`, `analyzes_inv`, or `assesses_effect_of_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): For the query `(antibiotic, uses_inv, ?)`, the `antibiotic` entity dictionary shows `- analyzes_inv -> diagnostic procedure`, `- assesses_effect_of_inv -> diagnostic procedure`, and `- measures_inv -> diagnostic procedure`. — Hard Negative contrast: For the same query, `laboratory procedure` is a hard negative. The `antibiotic` entity dictionary does not list any of these inverse relations pointing to `laboratory procedure`.

**Rationale:** These analytical relations (`measures`, `analyzes`, `assesses_effect_of`) are specific sub-types of the more general `uses` relation in a procedural context. Their presence is a highly reliable indicator.

### Pattern 3.3: Head Causes Tail

**Signal:** [Negative] — If the Head entity causes the Tail entity (e.g., a drug causes a condition), it is semantically inconsistent with the Tail "using" the Head.

**Confidence:** [High] — The `causes` relation implies a different, and often contrary, semantic role compared to being used by. An effect does not use its cause.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does the Head have a `causes` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** An edge `(Head, causes, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): For the query `(clinical drug, uses_inv, ?)`, the `clinical drug` entity dictionary shows `- causes -> pathologic function`. — Correct answer contrast: For the same query, `patient or disabled group` is a correct answer. The `clinical drug` dictionary does not show a `causes` edge to `patient or disabled group`.

**Rationale:** This pattern identifies a clear semantic clash. An entity that is an effect of the Head cannot simultaneously be an actor that uses the Head. This is a reliable disqualifier.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor-Resource Type Match

**Signal:** [Positive] — This pattern captures the core semantics of the `uses` relation: an actor entity uses a resource entity.

**Confidence:** [Medium] — This is a fundamental semantic check that is broadly applicable, but less precise than specific structural patterns as many entities can be actors. It is most useful when structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, can the Tail be considered an "actor" (e.g., a group, organization, procedure, activity) and the Head a "resource" (e.g., a tool, substance, concept, device)?

**Where to Apply:** Entity names and definitions, to infer the role of the Head and Tail.

**Accept if:** The Tail can be classified as an actor and the Head as a resource based on general knowledge of the domain.

**Concrete Example:**
- For `[Positive]`: Principle: "Actors use resources" is the underlying model for the `uses` relation. — Correct answer type: For `(manufactured object, uses_inv, ?)`, a correct answer like `therapeutic or preventive procedure` is an "activity" (actor) which can logically use a `manufactured object` (resource). — Hard Negative contrast: For `(clinical drug, uses_inv, ?)`, the hard negative `pathologic function` is a process, but not an intentional actor that "uses" things. This role mismatch makes it a poor candidate.

**Rationale:** This pattern provides a semantic fallback by checking if the candidate Tail and query Head fit the fundamental actor-resource model of the `uses` relation. It helps filter out candidates that are semantically nonsensical even if they are structurally close.

### Pattern 4.2: Clinical Application Preference

**Signal:** [Positive] — In a biomedical context, entities related to direct patient care (diagnosis, treatment) are often more plausible actors for using medical resources than general research entities.

**Confidence:** [Low] — This is a domain-specific heuristic for tie-breaking and may not hold universally, but it explains the distinction between some correct answers and hard negatives in the samples.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity's name or definition indicate a primary role in clinical healthcare, diagnosis, or therapy, as opposed to general research?

**Where to Apply:** Entity names and definitions, looking for keywords that indicate clinical vs. research focus.

**Accept if:** The Tail is an activity/procedure with a clear clinical or therapeutic application (e.g., contains 'diagnostic', 'therapeutic', 'health care', 'patient').

**Concrete Example:**
- For `[Positive]`: Principle: The knowledge graph appears to prioritize clinical applications for the `uses` relation. — Correct answer type: For `(antibiotic, uses_inv, ?)`, `diagnostic procedure` is a correct answer because it's a core part of the clinical workflow where an antibiotic might be used (e.g., for sensitivity testing). — Hard Negative contrast: `laboratory procedure` is a hard negative in the same query. While it might also use an antibiotic, its scope is broader and less specifically clinical than `diagnostic procedure`, making it a less likely answer in this specific context.

**Rationale:** This pattern captures a subtle ontological bias in the dataset. When multiple procedures could plausibly use a resource, the one with the more direct clinical application is often the intended answer. This serves as a useful tie-breaker.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | Negative | High       | Deterministic     | Always apply first to disqualify candidates with a conflicting `causes` relation. |
| 2    | 3.2        | Positive | High       | Deterministic     | Apply to identify procedures that analyze/measure the Head.                |
| 3    | 3.1        | Positive | High       | Deterministic     | Apply to identify groups/organizations that produce (and thus use) the Head. |
| 4    | 4.1        | Positive | Medium     | Semantic          | Apply as a general semantic check, especially if structural patterns fail. |
| 5    | 4.2        | Positive | Low        | Semantic          | Use as a tie-breaker between similar procedural or activity candidates.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.3** is ranked first because it is a high-confidence negative filter. Disqualifying semantically inconsistent candidates early is highly efficient.
- **Pattern 3.2** is ranked second as it's a very high-precision, deterministic signal. The link between "analyzing" and "using" is almost definitional for procedural entities.
- **Pattern 3.1** is ranked third. It is also a high-confidence structural signal, but slightly less general than 3.2 as it applies mainly to group entities and conceptual products.
- **Pattern 4.1** is ranked fourth as the main semantic fallback. It ensures the basic actor-resource roles are respected when more specific structural evidence is unavailable. Its confidence is lower due to its breadth.
- **Pattern 4.2** is ranked last. It is a low-confidence heuristic useful for fine-grained distinctions in a specific domain (clinical vs. research), making it suitable only as a final tie-breaker.