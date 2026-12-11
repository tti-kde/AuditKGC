# Relation Analysis: `causes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an effect (a disease, abnormality, or pathological function) that is caused by the Tail entity. This is the inverse of the `causes` relation, so `(Head, causes_inv, Tail)` is equivalent to `(Tail, causes, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Causal Language in Tail's Definition

**Signal:** [Positive] — The Tail's own definition explicitly states it has a capacity to cause harm, making it a plausible causal agent for the Head's pathological condition.

**Confidence:** [High] — A definition stating that an entity causes injury or harm is very strong evidence for a causal relationship with a specific injury or harm.

**Verification Type:** [Semantic] — This requires interpreting the meaning of the definition, not just matching keywords.

**Verification Query:** Does the Tail's definition contain phrases indicating it is a cause of harm, injury, disease, or other pathological conditions?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The definition contains language describing the entity as a cause of negative biological outcomes (e.g., "cause death, injury or harm", "infectious agent").

**Concrete Example:**
- For `[Positive]`: Correct answer (`hazardous or poisonous substance`): "In biology, poisons are substances that cause death, injury or harm to organisms..." — Hard Negative contrast: The definition for `pharmacologic substance` ("Pharmacology is the branch of biology concerned with the study of drug or medication action...") describes its study and action, not an inherent capacity to cause harm.

**Rationale:** This pattern leverages the formal definition of an entity. If an entity is defined by its ability to cause harm, it is a prime candidate for being the cause of a specific harmful outcome.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Causes a Superclass of the Head

**Signal:** [Positive] — If the Tail is known to cause a general category of condition, it is a strong candidate for causing a specific condition within that category.

**Confidence:** [High] — This pattern follows a standard deductive reasoning path (subsumption), which is typically reliable in well-structured ontologies.

**Verification Type:** [Deterministic] — This pattern relies on checking for the existence of specific, declared edges in the graph.

**Verification Query:** Does the Tail have a `causes` edge to an entity `Z` to which the Head has an `isa` edge?

**Where to Check:** Outgoing `causes` edges from the Tail candidate and outgoing `isa` edges from the Head entity.

**Accept if:** There exists an entity `Z` such that the graph contains both `(Tail, causes, Z)` and `(Head, isa, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`biologically active substance`) for query `(congenital abnormality, causes_inv, ?)`:
  - `biologically active substance`: `- causes -> \`anatomical abnormality\``
  - `congenital abnormality`: `- isa -> \`anatomical abnormality\``
  The pattern fires with `Z` = `anatomical abnormality`.
- Hard Negative contrast: For the same query, consider the hard negative `enzyme`. The `enzyme` entity has `causes` edges to `disease or syndrome`, `injury or poisoning`, etc., but not to `anatomical abnormality`. Therefore, the pattern does not fire.

**Rationale:** This pattern formalizes the common-sense inference that if something causes "abnormalities" in general, it's a good candidate for causing a specific "congenital abnormality".

### Pattern 3.2: Tail Treats or Prevents the Head

**Signal:** [Negative] — An entity that treats or prevents a condition is fundamentally opposed to being its cause. This is a powerful exclusion criterion.

**Confidence:** [High] — In biomedical ontologies, "treats" and "causes" are typically modeled as mutually exclusive for the same head-tail pair.

**Verification Type:** [Deterministic] — This is a direct check for the presence of specific edges.

**Verification Query:** Does the Head have a `treats_inv` or `prevents_inv` edge pointing to the Tail?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The graph contains an edge `(Head, treats_inv, Tail)` or `(Head, prevents_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pharmacologic substance`) for query `(pathologic function, causes_inv, ?)`: The sample data shows an existing relation `treats_inv` from the head to the candidate. The `pharmacologic substance` dictionary entry confirms this: `- treats -> \`pathologic function\``.
- Correct answer contrast: Correct answers for this query, like `hazardous or poisonous substance`, do not have a `treats_inv` or `prevents_inv` relationship with `pathologic function`.

**Rationale:** This pattern captures a strong, logical opposition. A substance is either the problem (cause) or the solution (treatment/prevention), but rarely both in the same context. Finding a `treats` or `prevents` relation is a reliable signal to disqualify a candidate.

### Pattern 3.3: Overly General Tail Candidate

**Signal:** [Negative] — Very general categories are less informative and often less likely to be the intended answer than their more specific children.

**Confidence:** [Medium] — This is a strong heuristic for pruning, but occasionally a general category might be the most appropriate answer available.

**Verification Type:** [Semantic] — Assessing whether a category is "overly general" requires some interpretation of the hierarchy, though it can be approximated by counting children.

**Verification Query:** Is the Tail entity a high-level superclass with many distinct types of children?

**Where to Check:** The Tail's `isa_inv` neighbors in the entity dictionary.

**Accept if:** The Tail entity has a large number of `isa_inv` neighbors (e.g., >10), indicating it is a broad superclass.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`chemical`) for query `(disease or syndrome, causes_inv, ?)`: The dictionary entry for `chemical` lists 21 `isa_inv` neighbors, including `antibiotic`, `enzyme`, `hormone`, and `hazardous or poisonous substance`, confirming it is a broad category.
- Correct answer contrast: A correct answer for a similar query, `hazardous or poisonous substance`, has zero `isa_inv` neighbors listed, indicating it is a more specific concept. The negative pattern does not fire on it.

**Rationale:** Causal statements are most useful when they are specific. This pattern disfavors abstract candidates like "chemical" when more precise options like "hazardous or poisonous substance" (which is a type of chemical) are available, reflecting a preference for informational specificity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent's Primary Role is Harmful

**Signal:** [Positive] — This pattern favors candidates whose fundamental nature or defining characteristic is to be harmful, toxic, or pathogenic.

**Confidence:** [Medium] — This is a strong domain heuristic but can be subjective. Some entities have dual roles (e.g., a chemotherapy drug is both a `pharmacologic substance` and a `hazardous substance`).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires applying domain knowledge about the entity's typical role.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity primarily known for causing harm or disease, rather than for a therapeutic or neutral purpose?

**Where to Apply:** The Tail's name and definition, interpreted through the lens of general biomedical knowledge.

**Accept if:** The entity's name or common understanding implies it is a toxin, pathogen, or other inherently harmful agent (e.g., contains "poisonous", "hazardous", "virus", "bacterium").

**Concrete Example:**
- For `[Positive]`: Principle: "Agents defined by their harmful nature are more likely causes of pathology than agents with therapeutic or neutral roles." — Correct answer type: `hazardous or poisonous substance` is defined by its toxicity. `virus` is an obligate pathogen. These are strong candidates. — Hard Negative contrast: `pharmacologic substance` is primarily for treatment. `food` is primarily for nutrition. `chemical` is a neutral, general category. These are weaker a priori candidates for causing harm.

**Rationale:** This pattern provides a crucial tie-breaking signal when structural or textual evidence is ambiguous. It uses domain knowledge to assess the a priori likelihood of an entity being a cause of harm, prioritizing entities whose fundamental nature is pathogenic or toxic over those that are typically beneficial or neutral. This explains why `hazardous or poisonous substance` is a better candidate than `pharmacologic substance` for causing `injury or poisoning`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to exclude candidates that treat/prevent the condition. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates that cause a superclass of the Head.              |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when Tail's definition is available and informative.                 |
| 4    | 3.3        | [Negative] | [Medium]   | [Semantic]        | Apply to penalize overly general candidates like "chemical" or "substance". |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or tie-breaker based on the entity's intrinsic nature.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-confidence, deterministic exclusion rule. Identifying a candidate as a treatment is the fastest way to disqualify it as a cause.
- **Pattern 3.1** is ranked second. It is a high-confidence, deterministic positive signal based on logical subsumption, making it very reliable for identifying strong candidates.
- **Pattern 2.1** is ranked third. It is also high-confidence but relies on semantic interpretation of text, which can be less consistently available or parsable than graph structure.
- **Pattern 3.3** is ranked fourth. This negative heuristic is useful for pruning the search space by removing common, low-utility candidates, but it is less precise than the higher-ranked patterns.
- **Pattern 4.1** is ranked last. It is the most general and subjective pattern, relying on domain knowledge outside the KG. It is best used as a final check or to break ties when more concrete signals are absent or conflicting.