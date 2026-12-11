# Relation Analysis: `isAffiliatedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) has a professional association with the Tail entity (an organization, typically a sports club or team).

---

## 2. Textual Patterns

### Pattern 2.1: Prefer Full Organization Name

**Signal:** [Positive] — This pattern is positive because knowledge graphs often contain duplicate entities, and the entity with the fully spelled-out name is typically the canonical or preferred one.

**Confidence:** [Medium] — This is a strong heuristic for resolving ambiguity between full names and abbreviations (e.g., `Sport Club` vs. `S.C.`), but it may not apply if no such ambiguity exists or if an abbreviation is the standard name (e.g., `S.L. Benfica`).

**Verification Type:** [Deterministic] — This is a simple, literal check for the presence of specific keywords in the entity's name.

**Verification Query:** Does the Tail entity's name contain a fully spelled-out organizational term like "Sport Club", "Sociedade Esportiva", or "Associação Atlética"?

**Where to Look:** The Tail entity name.

**Accept if:** The name contains phrases such as "Sport Club", "Sociedade Esportiva", or "Associação Atlética".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sport Club Internacional`): "Sport Club Internacional" — Hard Negative contrast: The name `S.C. Internacional` does not contain the fully spelled-out phrase "Sport Club".

**Rationale:** In the provided samples, hard negatives like `S.C. Internacional` and `S.E. Palmeiras` are abbreviations of the correct answers `Sport Club Internacional` and `Sociedade Esportiva Palmeiras`. This pattern correctly identifies the preferred, fully-specified entity name, which is a common way to resolve duplicates in knowledge graphs.

---

## 3. Structural Patterns

### Pattern 3.1: `playsFor` relation implies `isAffiliatedTo`

**Signal:** [Positive] — The existence of a `playsFor` edge is very strong evidence for a professional affiliation.

**Confidence:** [High] — In the context of athletes and sports clubs, "playing for" a team is a specific and verifiable form of affiliation. This pattern perfectly identified all correct answers in the sample data.

**Verification Type:** [Deterministic] — This pattern relies on checking for the explicit existence of a specific edge in the graph, which is a binary operation.

**Verification Query:** Does a `(Head, playsFor, Tail)` edge exist in the knowledge graph?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An outgoing `playsFor` edge from the Head entity points to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sport Club Internacional`): The Head entity `Elzo Coelho` has the following edge in its neighbor list: `- playsFor -> \`Sport Club Internacional\``. — Hard Negative contrast: The Hard Negative `S.C. Internacional` does not appear as a neighbor of `Elzo Coelho` via a `playsFor` relation.

**Rationale:** The `isAffiliatedTo` relation appears to be a super-relation or a broader category that includes the more specific `playsFor` relation. If a player `playsFor` a club, it logically follows that they are `isAffiliatedTo` that club. This structural implication is the most reliable signal in the provided data.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Person-Organization Type Constraint

**Signal:** [Positive] — This pattern supports candidates that fit the fundamental semantic types of the relation (a person affiliated with an organization).

**Confidence:** [Low] — While this pattern correctly describes the nature of the relation, it has low discriminative power when all candidates are of the correct type, as seen in the sample data where all correct and hard negative tails are organizations.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity's name or description, is the Head a person and the Tail an organization (such as a company, institution, or sports team)?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head entity can be classified as a person and the Tail entity can be classified as an organization.

**Concrete Example:**
- For `[Positive]`: Principle: "The `isAffiliatedTo` relation connects an individual to a group or institution." — Correct answer type: `Clube Atlético Mineiro` is described as a "Brazilian professional football club," which is an organization. — Hard Negative contrast: This pattern does not effectively contrast with the provided hard negatives like `Brazil national football team`, as it is also an organization. The value of this pattern is to filter out candidates of a completely wrong type (e.g., a city, a concept, or another person).

**Rationale:** This pattern captures the basic ontological constraint of the `isAffiliatedTo` relation. It serves as a foundational sanity check to ensure that candidates are of the correct semantic type. While not highly discriminative in this specific sample set, it is a crucial rule for general application to filter out nonsensical pairings.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A positive hit is a very strong signal for the candidate.                             |
| 2    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Apply when choosing between name variants (e.g., full name vs. abbreviation) or when Pattern 3.1 is absent. |
| 3    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a general sanity check to filter out candidates of the wrong semantic type.                      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is based on a direct, observable structural implication (`playsFor` -> `isAffiliatedTo`) that demonstrated perfect precision and recall on the sample data. It is the most reliable and precise signal.
- **Pattern 2.1 is ranked second** as it addresses a specific data quality issue (abbreviations vs. full names) that is common in KGs. It is less general than 3.1 but provides a precise signal for resolving ambiguity between entity name variants.
- **Pattern 4.1 is ranked last** because it is a low-confidence, broad-coverage pattern. It establishes the fundamental types of the relation (Person, Organization) but offers no discrimination between the plausible candidates provided in the sample. It is best used as a fallback or a basic filter.