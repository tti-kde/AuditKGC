# Relation Analysis: `hasCapital_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a city) is the capital of the Tail entity (a country, province, region, or historical state).

---

## 2. Textual Patterns

### Pattern 2.1: Disqualifying Tail Entity Type Keywords

**Signal:** [Negative] — The pattern identifies candidates that are not governable entities and therefore cannot have a capital city.

**Confidence:** [High] — Keywords like "Corporation", "Avenue", "University", or "Party" are strong indicators of an incorrect entity type for this relation.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of specific keywords in the entity's name or description.

**Verification Query:** Does the Tail's name or description contain disqualifying keywords such as "Corporation", "Avenue", "University", "Party", or "Network"?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name or description contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ayala Corporation`): "Ayala Corporation is a diversified conglomerate..." — Correct answer contrast: The correct answer `Philippines` is described as a "country", which is a plausible entity type to have a capital.

**Rationale:** The tail of a `hasCapital_inv` relation must be a geopolitical entity. Entities with names or descriptions indicating they are companies, streets, universities, or political organizations are fundamentally the wrong type and can be confidently excluded.

### Pattern 2.2: Head's Description Confirms Capital Status

**Signal:** [Positive] — The Head's own description explicitly states its role as the capital of the Tail entity.

**Confidence:** [High] — This is a direct, self-reported statement of the relationship, which is very reliable when present.

**Verification Type:** [Semantic] — This requires matching the Tail entity's name within a specific phrase in the Head's description, which involves some level of interpretation.

**Verification Query:** Does the Head's description contain the phrase "capital of" followed by the Tail's name?

**Where to Look:** The Head entity's description.

**Accept if:** The Head's description includes a phrase like "is the capital of [Tail name]" or "was... the capital of the [Tail name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Inca Empire`): The Head `Cusco`'s description states: "was once the capital of the Inca Empire". — Hard Negative contrast: For the hard negative `Peru`, the `Cusco` description does not state it is the capital of Peru.

**Rationale:** An entity's description often defines its primary roles. If a city's description explicitly names it as the capital of a specific polity (the Tail), this is strong evidence for the relation. This pattern is highly precise, though not always available.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Already Has a Different Capital

**Signal:** [Negative] — The pattern identifies candidates that already have a declared capital, which is not the Head entity.

**Confidence:** [High] — A geopolitical entity typically has only one capital at a time. If a different capital is explicitly recorded, the candidate is very likely incorrect.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type (`hasCapital`) pointing to a different entity.

**Verification Query:** Does the Tail have an outgoing `hasCapital` edge to any entity other than the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, hasCapital, Z)` exists, where `Z` is not the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Peru`): `- hasCapital -> \`Lima\`` — Correct answer contrast: For the query `(Cusco, hasCapital_inv, ?)`, the correct answer `Inca Empire` has a `hasCapital -> Cuzco` edge, which is a synonym for the Head, and thus does not fire this negative pattern.

**Rationale:** This pattern leverages the functional nature of the `hasCapital` relation. If a candidate province or country already has a designated capital in the graph, it cannot also have the Head entity as its capital. This is a powerful and precise rule for disqualification.

### Pattern 3.2: Head is Located in Tail

**Signal:** [Positive] — A capital city is almost always located geographically within the borders of the entity it governs.

**Confidence:** [Medium] — While this is a very common property of correct answers, it is not a sufficient condition, as a city is located in many nested entities (e.g., city -> province -> country -> continent), most of which are not the correct answer.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific `isLocatedIn` edge.

**Verification Query:** Does an edge exist from the Head to the Tail with the relation `isLocatedIn`?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The edge `(Head, isLocatedIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Barbados`): The Head `Bridgetown` has the edge: `- isLocatedIn -> \`Barbados\`` — Hard Negative contrast: For the query `(Cusco, hasCapital_inv, ?)`, the hard negative `United Provinces of the Río de la Plata` has no `isLocatedIn` relationship with `Cusco`.

**Rationale:** This pattern captures the fundamental geographic constraint that a capital must be inside its territory. It serves as an excellent filter, as any candidate not containing the Head city is unlikely to be correct. Its confidence is medium because it often fires on multiple hierarchically nested locations (e.g., a province and the country containing it), requiring other patterns for final disambiguation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic and Historical Incompatibility

**Signal:** [Negative] — This pattern uses domain knowledge to disqualify candidates that are geographically or historically separate from the Head city.

**Confidence:** [Medium] — This is a strong logical constraint, but it relies on external knowledge that may not be universally known or easy to automate. It's most useful when KG structural data is sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographic and historical knowledge, was the Head city ever located within the territory of the Tail entity?

**Where to Apply:** The names and descriptions of the Head and Tail entities, interpreted with external geographic and historical knowledge.

**Accept if:** The Tail entity represents a territory that has never included the Head city's location.

**Concrete Example:**
- For `[Negative]`: Principle: "A city can only be the capital of a polity that contains or contained it." — Hard Negative type: For the query `(Cusco, hasCapital_inv, ?)`, the candidate `United Provinces of the Río de la Plata` is historically centered on Argentina, and never included Cusco, which is in Peru. — Correct answer contrast: Correct answers like `Inca Empire` and `Cusco Province` are polities centered on or containing the city of Cusco.

**Rationale:** This pattern acts as a sanity check based on foundational world knowledge. It is particularly useful for disambiguating between historical states or geographically distant entities where explicit `isLocatedIn` edges may be missing from the graph, preventing false positives that might otherwise seem plausible.

### Pattern 4.2: Plausible Tail Entity Type

**Signal:** [Positive] — The pattern provides evidence for candidates that are of a type that can have a capital (e.g., countries, provinces, empires).

**Confidence:** [Low] — This is a weak positive signal that primarily helps filter out obviously incorrect entity types when more specific textual or structural patterns are not available.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail a governable geopolitical entity like a country, state, province, or historical empire?

**Where to Apply:** The Tail entity's name and description, interpreted with general knowledge about political geography.

**Accept if:** The Tail entity is identifiable as a polity that would have a seat of government.

**Concrete Example:**
- For `[Positive]`: Principle: "Only governable geopolitical entities have capitals." — Correct answer type: `Argentine Confederation` is a historical federation of provinces, a type of entity that has a capital. — Hard Negative contrast: For the query `(Makati, hasCapital_inv, ?)`, the candidate `Luzon` is an island, a geographical feature, not a polity. While it contains the capital, it does not *have* a capital itself.

**Rationale:** This pattern establishes a baseline for plausibility. While not highly discriminative on its own (as many plausible entities might be incorrect candidates), it helps to broadly filter the search space to relevant entity types, especially when negative keyword patterns (like 2.1) do not fire.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Negative]            | [High]     | [Deterministic]   | Always, as a primary filter. |
| 2    | 2.1        | [Negative]            | [High]     | [Deterministic]   | Always, as a primary filter. |
| 3    | 2.2        | [Positive]            | [High]     | [Semantic]        | When a candidate passes negative filters. |
| 4    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | As a strong positive indicator and filter. |
| 5    | 4.1        | [Negative]            | [Medium]   | [Semantic]        | As a fallback when structural links are missing. |
| 6    | 4.2        | [Positive]            | [Low]      | [Semantic]        | As a general plausibility check. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because having a different capital is a direct, structural contradiction. It is the most precise disqualifying signal.
- **Pattern 2.1 is ranked second** as it also provides a high-confidence negative signal based on entity type, which is nearly as reliable as Pattern 3.1.
- **Pattern 2.2 is ranked third** because it's the strongest positive signal—an explicit textual statement of the relationship. It is ranked below the negative filters because excluding impossible answers is a higher priority.
- **Pattern 3.2 is ranked fourth** as it's a necessary condition (`isLocatedIn`) for most correct answers but has lower precision than the patterns above it, as it also matches many incorrect, larger containing regions.
- **Pattern 4.1 is ranked fifth** as a semantic, negative fallback. It applies the same logic as the structural patterns but relies on external knowledge, making it less deterministic and suitable for cases with sparse graph data.
- **Pattern 4.2 is ranked last** because it provides the weakest signal. It's a general check for plausibility and is only useful for coarse filtering when no other signals are present.