# Relation Analysis: `analyzes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a substance, object, or entity that is analyzed by the Tail, which is a procedure or method. This is the inverse of the `analyzes` relation, so `(Head, analyzes_inv, Tail)` is equivalent to `(Tail, analyzes, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Process or Procedure

**Signal:** [Positive] — The relation requires the Tail to be an action or process that can perform analysis on the Head.

**Confidence:** [High] — This is a fundamental type constraint for the agent (Tail) in an `analyzes` relationship. Entities that are not processes or procedures are logically invalid candidates.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and/or definition to determine its type, as there isn't a single keyword for all cases.

**Verification Query:** Does the Tail entity's name or definition indicate it is a process, procedure, method, or activity?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains words like "procedure", "activity", "technique", or its definition describes it as a process.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "The name contains the word 'procedure', identifying it as a process." — Hard Negative contrast: "The name `clinical drug` identifies a substance/object, not a process."

**Rationale:** The subject of the verb "to analyze" must be an entity capable of performing an action. In this biomedical context, these are procedures, techniques, or activities. This pattern effectively filters out incorrect candidates that are objects, substances, or conditions.

---

## 3. Structural Patterns

### Pattern 3.1: Shared `measures` Relation

**Signal:** [Positive] — A procedure that measures a substance is a specific form of analyzing it.

**Confidence:** [High] — The `measures` relation is a very strong, semantically-related indicator for `analyzes`. The co-occurrence is extremely high and predictive.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `measures` edge pointing to the Head?

**Where to Check:** The outgoing edges from the Tail candidate, or equivalently, the incoming `measures_inv` edges to the Head.

**Accept if:** An edge `(Tail, measures, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): For the query `(steroid, analyzes_inv, ?)`, the `steroid` entity dictionary shows an incoming edge: `- measures_inv -> \`diagnostic procedure\``. This confirms the path `(diagnostic procedure, measures, steroid)`. — Hard Negative contrast: For the same query, the hard negative `clinical drug` has no `measures` relation with `steroid`; the sample data shows an `ingredient_of` relation instead.

**Rationale:** Measuring a substance is a form of analysis. This structural path `Tail -[measures]-> Head` is a strong proxy for the `Tail -[analyzes]-> Head` relation. This pattern is highly reliable for identifying correct candidates.

### Pattern 3.2: Shared `assesses_effect_of` Relation

**Signal:** [Positive] — A procedure that assesses the effect of a substance is another specific form of analysis.

**Confidence:** [High] — Similar to `measures`, the `assesses_effect_of` relation is a strong, semantically-related indicator for `analyzes`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `assesses_effect_of` edge pointing to the Head?

**Where to Check:** The outgoing edges from the Tail candidate, or equivalently, the incoming `assesses_effect_of_inv` edges to the Head.

**Accept if:** An edge `(Tail, assesses_effect_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): For the query `(steroid, analyzes_inv, ?)`, the `steroid` entity dictionary shows an incoming edge: `- assesses_effect_of_inv -> \`laboratory procedure\``. This confirms the path `(laboratory procedure, assesses_effect_of, steroid)`. — Hard Negative contrast: For the same query, the hard negative `professional or occupational group` has no such relation with `steroid`.

**Rationale:** Assessing the effect of a substance inherently involves analyzing that substance or its impact. This structural path `Tail -[assesses_effect_of]-> Head` is a strong proxy for the `Tail -[analyzes]-> Head` relation.

### Pattern 3.3: Shared Downstream Pathology Context

**Signal:** [Positive] — This pattern indicates that the Head and Tail are relevant in the same medical context, which is often a disease or pathology.

**Confidence:** [Low] — This pattern has high recall but low precision; it fires for many correct answers and hard negatives, making it a weak discriminator but a good general relevance signal.

**Verification Type:** [Semantic] — It requires identifying neighbors that belong to the semantic category of "disease" or "pathology".

**Verification Query:** Do the Head and the Tail share a common neighbor that is a type of disease, syndrome, or pathologic function?

**Where to Check:** The 1-hop neighborhoods of the Head and Tail entities.

**Accept if:** There exists an entity `N` (e.g., `disease or syndrome`, `neoplastic process`) such that `(Head, R1, N)` and `(Tail, R2, N)` (or their inverses) both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): For query `(steroid, analyzes_inv, ?)`, `steroid` has an edge `- causes -> \`disease or syndrome\`` and `diagnostic procedure` has an edge `- affects -> \`disease or syndrome\``. They share the neighbor `disease or syndrome`. — Hard Negative contrast: While many top hard negatives also share this feature, a completely unrelated candidate would not. For example, an entity from a different domain would likely not share these specific pathology neighbors.

**Rationale:** The analysis of a substance (Head) by a procedure (Tail) is frequently motivated by a disease or condition (shared neighbor `N`) that the substance is linked to and the procedure is used to diagnose or monitor. This `Head -> N <- Tail` motif establishes a strong contextual relevance.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Diagnostic vs. General Laboratory Context

**Signal:** [Positive] — This pattern helps to distinguish between `diagnostic procedure` and `laboratory procedure` when both are plausible candidates.

**Confidence:** [Medium] — This relies on a nuanced understanding of the Head entity's typical use case, which is not always explicit and requires some domain knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the analysis of the Head entity primarily for diagnosing a patient's condition, or is it for a more general purpose (e.g., forensic, environmental, research)?

**Where to Apply:** The name and common understanding of the Head entity.

**Accept if:** The choice between `diagnostic procedure` and `laboratory procedure` aligns with the Head's typical context. Prefer `diagnostic procedure` for endogenous substances or nutrients linked to deficiency diseases. Prefer `laboratory procedure` for exogenous substances like toxins or for general chemical analysis.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures are aimed at identifying a patient's disease, while laboratory procedures are a broader category including forensic or environmental testing." — Correct answer type: For `(vitamin, analyzes_inv, diagnostic procedure)`, this is a strong fit because vitamin levels are tested to diagnose conditions like deficiencies. — Hard Negative contrast: For `(hazardous or poisonous substance, analyzes_inv, diagnostic procedure)`, this is a weaker fit. The primary task is identifying an external agent in a lab, which is the core of a `laboratory procedure`, making `diagnostic procedure` a less precise choice.

**Rationale:** This pattern captures the subtle semantic difference between "diagnostic" (patient- and disease-focused) and "laboratory" (method-focused) procedures. This distinction is crucial for resolving ambiguity between these two very similar and structurally connected candidates, as seen in the contrast between Sample 1 (vitamin) and Sample 5 (poison).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | High       | Semantic          | Always; as a primary filter to ensure the candidate is a valid type (a process). |
| 2    | 3.1        | [Positive] | High       | Deterministic     | When candidate is a valid type; strongest positive structural signal.      |
| 3    | 3.2        | [Positive] | High       | Deterministic     | When candidate is a valid type; strong positive structural signal.         |
| 4    | 4.1        | [Positive] | Medium     | Semantic          | As a tie-breaker between `diagnostic procedure` and `laboratory procedure`.    |
| 5    | 3.3        | [Positive] | Low        | Semantic          | As a general relevance check or weak confirmation signal.                  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it enforces a fundamental type constraint. A candidate that is not a process or procedure is fundamentally incorrect, making this a highly precise filter.
- **Patterns 3.1 and 3.2** are ranked next. They are deterministic and represent extremely strong evidence (`measures` and `assesses_effect_of` are specific types of analysis). They are ranked below 2.1 because they are only meaningful to check if the candidate is a valid type.
- **Pattern 4.1** is ranked fourth because it is the designated tie-breaker for the most difficult cases observed in the data (distinguishing `diagnostic` vs. `laboratory` procedures). It is ranked below the structural patterns because it is semantic and requires external knowledge, making it less certain.
- **Pattern 3.3** is ranked last because it is the least discriminative. While it confirms contextual relevance, it often fires for both correct answers and top hard negatives, making it a poor primary signal but a useful check for overall plausibility.