# Relation Analysis: `prevents_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an intervention (e.g., a substance, device, or procedure) that prevents the occurrence of the Head entity, which is typically a negative health outcome (e.g., a disease, dysfunction, or process).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Negative Outcome or Harmful Agent

**Signal:** [Negative] — An entity that is itself a harmful substance or a negative health outcome cannot logically be an agent of prevention.

**Confidence:** [High] — This represents a fundamental semantic contradiction with the `prevents` relation.

**Verification Type:** [Semantic] — This requires interpreting the name and definition to determine if the entity is harmful or a negative condition.

**Verification Query:** Does the Tail's name or definition identify it as a negative health outcome, a harmful substance, or a poison?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The Tail's name contains keywords like "hazardous," "poisonous," or "injury," or its definition describes it as causing harm.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Correct answer contrast: `medical device` is described as intended for medical purposes to "benefit patients by helping health care providers diagnose and treat patients."

**Rationale:** The `prevents_inv` relation implies the Tail is a beneficial or protective intervention. Entities that are explicitly defined as harmful or as negative conditions are fundamentally incompatible with this role. This pattern effectively disqualifies entire categories of semantically inappropriate candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Preventing Agent

**Signal:** [Positive] — An entity that is already known to prevent other conditions is a plausible candidate for preventing the specific Head entity.

**Confidence:** [High] — The presence of existing `prevents` edges indicates the Tail belongs to the class of "preventive agents," which is a strong prerequisite.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have at least one outgoing `prevents` edge to any other entity in the graph?

**Where to Check:** The Tail's neighbor list in the entity dictionary.

**Accept if:** The Tail's neighbor list contains an entry of the form `- prevents -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`medical device`): `- prevents -> injury or poisoning` — Hard Negative contrast: `hazardous or poisonous substance` has no outgoing `prevents` edges in its provided neighbor list.

**Rationale:** This pattern acts as a powerful type-check based on graph structure. For `(Tail, prevents, Head)` to be true, the Tail must be an entity capable of prevention. The most reliable evidence for this capability is observing that it already prevents other things in the knowledge graph. This pattern effectively filters out entities that are not interventions.

### Pattern 3.2: Co-occurrence with `treats_inv`

**Signal:** [Positive] — Prevention and treatment are closely related therapeutic actions, and an entity that treats a condition is a plausible candidate for also preventing it.

**Confidence:** [Medium] — This is a strong correlation observed in the data, but it is not a strict rule. Some entities may treat but not prevent, and some hard negatives also exhibit this pattern.

**Verification Type:** [Deterministic] — This is a direct check for an existing edge between the Head and Tail.

**Verification Query:** Does a `treats_inv` edge already exist from the Head to the Tail?

**Where to Check:** The Head's neighbor list in the sample data's "Existing relations with Head" field, or the Head's full neighbor list.

**Accept if:** An edge `(Head, treats_inv, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure` in Sample 1): For the query `(disease or syndrome, prevents_inv, ?)`, the sample data shows `therapeutic or preventive procedure` has an existing relation `treats_inv` with the head. — Hard Negative contrast: In Sample 2, `therapeutic or preventive procedure` is a hard negative for `mental or behavioral dysfunction` and does not have a `treats_inv` link with it.

**Rationale:** The `treats` and `prevents` relations often apply to the same pairs of (Intervention, Condition). The existence of a `treats_inv` edge is strong evidence that the Tail is a relevant intervention for the Head, making a `prevents_inv` relation more likely. It helps distinguish between generally plausible interventions and those specifically relevant to the Head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specificity Mismatch between Agent and Condition

**Signal:** [Negative] — This pattern fires to disqualify candidates where a highly specific intervention is paired with an overly broad category of disease.

**Confidence:** [Medium] — This is a reliable heuristic for a specific failure mode (over-generalization) but requires a semantic understanding of entity specificity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a very high-level, general category of ailment (like 'disease or syndrome'), while the Tail is a specific class of intervention (like 'antibiotic' or 'pharmacologic substance')?

**Where to Apply:** The names of the Head and Tail entities to assess their relative level of abstraction in a medical ontology.

**Accept if:** The Head entity represents a top-level category (e.g., `disease or syndrome`) and the Tail represents a specific class of substance (e.g., `antibiotic`, `pharmacologic substance`).

**Concrete Example:**
- For `[Negative]`: Principle: "Specific drugs target specific diseases, not abstract, high-level categories." — Hard Negative type: In the query `(disease or syndrome, prevents_inv, antibiotic)`, the tail `antibiotic` is a specific class of substance. It is unlikely to prevent the entire abstract category of `disease or syndrome`; rather, it prevents specific bacterial diseases. — Correct answer contrast: A `therapeutic or preventive procedure` (which can represent general actions like sanitation) is more plausibly said to prevent "disease" in a general sense.

**Rationale:** This pattern captures an ontological mismatch. While a specific drug prevents a specific disease, it's a semantic overstatement to say it prevents the abstract concept of "disease." This pattern explains why substance-like entities are often hard negatives for the most general Head nodes, even if they are valid preventives for more specific conditions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | As a primary filter; candidates without outgoing `prevents` edges are suspect. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | To disqualify any candidate that is semantically harmful or a negative outcome. |
| 3    | 4.1        | [Negative] | [Medium]   | [Semantic]        | To disqualify pairings of specific agents with overly general conditions.       |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As a positive signal when a `treats_inv` link already exists.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic structural filter. It effectively establishes if a candidate is an "intervention-type" entity, which is a necessary condition. It has high precision and good coverage for filtering out irrelevant entity types.
- **Pattern 2.1** is ranked second. It is a high-confidence negative pattern that catches semantically incompatible candidates. It is ranked below 3.1 only because 3.1 is a broader positive filter, while 2.1 is a more targeted disqualifier.
- **Pattern 4.1** is ranked third. It is a negative pattern that addresses a specific, subtle error mode (specificity mismatch) that the structural patterns miss. Its precision in the cases it applies to is high, making it more valuable than a simple correlation.
- **Pattern 3.2** is ranked last. It captures a common but imperfect correlation (`treats` co-occurring with `prevents`). While useful, the samples show it can apply to both correct answers and hard negatives, giving it lower precision than the patterns ranked above it. It serves as a good secondary signal but not a primary discriminator.