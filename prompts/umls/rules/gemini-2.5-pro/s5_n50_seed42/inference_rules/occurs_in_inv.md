# Relation Analysis: `occurs_in_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a medical condition, process, or abnormality that is observed to happen within the Head, which is a population group or a broader medical context.

---

## 2. Textual Patterns

### Pattern 2.1: Pathological Condition Keywords

**Signal:** [Positive] — This signal is positive because the `occurs_in` relation in this biomedical context tracks the incidence of adverse conditions, diseases, and abnormalities.

**Confidence:** [High] — The names of correct answers consistently contain keywords indicating a pathological state, which is a strong feature of this relation's domain.

**Verification Type:** [Deterministic] — This pattern relies on a direct keyword match in the entity's name, which is a binary check.

**Verification Query:** Does the Tail's name contain any of the following keywords: "abnormality", "dysfunction", "disease", "syndrome", "neoplastic", "pathologic", "injury", or "poisoning"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`acquired abnormality`): "acquired **abnormality**" — Hard Negative contrast: The name `physiologic function` does not contain any of the pathological keywords.

**Rationale:** The `occurs_in_inv` relation connects a context (Head) to an event that happens within it (Tail). In this dataset, the events are overwhelmingly pathological in nature. Entity names that explicitly state this pathology are therefore strong candidates.

### Pattern 2.2: Exclusion of Normal Functions

**Signal:** [Negative] — This signal is negative because normal, non-pathological functions are part of a baseline state and are not typically described as "occurring in" a specific group or context in the way a disease is.

**Confidence:** [High] — This is a highly precise exclusion rule. If a candidate is explicitly a normal function, it is very unlikely to be the answer for a relation that tracks abnormal occurrences.

**Verification Type:** [Semantic] — Determining if a function is "normal" or "physiological" requires interpreting the name and definition, not just a keyword match.

**Verification Query:** Does the Tail's name or definition indicate it is a normal, non-pathological biological, physiological, or mental function?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail's name or definition includes terms like "physiologic", "normal function", or describes a standard biological process without reference to disease or disorder.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`physiologic function`): "Physiology (; from Ancient Greek φύσις (physis), meaning 'nature, origin', and -λογία (-logia), meaning 'study of') is the scientific study of the **functions and mechanisms which work within a**..." — Correct answer contrast: The name `pathologic function` explicitly denotes an abnormal, not a normal, function.

**Rationale:** This pattern captures the semantic opposite of Pattern 2.1. While Pattern 2.1 looks for positive evidence of pathology, this pattern looks for positive evidence of normalcy, which serves as a strong negative signal. It effectively filters out candidates representing baseline biological states.

---

## 3. Structural Patterns

### Pattern 3.1: Tail `occurs_in` Similar Context

**Signal:** [Positive] — This is a positive signal because if a condition is known to occur in one type of group or context, it is more likely to occur in other similar groups or contexts.

**Confidence:** [High] — This structural analogy is a very reliable indicator. The existence of `occurs_in` edges on a candidate Tail demonstrates its fundamental capability to be the subject of this relation type.

**Verification Type:** [Deterministic] — This pattern involves checking for the existence of specific edge types in the candidate's neighborhood.

**Verification Query:** Does the Tail have an outgoing `occurs_in` edge to any entity that is a known group type (e.g., `group`, `population group`, `patient or disabled group`) or a disease/condition type?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the form `occurs_in -> X`, where X is an entity representing a group or a medical condition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): `- occurs_in -> \`\_\_patient or disabled group\`` — Hard Negative contrast: The entity `biologic function` has no outgoing `occurs_in` edges in its neighbor list.

**Rationale:** This pattern leverages structural regularity. Entities that are valid tails for `occurs_in_inv` (i.e., subjects for `occurs_in`) will frequently have existing `occurs_in` links to various contexts. A candidate that already exhibits this behavior is a strong candidate.

### Pattern 3.2: Shared Hypernym Context

**Signal:** [Positive] — This signal is positive because if a general category (hypernym) is a context for an event, it's plausible that a more specific category (hyponym, the Head) is also a context for that same event.

**Confidence:** [High] — This path-based reasoning (`Head -isa-> Hypernym` and `Hypernym -occurs_in_inv-> Tail`) is a classic and reliable form of inference in hierarchical knowledge graphs.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph, which is an observable structural feature.

**Verification Query:** Does the Head have an `isa` edge to a hypernym entity, which in turn has an `occurs_in_inv` edge to the Tail?

**Where to Check:** The neighbor lists of the Head and its hypernyms.

**Accept if:** A path `Head -isa-> Z` and `Z -occurs_in_inv-> Tail` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`anatomical abnormality`): The head `family group` has the edge `- isa -> \`\_\_group\``. The entity `group` has the edge `- occurs_in_inv -> \`\_\_anatomical abnormality\``. — Hard Negative contrast: For the query with head `family group`, the hard negative `biologic function` does not have an `occurs_in_inv` link from the hypernym `group`.

**Rationale:** This pattern generalizes from a known fact about a broader category. If diseases occur in `group`s in general, then a specific disease is a plausible candidate for occurring in a `family group`.

### Pattern 3.3: `isa` Relation Exclusion

**Signal:** [Negative] — This signal is negative because an entity cannot "occur in" its own hypernym or hyponym; this violates the ontological meaning of both `occurs_in` and `isa`.

**Confidence:** [High] — This is a strict ontological constraint. The presence of an `isa` link between the Head and Tail is a definitive disqualifier.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a direct `isa` or `isa_inv` edge between the Head and Tail.

**Verification Query:** Is there a direct `isa` or `isa_inv` edge between the Head and the Tail?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** An edge `Head -isa-> Tail` or `Tail -isa-> Head` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`group`): In Sample 1, the Head is `family group`. The entity dictionary for `family group` shows the edge `- isa -> \`\_\_group\``. — Correct answer contrast: For the same query, the correct answer `disease or syndrome` has no `isa` relationship with `family group`.

**Rationale:** The `occurs_in` relation describes a process happening within a context. The `isa` relation describes class membership. These relationships are semantically incompatible in a direct pairing. For example, a `group` cannot "occur in" a `family group`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Pathological vs. Physiological Process

**Signal:** [Positive] — This signal is positive because, from a biomedical domain perspective, tracking the occurrence of phenomena within populations or disease contexts is primarily concerned with pathology, not normal function.

**Confidence:** [Medium] — This principle is generally reliable but requires domain knowledge to apply, making it less certain than direct textual or structural evidence. It serves as a good fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a biomedical perspective, does the Tail represent a pathological process or condition (a disease, disorder, abnormality), as opposed to a normal physiological function?

**Where to Apply:** The semantic category of the Tail entity.

**Accept if:** The Tail can be classified as a pathological or abnormal process based on general biomedical knowledge.

**Concrete Example:**
- For `[Positive]`: Principle: "Medical surveillance and epidemiology track the occurrence of diseases and abnormal conditions in populations." — Correct answer type: `neoplastic process` is an inherently pathological growth. — Hard Negative contrast: `physiologic function` represents the normal, baseline operation of a biological system, which is studied but not tracked as an "occurrence" in the same way as a disease.

**Rationale:** This pattern captures the core domain-specific meaning of the `occurs_in` relation in a medical context. It provides a robust semantic check that complements textual patterns, especially when entity names are ambiguous or lack explicit keywords.

### Pattern 4.2: Semantic Type Compatibility

**Signal:** [Positive] — This signal is positive because the relationship requires a logical pairing of an event/process (Tail) and a context/location (Head).

**Confidence:** [Medium] — This is a fundamental ontological check. It's reliable for filtering out nonsensical pairings but has less discriminative power among plausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail an event, process, or condition, and is the Head a context (like a population group or another condition) where such a thing could plausibly occur?

**Where to Apply:** The semantic types of the Head and Tail entities.

**Accept if:** The Tail is a specific instance of a disease, abnormality, or pathological process, and the Head is a demographic group or a broader medical condition.

**Concrete Example:**
- For `[Positive]`: Principle: "Diseases and medical conditions are phenomena that are documented as occurring within specific populations or as comorbidities with other conditions." — Correct answer type: A `disease or syndrome` is a condition that can logically occur in a `family group`. — Hard Negative contrast: A `group` is an abstract categorization, not a process that "occurs in" a `family group`. This pairing is ontologically invalid.

**Rationale:** This pattern acts as a high-level semantic sanity check. It ensures that the candidate Tail and the query Head are of compatible types for the `occurs_in` relation to make sense, preventing category errors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first; an `isa` link is a definitive disqualifier.            |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to filter out candidates that are explicitly normal functions. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | High-precision positive signal based on a specific 2-hop graph path.       |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | Strong positive signal based on structural analogy; broad and reliable.    |
| 5    | 2.1        | [Positive] | [High]     | [Deterministic]   | Good positive signal with high coverage based on pathological keywords.    |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Semantic fallback for identifying pathological tails without clear keywords. |
| 7    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Broadest semantic check for type compatibility; use as a final confirmation. |

**Application order:** Apply patterns top-down. The negative patterns (3.3, 2.2) are highly precise and should be used first to prune the candidate list. The positive structural patterns (3.2, 3.1) offer the most reliable evidence for inclusion. Textual and General Knowledge patterns follow to broaden coverage and handle cases with sparse structural information.

**Priority rationale:**

- **Rank 1 (3.3):** This is a strict ontological violation, making it the most precise and highest-priority pattern for disqualifying a candidate.
- **Rank 2 (2.2):** This is another high-precision negative filter. Identifying a candidate as a normal function is a strong reason for exclusion.
- **Rank 3 (3.2):** This path-based pattern is very precise because it relies on an explicit hierarchical link (`isa`) combined with an existing instance of the target relation.
- **Rank 4 (3.1):** This structural pattern is highly reliable as it confirms the candidate is of the correct "type" to participate in an `occurs_in` relation by observing its existing connections.
- **Rank 5 (2.1):** This textual pattern is fast and has high coverage, but it's ranked below structural patterns because a pathological entity can still be a hard negative for other reasons (e.g., Sample 3).
- **Rank 6 & 7 (4.1, 4.2):** The General Knowledge patterns are ranked last as they are the most general. They provide a semantic fallback when more concrete textual or structural signals are absent or conflicting, ensuring the fundamental logic of the relation holds.