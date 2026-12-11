# Relation Analysis: `treats`

## 1. Basic Properties

**Core Meaning:** The Head entity is a medical intervention, substance, device, or professional group that is used to remedy, cure, or manage the Tail entity, which is a disease, condition, symptom, or patient group.

---

## 2. Textual Patterns

### Pattern 2.1: Abstract Concept Exclusion

**Signal:** [Negative] — This pattern identifies candidates that are abstract concepts or observations, which are not the direct target of a medical treatment.

**Confidence:** [High] — Treatments are applied to concrete health problems, not to abstract observations or concepts about them. This is a fundamental distinction.

**Verification Type:** [Semantic] — This requires interpreting the role of the entity (e.g., as a condition vs. an observation), which is a semantic judgment.

**Verification Query:** Does the Tail's name or definition indicate it is an abstract concept like a 'finding', 'result', 'attribute', or 'concept'?

**Where to Look:** The entity name and description.

**Accept if:** The Tail's name is 'finding', 'laboratory or test result', 'organism attribute', 'qualitative concept', or its definition describes it as an observation or measurement rather than a pathological condition.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`finding`): "Finding" — Correct answer contrast: `disease or syndrome` is a concrete condition described as a "long term disorder," not an abstract finding.

**Rationale:** This pattern reliably filters out candidates that are ontologically unsuitable for being "treated." You treat a disease, not the "finding" of that disease. This is a consistent signal across all sample cases where such candidates appear.

### Pattern 2.2: Specific Patient Group

**Signal:** [Positive] — When a professional group is the Head, the valid Tail is a group specifically defined by a patient or disability status.

**Confidence:** [High] — This pattern is highly specific and discriminates perfectly in the provided sample case between a valid patient group and other more general demographic groups.

**Verification Type:** [Deterministic] — The pattern relies on a keyword match in the entity name.

**Verification Query:** If the Head is a 'professional or occupational group', does the Tail's name contain the words 'patient' or 'disabled'?

**Where to Look:** The Tail entity name.

**Accept if:** The condition in the Verification Query is met.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): "patient or disabled group" — Hard Negative contrast: The name `group` does not contain 'patient' or 'disabled'.

**Rationale:** This pattern captures the specific relationship between a care-providing group and a care-receiving group. General demographic groups like `age group` or `family group` are not the direct targets of treatment in the same way a `patient group` is.

### Pattern 2.3: Tail is a Medical Condition

**Signal:** [Positive] — The `treats` relation fundamentally connects an intervention to a medical problem. The Tail must be a type of medical problem.

**Confidence:** [Low] — While necessary, this condition is not sufficient. Many hard negatives are also valid medical conditions (due to dataset incompleteness or fine-grained distinctions), so this pattern has low precision on its own but is a good basic check.

**Verification Type:** [Semantic] — Determining if something is a "medical condition" requires interpreting the entity's definition.

**Verification Query:** Does the Tail's name or definition describe it as a disease, disorder, abnormality, symptom, injury, or other negative health condition?

**Where to Look:** The Tail entity name and description.

**Accept if:** The definition contains keywords like "disorder," "abnormality," "defect," "dysfunction," "syndrome," "injury," "poisoning," or "symptom."

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): "A birth defect, also known as a congenital disorder, is a condition present at birth..." — Hard Negative contrast: The definition for `qualitative concept` ("Qualitative research is a scientific method of observation...") does not describe a medical condition.

**Rationale:** This pattern establishes the basic semantic validity of the candidate. It serves as a broad filter to ensure the candidate is of the correct ontological category, even if it can't resolve finer distinctions.

---

## 3. Structural Patterns

### Pattern 3.1: Treatment by Superclass

**Signal:** [Positive] — This pattern identifies cases where the specific Head entity is a subtype of a more general concept that is already known to treat the Tail.

**Confidence:** [High] — This is a strong, precise signal that leverages both the type hierarchy (`isa`) and existing treatment evidence (`treats_inv`) to make a reliable inference.

**Verification Type:** [Deterministic] — The pattern checks for the existence of specific, verifiable edges in the graph.

**Verification Query:** Does the Head have an `isa` edge to an entity `X`, and does the Tail have a `treats_inv` edge from that same entity `X`?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** A common entity `X` is found that satisfies `Head -isa-> X` and `Tail -treats_inv-> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): In Sample 3, the Head is `drug delivery device`. Head: `- isa -> medical device`. Correct answer `congenital abnormality`: `- treats_inv -> medical device`. The pattern fires with `X` = `medical device`. — Hard Negative contrast: For the hard negative `acquired abnormality`, its only `treats_inv` edge is `- treats_inv -> pharmacologic substance`. Since `drug delivery device` does not have an `isa` link to `pharmacologic substance`, the pattern does not fire.

**Rationale:** This pattern formalizes the logic: "If medical devices treat this condition, and this specific thing is a medical device, then it's plausible this specific thing also treats the condition."

### Pattern 3.2: Co-participation in a Procedure

**Signal:** [Positive] — This pattern identifies a relationship between a professional group (Head) and a patient group (Tail) by finding a common therapeutic procedure they are both involved with.

**Confidence:** [Medium] — This is a strong structural indicator of a relevant interaction. Its confidence is medium rather than high because a `population group` might also undergo a procedure for screening purposes, making the signal slightly less precise than one targeting only explicitly defined `patient` groups.

**Verification Type:** [Deterministic] — This pattern relies on finding a specific two-hop path in the graph.

**Verification Query:** Does the Head have a `performs` edge to a `therapeutic or preventive procedure` entity `X`, and does the Tail have a `performs_inv` edge from that same entity `X`?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** A common `therapeutic or preventive procedure` entity `X` is found that connects the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): In Sample 2, the Head is `professional or occupational group`. Head: `- performs -> therapeutic or preventive procedure`. Correct answer `patient or disabled group`: `- performs_inv -> therapeutic or preventive procedure`. — Hard Negative contrast: The hard negative `family group` does not have a `performs_inv -> therapeutic or preventive procedure` edge in its neighbor list.

**Rationale:** This pattern captures the functional relationship where professionals `perform` procedures that are performed `on` patients. It's a strong indicator that the professional group "treats" the patient group.

### Pattern 3.3: Generic Treatability

**Signal:** [Positive] — A candidate is more plausible if the knowledge graph already contains evidence that it is treatable by *something*.

**Confidence:** [Medium] — This is a good general heuristic with broad coverage. However, it is not a definitive signal, as some hard negatives in the samples also have this property, indicating that while a condition is treatable, it may not be treatable by the specific Head in the query.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type.

**Verification Query:** Does the Tail have at least one incoming edge of type `treats_inv`?

**Where to Check:** The Tail entity's neighbor list.

**Accept if:** The `treats_inv` relation is present in the Tail's neighbor list.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): `- treats_inv -> antibiotic` — Hard Negative contrast: The hard negative `qualitative concept` has no `treats_inv` neighbors in its entity dictionary entry.

**Rationale:** This pattern acts as a strong prior. If a condition has never been recorded as being treated by anything, it is less likely to be a correct answer than one that is known to be treatable. It effectively filters out entities that are not in the "disease/condition" class.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Provider-Recipient Group

**Signal:** [Positive] — This pattern applies domain knowledge about the structure of healthcare delivery to distinguish between different types of groups.

**Confidence:** [Medium] — This is a reliable principle but requires semantic interpretation of the entity's role, making it less deterministic than a pure keyword match. It's most useful when a query involves groups of people.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of healthcare systems, does the Head entity represent a group of care providers and does the Tail entity represent a group of care recipients defined by their health status?

**Where to Apply:** Entity names and definitions, to understand the social or professional role of a group.

**Accept if:** The Head is identifiable as a group of practitioners (e.g., "doctors," "therapists," "nurses") and the Tail is identifiable as a group of people seeking or receiving care for a condition.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical care is delivered by professional groups to patient groups." — Correct answer type: `patient or disabled group` is explicitly a group of care recipients. — Hard Negative contrast: `family group` or `age group` are demographic groups defined by relationships or age, not by their role as care recipients in a clinical context.

**Rationale:** This pattern captures the social/professional structure of healthcare that is not always explicit in graph edges. It explains why a `professional or occupational group` treats a `patient or disabled group` (a relationship based on a service) and not a `family group` (a relationship based on kinship). It provides the semantic "why" for the textual Pattern 2.2.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out abstract, non-treatable candidates.       |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head has `isa` links; highly precise structural evidence.             |
| 3    | 2.2        | [Positive] | [High]     | [Deterministic]   | When Head is a professional group and Tail is a group; highly precise.     |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When Head is a professional group; strong evidence of interaction.         |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | As a general signal of plausibility; good coverage but lower precision.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback for group-based queries when textual patterns don't fire.    |
| 7    | 2.3        | [Positive] | [Low]      | [Semantic]        | As a final, low-confidence check that the candidate is a medical problem. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.1):** A high-confidence negative filter is the most powerful tool for reducing the search space. Removing ontologically invalid candidates first is most efficient.
- **Rank 2 (3.1):** This is the most precise positive structural pattern, combining type hierarchy with known treatment relations. Its deterministic nature and high precision place it near the top.
- **Rank 3 (2.2):** This textual pattern is extremely precise for the specific case it covers (professional groups treating patient groups), acting almost like a deterministic rule.
- **Rank 4 (3.2):** This structural path is strong evidence of a relevant interaction, but slightly less precise than the patterns above it, so it is ranked just below them.
- **Rank 5 (3.3):** This pattern has broad applicability (any candidate can be checked) but medium confidence, making it a valuable general-purpose signal after more specific, higher-precision patterns have been checked.
- **Rank 6 (4.1):** The general knowledge pattern provides a semantic fallback for the logic in 2.2 and 3.2, making it useful when direct textual or structural evidence is missing.
- **Rank 7 (2.3):** This is the most general and lowest-precision pattern. It's a basic sanity check that should only be relied upon if no other signals are present.