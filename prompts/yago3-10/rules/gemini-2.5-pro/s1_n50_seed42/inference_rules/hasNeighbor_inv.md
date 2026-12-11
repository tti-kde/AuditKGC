# Relation Analysis: `hasNeighbor`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country) shares a direct land border with the Tail entity (another country).

---

## 2. Textual Patterns

### Pattern 2.1: Same Geographic Region

**Signal:** [Positive] — This is a positive signal because countries must be in the same general geographic area to share a border.

**Confidence:** [Medium] — This pattern effectively filters out candidates from different continents or distant regions, but it is not precise enough to distinguish between multiple countries within the same large region.

**Verification Type:** [Semantic] — This requires parsing entity descriptions to identify and compare named geographical regions (e.g., "West Africa," "Middle East"), which is an interpretive task.

**Verification Query:** "Does the Tail's description mention the same supra-national geographical region (e.g., 'West Africa', 'Central Africa') as the Head's description?"

**Where to Look:** The entity descriptions, typically within the first sentence.

**Accept if:** A geographical region keyword or phrase found in the Head's description is also present in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Senegal`): The Head `Guinea-Bissau`'s description states it is a "**West African** country". The correct answer `Senegal`'s description also states it is a "**West African** country". — Hard Negative contrast: The description for `United Arab Emirates` states it is "located in the **Middle East**", which is a mismatch.

**Rationale:** This pattern captures the fundamental geographical principle of proximity. While not sufficient on its own, it serves as a strong prerequisite and helps eliminate geographically impossible candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric `hasNeighbor` Relation

**Signal:** [Positive] — This is a strong positive signal because the relationship of sharing a border is inherently symmetric.

**Confidence:** [High] — If country B is a neighbor of country A, then A must be a neighbor of B. The existence of the reverse edge is definitive proof, assuming the graph is consistent.

**Verification Type:** [Deterministic] — This is a direct lookup for a specific edge (`hasNeighbor`) from the Tail back to the Head.

**Verification Query:** "Does the Tail have a `hasNeighbor` edge pointing back to the Head?"

**Where to Check:** The Tail entity's list of outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an edge of the form `hasNeighbor -> {Head_entity_name}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Senegal`): The Entity Dictionary entry for `Senegal` contains the edge `- hasNeighbor -> \`Guinea-Bissau\``. — Hard Negative contrast: The entry for `Ghana` does not have an edge `- hasNeighbor -> \`Guinea-Bissau\``; its neighbors are `Burkina Faso`, `Ivory Coast`, and `Togo`.

**Rationale:** This pattern leverages the symmetric nature of the `hasNeighbor` relation. It is the most reliable structural pattern for confirming a correct candidate.

### Pattern 3.2: Disqualify 2-Hop `hasNeighbor` Path

**Signal:** [Negative] — This is a negative signal because it identifies candidates that are "neighbors of a neighbor," which are geographically close but not direct neighbors.

**Confidence:** [High] — This pattern is very effective at pruning common false positives that are structurally adjacent in the graph but incorrect.

**Verification Type:** [Deterministic] — This pattern involves a clear, two-step path check in the graph.

**Verification Query:** "Is the Tail a `hasNeighbor` of any of the Head's known neighbors (other than the Head itself)?"

**Where to Check:** The `hasNeighbor` lists of the Head's direct neighbors.

**Accept if:** The Tail entity appears in the `hasNeighbor` list of an entity `X`, where `X` is a known neighbor of the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`The Gambia`): The Head `Guinea-Bissau` has a known neighbor `Senegal`. The entity `Senegal`'s dictionary entry includes the edge `- hasNeighbor -> \`The Gambia\``. This establishes `The Gambia` as a 2-hop neighbor, which is a disqualifying feature for a direct `hasNeighbor` relation. — Correct answer contrast: The correct answer `Senegal` is a 1-hop neighbor and therefore does not trigger this 2-hop condition.

**Rationale:** This pattern specifically targets and excludes "graph-structural" hard negatives. These entities are often very similar to the correct answer in terms of location and shared properties, making them difficult to distinguish without this precise structural rule.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Consistency (Country)

**Signal:** [Positive] — This is a positive signal because the `hasNeighbor` relation, in this geopolitical context, connects entities of the same ontological type (countries).

**Confidence:** [High] — A country can only share a land border with another country or an equivalent top-level political geography. This is a definitional constraint.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge and its description, is the Tail entity a country, similar to the Head entity?"

**Where to Apply:** The entity's name and description, using general knowledge to identify it as a sovereign state or country.

**Accept if:** The Tail entity can be classified as a country.

**Concrete Example:**
- For `[Positive]`: Principle: "The `hasNeighbor` relation connects sovereign states." — Correct answer type: `Senegal` is a well-known country, and its description confirms this ("Senegal is a West African country..."). — Hard Negative contrast: A hypothetical candidate like `Dakar` (a city) or `Guinean forest-savanna mosaic` (an ecoregion) would be invalid because they are not countries. This pattern acts as a fundamental type-check.

**Rationale:** This pattern enforces a basic ontological constraint on the relation. While all candidates in the provided sample are countries, this rule is essential for filtering out candidates of an incorrect type that an embedding-based model might propose due to semantic similarity or co-location.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A positive hit is strong confirmation.                 |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply to any remaining candidates. A positive hit is a strong disqualifier. |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fundamental sanity check to ensure the candidate is the correct type. |
| 4    | 2.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback heuristic if structural signals are sparse or absent.        |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it provides direct, definitive evidence for the relation by confirming its symmetric nature. It has the highest precision.
- **Pattern 3.2** is ranked second as it is a highly precise negative pattern that eliminates the most common and difficult type of false positive (neighbors-of-neighbors).
- **Pattern 4.1** is ranked third because it enforces a fundamental, high-confidence type constraint. While it may not discriminate between strong candidates, it's a crucial filter for invalid entity types.
- **Pattern 2.1** is ranked last because it is a useful but lower-precision heuristic. Many countries can exist in the same broad region without being neighbors, so it serves best as a preliminary filter or a fallback signal.