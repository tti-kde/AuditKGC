# Relation Analysis: `_instance_hypernym`

## 1. Basic Properties

**Core Meaning:** The Head is a specific instance or individual belonging to the category represented by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Definition Keyword Match

**Signal:** [Positive] — The Tail's name acts as a primary descriptor for the Head found within its definition.

**Confidence:** [Medium] — While highly precise when the word matches verbatim, many valid relations rely on semantic synonyms rather than literal string matches.

**Verification Type:** [Deterministic] — This checks for the presence of a specific substring or word within a text block.

**Verification Query:** Does the Head entity's description contain the Tail entity's name as a keyword?

**Where to Look:** Examine the "Description" field of the Head and compare it to the name of the Tail.

**Accept if:** The Tail's name (or its core noun) appears verbatim in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__writer_NN_1`): "[the Head `__karen_blixen_NN_1` description contains 'Danish writer']" — Hard Negative contrast: "[the Head `__karen_blixen_NN_1` description does not mention 'historiographer']"
- For `[Negative]`: Hard Negative (`__historiographer_NN_1`): "[not applicable—this pattern is designed to find positive signals]" — Correct answer contrast: "[The pattern is not required to fire for all correct answers, but when it does, it is a strong indicator.]"

**Rationale:** In taxonomical KGs, definitions often explicitly state the class membership of an instance (e.g., "X is a [Class]").

---

## 3. Structural Patterns

### Pattern 3.1: Graph Hubness

**Signal:** [Positive] — The Tail is a "hub" entity with significantly higher connectivity than the Head.

**Confidence:** [High] — Hypernyms (classes) naturally aggregate many instances, resulting in much higher degrees than specific individuals or locations.

**Verification Type:** [Deterministic] — Degree is a measurable numerical property of the node.

**Verification Query:** Is the number of unique neighbors of the Tail significantly greater than the number of unique neighbors of the Head?

**Where to Check:** Compare the "Unique neighbors" count in the Entity Dictionary for both the Head and the Candidate Tail.

**Accept if:** `Tail.degree >> Head.degree`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__urban_center_NN_1`): "- Unique neighbors: 481" (Head `__tartu_NN_1` has 2) — Hard Negative contrast: "`__city_state_NN_1` (Unique neighbors: 2)"
- For `[Negative]`: Hard Negative (`__city_state_NN_1`): "- Unique neighbors: 2" — Correct answer contrast: "`__urban_center_NN_1` (Unique neighbors: 481)"

**Rationale:** Classes/Hypernyms are high-degree nodes in a knowledge graph because they serve as the convergence point for many distinct instances.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Taxonomic Class vs. Specific Instance

**Signal:** [Positive] — The Tail represents a general category or ontological class, whereas the Head is a singular, named entity.

**Confidence:** [High] — This distinction is fundamental to the definition of an "instance-of" relationship.

**Verification Type:** [Semantic] — Requires distinguishing between a concept (class) and a concrete object (instance).

**Verification Query:** Is the Tail a general category of things rather than a specific, uniquely named entity?

**Where to Apply:** Evaluate the semantics of the Tail's name and definition. Determine if it describes a set of objects/people (e.g., "desert," "writer") or a single specific entity (e.g., "Great Arabian Desert," "Albert Camus").

**Accept if:** The Tail is an abstract concept or a collective class, and the Head is a member of that class.

**Concrete Example:**
- For `[Positive]`: Principle: "A hypernym must be a class, not a member of that class." — Correct answer type: "`__desert_NN_1` is a general landform category." — Hard Negative contrast: "`__great_arabian_desert_NN_1` is a specific, named desert, making it an instance, not a hypernym."
- For `[Negative]`: Principle: "A specific entity cannot be its own hypernym." — Hard Negative type: "`__great_arabian_desert_NN_1` is a specific geographic location." — Correct answer contrast: "`__desert_NN_1` is the taxonomic category."

**Rationale:** This prevents the model from selecting a sub-class (a "more specific" incorrect answer) instead of the direct hypernym.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Positive] | [High] | [Deterministic] | Primary filter: Use to identify potential hub entities that act as classes. |
| 2 | 2.1 | [Positive] | [Medium] | [Deterministic] | Refinement: Use when the Tail's name is explicitly mentioned in the Head's definition. |
| 3 | 4.1 | [Positive] | [High] | [Semantic] | Fallback: Use to disqualify specific named entities that are being mistaken for classes. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **3.1** is ranked first because graph degree is an objective, highly discriminative signal for hypernymy in large-scale KGs; it effectively separates categories from instances.
- **2.1** is ranked second as it provides high-precision confirmation when textual evidence is explicit, though it is less universally applicable than structural signals.
- **4.1** is ranked third because it is a semantic fallback used to resolve ambiguity when structural signals (like degree) might be similar between a class and a sub-class.