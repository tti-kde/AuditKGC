# Relation Analysis: `analyzes`

## 1. Basic Properties

**Core Meaning:** The Head, a type of procedure, is used to study, measure, or identify the Tail, which is typically a chemical, substance, or biological component.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Diagnostic Aid or Reagent

**Signal:** [Negative] — A procedure analyzes a substance; it does not analyze the tools or reagents used within the procedure itself.

**Confidence:** [High] — This is a clear semantic distinction. If a candidate is described as a tool or aid, it is part of the process, not the subject of it.

**Verification Type:** [Semantic] — Identifying terms like "tool," "reagent," or "aid" requires semantic understanding of the entity's role.

**Verification Query:** Does the Tail's name or definition describe it as a tool, reagent, or aid used in a diagnostic or laboratory process?

**Where to Look:** The Tail's name and definition.

**Accept if:** The Tail's name or definition contains keywords like "tool", "reagent", "aid", "indicator", or "dipstick".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`indicator reagent or diagnostic aid`): "A urine test strip or dipstick is a basic diagnostic tool used to determine pathological changes..." — Correct answer contrast: Correct answers like `chemical` are described as "a form of matter" or `body substance` as substances like "blood, urine, feces", not as tools for analysis.

**Rationale:** This pattern identifies candidates that are part of the analysis methodology rather than the target of the analysis. This is a reliable disqualifying feature.

### Pattern 2.2: Head is a Procedure

**Signal:** [Positive] — The `analyzes` relation is performed by a procedure.

**Confidence:** [High] — In all samples, the Head entity is explicitly a `diagnostic procedure` or `laboratory procedure`.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Head entity's name contain the word "procedure"?

**Where to Look:** The Head entity's name.

**Accept if:** The Head's name contains the substring "procedure".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "diagnostic procedure" — Hard Negative contrast: This pattern applies to the Head, not the Tail, and serves as a strong contextual check for the validity of the query itself. It does not discriminate between Tail candidates but confirms the relation's domain.

**Rationale:** This pattern validates that the Head entity is of the correct type to perform an analysis, which is a fundamental constraint for this relation.

### Pattern 2.3: Tail is a Substance or Component

**Signal:** [Positive] — The `analyzes` relation targets physical substances, chemicals, or biological components.

**Confidence:** [Low] — This is a broad type constraint that correctly identifies the general category of valid tails but has low precision, as most hard negatives are also substances.

**Verification Type:** [Semantic] — Requires understanding from the name or definition that the entity is a physical substance.

**Verification Query:** Does the Tail's name or definition describe it as a physical substance, chemical, biological molecule, or body component?

**Where to Look:** The Tail's name and definition.

**Accept if:** The Tail's name or description identifies it as a substance, chemical, material, protein, lipid, hormone, etc.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): "Body substance isolation is a practice of isolating all body substances (blood, urine, feces, tears, etc.)" — Hard Negative contrast: This pattern is not highly discriminative. For example, the hard negative `pharmacologic substance` also fits this pattern, as its description defines it as a type of "drug or medication action" on a substance. The pattern's main value is filtering out non-substance entities (e.g., processes, functions).

**Rationale:** This pattern establishes a basic type requirement for the Tail. While not highly discriminative on its own, it serves as a necessary condition and filters out categorically incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Head Measures or Assesses Tail

**Signal:** [Positive] — The relations `measures` and `assesses_effect_of` are semantically very close to `analyzes`.

**Confidence:** [High] — If a procedure is already known to measure a substance or assess its effect, it is highly probable that it also analyzes it. This is a strong indicator of a close functional relationship.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, measures, Tail)` or `(Head, assesses_effect_of, Tail)` exist in the graph?

**Where to Check:** The "Existing relations with Head" field in the sample data, or the Head's neighbor list for outgoing `measures` or `assesses_effect_of` edges pointing to the Tail.

**Accept if:** The Head has a `measures` or `assesses_effect_of` relation to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`carbohydrate`): For the query `(diagnostic procedure, analyzes, ?)`, the sample data for `carbohydrate` shows "Existing relations with Head: [measures, assesses_effect_of]". — Hard Negative contrast: For the query `(laboratory procedure, analyzes, ?)`, the hard negative `biomedical or dental material` has no "Existing relations with Head" listed, indicating the absence of this strong signal.

**Rationale:** This pattern leverages co-occurring, semantically related relations as strong evidence. The actions of measuring, assessing, and analyzing are often facets of the same underlying process.

### Pattern 3.2: Tail is Analyzed by a Procedure

**Signal:** [Positive] — This indicates that the candidate is the correct type of entity to be a tail for the `analyzes` relation.

**Confidence:** [High] — If a candidate is already known to be analyzed by some procedure, it is a very strong candidate for being analyzed by the specific procedure in the query.

**Verification Type:** [Deterministic] — This pattern checks for a specific inverse edge on the candidate.

**Verification Query:** Does the Tail have an outgoing `analyzes_inv` edge to an entity of type `laboratory procedure` or `diagnostic procedure`?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The Tail has an edge of the form `analyzes_inv -> [some procedure]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body substance`): `- analyzes_inv -> \`laboratory procedure\`` — Hard Negative contrast: The hard negative `neuroreactive substance or biogenic amine` does not have an `analyzes_inv` edge in its provided neighbor list.

**Rationale:** This pattern uses existing `analyzes` relationships to generalize. It confirms that the candidate entity plays the role of "thing being analyzed" elsewhere in the graph, making it a plausible candidate here.

### Pattern 3.3: Tail is Measured or Assessed by a Procedure

**Signal:** [Positive] — Similar to Pattern 3.2, this confirms the candidate is the right type of entity to be acted upon by a procedure, using closely related relations as evidence.

**Confidence:** [High] — If a candidate is measured by a procedure, it is functionally similar to being analyzed. This is a strong positive signal.

**Verification Type:** [Deterministic] — This pattern checks for specific inverse edges on the candidate.

**Verification Query:** Does the Tail have an outgoing `measures_inv` or `assesses_effect_of_inv` edge to an entity of type `laboratory procedure` or `diagnostic procedure`?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The Tail has an edge of the form `measures_inv -> [some procedure]` or `assesses_effect_of_inv -> [some procedure]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`carbohydrate`): `- measures_inv -> \`diagnostic procedure\`` and `- measures_inv -> \`laboratory procedure\`` — Hard Negative contrast: The hard negative `neuroreactive substance or biogenic amine` does not have `measures_inv` or `assesses_effect_of_inv` edges in its provided neighbor list.

**Rationale:** This pattern leverages the semantic proximity of `measures` and `assesses_effect_of` to `analyzes`. If a substance is known to be measured by procedures, it is a strong candidate for being analyzed as well.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Indicator of Biological State (Biomarker)

**Signal:** [Positive] — From a biomedical perspective, diagnostic and laboratory procedures primarily analyze substances that act as biomarkers, indicating a biological state, disease, or exposure.

**Confidence:** [Medium] — This principle is generally true but can be subtle. Some substances (like therapeutic drugs) are analyzed for other reasons, and the definition of a biomarker can be broad.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a substance typically measured as a biomarker for diagnosis, health monitoring, or toxicology?

**Where to Apply:** The Tail's name and definition, interpreted with domain knowledge of biology and medicine.

**Accept if:** The Tail is a class of substance known to be a biomarker, such as an endogenous protein, enzyme, hormone, metabolite, or a known toxin whose presence is diagnostic.

**Concrete Example:**
- For `[Positive]`: Principle: "Diagnostic procedures analyze substances (biomarkers) that reflect the state of a biological system." — Correct answer type: "Entities like `enzyme`, `hormone`, and `body substance` are classic examples of biomarkers whose levels are analyzed to diagnose conditions." — Hard Negative contrast: "An entity like `pharmacologic substance` is primarily a therapeutic agent, not an endogenous biomarker. While its levels are measured, its primary role is intervention, not indication of a pre-existing state."

**Rationale:** This pattern captures the core purpose of many analysis procedures in the biomedical domain. It provides a useful semantic filter when direct structural evidence is ambiguous or absent, helping to distinguish between substances that are indicators vs. those that are interventions or structural materials.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A direct `measures` or `assesses_effect_of` link is the strongest evidence. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to prune candidates that are tools/reagents. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1 does not fire. Confirms the candidate is the right "type" of object to be analyzed. |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1/3.2 do not fire. Provides similar evidence to 3.2 using related relations. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when structural signals are weak or absent. Requires domain knowledge. |
| 6    | 2.2        | [Positive] | [High]     | [Deterministic]   | Use as a basic sanity check on the Head entity type. Does not help rank Tail candidates. |
| 7    | 2.3        | [Positive] | [Low]      | [Semantic]        | Use as a final, low-precision filter to ensure the candidate is a physical substance. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it identifies a direct, highly correlated structural relationship (`measures`/`assesses_effect_of`) between the specific Head and Tail, making it the most precise predictor.
- **Pattern 2.1** is ranked second as it's a highly precise negative filter. Eliminating candidates that are tools or reagents is a very reliable step.
- **Patterns 3.2 and 3.3** are ranked next. They are slightly less precise than 3.1 because they confirm the candidate's general role in the graph (as something that is analyzed/measured) rather than its specific relationship with the Head. They are still very strong structural signals.
- **Pattern 4.1** is a semantic fallback. It's ranked lower than the structural patterns because it relies on external domain knowledge and is less definitive than observable graph edges.
- **Patterns 2.2 and 2.3** are ranked last. They are basic type-checking rules with low discriminative power for choosing between plausible candidates, but they are useful for validating the overall query context and filtering out completely irrelevant entity types.