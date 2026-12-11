# Relation Analysis: `uses_inv`

## 1. Basic Properties

**Core Meaning:** The relationship `(Head, uses_inv, Tail)` signifies that the Tail entity utilizes, employs, or applies the Head entity in some capacity; this is equivalent to the base relation `(Tail, uses, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Research or Laboratory Procedure Tail

**Signal:** [Negative] — This pattern identifies activities that are for research or laboratory analysis, which are consistently hard negatives, suggesting a different, more specific type of 'use' than the clinical or general application implied by the correct answers.

**Confidence:** [High] — This pattern reliably identifies hard negatives across multiple sample cases where the head is a medical device or substance.

**Verification Type:** [Deterministic] — The check is based on a specific keyword match in the entity name.

**Verification Query:** Does the Tail's name contain the word "research", "laboratory", or "technique"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains any of the keywords: "research", "laboratory", "technique".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The name "laboratory procedure" contains the disqualifying keyword "laboratory". — Correct answer contrast: For the query `(pharmacologic substance, uses_inv, ?)`, the correct answer `diagnostic procedure` does not contain any of the negative keywords.

**Rationale:** The `uses` relation in this dataset appears to distinguish between clinical/therapeutic application and purely analytical/research application. Procedures or activities explicitly named as "laboratory", "research", or a "technique" are consistently incorrect candidates for heads like drugs and devices, which are linked to clinical procedures or population groups. This pattern acts as a precise filter to exclude these types of candidates.

### Pattern 2.2: Physical Head and Procedure Tail

**Signal:** [Positive] — This pattern captures the common paradigm where a physical object or substance (the Head) is used within a procedure or activity (the Tail).

**Confidence:** [Medium] — This pattern correctly identifies the type of the Tail for most physical Heads, but is not sufficient on its own as some procedures are hard negatives. It's a good type-matching rule.

**Verification Type:** [Deterministic] — The check is based on keyword matches in both the Head and Tail entity names.

**Verification Query:** Does the Head's name contain a word indicating it is a physical item (e.g., "drug", "device", "food", "substance"), AND does the Tail's name contain "procedure"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head's name contains "drug", "device", "food", or "substance", AND the Tail's name contains "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): For the query `(drug delivery device, uses_inv, ?)`, the Head name contains "device" and the Tail name contains "procedure". — Hard Negative contrast: The hard negative `professional or occupational group` for the same query does not have a name containing "procedure".

**Rationale:** This pattern establishes a fundamental type constraint: physical tools are used in procedures. It effectively filters out candidate Tails that are of the wrong type, such as groups of people, when the Head is a physical object. While it can't distinguish between different types of procedures, it provides a strong initial filter.

### Pattern 2.3: Conceptual Head and Group Tail

**Signal:** [Positive] — This pattern captures the paradigm where an abstract concept or classification (the Head) is used by a group of people (the Tail).

**Confidence:** [Medium] — This pattern correctly identifies the type of all correct answers for the `classification` head, but it also fires for the hard negative `group`. It's a useful type-matching rule but lacks full precision.

**Verification Type:** [Deterministic] — The check is based on the Head's specific name and a keyword in the Tail's name.

**Verification Query:** Is the Head entity `classification`, AND does the Tail's name end with the word "group"?

**Where to Look:** The Head and Tail entity names.

**Accept if:** The Head is `classification` and the Tail's name ends with " group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional or occupational group`): For the query `(classification, uses_inv, ?)`, the Head is `classification` and the Tail name ends with "group". — Hard Negative contrast: The hard negative `diagnostic procedure` for the same query does not have a name ending in "group".

**Rationale:** This pattern captures a different kind of `uses` relationship: the cognitive use of a conceptual tool. Classifications are used by people, organized into groups, to structure knowledge. This pattern correctly separates group-type candidates from procedure-type candidates when the Head is conceptual.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Treatment Target

**Signal:** [Positive] — If a device/drug (Head) and a procedure (Tail) both treat the same condition, it strongly implies the procedure uses that device/drug to achieve the treatment.

**Confidence:** [High] — This pattern represents a very specific and logical functional relationship. When it fires, it is a highly reliable indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific 2-hop path with defined edge types.

**Verification Query:** Do the Head and the Tail both have an outgoing `treats` edge to a common third entity?

**Where to Check:** The 1-hop outgoing neighbors of the Head and Tail.

**Accept if:** There exists a mediator entity `M` such that the edge `(Head, treats, M)` and the edge `(Tail, treats, M)` both exist in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): For query `(drug delivery device, uses_inv, ?)`, the dictionary shows `drug delivery device`: `- treats -> \`\_\_neoplastic process\`` and `therapeutic or preventive procedure`: `- treats -> \`\_\_neoplastic process\``. — Hard Negative contrast: The hard negative `diagnostic procedure` has a `diagnoses -> \`\_\_neoplastic process\`` edge, not a `treats` edge, so the pattern does not fire.

**Rationale:** This pattern identifies a powerful explanatory structure: a shared goal. The fact that both the tool and the action are directed at treating the same specific problem `M` is strong evidence of a `uses` relationship between them. Its precision comes from requiring the exact same relation (`treats`) to the shared neighbor.

### Pattern 3.2: Tail Assesses, Analyzes, or Measures Head

**Signal:** [Positive] — A procedure that directly assesses, analyzes, or measures a substance is a form of 'use', typically in a diagnostic or analytical context.

**Confidence:** [Medium] — This is a strong signal of direct interaction, but it is not perfectly discriminative on its own, as it can fire for both correct answers (`diagnostic procedure`) and hard negatives (`laboratory procedure`). It is best used to identify a small set of highly plausible candidates.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a direct edge between the Tail and Head with a specific relation type.

**Verification Query:** Does the Tail have an outgoing `assesses_effect_of`, `analyzes`, or `measures` edge pointing to the Head?

**Where to Check:** Direct edges between the Tail and the Head.

**Accept if:** The edge `(Tail, assesses_effect_of, Head)`, `(Tail, analyzes, Head)`, or `(Tail, measures, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): For query `(pharmacologic substance, uses_inv, ?)`, the dictionary entry for `pharmacologic substance` shows `- assesses_effect_of_inv -> \`\_\_diagnostic procedure\``, which is equivalent to `(diagnostic procedure, assesses_effect_of, pharmacologic substance)`. — Hard Negative contrast: While this pattern also fires for the hard negative `laboratory procedure`, it successfully filters out other candidates like `group` or `research activity` that lack this direct interaction edge.

**Rationale:** This pattern captures a direct functional link between a procedure and a substance. While less precise than Pattern 3.1 because it doesn't distinguish between clinical and lab contexts, it's an excellent signal for identifying a candidate pool where the Tail is known to interact with the Head, which other patterns can then refine.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Functional Alignment of Head and Tail

**Signal:** [Positive] — This pattern leverages domain knowledge that medical tools are used in procedures with a matching function (e.g., therapeutic tools for therapeutic procedures).

**Confidence:** [High] — This reasoning is fundamental to the medical domain and is very reliable for disambiguating between different types of procedures that may be structurally similar.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their names and definitions, do the Head (tool/substance) and Tail (procedure) share a common functional purpose, such as "therapeutic" or "diagnostic"?

**Where to Apply:** Entity names and definitions, looking for keywords indicating function.

**Accept if:** The Head is described as being for a specific purpose (e.g., "therapeutic effect") and the Tail's name or function matches that purpose (e.g., "therapeutic procedure").

**Concrete Example:**
- For `[Positive]`: Principle: "Therapeutic devices are used in therapeutic procedures." — Correct answer type: For the Head `drug delivery device` (definition: "achieve its desired therapeutic effect"), the Tail `therapeutic or preventive procedure` is a functional match. — Hard Negative contrast: The hard negative `diagnostic procedure` is a functional mismatch for a therapeutic device, explaining why it's an incorrect answer in this context.

**Rationale:** This pattern resolves ambiguities that purely textual or structural patterns cannot. For example, `diagnostic procedure` and `therapeutic procedure` may be structurally similar, but domain knowledge about the Head's function (e.g., a `drug delivery device` is therapeutic) allows for precise selection of the correct procedure.

### Pattern 4.2: User vs. Subject Distinction for Groups

**Signal:** [Positive] — This pattern uses domain knowledge to determine the most likely "user" of an item by distinguishing between the administrator of an intervention (a professional) and the subject of an intervention (a patient).

**Confidence:** [Medium] — This reasoning is sound but can be subtle. It is most useful for refining choices among different "group" candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the nature of the Head entity, is the Tail (a group) more likely to be the subject/recipient of the Head's effect, or the administrator/professional who applies it?

**Where to Apply:** Entity names and definitions, reasoning about the typical user of the Head entity.

**Accept if:** The Head is a patient-centric item (like a `drug delivery device`) and the Tail is a patient-demographic group, OR the Head is a professional tool (like a `classification`) and the Tail is a professional group.

**Concrete Example:**
- For `[Positive]`: Principle: "Classifications are tools used by professionals to organize knowledge." — Correct answer type: For the Head `classification`, the Tail `professional or occupational group` is a correct user. — Hard Negative contrast: For the Head `drug delivery device`, the hard negative `professional or occupational group` is a less direct user than a patient-focused group (like `patient or disabled group`), because the device is applied *to* the patient.

**Rationale:** This pattern explains why `professional or occupational group` is a correct answer for `uses_inv` of `classification` and `clinical drug`, but a hard negative for `drug delivery device`. The nature of the Head determines whether the "user" is the professional applying the tool or the patient receiving the benefit.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | To filter out any candidate that is a research or laboratory activity.     |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head and Tail are plausibly a tool/procedure pair in a medical context. |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | To resolve ambiguity between different procedure types (e.g., diagnostic vs. therapeutic). |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | To resolve ambiguity between different group types (e.g., patient vs. professional). |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | To identify a small set of plausible procedures that directly interact with the Head. |
| 6    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | As a type-matching rule when the Head is a physical object or substance.   |
| 7    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | As a type-matching rule when the Head is a conceptual entity.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** This negative filter is ranked first due to its high precision and ability to immediately prune a class of consistently incorrect candidates, simplifying the problem for subsequent patterns.
- **Rank 2 (Pattern 3.1):** This structural pattern is ranked second because it is the most precise positive signal. A shared treatment target is extremely strong evidence.
- **Rank 3 (Pattern 4.1):** This GK pattern is ranked highly because it resolves the critical ambiguity between procedure types (e.g., diagnostic, therapeutic, laboratory) that other patterns cannot, which is essential for precision.
- **Rank 4 (Pattern 4.2):** This GK pattern is ranked next as it addresses another key ambiguity: which type of group is the correct user. It is crucial for queries involving group entities.
- **Rank 5 (Pattern 3.2):** This structural pattern is a reliable indicator of interaction but is less precise than the patterns above it. It's good for finding plausible candidates that the higher-ranked patterns can then verify.
- **Rank 6 & 7 (Patterns 2.2, 2.3):** These textual typing rules are ranked last. They are useful for establishing the general category of the answer but are the least precise and can be overruled by the more specific logic in higher-ranked patterns.