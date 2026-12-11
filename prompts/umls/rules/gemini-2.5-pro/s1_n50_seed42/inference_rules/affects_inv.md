# Relation Analysis: `affects_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a substance, process, or activity that has a causal or influential impact on the Head entity. This is the inverse of the `affects` relation, so `(Tail, affects, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Overly Broad Chemical Category

**Signal:** [Negative] — This pattern fires on overly general categories that are less likely to be the specific agent in a biomedical interaction compared to their more specific subtypes.

**Confidence:** [High] — In curated knowledge graphs, relations are typically asserted between the most specific entities possible. A link from a general category is often a sign of a less precise or incorrect candidate.

**Verification Type:** [Deterministic] — This is a simple string match on the entity name.

**Verification Query:** Is the Tail's name exactly "chemical" or "organic chemical"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name is one of the specified general chemical terms.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`chemical`): The entity name is "chemical". — Correct answer contrast: `pharmacologic substance` is a more specific type of chemical, and thus a more plausible agent for a specific effect.

**Rationale:** The `affects` relation in a biomedical context typically describes a specific interaction. General categories like "chemical" are usually too broad to be the direct subject of such a relation; a more specific substance (e.g., `hormone`, `pharmacologic substance`) is the true agent. This pattern identifies candidates that are likely hypernyms of the correct answer, not the answer itself.

---

## 3. Structural Patterns

### Pattern 3.1: Component or Method

**Signal:** [Negative] — This pattern identifies candidates that are components or methods of a larger process, suggesting they are too granular and their effect is indirect.

**Confidence:** [High] — If an entity is explicitly defined as a `method_of` another, the encompassing entity is almost always the more appropriate subject for a high-level relation like `affects`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type.

**Verification Query:** Does the Tail have an outgoing `method_of` edge to any other entity?

**Where to Check:** The Tail entity's outgoing edges in the graph.

**Accept if:** The Tail entity has an edge of type `method_of`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): The dictionary entry for `diagnostic procedure` shows `- method_of_inv -> \`laboratory procedure\``, which implies the existence of the edge `(laboratory procedure, method_of, diagnostic procedure)`. — Correct answer contrast: The correct answer `diagnostic procedure` is the encompassing process and does not have an outgoing `method_of` edge in the provided data.

**Rationale:** The `affects` relation implies a certain level of direct influence. An entity that is merely a `method_of` another is likely too granular or indirect. The more encompassing process (in this case, `diagnostic procedure`) is the entity that is understood to "affect" the patient's condition, not the individual lab techniques it comprises.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent of Intervention or Pathology

**Signal:** [Positive] — This pattern favors candidates that are defined by their role in causing, treating, or diagnosing disease, as these are the most common subjects of the `affects` relation in a biomedical context.

**Confidence:** [Medium] — This relies on a semantic understanding of the entity's role, which is reliable but less binary than a structural or simple text match. It effectively separates specific agents from general biological components.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity primarily defined as an agent of intervention (like a drug or procedure) or a direct cause of pathology (like a toxin or dysfunction), rather than a substance for general metabolic support or a basic chemical building block?

**Where to Apply:** The name and definition of the Tail entity, interpreted through the lens of general biomedical domain knowledge.

**Accept if:** The Tail's primary role is to interact with, modify, or cause pathological or physiological states.

**Concrete Example:**
- For `[Positive]`: Principle: "Entities that `affect` a specific pathological process like a neoplasm are typically either interventions designed to modify it or other pathological agents that interact with it." — Correct answer type: `pharmacologic substance` is a drug (an intervention). `hazardous or poisonous substance` is a pathological agent. These fit the principle. — Hard Negative contrast: `vitamin` is primarily for normal metabolic function, not intervention in pathology. While deficiencies can cause disease, its primary definition is not as a pathological agent.

**Rationale:** This pattern captures the semantic intent of the `affects` relation in this knowledge graph. It distinguishes specific agents of change (drugs, toxins, other diseases) from general-purpose substances (`vitamin`, `steroid` in its structural role) or overly broad categories. The `affects` relation implies a more direct, often pathological or therapeutic, interaction than simply being present in the same biological system.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are components or methods of a larger process.                              |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates that are overly broad chemical categories.                                       |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To score remaining candidates based on their semantic role as an agent of intervention or pathology.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a high-precision, deterministic, structural rule. If a candidate is a `method_of` something else, it is very likely an incorrect answer representing an indirect effect, making this a strong disqualifier.
- **Pattern 2.1 is ranked second** as another high-precision negative filter. It relies on a common principle in KG construction (linking to the most specific entity) and is deterministic, making it a reliable way to prune overly general candidates.
- **Pattern 4.1 is ranked last** because it is semantic and requires interpretation, making it less precise than the deterministic negative filters. It serves as the primary positive signal to differentiate between the remaining plausible candidates that were not filtered out by the higher-ranked, more precise negative patterns. It captures the core meaning of the relation in this domain.