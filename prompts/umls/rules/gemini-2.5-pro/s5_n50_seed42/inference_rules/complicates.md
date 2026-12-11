# Relation Analysis: `complicates`

## 1. Basic Properties

**Core Meaning:** The Head, which can be a condition, substance, or procedure, introduces a new problem or worsens an existing one, represented by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological Condition

**Signal:** [Positive] — The `complicates` relation describes a negative health outcome, so the Tail must be a pathological state like a disease, disorder, or abnormality.

**Confidence:** [Medium] — This is a strong indicator, but some hard negatives can also be pathological conditions, so it's not perfectly discriminative on its own.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to determine if it represents a pathological state versus a normal function or abstract concept.

**Verification Query:** Does the Tail's name or definition describe it as a disease, disorder, syndrome, abnormality, dysfunction, injury, or pathological process?

**Where to Look:** The Tail's entity name and its full definition text.

**Accept if:** The name contains keywords like "abnormality", "dysfunction", "disease", "syndrome", "injury", "poisoning", "process" (in a neoplastic context), or the definition describes an abnormal or pathological state.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): "A neoplasm is a type of abnormal and excessive growth, called neoplasia, of tissue." — Hard Negative contrast: The hard negative `biologic function` is described as a "signaling molecule involved in many physiological and..." which refers to a normal, not pathological, function.

### Pattern 2.2: Tail is Not a Normal Function, Procedure, or Finding

**Signal:** [Negative] — This pattern disqualifies candidates that are normal functions, procedures, or abstract concepts, as a complication must be a concrete pathological state.

**Confidence:** [High] — This is a very reliable way to filter out common types of incorrect candidates that are ontologically incompatible with being a "complication".

**Verification Type:** [Semantic] — Requires interpreting the candidate's role (e.g., is it a normal process, an action, or an observation?).

**Verification Query:** Does the Tail's name or definition identify it as a normal biological function/process, a diagnostic/therapeutic procedure, or an abstract finding/symptom?

**Where to Look:** The Tail's entity name and its full definition text.

**Accept if:** The candidate is described as a normal function (e.g., "cell function", "physiologic function"), a procedure (e.g., "diagnostic procedure"), or an abstract observation (e.g., "finding", "sign or symptom").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Correct answer contrast: Correct answers like `injury or poisoning` are defined as pathological states ("Diseases of the Digestive System..."), not procedures or normal functions.

---

## 3. Structural Patterns

### Pattern 3.1: Disallow Reflexive Relation

**Signal:** [Negative] — An entity cannot complicate itself; the relation requires two distinct entities.

**Confidence:** [High] — This is a deterministic logical constraint that should always hold.

**Verification Type:** [Deterministic] — This is a simple string comparison of the Head and Tail entity names.

**Verification Query:** Is the Tail entity the same as the Head entity?

**Where to Check:** The names of the Head and Tail entities.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell or molecular dysfunction`): In the query `(cell or molecular dysfunction, complicates, ?)`, this candidate is identical to the head. — Correct answer contrast: All correct answers, such as `congenital abnormality`, are distinct entities from the head.

### Pattern 3.2: Inverse Relation Exists

**Signal:** [Positive] — The existence of a `complicates_inv` edge from the Tail to the Head is direct structural evidence of the `complicates` relationship.

**Confidence:** [High] — This is a very strong, explicit signal when present, as it represents the same fact from the opposite direction.

**Verification Type:** [Deterministic] — This involves a direct lookup for a specific edge in the graph.

**Verification Query:** Does the Tail entity have a `complicates_inv` edge pointing to the Head entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- complicates_inv -> \`Head_entity_name\`` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`experimental model of disease`): In the query `(cell or molecular dysfunction, complicates, ?)`, the dictionary entry for `experimental model of disease` contains the edge `- complicates_inv -> \`cell or molecular dysfunction\``. — Hard Negative contrast: The dictionary entry for the hard negative `finding` does not contain a `complicates_inv` edge to `cell or molecular dysfunction`.

### Pattern 3.3: Head Causes Tail

**Signal:** [Positive] — If the Head is known to cause the Tail, it is highly plausible that it also complicates it, as causality is a strong form of complication.

**Confidence:** [High] — The `causes` relation is a strong semantic precursor to `complicates`.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Head and Tail.

**Verification Query:** Does the Head entity have a `causes` edge pointing to the Tail entity?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- causes -> \`Tail_entity_name\`` exists for the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): In the query `(antibiotic, complicates, ?)`, the dictionary entry for `antibiotic` contains the edge `- causes -> \`congenital abnormality\``. — Hard Negative contrast: The dictionary entry for the hard negative `cell function` does not show a `causes` edge from `antibiotic`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Coherence

**Signal:** [Positive] — A complication is often a problem of a similar or logically sequential type to the primary condition.

**Confidence:** [Medium] — This pattern helps resolve ambiguity when direct signals are absent, but requires domain knowledge and is less precise than structural or keyword-based patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, are the Head and Tail entities from closely related ontological classes (e.g., both are structural abnormalities), or do they represent a plausible primary-secondary problem sequence?

**Where to Apply:** The high-level types of the Head and Tail entities, as inferred from their names and definitions.

**Accept if:** The Head and Tail share a high-level classification (e.g., both are 'abnormalities') or represent a standard progression where the Head type is known to lead to the Tail type (e.g., a 'substance' complicating a 'physiologic function').

**Concrete Example:**
- For `[Positive]`: Principle: "A specific type of medical problem often complicates another problem of a similar type." — Correct answer type: For the query `(anatomical abnormality, complicates, ?)`, the correct answer `congenital abnormality` is also a type of structural abnormality, indicating ontological coherence. — Hard Negative contrast: A candidate like `disease or syndrome` is a much broader category that includes non-structural issues, making it a less specific and thus less likely direct complication compared to another specific abnormality.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate invalid reflexive candidates.              |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to filter out entire classes of invalid candidates (functions, procedures, findings). |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | A primary, high-precision signal for confirming a candidate.               |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Another primary, high-precision signal based on a closely related relation. |
| 5    | 2.1        | [Positive] | [Medium]   | [Semantic]        | A general check for candidate validity; good coverage but less precise.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to resolve ambiguity between similarly plausible candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **1. Pattern 3.1 (Disallow Reflexive Relation):** Ranked first because it is a simple, absolute logical constraint. It is the most precise filter.
- **2. Pattern 2.2 (Tail is Not a Normal Function...):** Ranked second as it is a highly precise negative filter that disqualifies broad categories of common hard negatives based on their fundamental type, which is a strong disqualifier for being a "complication".
- **3. Pattern 3.2 (Inverse Relation Exists):** Ranked third, this is the strongest positive signal. The explicit `complicates_inv` edge is direct evidence. It is ranked after the negative filters for efficiency.
- **4. Pattern 3.3 (Head Causes Tail):** Ranked fourth, the `causes` relation is a powerful proxy for `complicates`, making this a very high-precision positive pattern.
- **5. Pattern 2.1 (Tail is a Pathological Condition):** Ranked fifth, this positive textual pattern provides broad coverage by ensuring the candidate is of the correct general type (a negative health state). It is less precise than the structural patterns, as some hard negatives may also be pathological.
- **6. Pattern 4.1 (Ontological Coherence):** Ranked last, this pattern provides a semantic fallback for fine-grained distinctions when more direct evidence is unavailable or insufficient to distinguish between multiple valid-seeming candidates.