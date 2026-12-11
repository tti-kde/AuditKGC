# Relation Analysis: `diagnoses_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a method, tool, substance, observation, or professional group used to diagnose the Head entity, which is a medical condition.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Diagnostic Tool or Process

**Signal:** [Positive] — The pattern firing indicates the Tail's function is aligned with the act of diagnosis.

**Confidence:** [High] — The presence of explicit diagnostic terminology is a very strong indicator of the entity's role.

**Verification Type:** [Semantic] — This requires interpreting the meaning of keywords within the context of the definition.

**Verification Query:** Does the Tail's name or definition contain keywords related to diagnosis, such as 'diagnosis', 'diagnostic', 'analysis', 'assessment', 'symptom', 'sign', or 'procedure'?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains one or more of the specified keywords indicating a diagnostic function.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical **diagnosis** (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: The definition for `antibiotic` focuses on "fighting bacterial infections," which is treatment, not diagnosis.

**Rationale:** Entities whose primary purpose is diagnosis are often described using specific, unambiguous terms. This pattern captures the most direct textual evidence of a candidate's suitability.

### Pattern 2.2: Tail is Explicitly for Treatment or Prevention

**Signal:** [Negative] — The pattern firing indicates the Tail's primary function is therapeutic or preventive, which is distinct from diagnosis.

**Confidence:** [High] — Explicit terms like "therapeutic" or "preventive" create a strong semantic opposition to the "diagnoses" relation.

**Verification Type:** [Semantic] — This requires interpreting keywords that define the entity's purpose as non-diagnostic.

**Verification Query:** Does the Tail's name or definition contain keywords that explicitly state a therapeutic or preventive purpose, such as 'therapeutic', 'preventive', 'treats', 'fighting', or 'antibiotic'?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains one or more keywords indicating a primary role in treatment or prevention.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): The entity name itself contains "**therapeutic**" and "**preventive**". — Correct answer contrast: The name `diagnostic procedure` contains no such terms, and its definition is focused on "determining which disease or condition".

**Rationale:** While some diagnostic tools can be used during therapy (and vice-versa), entities explicitly defined by their therapeutic or preventive role are poor candidates for a primary diagnostic relationship. This pattern effectively filters out candidates whose core function is treatment.

### Pattern 2.3: Tail is a Result, Not a Process

**Signal:** [Negative] — The pattern firing indicates the Tail is the output of a diagnostic process, not the process itself.

**Confidence:** [High] — The distinction between a process and its result is fundamental. The `diagnoses` relation describes the process.

**Verification Type:** [Semantic] — This requires understanding the conceptual difference between a "procedure" and a "result" from the entity's name or description.

**Verification Query:** Does the Tail's name or definition identify it as a 'result' or 'finding'?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The name or description contains words like "result" or "finding".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory or test result`): The entity name explicitly includes the word "**result**". — Correct answer contrast: The name of the correct answer `laboratory procedure` explicitly identifies it as a "**procedure**" (a process).

**Rationale:** Knowledge graphs often contain distinct entities for a process and its outcome. Models can confuse these due to high semantic similarity. This pattern uses explicit naming conventions to disqualify entities that represent the result of a diagnosis rather than the act of diagnosing.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Outgoing `diagnoses` Edges

**Signal:** [Positive] — This is direct structural evidence that the Tail entity is used to diagnose conditions within the knowledge graph.

**Confidence:** [High] — The presence of outgoing `diagnoses` edges is the most direct structural confirmation of a candidate's function.

**Verification Type:** [Deterministic] — This is a binary check for the existence of a specific edge type in the Tail's neighbor list.

**Verification Query:** Does the Tail entity have any outgoing edges of the type `diagnoses` in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one entry of the form `- diagnoses -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): `- diagnoses -> \`\_\_disease or syndrome\`` — Hard Negative contrast: The `medical device` entity has no outgoing `diagnoses` edges; its dictionary entry shows relations like `causes`, `prevents`, and `treats`.

**Rationale:** This pattern leverages the existing graph structure as strong evidence. If an entity is already known to diagnose other conditions, it is a highly plausible candidate for diagnosing the Head condition as well. Its absence is a strong negative signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausibility of Diagnostic Method for Condition Type

**Signal:** [Positive] — This pattern leverages domain knowledge to assess if the specific diagnostic method (Tail) is appropriate for the specific type of medical condition (Head).

**Confidence:** [Medium] — This relies on general medical knowledge which can be nuanced, but it is effective for resolving ambiguity between structurally similar candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical knowledge, is the Tail a plausible and common method for diagnosing the category of condition represented by the Head?

**Where to Apply:** Use this pattern to differentiate between multiple candidates that all seem plausible based on textual and structural signals alone (e.g., both are types of "procedures").

**Accept if:** There is a well-known link in medicine between the diagnostic modality (Tail) and the disease category (Head).

**Concrete Example:**
- For `[Positive]`: Principle: "Injuries, such as broken bones or internal bleeding, are commonly diagnosed using imaging procedures." — Correct answer type: For the Head `injury or poisoning`, the Tail `diagnostic procedure` (which includes methods like X-rays and CT scans) is a highly plausible diagnostic tool. — Hard Negative contrast: For the Head `congenital abnormality`, a `diagnostic procedure` might be less typical than a `laboratory procedure` (e.g., genetic testing), making the latter a better candidate in that context.

**Rationale:** This pattern provides a crucial layer of domain-specific reasoning. It helps to resolve cases where multiple candidates are valid "diagnostic tools" in general, but only one is a conventional choice for the specific condition in the query. It addresses the "fitness for purpose" that may not be explicitly encoded in the graph structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A strong prerequisite for any candidate.               |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply as a strong filter to remove entities that are outcomes, not processes. |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply as a strong filter to remove entities with a primary therapeutic role. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Use to confirm candidates that pass the initial filters.                   |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to resolve ambiguity between remaining plausible candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, structural check that directly verifies the candidate's function within the KG. Its presence is a near-mandatory prerequisite.
- **Patterns 2.3 and 2.2** are ranked next as high-confidence negative filters. They use strong semantic cues from entity names/definitions to efficiently eliminate entire classes of incorrect candidates (results and treatments) that models often confuse with diagnostic processes.
- **Pattern 2.1** is a positive textual confirmation. It's ranked below the negative filters because finding explicit diagnostic keywords confirms a good candidate, but not finding them doesn't necessarily disqualify it, making it slightly less decisive than the hard filters above it.
- **Pattern 4.1** is ranked last because it requires external domain knowledge and is the most interpretive. It is a powerful tool for fine-grained distinctions but should only be used when the more direct, KG-based signals are insufficient to make a clear choice.