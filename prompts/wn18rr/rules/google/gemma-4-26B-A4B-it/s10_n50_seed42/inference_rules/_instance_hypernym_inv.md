# Relation Analysis: `_instance_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Head is the hypernym (category/class) and the Tail is a specific instance of that Head.

---

## 2. Textual Patterns

### Pattern 2.1: Name Substring Match

**Signal:** [Positive] — If the Tail's name contains the Head's name, it is highly likely to be a specific instance of that named concept.

**Confidence:** [High] — While not universal, name containment is a very strong indicator of an instance-of relationship for geographical features and named objects.

**Verification Type:** [Deterministic] — This relies on a literal string comparison between the two entity names.

**Verification Query:** Does the Tail's entity name contain the Head's entity name as a substring?

**Where to Look:** Examine the strings of both the Head entity name and the Candidate Tail entity name.

**Accept if:** The Head's name is a substring of the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__puget_sound_NN_1`): "puget sound" contains "sound" — Hard Negative contrast: `__north_sea_NN_1` does not contain "sound".
- For `[Negative]`: Hard Negative (`__north_sea_NN_1`): "north sea" does not contain "sound" — Correct answer contrast: `__long_island_sound_NN_1` does contain "sound".

**Rationale:** Many instances in knowledge graphs are named after their category (e.g., "Puget Sound" is an instance of a "Sound").

### Pattern 2.2: Definition Keyword Match

**Signal:** [Positive] — If the Tail's description explicitly mentions the Head's name or a synonymous profession/type, it provides evidence of an instance relationship.

**Confidence:** [Medium] — Descriptions are helpful but can sometimes be generic or omit the specific hypernym.

**Verification Type:** [Semantic] — Requires interpreting whether the keywords in the definition denote the same semantic category as the Head.

**Verification Query:** Does the Tail's definition contain a noun phrase that identifies it as an instance of the Head's category?

**Where to Look:** Examine the "Description" field of the Tail entity.

**Accept if:** The Tail's description contains the Head's name or a direct semantic equivalent (e.g., if Head is "physician", Tail's description includes "physician").

**Concrete Example:**
- For `[Positive]`: Correct answer (`__sigmund_freud_NN_1`): "Austrian neurologist" matches Head `__neurologist_NN_1` — Hard Negative contrast: `__fallot_NN_1` is described as a "French physician," which is a different (broader) category.
- For `[Negative]`: Hard Negative (`__fallot_NN_1`): "French physician" does not match "neurologist" — Correct answer contrast: `__sigmund_freud_NN_1` specifically uses the term "neurologist".

**Rationale:** Entity descriptions often explicitly state the taxonomic role of the entity.

---

## 3. Structural Patterns

N/A

---

## 4. General Knowledge Patterns

### Pattern 4.1: Taxonomic Integrity (Instance vs. Class)

**Signal:** [Positive] — The Tail must be an individual, specific entity (an instance) rather than another general category or a superclass of the Head.

**Confidence:** [High] — This is a fundamental property of the `_instance_hypernym` relation.

**Verification Type:** [Semantic] — Requires domain reasoning to distinguish between an individual entity and a collective or categorical entity.

**Verification Query:** Is the Tail an individual entity rather than a general class or superclass of the Head?

**Where to Apply:** Consider the semantic nature of the Head (the class) and the Tail (the potential instance). Determine if the Tail is a single specific entity or a broad grouping.

**Accept if:** The Tail represents a unique, singular entity that falls within the definition of the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "An instance must be a specific member of a class, not the class itself or a broader category." — Correct answer type: `__sigmund_freud_NN_1` is a specific person (an instance of a neurologist) — Hard Negative contrast: `__physician_NN_1` is a general class/superclass, not a specific individual.
- For `[Negative]`: Principle: "The relation cannot link a class to its own superclass." — Hard Negative type: `__physician_NN_1` is a superclass of `__neurologist_NN_1` — Correct answer contrast: `__sigmund_freud_NN_1` is a specific member of the class.

**Rationale:** This distinguishes between "moving up" the hierarchy (hypernymy) and "moving down" the hierarchy (instantiation).

### Pattern 4.2: Categorical Exclusivity (Subclass Specificity)

**Signal:** [Positive] — The Tail must satisfy the specific constraints of the Head's subclass, not just any member of a related sibling class.

**Confidence:** [High] — This is crucial for distinguishing between closely related entities (e.g., different types of water bodies or professionals).

**Verification Type:** [Semantic] — Requires reasoning about the specific attributes that differentiate subclasses within a larger domain.

**Verification Query:** Does the Tail possess the specific defining characteristics of the Head's subtype, as opposed to a related but different subtype?

**Where to Apply:** Evaluate the semantic distinction between the Head's category and the Candidate's category within their shared domain.

**Accept if:** The Tail is a member of the specific subclass defined by the Head, and not a member of a different, co-occurring subclass.

**Concrete Example:**
- For `[Positive]`: Principle: "An instance of a specific subtype must belong to that subtype, not a parallel one." — Correct answer type: `__lake_powell_NN_1` is a reservoir (instance of `__reservoir_NN_2`) — Hard Negative contrast: `__hoover_dam_NN_1` is a dam, which is a related but distinct hydraulic structure.
- For `[Negative]`: Principle: "Entities belonging to sibling categories are invalid candidates." — Hard Negative type: `__hoover_dam_NN_1` belongs to the category 'Dam' — Correct answer contrast: `__lake_powell_NN_1` belongs to the category 'Reservoir'.

**Rationale:** In dense KGs, siblings (e.g., "Bay" vs "Sound" vs "Gulf") are the most common source of errors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.1 | [Positive] | [High] | [Deterministic] | When the Tail's name contains the Head's name (e.g., geography). |
| 2 | 2.2 | [Positive] | [Medium] | [Semantic] | When the Tail's definition explicitly mentions the Head's class. |
| 3 | 4.1 | [Positive] | [High] | [Semantic] | As a fundamental filter to ensure the Tail is an individual, not a category. |
| 4 | 4.2 | [Positive] | [High] | [Semantic] | To disambiguate between closely related sibling classes (e.g., dam vs reservoir). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- 2.1 is ranked first because string matching is a high-precision, low-ambiguity signal whenever it applies.
- 2.2 follows as it uses explicit KG metadata, though it is slightly less certain than string matching.
- 4.1 and 4.2 are ranked last as they are semantic fallbacks used to prune candidates that are logically impossible based on the relation's definition, especially when textual or structural evidence is missing.