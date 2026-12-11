# Relation Analysis: `part_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is a constituent component, substance, or characteristic of the Tail entity, which represents the whole.

---

## 2. Textual Patterns

### Pattern 2.1: Component of Organism

**Signal:** [Positive] — This pattern identifies the common biological paradigm where a lower-level component is part of a higher-level, complete organism.

**Confidence:** [High] — This is a fundamental and frequently observed type of part-whole relationship in this dataset, especially for heads like 'tissue' or 'abnormality'.

**Verification Type:** [Semantic] — It requires recognizing entity names as either components/conditions or whole organisms, which is an interpretive step.

**Verification Query:** Does the Head entity name refer to an anatomical part, component, or condition (e.g., 'tissue', 'abnormality'), and does the Tail entity name refer to a type of whole organism (e.g., 'animal', 'plant', 'fungus')?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head is a component/condition and the Tail is a whole organism.

**Concrete Example:**
- For `[Positive]`: Correct answer (`animal`): The head `tissue` is a component, and the tail `animal` is a whole organism. This is a valid part-whole relationship. — Hard Negative contrast: For the query `(tissue, part_of, ?)`, the hard negative `gene or genome` is another component, not a whole organism that contains tissue.

**Rationale:** This pattern captures the most common hierarchical structure in biology: components make up a whole organism. Many queries, such as those with heads like `tissue`, `anatomical abnormality`, or `congenital abnormality`, correctly link to tails that are types of organisms.

### Pattern 2.2: Inverted Biological Hierarchy

**Signal:** [Negative] — This pattern fires when the candidate relationship violates the fundamental principle of meronymy, where a part cannot contain the whole.

**Confidence:** [High] — A part-whole relationship is asymmetric and hierarchical. A candidate that inverts this hierarchy is fundamentally incorrect.

**Verification Type:** [Semantic] — This requires general knowledge of biological scale to determine which entity is the component and which is the whole.

**Verification Query:** Based on general biological knowledge, is the Tail entity a component of the Head entity?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Tail is a component of the Head (e.g., Tail is 'gene', Head is 'tissue').

**Concrete Example:**
- For `[Negative]`: Hard Negative (`gene or genome`): For the query `(tissue, part_of, ?)`, the candidate `gene or genome` is a part of a cell, which is a part of a tissue. Therefore, the hierarchy is inverted, making this an invalid `part_of` relationship. — Correct answer contrast: For the correct answer `animal`, a tissue is a part of an animal, which respects the hierarchy.

**Rationale:** This is a powerful and precise negative pattern. The `part_of` relation requires the Head to be a constituent of the Tail. If the Tail is actually a constituent of the Head, the relationship is invalid. This effectively prunes candidates that are at a lower level of biological organization than the head.

### Pattern 2.3: Substance within a Structure

**Signal:** [Positive] — This pattern identifies a specific type of part-whole relationship where a non-structural substance is contained within a larger anatomical structure.

**Confidence:** [Medium] — This pattern is highly precise for substance-like heads but has lower coverage as it does not apply to component or abnormality heads.

**Verification Type:** [Semantic] — It requires interpreting entity names as substances versus structures.

**Verification Query:** Does the Head entity name refer to a substance (e.g., 'body substance'), and does the Tail entity name refer to a composite anatomical structure (e.g., 'organ', 'body part')?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head is a substance and the Tail is a containing structure that is not a whole organism.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component`): For the query `(body substance, part_of, ?)`, the tail `body part organ or organ component` is a structure that contains substances. — Hard Negative contrast: The hard negative `animal` is a whole organism. While an animal contains substances, the relationship is less direct in this ontology than substance-to-organ.

**Rationale:** This pattern handles cases that deviate from the simple "component of organism" rule. Some entities, like `body substance`, are parts of intermediate structures (organs) rather than being considered direct parts of a whole organism in this knowledge graph's hierarchy.

---

## 3. Structural Patterns

N/A

**Rationale:** The provided entity dictionary snippets do not contain sufficient verbatim evidence to construct a reliable and generalizable structural pattern. For instance, while co-occurring relations like `contains_inv` exist between heads and tails in some samples (e.g., Sample 3), they also exist for hard negatives, making them non-discriminative. Similarly, expected inverse relations (`part_of_inv`) or other path-based patterns are not consistently present across the samples to meet the strict evidence requirements.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Adherence to Meronymic Level

**Signal:** [Positive] — This pattern favors candidates that represent the most direct or conventional "whole" for a given "part," reflecting common ontological modeling principles.

**Confidence:** [Low] — This is a soft preference rather than a hard rule, as transitivity means longer-distance part-whole relations are not strictly incorrect. It is best used to rank candidates when multiple seem plausible.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common biological organization, is the Tail the most immediate and logical super-structure for the Head?

**Where to Apply:** Use general knowledge of biological hierarchies (e.g., cell → tissue → organ → system → organism).

**Accept if:** The Tail represents the next level up in the standard biological hierarchy from the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Ontologies often model part-whole relations between adjacent levels of organization." — Correct answer type: For `(body substance, part_of, ?)`, the candidate `body part organ or organ component` is the immediate container. — Hard Negative contrast: The candidate `animal` is a higher-level container, making the relationship less direct. The KG appears to prefer the more granular `organ` level for substances.

**Rationale:** This pattern captures the nuance that while a cell is part of an animal, it's more precisely part of a tissue. When the KG provides evidence of preferring a specific level of granularity (like in Sample 3, where `organ` is correct but `animal` is not), this principle can help select the best candidate among several technically correct options. It serves as a fallback when textual patterns are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply first to eliminate candidates that violate the basic part-whole hierarchy.                   |
| 2    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Apply when the Head is a substance to find a specific structural container.                               |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply for component/abnormality Heads to find a whole organism Tail. This is the most common positive case. |
| 4    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback to resolve ambiguity between multiple plausible candidates based on hierarchical level. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.2 (Inverted Biological Hierarchy)** is ranked first because it is a definitive exclusion rule with very high precision. If the proposed relationship inverts the natural hierarchy, it is fundamentally wrong.
- **Pattern 2.3 (Substance within a Structure)** is ranked second. Although it has lower coverage, it is highly precise for the specific case of substance-like heads, which act as an exception to the more general "part of organism" rule.
- **Pattern 2.1 (Component of Organism)** is ranked third. It has high confidence and covers the majority of cases in the samples, but the more specific exception (Pattern 2.3) should be checked first.
- **Pattern 4.1 (Adherence to Meronymic Level)** is ranked last. It is a general principle that is useful for tie-breaking or reasoning when KG signals are sparse, but it is less precise than the textual patterns derived directly from entity names and observed sample structures.