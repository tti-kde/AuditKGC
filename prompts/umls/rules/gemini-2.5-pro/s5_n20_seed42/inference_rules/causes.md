# Relation Analysis: `causes`

## 1. Basic Properties

**Core Meaning:** The Head entity is a causal agent (such as a substance, organism, or material) that brings about the Tail entity, which is typically a pathological condition, dysfunction, or injury.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological Condition

**Signal:** [Positive] — The `causes` relation in this biomedical context links an agent to a negative health outcome, so names indicating pathology are strong evidence.

**Confidence:** [High] — Across all samples, correct tails are consistently described by terms indicating a pathological state or process.

**Verification Type:** [Semantic] — This pattern relies on interpreting the meaning of keywords, not just their presence.

**Verification Query:** Does the Tail entity's name contain keywords indicating a disease, disorder, dysfunction, abnormality, injury, or pathological process?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains one or more of the following substrings: `abnormality`, `dysfunction`, `injury`, `poisoning`, `pathologic`, `disease`, `syndrome`, `neoplastic`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The name contains "disease" and "syndrome", which are explicit indicators of a pathological condition. — Hard Negative contrast: The name `laboratory procedure` does not contain any pathological keywords; it describes an action or method, not a health state.

**Rationale:** This pattern captures the fundamental nature of the effect in a biomedical `causes` relationship. The vast majority of valid Tail entities are types of pathologies, and their names reflect this.

### Pattern 2.2: Tail is a Procedure

**Signal:** [Negative] — A procedure is an action taken by a practitioner, not a biological state caused by an agent like a lipid or virus.

**Confidence:** [High] — This is a reliable disqualifier. Procedures are consistently hard negatives when they appear.

**Verification Type:** [Deterministic] — The presence of the word "procedure" is a clear, unambiguous signal.

**Verification Query:** Does the Tail entity's name contain the word "procedure"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains the substring "procedure".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The name explicitly contains "procedure". — Correct answer contrast: The name `disease or syndrome` does not contain "procedure" and describes a state, not an action.

**Rationale:** This pattern distinguishes between biological effects (correct tails) and human interventions or methods of study (incorrect tails). An agent might be the *subject* of a procedure, but it does not *cause* the procedure itself in the context of this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Common Effect

**Signal:** [Positive] — If a candidate entity is already known to be the effect of many other causes, it is a plausible candidate for being an effect in the current query.

**Confidence:** [High] — Correct Tail entities consistently have many incoming `causes_inv` edges, indicating they are common outcomes in the knowledge graph.

**Verification Type:** [Semantic] — The strength of the signal depends on the number of `causes_inv` edges, which requires interpretation (more is better).

**Verification Query:** Does the Tail have one or more incoming `causes_inv` edges?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one `causes_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): `- causes_inv -> \`bacterium\`` — Hard Negative contrast: The `laboratory procedure` entity dictionary shows its top relations are `measures`, `assesses_effect_of`, and `analyzes`; it has no `causes_inv` edges, indicating it is not typically an effect.

**Rationale:** This pattern leverages the graph structure to identify entities that are ontologically "effects." An entity that is frequently caused by other things is a strong candidate for being a valid Tail for the `causes` relation.

### Pattern 3.2: Pre-existing `affects` Path

**Signal:** [Positive] — The `affects` relation is a broader, related concept; if the Head is already known to affect the Tail, it is a strong candidate for the more specific `causes` relation.

**Confidence:** [Medium] — This is a strong indicator and present in many correct answers, but it can also appear for some hard negatives, suggesting `causes` is a subset of `affects`.

**Verification Type:** [Deterministic] — The existence of the `(Head, affects, Tail)` edge is a binary check.

**Verification Query:** Does an edge `(Head, affects, Tail)` already exist in the graph?

**Where to Check:** The Head's neighbor list for an outgoing `affects` edge to the Tail.

**Accept if:** An `(Head, affects, Tail)` edge exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome` in query `(lipid, causes, ?)`): The sample data notes "Existing relations with Head: [affects]". — Hard Negative contrast: For the same query, the hard negative `acquired abnormality` has no existing relations listed with the head `lipid`.

**Rationale:** The `affects` relationship indicates a known interaction between the Head and Tail. This pre-existing link makes a causal relationship much more plausible than for a candidate with no prior known interaction.

### Pattern 3.3: Tail is a Procedure that Measures/Analyzes Head

**Signal:** [Negative] — This indicates the Tail is a tool for investigating the Head, which is the inverse of the required causal relationship.

**Confidence:** [High] — This is a highly precise disqualifying pattern. If the Tail analyzes the Head, it cannot be an effect of the Head.

**Verification Type:** [Deterministic] — The existence of these specific edges is a clear, observable signal.

**Verification Query:** Does an edge `(Tail, measures, Head)`, `(Tail, analyzes, Head)`, or `(Tail, assesses_effect_of, Head)` exist in the graph?

**Where to Check:** The Head's neighbor list for incoming edges `measures_inv`, `analyzes_inv`, or `assesses_effect_of_inv` from the Tail.

**Accept if:** The Head has an existing relation with the Tail of type `measures_inv`, `analyzes_inv`, or `assesses_effect_of_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure` in query `(lipid, causes, ?)`): The sample data shows "Existing relations with Head: [analyzes_inv, assesses_effect_of_inv, measures_inv]". — Correct answer contrast: The correct answer `disease or syndrome` does not have this type of relationship with `lipid`; its existing relation is `affects`.

**Rationale:** This pattern identifies a specific, incorrect relationship type that can be confused with `causes` by models that only consider proximity. It provides a clear structural basis for exclusion, complementing the textual Pattern 2.2.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent Causes Pathological State

**Signal:** [Positive] — This pattern enforces the core domain semantics of a biomedical causal relationship.

**Confidence:** [High] — This principle is fundamental to pathophysiology and toxicology.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Head entity an agent (e.g., a substance, organism, physical force) and is the Tail entity a pathological state or process (e.g., a disease, dysfunction, injury)?

**Where to Apply:** The entity names and definitions, interpreted through the lens of general biomedical and ontological principles.

**Accept if:** The Head can be classified as a causal agent and the Tail can be classified as a pathological outcome.

**Concrete Example:**
- For `[Positive]`: Principle: "Causal agents like chemicals, microorganisms, or physical materials can lead to pathological outcomes in an organism." — Correct answer type: A `virus` (an agent) is known to cause a `disease or syndrome` (a pathological outcome). This aligns with the fundamental model of infectious disease. — Hard Negative contrast: A `lipid` (an agent) does not cause a `laboratory procedure` (an investigative action). A procedure is something performed *by* a human agent *on* a system; it is not a state *of* the system caused by a substance.

**Rationale:** This pattern provides a semantic fallback when textual or structural signals are sparse or ambiguous. It ensures that inferred relations adhere to the basic ontological categories of cause (agent) and effect (pathological state) that are expected in this domain.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative]            | [High]     | [Deterministic]   | To exclude candidates that are procedures for analyzing the Head.           |
| 2    | 2.2        | [Negative]            | [High]     | [Deterministic]   | To exclude candidates whose names identify them as procedures.             |
| 3    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | To strongly favor candidates that the Head is already known to `affects`.  |
| 4    | 3.1        | [Positive]            | [High]     | [Semantic]        | To favor candidates that are known to be common effects of other causes.   |
| 5    | 2.1        | [Positive]            | [High]     | [Semantic]        | To favor candidates whose names indicate a pathological condition.          |
| 6    | 4.1        | [Positive]            | [High]     | [Semantic]        | As a general semantic check when other signals are weak or conflicting.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.3, 2.2):** These are highly precise, deterministic negative patterns. They identify and exclude candidates that represent a fundamentally incorrect relationship type (procedures/tools vs. effects). They are ranked first to quickly prune the search space.
- **Rank 3 (3.2):** This is the most precise positive pattern because it relies on a specific, pre-existing edge between the query's Head and the candidate Tail (`affects`). This indicates a direct, known relationship.
- **Rank 4 & 5 (3.1, 2.1):** These patterns are slightly less precise as they evaluate the candidate Tail in isolation from the Head. They are excellent for identifying the correct *type* of entity (a pathological state/common effect) but don't confirm the specific link to the Head. The structural pattern (3.1) is ranked slightly higher than the textual one (2.1) as it is based on demonstrated causal links in the graph, which may be more reliable than name-based heuristics.
- **Rank 6 (4.1):** The General Knowledge pattern is ranked last. It serves as a valuable semantic backstop to ensure the fundamental logic of the relationship holds, especially for new or sparsely connected entities where other signals might fail.