# Relation Analysis: `manifestation_of_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a manifestation of the Head; this means the Head is an underlying condition, disease, or dysfunction, and the Tail is an observable sign, symptom, finding, or a related pathological process that results from or constitutes the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Behavioral Entity

**Signal:** [Negative] — This is a disqualifying signal because general behavioral categories are ontologically distinct from medical manifestations like symptoms or pathological processes.

**Confidence:** [High] — The sample data consistently shows general `behavior` entities as hard negatives, distinguishing them from more specific medical concepts like `mental or behavioral dysfunction`.

**Verification Type:** [Semantic] — This pattern identifies a semantic category based on the entity's name.

**Verification Query:** Is the Tail entity's name a general category of behavior (e.g., `behavior`, `social behavior`)?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name is one of `behavior`, `social behavior`, or `individual behavior`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior` in Sample 1): The entity name is "behavior". — Correct answer contrast: Correct answers like `sign or symptom` or `acquired abnormality` refer to clinical findings or pathological states, not general behaviors.

**Rationale:** While specific behaviors can be symptoms of a disorder, the broad entity `behavior` is not itself a manifestation in the same way a specific disease or finding is. This pattern filters out candidates that are of the wrong ontological type.

### Pattern 2.2: Tail is an Attribute

**Signal:** [Negative] — This is a disqualifying signal because attributes are properties of entities, whereas manifestations are resultant processes or observations.

**Confidence:** [High] — The sample data consistently shows `... attribute` entities as hard negatives, indicating a fundamental type mismatch for this relation.

**Verification Type:** [Deterministic] — This pattern checks for a specific suffix in the entity name.

**Verification Query:** Does the Tail entity's name end with the word "attribute"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name ends with "attribute".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`clinical attribute` in Sample 1): The entity name is "clinical attribute". — Correct answer contrast: Correct answers like `pathologic function` or `disease or syndrome` describe processes or conditions, not attributes.

**Rationale:** The `manifestation_of` relation connects a condition to a resulting phenomenon, not to a descriptive attribute. This pattern reliably excludes entities that represent properties rather than processes or findings.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Indicates or Diagnoses Head

**Signal:** [Positive] — An entity that indicates or is used to diagnose another is very likely to be a manifestation of it.

**Confidence:** [High] — These relations (`indicates`, `diagnoses`) are semantically very close to `manifestation_of` and represent a strong, explicit link between an observation and a condition. This pattern is highly precise.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does the Head have an incoming `diagnoses` or `indicates` edge from the Tail?

**Where to Check:** The list of existing relations between the Head and the Tail candidate, specifically looking for inverse relations on the Head's side.

**Accept if:** The graph contains an edge `(Tail, diagnoses, Head)` or `(Tail, indicates, Head)`. This would appear as `diagnoses_inv` or `indicates_inv` in the Head's neighbor list pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom` in Sample 2 query for `congenital abnormality`): The sample data shows an existing `diagnoses_inv` relation from the Head `congenital abnormality` to `sign or symptom`, which corresponds to the edge `(sign or symptom, diagnoses, congenital abnormality)`. — Hard Negative contrast: The hard negative `acquired abnormality` in the same sample has relations like `co-occurs_with` and `complicates` with the Head, but not `diagnoses` or `indicates`.

**Rationale:** A sign, symptom, or test result (Tail) that is used to diagnose or that indicates a condition (Head) is a canonical example of a manifestation. This structural pattern captures this core diagnostic logic directly from the graph structure.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Plausibility

**Signal:** [Positive] — A manifestation of a medical condition must itself be a plausible medical phenomenon, such as a clinical finding or another pathological process.

**Confidence:** [Medium] — This is a strong guiding principle that helps filter out many irrelevant candidates, but it can be ambiguous when distinguishing between different types of pathological processes, some of which are correct answers and some hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general medical and ontological knowledge, is the Tail a type of entity that can be a manifestation (e.g., a finding, symptom, or pathological process), as opposed to an unrelated concept (e.g., a general behavior, an abstract attribute)?

**Where to Apply:** The general category of the Tail entity, as inferred from its name and definition.

**Accept if:** The Tail entity represents a clinical observation (like a sign, symptom, or test result) or a pathological process/state (like a dysfunction, abnormality, or disease).

**Concrete Example:**
- For `[Positive]`: Principle: "A disease or dysfunction manifests as either an observable clinical finding or as a related, often more specific, pathological process." — Correct answer type: `sign or symptom` is a classic observable manifestation of a `disease or syndrome`. `cell or molecular dysfunction` is a plausible underlying process that manifests from a higher-level `disease or syndrome`. — Hard Negative contrast: `organism attribute` is a property of an organism, not a process or finding that manifests from a disease. It is ontologically unsuitable.

**Rationale:** This pattern enforces the fundamental semantic constraint of the relation. It serves as a crucial fallback to assess candidate suitability when specific textual or structural signals are absent, ensuring that candidates are at least in the correct domain (medicine) and of a plausible type (finding or process).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out candidates that are general behaviors.                                   |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are attributes.                                          |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to identify high-precision candidates that are explicitly linked as diagnostic indicators for the Head. |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general semantic check, especially when higher-ranked patterns do not fire.                    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (Patterns 2.1, 2.2):** These are ranked first because they are high-confidence negative filters that disqualify entire categories of ontologically unsuitable candidates. Removing these invalid candidates early is the most efficient step.
- **Rank 3 (Pattern 3.1):** This is the most precise positive pattern. It identifies candidates with a direct, explicit structural link (`indicates` or `diagnoses`) that strongly implies the target `manifestation_of_inv` relation. Its precision is higher than the general semantic pattern, so it takes precedence.
- **Rank 4 (Pattern 4.1):** This general knowledge pattern is ranked last. It serves as a crucial fallback to assess the semantic plausibility of a candidate when the more precise structural or negative textual patterns do not apply. It has broader coverage but lower precision than the patterns above it.