# Relation Analysis: `result_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is an effect, outcome, or consequence of the Tail entity; this implies the Tail is a cause, origin, or preceding process that leads to the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Cause Keywords

**Signal:** [Positive] — This is a positive signal because effects in a biomedical context are frequently the result of pathological processes, abnormalities, or injuries.

**Confidence:** [Medium] — This pattern identifies a large class of valid causes, but not all causes are pathological (e.g., normal functions can result from other normal functions), and some entities with these keywords can appear as hard negatives if the specific causal link is incorrect.

**Verification Type:** [Deterministic] — This is a check for the presence of specific keywords in the entity name.

**Verification Query:** Does the Candidate's name contain any of the following keywords: "abnormality", "dysfunction", "pathologic", "disease", "syndrome", "neoplastic", "injury", or "poisoning"?

**Where to Look:** The Candidate entity name.

**Accept if:** The Candidate's name contains one or more of the keywords from the list.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): The name contains "abnormality". — Hard Negative contrast: The name of the hard negative `physiologic function` does not contain any of the specified pathological keywords.

**Rationale:** In biomedical knowledge graphs, many `result_of` relationships describe how a normal state is altered by a pathological event. An entity representing a disease, dysfunction, or injury is therefore a plausible cause (Tail) for a resulting state (Head). This pattern captures this common causal theme.

---

## 3. Structural Patterns

### Pattern 3.1: Manifestation Of (Negative Signal)

**Signal:** [Negative] — This is a negative signal because if the Candidate is a manifestation of the Head, the causal direction is reversed; the Head (a state or dysfunction) causes the Candidate (a behavior or symptom).

**Confidence:** [High] — The `manifestation_of` relation has a clear and opposing causal implication to `result_of`, making it a strong disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, directed edge in the graph.

**Verification Query:** Does an edge `(Candidate, manifestation_of, Head)` exist in the graph?

**Where to Check:** The outgoing edges from the Candidate entity.

**Accept if:** The Candidate has an outgoing `manifestation_of` edge pointing to the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): `- manifestation_of -> \`mental or behavioral dysfunction\`` (from `behavior` dictionary) — Correct answer contrast: For the query `(mental or behavioral dysfunction, result_of, ?)`, the correct answer `anatomical abnormality` does not have an outgoing `manifestation_of` edge to the head. Instead, it has an incoming one (`manifestation_of_inv`), which does not trigger this negative pattern.

**Rationale:** The relationship `(A, manifestation_of, B)` implies that A is a symptom or observable sign of the underlying condition B. This means B causes A. Therefore, if we see `(Candidate, manifestation_of, Head)`, it implies `(Head, causes, Candidate)`, which is the opposite of the queried `(Head, result_of, Candidate)` relationship.

### Pattern 3.2: Location Link

**Signal:** [Positive] — This is a positive signal because if the Head is a location/region and the Candidate is a process located within it, the state of the location can be a result of that process.

**Confidence:** [High] — This pattern is highly precise for its specific scope (when the Head is a location). The co-location of a process strongly suggests a potential for influence.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, directed edge in the graph.

**Verification Query:** Does an edge `(Head, location_of, Candidate)` exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an outgoing `location_of` edge pointing to the Candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental process`): In the query `(body location or region, result_of, ?)`, the Head's dictionary shows `- location_of -> \`mental process\``. — Hard Negative contrast: For the same query, the hard negative `natural phenomenon or process` is not a neighbor of `body location or region` via the `location_of` relation.

**Rationale:** This pattern applies to cases where the Head is a spatial concept (like a body region). If a process (the Candidate) is explicitly located in that region, it is plausible that the state or perception of that region is a result of the process (e.g., phantom limb pain is a perception of a `body location or region` that is the `result_of` a `mental process`).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Diagnostic/Measurement Process

**Signal:** [Negative] — This is a negative signal because a procedure that observes or measures a state does not cause that state to exist.

**Confidence:** [High] — The distinction between a causal process and an observational one is fundamental. A diagnostic test reveals a result; it does not create it.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Candidate an activity primarily for observing, measuring, or diagnosing, rather than causing a physical or biological change?

**Where to Apply:** The Candidate's name and definition, to determine its fundamental purpose (causal vs. observational).

**Accept if:** The Candidate is identified as a procedure for measurement, analysis, or diagnosis.

**Concrete Example:**
- For `[Negative]`: Principle: "Observational or diagnostic actions do not cause the phenomena they observe." — Hard Negative type: `diagnostic procedure` (from Sample 1) is defined as "the process of determining which disease or condition explains a person's symptoms". This is an act of observation and determination, not causation. — Correct answer contrast: A `therapeutic or preventive procedure` (a correct answer in Sample 4) is designed to cause a change in the body, and can have unintended side effects, which are valid `result_of` relationships.

**Rationale:** The `result_of` relation implies causality. Diagnostic, laboratory, and measurement procedures are, by their nature, observational. They are used to discover or quantify an existing state (the Head), not to bring it about. This pattern uses domain knowledge to exclude candidates that have a non-causal relationship with the Head.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates with a reverse-causal relationship. |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates that are observational/diagnostic procedures.    |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply when the Head is a location-based entity; provides strong evidence.  |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Apply as a general scoring signal when stronger patterns do not fire.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Manifestation Of)** is ranked first because it is a high-confidence, deterministic negative signal based on a structurally explicit reverse-causal relationship. It is excellent for reliably pruning incorrect candidates.
- **Pattern 4.1 (Diagnostic/Measurement Process)** is ranked second. It is also a high-confidence negative signal. While semantic, the distinction between causal and observational procedures is a very reliable domain principle for disqualifying candidates.
- **Pattern 3.2 (Location Link)** is ranked third. It is a high-confidence positive signal, but its application is limited to specific types of Head entities (locations). When it applies, it is a very strong indicator.
- **Pattern 2.1 (Pathological Cause Keywords)** is ranked last. It provides broad, positive evidence by identifying a common theme (pathology as a cause), but its precision is lower than the other patterns, making it best used as a general scoring mechanism rather than a definitive rule.