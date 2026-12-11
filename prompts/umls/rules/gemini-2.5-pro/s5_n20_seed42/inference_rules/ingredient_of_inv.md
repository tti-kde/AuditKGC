# Relation Analysis: `ingredient_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a product (e.g., `clinical drug`), and the Tail is a substance or material that is an ingredient of the Head. This corresponds to the underlying base relation `(Tail, ingredient_of, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Pharmacological Context

**Signal:** [Positive] — This is a positive signal because the Head is a `clinical drug`, so its ingredients are highly likely to be substances defined in pharmacological or biomedical terms.

**Confidence:** [High] — The shared domain context between a drug and its components provides a very reliable signal.

**Verification Type:** [Semantic] — This pattern requires interpreting terms within the context of pharmacology, not just matching literal strings.

**Verification Query:** Does the Tail's name or definition contain keywords related to pharmacology, medicine, or biological activity, such as "drug", "medication", "pharmacologic", "active", "therapeutic", "reagent", or "diagnostic"?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name or definition contains one or more of the specified keywords indicating a role in medicine or biology.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): "Pharmacology is the branch of biology concerned with the study of drug or medication action..." — Hard Negative contrast: The definition for `element ion or isotope` ("Isotopes are variants of a particular chemical element...") contains no pharmacological terms.

**Rationale:** A `clinical drug` is, by definition, a pharmacological product. Its ingredients, particularly the active ones, will almost always be describable in pharmacological terms. This pattern identifies candidates that belong to the same domain as the head entity.

### Pattern 2.2: Toxin/Poison Exclusion

**Signal:** [Negative] — This is a negative signal because an entity primarily categorized by its toxicity is conceptually opposite to an ingredient for a therapeutic product.

**Confidence:** [Medium] — While many drugs have toxic side effects, being categorized primarily as a "poison" or "hazardous substance" makes it an unlikely ingredient for a `clinical drug`. The rule is strong but might have rare exceptions.

**Verification Type:** [Semantic] — This pattern requires identifying the concept of toxicity, which can be expressed with various words.

**Verification Query:** Is the Tail entity's primary definition centered on it being a poison, toxin, or hazardous substance?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The name or definition contains keywords like "poisonous", "hazardous", "toxic", or describes the substance's primary characteristic as causing harm, injury, or death.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Correct answer contrast: The definition for `antibiotic` ("...substance active against bacteria...") focuses on a therapeutic action, not general toxicity.

**Rationale:** This pattern works by identifying candidates whose primary classification is incompatible with the purpose of a `clinical drug`. While drugs can be dangerous, their ingredients are selected for therapeutic or formulation purposes, not for their toxicity.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Is an Ingredient

**Signal:** [Positive] — If a candidate is already known to be an ingredient of anything in the knowledge graph, it's a strong indicator that its role is that of a component, making it a plausible ingredient for other products.

**Confidence:** [High] — This pattern relies on an explicit statement of the candidate's function in the graph. The presence of an `ingredient_of` edge is direct evidence of the candidate's role as a component.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does the Tail entity have an outgoing `ingredient_of` edge to any other entity in the graph?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's graph properties or neighbor list shows it has an outgoing `ingredient_of` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`food`): `Graph Property: ... ingredient_of(1)` — Hard Negative contrast: The graph properties for `hormone` do not list any outgoing `ingredient_of` edges (`Top relations: complicates(15), interacts_with_inv(14), disrupts(12), produces_inv(12), affects(11)`).

**Rationale:** This pattern identifies candidates that have been explicitly modeled as ingredients. This structural role is highly generalizable and suggests the candidate is a component-type entity, which is exactly what is needed for the `ingredient_of_inv` relation with `clinical drug`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Physiological Role vs. Compositional Class

**Signal:** [Negative] — This is a negative signal because the ontology appears to distinguish between substances defined by their natural role in a healthy organism and substances defined by their chemical class or use in formulations.

**Confidence:** [Medium] — The distinction is subtle and requires domain knowledge to apply, but it correctly separates several hard negatives from correct answers.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity primarily defined by its natural, endogenous role in a biological system (e.g., as a fundamental building block or signaling molecule) rather than as a chemical or therapeutic category?

**Where to Apply:** The Tail entity's name and definition, interpreted with biomedical domain knowledge.

**Accept if:** The entity is a category for a substance's natural physiological function (like a hormone or a proteinogenic amino acid).

**Concrete Example:**
- For `[Negative]`: Principle: "Entities defined by their natural physiological role are treated differently from entities defined as compositional classes." — Hard Negative type: `hormone` is defined as a natural signaling molecule produced by glands. `amino acid peptide or protein` is defined as a biosynthetic building block of life. These are physiological roles. — Correct answer contrast: `steroid` is a chemical structure class, and `antibiotic` is a therapeutic use class. These are compositional/functional categories suitable as ingredients.

**Rationale:** This pattern captures a key ontological distinction that is not obvious from text keywords or simple graph structure. `Clinical drug` is a formulated product, and its ingredients are typically drawn from compositional classes (e.g., `lipid`, `steroid`) or therapeutic classes (`antibiotic`), not from classes defined by a natural physiological role (`hormone`).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. If a candidate is explicitly an ingredient of anything, it's a very strong candidate. |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when a candidate's name/definition suggests a role in medicine or pharmacology.                     |
| 3    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Apply as a filter to remove candidates primarily defined by toxicity.                                     |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply as a fallback to distinguish between compositional classes and physiological role classes.          |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it uses direct, explicit structural evidence of the candidate's role as a component, which is the most precise signal for an "ingredient" relation.
- **Pattern 2.1** is ranked second because sharing a specific domain context (pharmacology) with the `clinical drug` head is a very strong, high-precision positive signal.
- **Pattern 2.2** is ranked third as a reliable negative filter. While not a positive signal, ruling out candidates based on a conflicting primary definition is a precise operation.
- **Pattern 4.1** is ranked last because it requires the most interpretation and domain knowledge. It is a valuable tool for resolving ambiguity among otherwise similar candidates (e.g., `steroid` vs. `hormone`) but is less direct than the other patterns.