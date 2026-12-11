# Relation Analysis: `isMarriedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) is or was married to the Tail entity (another person).

---

## 2. Textual Patterns

### Pattern 2.1: Mention in Definition

**Signal:** [Positive] — A person's biography often mentions their spouse, especially if the spouse is also a public figure.

**Confidence:** [High] — A direct mention of the Tail's name in the Head's definition is strong evidence of a significant relationship.

**Verification Type:** [Semantic] — This requires matching a proper noun within the definition text, which is a semantic task.

**Verification Query:** Does the Head entity's description text contain the name of the Tail entity?

**Where to Look:** The `Description` field of the Head entity.

**Accept if:** The full name of the Tail entity appears as a string in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jean-Luc Godard`): The definition of `Anna Karina` contains the phrase "...collaborations with French New Wave director Jean-Luc Godard...". — Hard Negative contrast: The definition of `Anna Karina` does not contain the names "Anne Wiazemsky", "Fritz Lang", or "Roger Vadim".

**Rationale:** Biographies of notable people frequently name their spouses, especially when they are also famous or collaborated in their professional lives. While a mention could be for other reasons (like collaboration), in the context of a `isMarriedTo` query, it's a highly indicative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relation Check

**Signal:** [Positive] — The `isMarriedTo` relation is inherently symmetric; if A is married to B, then B is married to A.

**Confidence:** [High] — The presence of the inverse edge is a near-certain confirmation, likely reflecting how a symmetric relationship is stored in the graph.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail entity have an `isMarriedTo` edge pointing back to the Head entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include an edge `isMarriedTo -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jean-Luc Godard`): `- isMarriedTo -> Anna Karina` — Hard Negative contrast: The neighbor list for `Anne Wiazemsky` does not contain an edge `isMarriedTo -> Anna Karina`.

**Rationale:** A well-formed knowledge graph will represent symmetric relations with reciprocal edges. Finding this reciprocal edge is the strongest possible structural confirmation that the relationship is known to the graph.

### Pattern 3.2: Gender Opposition

**Signal:** [Negative] — A candidate is highly unlikely to be correct if they share the same gender as the Head, given the socio-historical context of the entities in this dataset.

**Confidence:** [High] — For the entities and time period represented (20th-century European figures), marriage was overwhelmingly between people of opposite genders.

**Verification Type:** [Deterministic] — This pattern checks for a shared neighbor connected by the `hasGender` relation, which is a direct structural check.

**Verification Query:** Do the Head and the Tail both have a `hasGender` edge pointing to the same gender entity (e.g., `female`)?

**Where to Check:** The `hasGender` edges for both the Head and Tail entities.

**Accept if:** The Head and Tail entities share a common neighbor via the `hasGender` relation.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Anne Wiazemsky`): `Anna Karina` has the edge `- hasGender -> female` and `Anne Wiazemsky` also has the edge `- hasGender -> female`. — Correct answer contrast: The correct answer `Jean-Luc Godard` has the edge `- hasGender -> male`, which is different from `Anna Karina`'s gender.

**Rationale:** This pattern acts as a powerful and precise filter. While not universally true for all marriages, it is a very strong heuristic for this dataset's domain. It effectively disqualifies a large number of incorrect candidates, such as `Anne Wiazemsky` in the sample query.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Constraint

**Signal:** [Positive] — The `isMarriedTo` relation is a social contract that applies exclusively to people.

**Confidence:** [High] — This is a fundamental ontological constraint. A candidate that is not a person is definitionally incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; determining if an entity represents a "person" requires interpretation of its name and properties.

**Verification Query:** Based on its name and associated relations (like `actedIn`, `directed`, `hasGender`), is the Tail entity a person?

**Where to Apply:** The Tail entity's name and its list of relations. Look for indicators of personhood (`hasGender`, `wasBornIn`, `diedIn`, professional roles like `actedIn`) versus non-personhood (e.g., a film title, a company name).

**Accept if:** The Tail entity can be reasonably identified as a human being.

**Concrete Example:**
- For `[Positive]`: Principle: "Marriage is a relationship between people." — Correct answer type: `Jean-Luc Godard` is clearly a person, as indicated by his name and relations like `hasGender`, `wasBornIn`, and `directed`. — Hard Negative contrast: A hypothetical hard negative like `The Seven Deadly Sins (1962 film)` is a creative work, not a person, and would be correctly filtered out by this principle.

**Rationale:** This pattern serves as a basic sanity check to ensure that candidates are of the correct semantic type. While it may not discriminate between the provided hard negatives (which are all people), it is essential for filtering out nonsensical suggestions (e.g., films, locations, organizations) that a machine learning model might propose.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first. If the symmetric edge exists, the candidate is correct. |
| 2    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Apply as a high-precision filter to disqualify same-gender candidates.     |
| 3    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply when structural signals are absent; a strong positive indicator.     |
| 4    | 4.1        | [Positive]            | [High]     | [Semantic]        | Apply as a fundamental sanity check to ensure the candidate is a person.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **1. Pattern 3.1 (Symmetric Relation Check)** is ranked first because it is a deterministic and definitive confirmation of the relationship's existence within the KG. It is the most precise signal possible.
- **2. Pattern 3.2 (Gender Opposition)** is ranked second. As a negative pattern, it is extremely precise for disqualifying a specific class of incorrect candidates with high confidence. Its deterministic nature makes it more reliable than semantic text analysis.
- **3. Pattern 2.1 (Mention in Definition)** is ranked third. It is a very strong positive signal but is semantic and relies on the completeness of the text description, making it slightly less reliable than the absolute structural patterns. It is the best pattern to use when the symmetric edge (Pattern 3.1) is missing.
- **4. Pattern 4.1 (Entity Type Constraint)** is ranked last. It is a fundamental, non-negotiable constraint but offers the least discriminative power among the provided candidates, which are all of the correct type (person). It serves as a baseline filter rather than a tool for fine-grained selection.