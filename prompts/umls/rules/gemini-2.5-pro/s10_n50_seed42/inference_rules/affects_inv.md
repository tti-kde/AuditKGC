# Relation Analysis: `affects_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity has an effect on the Head entity, which can be represented as the base relation `(Tail, affects, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Law or Regulation for an Organization/Group Head

**Signal:** [Positive] — This pattern identifies a specific, high-confidence interaction type where legal or regulatory concepts affect social entities.

**Confidence:** [High] — This is a very specific and precise pattern that correctly identifies answers in the social/organizational domain and discriminates against biomedical candidates.

**Verification Type:** [Semantic] — This requires interpreting the entity types from their names and definitions, not just keyword matching.

**Verification Query:** Is the Head entity an organization or a group of people, and is the Tail entity a law, regulation, or policy?

**Where to Look:** Head and Tail entity names and definitions.

**Accept if:** The Head's name or definition indicates it is an organization, society, or group, and the Tail's name or definition identifies it as a law or regulation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`regulation or law`): The query is `(professional society, affects_inv, ?)`. The Head `professional society` is an organization. The Tail `regulation or law` is explicitly a legal concept. Its definition states it is a "system of rules ... to regulate behavior." — Hard Negative contrast: For the same query, `diagnostic procedure` is a medical activity, not a law, and is thus an inappropriate type to affect an organization in this specific semantic context.

**Rationale:** Laws and regulations are created specifically to affect the behavior and structure of organizations and groups. This represents a strong, well-defined ontological relationship that is distinct from the more common biomedical interactions in the dataset.

### Pattern 2.2: Tail is a Substance or Chemical

**Signal:** [Positive] — This pattern identifies a common interaction type in the biomedical domain where a substance has a biological effect.

**Confidence:** [Medium] — This pattern has high coverage for biomedical cases but is less precise than structural patterns, as not all "actors" are substances.

**Verification Type:** [Semantic] — Requires identifying the Tail as a substance based on its name or definition.

**Verification Query:** Does the Tail's name or definition identify it as a chemical, substance, drug, or food?

**Where to Look:** Tail entity name and definition.

**Accept if:** The Tail's definition or name contains keywords like "substance", "chemical", "protein", "lipid", "hormone", "drug", "antibiotic", "food", etc.

**Concrete Example:**
- For `[Positive]`: Correct answer (`lipid`): For the query `(disease or syndrome, affects_inv, ?)`, the Tail `lipid` is defined as a "biomolecule that is soluble in nonpolar solvents," clearly identifying it as a substance. — Hard Negative contrast: For the query `(vertebrate, affects_inv, ?)`, the hard negative `health care activity` is defined as "the maintenance or improvement of health via ... prevention, diagnosis, and treatment," which is an activity, not a substance.

**Rationale:** In biomedicine, a very common and fundamental interaction is a substance or chemical affecting a biological entity (e.g., an organism, function, or disease state). This pattern captures this large class of valid `affects` relationships.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Causes Head

**Signal:** [Positive] — The `causes` relation is a more specific and potent form of `affects`, making it a very strong positive signal.

**Confidence:** [High] — The semantic overlap between `causes` and `affects` is extremely strong, providing a high-precision indicator.

**Verification Type:** [Deterministic] — This pattern relies on the explicit existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Tail, causes, Head)` exist in the graph?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `causes -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`lipid`): For the query `(disease or syndrome, affects_inv, ?)`, the dictionary for `lipid` shows the edge: `causes -> disease or syndrome`. — Hard Negative contrast: The hard negative `therapeutic or preventive procedure` for the same query has `treats` and `prevents` edges to diseases but does not `cause` them.

**Rationale:** The relationship `(Tail, causes, Head)` is a strong indicator for `(Tail, affects, Head)`, as causing something is a direct and unambiguous form of affecting it.

### Pattern 3.2: Head is Result of Tail (Negative Signal)

**Signal:** [Negative] — This pattern indicates a causal direction opposite to what `affects_inv` implies, making it a strong disqualifier.

**Confidence:** [High] — The `result_of` relation implies a `Head -> Tail` causal flow, which directly contradicts the `Tail -> Head` flow of `(Tail, affects, Head)`.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, result_of, Tail)` exist in the graph?

**Where to Check:** The Head's outgoing edges in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `result_of -> {Tail}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): For the query `(disease or syndrome, affects_inv, ?)`, the dictionary for `therapeutic or preventive procedure` shows `result_of_inv -> disease or syndrome`, which is equivalent to `(disease or syndrome, result_of, therapeutic or preventive procedure)`. — Correct answer contrast: `food` is a correct answer for the same query. The dictionary for `food` has no `result_of_inv` edges, so no `(disease or syndrome, result_of, food)` edge exists.

**Rationale:** If the Head is a result of the Tail, the causal direction is `Head -> Tail`. The query `(Head, affects_inv, Tail)` implies `Tail affects Head`, a `Tail -> Head` causality. The presence of a `result_of` edge suggests a conflicting causal model, making the `affects_inv` relation unlikely.

### Pattern 3.3: Tail Treats or Prevents Head (Negative Signal)

**Signal:** [Negative] — The existence of a more specific therapeutic relation like `treats` or `prevents` appears to be mutually exclusive with the general `affects` relation in this KG.

**Confidence:** [High] — This pattern is based on clear hard negative examples where candidates that would otherwise seem correct are disqualified by having a `treats` or `prevents` link.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edges.

**Verification Query:** Does an edge `(Tail, treats, Head)` or `(Tail, prevents, Head)` exist in the graph?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains `treats -> {Head}` or `prevents -> {Head}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`therapeutic or preventive procedure`): For the query `(disease or syndrome, affects_inv, ?)`, the dictionary for `therapeutic or preventive procedure` shows `treats -> disease or syndrome`. — Correct answer contrast: `lipid` is a correct answer for the same query. Its dictionary shows it `causes` diseases but does not have a `treats` or `prevents` edge to `disease or syndrome`.

**Rationale:** The knowledge graph ontology appears to use `treats` and `prevents` for specific, positive therapeutic effects, while `affects` is used for more general, neutral, or pathogenic effects. The presence of the more specific therapeutic relation makes the general `affects` relation redundant and likely incorrect by convention.

### Pattern 3.4: Head Produces Tail

**Signal:** [Positive] — This structural pattern is a strong indicator in the social/organizational domain, where an entity is affected by the regulations or products it creates.

**Confidence:** [High] — This pattern is highly precise for the non-biomedical cases observed in the samples.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, produces, Tail)` exist in the graph?

**Where to Check:** The Head's outgoing edges in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `produces -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`regulation or law`): For the query `(professional society, affects_inv, ?)`, the dictionary for `professional society` confirms the edge `produces -> regulation or law`. — Hard Negative contrast: `diagnostic procedure` is a hard negative for the same query, and there is no `(professional society, produces, diagnostic procedure)` edge.

**Rationale:** For organizations and groups, the act of producing a rule or product (`Head, produces, Tail`) is a primary mechanism by which that rule/product comes to have an effect on the organization (`Tail, affects, Head`).

### Pattern 3.5: Head is Manifestation of Tail

**Signal:** [Positive] — This relation implies that the Tail is an underlying cause whose observable effect is the Head, which is a strong form of the `affects` relationship.

**Confidence:** [High] — `manifestation_of` is a strong causal indicator that aligns well with the meaning of `affects`.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, manifestation_of, Tail)` exist in the graph?

**Where to Check:** The Head's outgoing edges in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains the entry `manifestation_of -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`mental or behavioral dysfunction`): For the query `(behavior, affects_inv, ?)`, the dictionary for `behavior` shows the edge `manifestation_of -> mental or behavioral dysfunction`. — Hard Negative contrast: `neoplastic process` is a hard negative for the same query, and the dictionary for `behavior` does not contain a `manifestation_of -> neoplastic process` edge.

**Rationale:** If the Head is a "manifestation of" the Tail, it means the Tail is the underlying process or condition that is expressing itself as the Head. This is a clear-cut case of the Tail affecting the Head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor-Patient Type Compatibility

**Signal:** [Positive] — This pattern provides a basic semantic sanity check, ensuring the Tail is a plausible "actor" and the Head is a plausible "patient" or target.

**Confidence:** [Medium] — This is a useful general principle, especially when structural signals are absent, but the types can be broad and may not always be cleanly separable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical and world knowledge, is the Tail entity an "actor" type (e.g., substance, process, event, force) and the Head entity a "patient" type (e.g., organism, object, function, state, organization) that can plausibly be affected by the Tail?

**Where to Apply:** Entity names and definitions, interpreted with domain knowledge.

**Accept if:** The Tail is a plausible causal agent for the Head (e.g., a chemical affecting a biological function, a law affecting an organization).

**Concrete Example:**
- For `[Positive]`: Principle: "An active agent (substance, process, law) can affect a passive entity (organism, function, organization)." — Correct answer type: For `(disease or syndrome, affects_inv, food)`, `food` is a substance (actor) that is known to affect health conditions like diseases (patient). This is a plausible interaction. — Hard Negative contrast: For `(vertebrate, affects_inv, anatomical abnormality)`, an `anatomical abnormality` is more of a state or property of the `vertebrate` itself, rather than an external agent acting upon it. The more typical "actors" are diseases, substances, or environmental factors.

**Rationale:** This pattern captures the core semantics of the `affects` relation at a high level. It is useful when specific lexical or structural patterns are missing, filtering out candidates where the causal direction is nonsensical (e.g., a specific organism affecting a general chemical class).

### Pattern 4.2: Non-Therapeutic Effect

**Signal:** [Positive] — This pattern captures a likely convention in the KG where `affects` is used for general, neutral, or harmful effects, distinguishing it from `treats` or `prevents`.

**Confidence:** [Low] — This is a subtle semantic distinction that explains certain hard negatives but may not be universally applied. It serves as a useful tie-breaker or final filter.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the primary or typical effect of the Tail on the Head something other than therapeutic or preventive?

**Where to Apply:** Entity names and definitions, interpreted with domain knowledge about the interaction.

**Accept if:** The effect is pathogenic (e.g., a poison), a side-effect, a general biological interaction, or a regulatory interaction, rather than a planned medical treatment.

**Concrete Example:**
- For `[Positive]`: Principle: "The `affects` relation typically describes general, neutral, or negative interactions, while `treats` or `prevents` describe specific therapeutic interventions." — Correct answer type: For `(disease or syndrome, affects_inv, food)`, food can influence a disease (e.g., a high-sugar diet affecting diabetes), but this is a general biological interaction, not typically framed as a "treatment". — Hard Negative contrast: For `(disease or syndrome, affects_inv, therapeutic or preventive procedure)`, a therapeutic procedure is by definition intended to treat or prevent a disease. This interaction is better described by `treats` or `prevents`, making `affects` a less precise label.

**Rationale:** This pattern helps to resolve ambiguity by adhering to an inferred ontological distinction within the KG. It prunes candidates that, while semantically plausible, are better described by a more specific relation like `treats`, which appears to be mutually exclusive with `affects`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. `causes` is the strongest positive structural signal.    |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply. `result_of` indicates contradictory causality.               |
| 3    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply. `treats`/`prevents` indicates a mutually exclusive relation. |
| 4    | 3.5        | [Positive] | [High]     | [Deterministic]   | High-confidence positive signal based on `manifestation_of`.               |
| 5    | 3.4        | [Positive] | [High]     | [Deterministic]   | High-confidence signal for the social/organizational domain.               |
| 6    | 2.1        | [Positive] | [High]     | [Semantic]        | Textual equivalent of 3.4, for when the structural link is missing.        |
| 7    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Broadly applicable pattern for biomedical cases (substance affecting entity). |
| 8    | 4.1        | [Positive] | [Medium]   | [Semantic]        | General semantic fallback when more specific signals are absent.           |
| 9    | 4.2        | [Positive] | [Low]      | [Semantic]        | A final, low-confidence check to distinguish `affects` from `treats`.      |

**Application order:** Apply patterns top-down. The high-confidence deterministic patterns (both positive and negative) should be evaluated first to quickly confirm or disqualify candidates. If these fire, lower-ranked patterns serve as confirmation. If no high-rank patterns fire, proceed down the list to the broader semantic and general knowledge patterns to find evidence.

**Priority rationale:**

- **Rank 1-3:** Patterns 3.1, 3.2, and 3.3 are ranked highest because they are deterministic structural checks for relations (`causes`, `result_of`, `treats`/`prevents`) with extremely strong positive or negative implications for `affects_inv`. They are the most precise filters.
- **Rank 4-5:** Patterns 3.5 and 3.4 are also high-precision deterministic signals (`manifestation_of`, `produces`) that point strongly toward an `affects` relationship in their respective domains.
- **Rank 6-7:** The textual patterns (2.1, 2.2) are ranked next. They are slightly less precise than direct structural links but still capture strong domain-specific semantics (legal effects on organizations, substances on biological entities).
- **Rank 8-9:** The General Knowledge patterns (4.1, 4.2) are ranked last. They are the most general and serve as fallbacks when more concrete textual or structural evidence is unavailable. They rely on broader semantic interpretation and are therefore lower in confidence than KG-observable signals.