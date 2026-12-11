# Relation Analysis: `hasCapital`

## 1. Basic Properties

**Core Meaning:** The Head entity is a geopolitical area (e.g., country, province, district, region) and the Tail entity is the city or town that serves as its administrative center.

---

## 2. Textual Patterns

### Pattern 2.1: Name Substring Match

**Signal:** [Positive] — This pattern reflects a common toponymic convention where an administrative region is named after its main city, which is typically the capital.

**Confidence:** [High] — When applicable, this is a very strong and reliable indicator, as seen in multiple samples.

**Verification Type:** [Deterministic] — This is a direct string comparison that requires no semantic interpretation.

**Verification Query:** Does the Head's name string contain the Tail's name string as a substring?

**Where to Look:** The full entity names of the Head and the Tail.

**Accept if:** The Tail's name is a literal substring of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Çankırı`): The Head name "`Çankırı Province`" contains the Tail name "`Çankırı`". — Hard Negative contrast: For the same query, the Head name "`Çankırı Province`" does not contain the Hard Negative name "`Eskişehir`".

**Rationale:** This pattern captures a frequent naming convention for administrative divisions. For example, `Çankırı Province` has `Çankırı` as its capital, and `Chrudim District` has `Chrudim` as its capital. This is a simple but highly precise heuristic.

### Pattern 2.2: Non-City/Town Tail

**Signal:** [Negative] — This pattern disqualifies candidates that are themselves large administrative areas, as a capital is typically a city or town (a point-like location), not another container-like region.

**Confidence:** [High] — It is ontologically inconsistent for a region or district to be the capital of another region or district.

**Verification Type:** [Semantic] — This requires interpreting keywords in the entity's description to determine its type.

**Verification Query:** Does the Tail's description contain keywords like "region", "province", "district", or "county", identifying it as a container entity rather than a city or town?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's description contains keywords such as "region", "province", "district", "county", "landlocked province", etc.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Pardubice Region`): "Pardubice Region is a **region** in the Czech Republic..." — Correct answer contrast: The correct answer `Chrudim` is described as a "historic **town**", which is a valid type for a capital and does not trigger this negative pattern.

**Rationale:** The `hasCapital` relation connects a region (Head) to a city/town (Tail). If a candidate Tail is described as being a region, province, or district itself, it is of the wrong entity type to be a capital in this context. This is a powerful filter for eliminating structurally similar but incorrect candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Bidirectional `isLocatedIn` Relationship

**Signal:** [Positive] — This pattern identifies a specific, highly discriminative structural encoding in the graph where the capital and its region point to each other with `isLocatedIn` edges.

**Confidence:** [High] — While ontologically unusual, this bidirectional link is a highly precise empirical pattern in the provided data, successfully distinguishing the correct capital from other cities in the same region.

**Verification Type:** [Deterministic] — This is a check for the existence of two specific edges in the graph.

**Verification Query:** Does the Head have an `isLocatedIn` edge pointing to the Tail, AND does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The neighbor lists of both the Head and the Tail entity for `isLocatedIn` edges.

**Accept if:** The graph contains both `(Head, isLocatedIn, Tail)` and `(Tail, isLocatedIn, Head)` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seville`): The graph for `(Andalusia, hasCapital, Seville)` contains `Andalusia: - isLocatedIn -> \`Seville\`` AND `Seville: - isLocatedIn -> \`Andalusia\``. — Hard Negative contrast: For the hard negative `Málaga`, the graph contains `Málaga: - isLocatedIn -> \`Andalusia\``, but the entry for `Andalusia` does not contain an edge `- isLocatedIn -> \`Málaga\``.

**Rationale:** This pattern reveals a data representation choice in the knowledge graph where the capital relationship is encoded via a unique, symmetric-like `isLocatedIn` structure. While other cities are located in the region (`(Tail, isLocatedIn, Head)`), only the capital has the reciprocal link from the region back to it. This makes it a very precise signal.

### Pattern 3.2: Tail is Located In Head

**Signal:** [Positive] — This captures the fundamental geographic requirement that a capital city must be located within the administrative area it governs.

**Confidence:** [Medium] — This pattern has high recall (it's a necessary condition for most cases) but low precision. Many cities can be located within a region, but only one (or a few) can be the capital. It's best used as a filter or for candidate generation.

**Verification Type:** [Deterministic] — This is a check for the existence of a single, specific edge.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The graph contains the edge `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seville`): `Seville: - isLocatedIn -> \`Andalusia\`` — Hard Negative contrast: This pattern is not discriminative on its own. For the query on `Andalusia`, the hard negative `Málaga` also satisfies this condition: `Málaga: - isLocatedIn -> \`Andalusia\``. This demonstrates why the pattern has medium confidence despite being a valid positive signal.

**Rationale:** A city cannot be the capital of a region it is not part of. This pattern enforces that basic geographic constraint. While not sufficient to pinpoint the capital, it is excellent for identifying a set of plausible candidates and for confirming that a potential answer is geographically valid. It is a weaker, more general version of Pattern 3.1.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The provided textual and structural patterns, particularly the highly discriminative `Bidirectional isLocatedIn` (3.1) and `Name Substring Match` (2.1) patterns, are sufficient to resolve the majority of cases. The remaining ambiguous cases (e.g., historical regions like `County of Holland`) lack consistent signals in the provided data, and any general knowledge rule would be speculative and not reliably grounded in the samples.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | The primary check; its presence is a very strong signal for the answer.    |
| 2    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Apply when regions are named after their capital city. Highly precise.     |
| 3    | 2.2        | [Negative]            | [High]     | [Semantic]        | A crucial filter to eliminate candidates of the wrong ontological type.     |
| 4    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | A necessary condition; good for generating candidates or as supporting evidence. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 (Bidirectional `isLocatedIn`)** is ranked first because it is the most precise positive signal observed in the data. It leverages a specific structural encoding in this KG that reliably separates the true capital from other cities within the same region.
- **Pattern 2.1 (Name Substring Match)** is ranked second. It is also a high-precision, deterministic signal, but it applies to fewer cases than 3.1, making it slightly less general.
- **Pattern 2.2 (Non-City/Town Tail)** is ranked third. As a high-confidence negative filter, its main role is to prune the candidate space by eliminating ontologically invalid options. It is applied after checking for the strongest positive signals.
- **Pattern 3.2 (Tail is Located In Head)** is ranked last. It represents the most basic geographic requirement for this relation. While it has broad applicability (high recall), its low precision means it cannot be used for confirmation on its own. It is a good baseline requirement that any valid candidate must meet.