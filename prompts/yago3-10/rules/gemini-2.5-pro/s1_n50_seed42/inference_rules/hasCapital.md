# Relation Analysis: `hasCapital`

## 1. Basic Properties

**Core Meaning:** The Head entity, an administrative or historical region, has the Tail entity, a city, as its capital.

---

## 2. Textual Patterns

### Pattern 2.1: Major City Descriptor

**Signal:** [Positive] — The description of a regional capital often highlights its significance beyond being just a city.

**Confidence:** [Medium] — While terms like "major city" are strong indicators, their presence is not guaranteed, and other forms of importance (e.g., "historic city") might not be relevant.

**Verification Type:** [Semantic] — This pattern requires interpreting the meaning of descriptive adjectives, not just matching specific keywords.

**Verification Query:** Does the Tail's description contain adjectives or phrases indicating it is a major, principal, or primary city?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains phrases like "major city", "principal city", "fashion capital", "financial center", or similar terms denoting high importance.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Milan`): "Milan is a **major city** in northern Italy, known for its **fashion and design industries**..." — Hard Negative contrast: The description for `Lecco` ("Lecco is a city and comune... known for its picturesque landscapes") does not contain similar terms of administrative or economic preeminence.

**Rationale:** Capitals of large regions like Lombardy are typically major economic and cultural centers. This status is often explicitly mentioned in their encyclopedic descriptions, distinguishing them from other cities in the same region.

---

## 3. Structural Patterns

### Pattern 3.1: Head `isLocatedIn` Tail

**Signal:** [Positive] — This structural convention appears to be a direct proxy for the capital relationship in this knowledge graph.

**Confidence:** [High] — This is a specific, 1-hop structural pattern that perfectly discriminates the correct answer from all hard negatives in the provided sample.

**Verification Type:** [Deterministic] — The pattern relies on the presence or absence of a specific, observable edge.

**Verification Query:** Does the Head have an `isLocatedIn` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** An edge `(Head, isLocatedIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Milan`): The Head entity `Lombardy` has the edge `- isLocatedIn -> \`Milan\``. — Hard Negative contrast: The Head entity `Lombardy` does not have an `isLocatedIn` edge to any hard negative. For `Lecco`, the relation is `isLocatedIn_inv`, as seen in `Lombardy`'s neighbors: `- isLocatedIn_inv -> \`Lecco\``.

**Rationale:** While geographically a city is in a region, this graph uses the `isLocatedIn` relation from a region to a city to denote that the region's administrative center is located in that city. This is a highly precise, albeit counter-intuitive, structural signal for the `hasCapital` relation.

### Pattern 3.2: High `hasCapital_inv` Degree

**Signal:** [Positive] — A city that is a major regional capital has often been the capital for multiple historical and administrative entities.

**Confidence:** [High] — The quantitative difference in the number of `hasCapital_inv` edges between the correct answer (8) and the hard negatives (1 each) is a very strong discriminating signal.

**Verification Type:** [Semantic] — The pattern requires a comparative judgment ("significantly more") rather than a fixed threshold, as the absolute number can vary.

**Verification Query:** Does the Tail have a significantly larger number of incoming `hasCapital_inv` edges compared to other candidates?

**Where to Check:** The Tail entity's list of incoming neighbors.

**Accept if:** The count of `(?, hasCapital_inv, Tail)` edges is substantially greater than 1 and greater than the count for other plausible candidates.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Milan`): `- hasCapital_inv -> \`Duchy of Milan\``, `- hasCapital_inv -> \`Italian Social Republic\``, `- hasCapital_inv -> \`Kingdom of Italy (Napoleonic)\``, and 5 others, for a total of 8. — Hard Negative contrast: `Lecco` has only one such edge: `- hasCapital_inv -> \`Lecco (Province)\``.

**Rationale:** Major regional capitals are often historically significant, having served as the seat of power for various preceding states, duchies, or kingdoms. This history is captured in the graph as multiple `hasCapital_inv` relationships, distinguishing them from cities that are only capitals of a single, smaller, contemporary administrative division (like a province).

### Pattern 3.3: Tail `isLocatedIn` Head

**Signal:** [Positive] — This pattern establishes the basic geographical prerequisite for a capital city.

**Confidence:** [Low] — While this condition is necessary, it is not sufficient. In the sample case, all hard negatives also satisfy this condition, giving it zero discriminative power among plausible candidates.

**Verification Type:** [Deterministic] — The pattern checks for the existence of a specific edge.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The Tail entity's list of outgoing neighbors.

**Accept if:** An edge `(Tail, isLocatedIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Milan`): `- isLocatedIn -> \`Lombardy\`` — Hard Negative contrast: This pattern is not discriminative. For example, the hard negative `Lecco` also has the edge `- isLocatedIn -> \`Lombardy\``.

**Rationale:** A city must be geographically located within the territory it serves as a capital. This pattern enforces this fundamental constraint, making it a useful filter to eliminate geographically incorrect candidates, but it cannot distinguish between multiple valid cities within the same territory.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Administrative Level Correspondence

**Signal:** [Positive] — General geopolitical knowledge distinguishes between administrative levels (e.g., national, regional, provincial), and a capital's status corresponds to the level of the entity it serves.

**Confidence:** [Medium] — This reasoning is sound but relies on external knowledge that may not be consistently represented in entity names or descriptions, and requires a correct interpretation of the Head entity's administrative level.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geopolitical knowledge, is the Tail known to be the capital of a region-level entity like the Head, rather than just a sub-division within it?

**Where to Apply:** Entity names and descriptions, interpreted with general knowledge of administrative geography.

**Accept if:** The Head is identifiable as a major administrative region (e.g., a country, state, or region like Lombardy), and the Tail is generally known as the capital for that level of administration, not just a smaller component (like a province or county).

**Concrete Example:**
- For `[Positive]`: Principle: "The capital of a region is a single city with a higher administrative status than the capitals of the provinces that make up the region." — Correct answer type: `Lombardy` is a major Italian region. General knowledge confirms that `Milan` is its designated regional capital. — Hard Negative contrast: `Como`, `Lecco`, and `Bergamo` are known as capitals of their respective *provinces* within Lombardy. They are at a lower tier in the administrative hierarchy, making them incorrect choices for the capital of the entire region.

**Rationale:** This pattern leverages external domain knowledge about how administrative hierarchies work. It resolves the ambiguity when multiple cities within a region are candidates by identifying which city holds the appropriate administrative rank (regional capital vs. provincial capital). This is crucial when graph signals are sparse or ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a hit is a very strong indicator of the correct answer.  |
| 2    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply when 3.1 is not present, or as strong confirmation.                  |
| 3    | 2.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker or when structural signals are weak or absent.        |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when KG-native signals (text, structure) are inconclusive. |
| 5    | 3.3        | [Positive] | [Low]      | [Deterministic]   | Use as a basic filter for candidate generation, not for ranking.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it identifies a direct, deterministic structural proxy for the `hasCapital` relation. Its presence is the single most precise signal available in the graph.
- **Pattern 3.2 is ranked second** as it provides another very strong, albeit slightly less direct, structural signal. The large quantitative difference in `hasCapital_inv` degree is highly discriminative.
- **Pattern 2.1 is ranked third**, prioritizing observable KG data (textual descriptions) over external knowledge. It is a good signal but less reliable than the structural patterns as descriptions can vary.
- **Pattern 4.1 is ranked fourth** as a general knowledge fallback. It captures the core semantic logic but requires reasoning outside the provided data, making it less preferable than patterns based on direct evidence.
- **Pattern 3.3 is ranked last** because it has the lowest discriminative power. It's a necessary precondition that all plausible candidates meet, making it useful for initial filtering but not for final selection.