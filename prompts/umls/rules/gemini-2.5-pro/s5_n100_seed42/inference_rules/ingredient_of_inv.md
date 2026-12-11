# Relation Analysis: `ingredient_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a product or mixture of which the Tail is an ingredient or component. For the query `(clinical drug, ingredient_of_inv, ?)` this means the Tail is an ingredient of a clinical drug.

---

## 2. Textual Patterns

### Pattern 2.1: Hazardous/Poisonous Substance Exclusion

**Signal:** [Negative] — A substance primarily defined by its toxicity or as a pesticide is not a valid ingredient for a clinical drug.

**Confidence:** [High] — This is a strong, common-sense exclusion criterion based on the primary purpose of the entities.

**Verification Type:** [Semantic] — This requires interpreting the definition to identify concepts of toxicity, not just matching keywords.

**Verification Query:** Does the Tail's name or definition explicitly describe it as a poison, hazardous substance, or pesticide?

**Where to Look:** The Tail entity's name and definition text.

**Accept if:** The definition contains terms like "poison", "hazardous", "harm to organisms", or "pest control".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms, usually by chemical reaction or other activity on the molecular scale..." — Correct answer contrast: The definition for `antibiotic` describes it as "active against bacteria" for "fighting bacterial infections," which is a therapeutic purpose, not a generally toxic one.

**Rationale:** Clinical drugs are intended for therapeutic use and are subject to safety regulations. Substances whose primary definition is based on toxicity are fundamentally incompatible with this purpose and can be confidently excluded. This pattern effectively filters out candidates that are contextually inappropriate.

---

## 3. Structural Patterns

### Pattern 3.1: Therapeutic Action Marker

**Signal:** [Positive] — A substance that has a known therapeutic action, such as treating or preventing a disease, is a very strong candidate for being an active ingredient in a clinical drug.

**Confidence:** [High] — The presence of a `treats` or `prevents` edge is a direct, explicit representation of the function expected from a drug's active ingredient.

**Verification Type:** [Deterministic] — This pattern relies on the explicit existence of a specific edge type, which is a binary check.

**Verification Query:** Does the Tail have an outgoing `treats` or `prevents` edge in the knowledge graph?

**Where to Check:** The Tail candidate's list of outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of type `treats` or `prevents`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`antibiotic`): `- treats -> disease or syndrome` — Hard Negative contrast: The entity dictionary for `hormone` shows it has `complicates`, `disrupts`, and `affects` edges, but no `treats` or `prevents` edges.

**Rationale:** This pattern identifies candidates that are explicitly modeled in the graph as having a therapeutic effect. Since clinical drugs are created to produce such effects, any substance with this property is a highly plausible active ingredient. This provides a very precise, though not exhaustive, signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Pharmaceutical Role Plausibility

**Signal:** [Positive] — This pattern uses domain knowledge to assess if a candidate fits the role of an "ingredient" in the specific context of a "clinical drug".

**Confidence:** [Medium] — This reasoning is powerful but requires interpretation and is less certain than a direct structural or textual signal. It helps distinguish between chemically similar but functionally different substance classes.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a pharmacology domain perspective, is the Tail a recognized class of active pharmaceutical ingredient (API), excipient, or other formulation component?

**Where to Apply:** The Tail's entity name and definition, interpreted with general knowledge of drug formulation and manufacturing.

**Accept if:** The Tail represents a class of substances known to be used in formulating drugs, either as the main active component or as a supporting substance (e.g., filler, solvent, stabilizer).

**Concrete Example:**
- For `[Positive]`: Principle: "Clinical drugs are formulations of active ingredients (APIs) and inactive excipients." — Correct answer type: `antibiotic` is a classic class of API. `lipid` is a class of substance often used as an excipient for solubility or in drug delivery systems. `steroid` is a structural class of molecules frequently used as APIs. — Hard Negative contrast: `hazardous or poisonous substance` is excluded by its definition of causing harm. `amino acid peptide or protein` is a very broad class of biological building blocks; while specific peptides can be drugs, this general category is not a typical ingredient class in a formulation context.

**Rationale:** Many substances can be ingredients in a general sense, but only certain types are used to formulate clinical drugs. This pattern leverages domain knowledge of pharmacology to identify candidates that are plausible components of a pharmaceutical product, providing a crucial filter when more direct textual or structural signals are absent or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Semantic          | Always apply first to exclude clearly inappropriate candidates.            |
| 2    | 3.1        | Positive | High       | Deterministic     | Apply to find high-confidence candidates with explicit therapeutic action. |
| 3    | 4.1        | Positive | Medium     | Semantic          | Apply as a general filter when more precise signals are not present.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-confidence negative filter. Excluding definitively incorrect candidates (like poisons) is a highly precise operation that should be performed before any positive inference.
- **Pattern 3.1 is ranked second** because it is a high-confidence, deterministic positive signal. An explicit `treats` or `prevents` edge is strong, unambiguous evidence. It is ranked below the negative filter because a single strong negative signal is often more decisive than a single strong positive one.
- **Pattern 4.1 is ranked third** because it provides the broadest coverage but relies on semantic interpretation and domain knowledge, making it less precise than the other two. It serves as the essential fallback to evaluate the many plausible candidates that lack the explicit negative or positive signals captured by the higher-ranked patterns.