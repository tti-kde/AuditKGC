# Relation Analysis: `assesses_effect_of`

## 1. Basic Properties

**Core Meaning:** The Head, a procedure or activity, is used to evaluate the consequences or influence of the Tail, which is typically a substance, biological process, or function.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Active Agent or Intervention

**Signal:** [Positive] — This signal helps distinguish substances used as active interventions (like drugs) from endogenous components, which is a key distinction for higher-level procedures.

**Confidence:** [Medium] — This pattern effectively explains the distinction between correct answers and hard negatives in Sample 1, but is less discriminative for Sample 2 where procedures can assess both types. It relies on semantic interpretation.

**Verification Type:** [Semantic] — Requires interpreting the role of the entity from its definition, not just keyword matching.

**Verification Query:** Does the Tail's name or definition describe it as an agent that is actively introduced to or manipulated within a biological system to produce an effect (e.g., a drug, toxin, reagent, material)?

**Where to Look:** The entity name and the first sentence of its description.

**Accept if:** The Tail is described as an active agent, intervention, or external substance.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): "An antibiotic is a type of antimicrobial substance active against bacteria..." — Hard Negative contrast: `lipid` (Hard Negative for S1) is described as "a biomolecule that is soluble in nonpolar solvents," which frames it as a fundamental component rather than an external intervention.

**Rationale:** High-level procedures like `diagnostic procedure` are often concerned with the effects of external interventions (drugs, materials, toxins). Lower-level `laboratory procedure`s might measure the levels of endogenous components (`lipid`, `enzyme`), but the "effect" being assessed by a *diagnostic* procedure is more likely related to an external agent. This pattern captures that semantic distinction.

---

## 3. Structural Patterns

### Pattern 3.1: Prerequisite Path via `measures` or `analyzes`

**Signal:** [Positive] — The presence of a `measures` or `analyzes` link is a strong indicator of relevance, acting as a necessary (but not sufficient) condition.

**Confidence:** [Medium] — This pattern has very high recall, covering almost all correct answers and hard negatives. Its low precision means it's best used for candidate generation or as a low-weight confirmation signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges in the graph.

**Verification Query:** Does the Head have an outgoing `measures` or `analyzes` edge to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, measures, Tail)` or `(Head, analyzes, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `diagnostic procedure` has `- analyzes -> `antibiotic`` and `- measures -> `antibiotic``. — Hard Negative contrast: `lipid` (Hard Negative for S1) also has `- analyzes -> `lipid`` and `- measures -> `lipid``. This demonstrates the pattern is a prerequisite, not a final discriminator.

**Rationale:** A procedure that assesses the effect of something is very likely to also be a procedure that measures or analyzes that same thing. This pattern captures this strong co-occurrence, making it a reliable filter to generate a set of plausible candidates.

### Pattern 3.2: High-Precision Path via `uses`

**Signal:** [Positive] — The `uses` relation implies a direct, active employment of the Tail in the Head procedure, which is a very strong signal for `assesses_effect_of`.

**Confidence:** [High] — This pattern is highly precise. When it fires for `diagnostic procedure`, it correctly identifies answers and excludes hard negatives. Its coverage is low.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge.

**Verification Query:** Does the Head have an outgoing `uses` edge to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, uses, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `diagnostic procedure` has `- uses -> `antibiotic``. — Hard Negative contrast: `lipid` (Hard Negative for S1) has no incoming `uses` edge from `diagnostic procedure`.

**Rationale:** If a diagnostic procedure actively `uses` a substance (e.g., in a challenge test), it is extremely likely that the procedure is intended to assess that substance's effect. This pattern identifies a specific functional relationship that is more precise than `measures` or `analyzes`.

### Pattern 3.3: Overly General Tail Category

**Signal:** [Negative] — This pattern identifies candidates that are likely too general, as the `assesses_effect_of` relation tends to be applied at the most specific level possible.

**Confidence:** [Medium] — This heuristic works well for excluding broad categories in Sample 2 (e.g., `biologically active substance`, `physiologic function`) in favor of their more specific children (e.g., `enzyme`, `molecular function`).

**Verification Type:** [Deterministic] — This is a check for the existence of `isa_inv` edges, which are explicit hypernym-hyponym links in the graph.

**Verification Query:** Does the Tail have any outgoing `isa_inv` edges?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** The Tail has one or more `isa_inv` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`biologically active substance`): has `- isa_inv -> `immunologic factor``, indicating it is a hypernym. — Correct answer contrast: `enzyme` (Correct Answer for S2) has no outgoing `isa_inv` edges listed in its dictionary entry, suggesting it is a more specific, leaf-level concept in this context.

**Rationale:** Knowledge graphs often encode relationships at the most specific practical level. If a candidate is a broad category that contains other, more specific entities that could also be valid tails, the broad category itself is often not the intended answer. This pattern uses `isa_inv` as a proxy for being a "category" rather than a "specific thing".

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | --------------------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive]            | [High]     | [Deterministic]   | When Head is `diagnostic procedure`, check if it `uses` the Tail. This is a highly precise positive signal. |
| 2    | 3.3        | [Negative]            | [Medium]   | [Deterministic]   | As a strong negative filter; if a Tail is a hypernym of other concepts, it's likely too general.        |
| 3    | 2.1        | [Positive]            | [Medium]   | [Semantic]        | To distinguish external interventions from endogenous components, especially for clinical procedures.       |
| 4    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | As a low-weight prerequisite or final confirmation; most plausible candidates will satisfy this.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2 (Path via `uses`)** is ranked first due to its extremely high precision. Although its coverage is low, a positive signal from this pattern is almost definitive.
- **Pattern 3.3 (Overly General Tail)** is ranked second. It is a strong negative filter that effectively removes candidates that are too abstract, which is a key reason for many hard negatives in Sample 2.
- **Pattern 2.1 (Tail is Active Agent)** is ranked third. It captures the core semantic distinction needed to solve Sample 1, which structural patterns alone cannot. It requires semantic interpretation, so it is ranked below the more deterministic structural rules.
- **Pattern 3.1 (Prerequisite Path)** is ranked last. It is a weak positive signal with low precision, as it fires for nearly all correct and incorrect candidates. Its main role is to establish a baseline of plausibility; a candidate lacking this signal is highly unlikely to be correct.