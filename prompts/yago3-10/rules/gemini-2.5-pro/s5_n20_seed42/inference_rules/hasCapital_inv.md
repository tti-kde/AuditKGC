# Relation Analysis: `hasCapital_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a country, region, province, or historical state for which the Head entity serves as the capital city.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Geopolitical Region

**Signal:** [Positive] — This pattern identifies candidates that are of the correct semantic type (a polity) to have a capital, filtering out incorrect types like other cities, corporations, or landmarks.

**Confidence:** [Medium] — This is a good filtering criterion but is not highly discriminative on its own, as a city can be located within multiple nested geopolitical regions, only one or two of which it is the capital of.

**Verification Type:** [Semantic] — It requires interpreting the description to identify keywords related to administrative or political geography.

**Verification Query:** Does the Tail's description identify it as a country, province, region, empire, district, or other administrative/geopolitical area?

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description contains keywords such as "country", "nation", "province", "region", "empire", "district", "confederation", "parish", or "state".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cusco Region`): "Cusco Region is a **region** in southeastern Peru known for its rich history..." — Hard Negative contrast: The hard negative `Ayala Avenue` is described as a "thoroughfare", not a geopolitical region.

**Rationale:** The `hasCapital` relation connects a polity (the domain) to a city (the range). For the inverse relation `hasCapital_inv`, the Tail must be a polity. This pattern enforces that type constraint.

### Pattern 2.2: Head Name in Tail Name

**Signal:** [Positive] — This signals a common naming convention where an administrative region is named after its capital city.

**Confidence:** [High] — When this pattern fires, it is a very strong indicator of the correct answer, especially for provinces, districts, or regions.

**Verification Type:** [Deterministic] — This is a direct substring match between entity names.

**Verification Query:** Does the Tail's name contain the Head's full name as a prefix or substring?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The Tail's name string contains the Head's name string.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cusco Region`): The name "Cusco Region" contains the Head's name, "Cusco". — Hard Negative contrast: For the same query, the hard negative `Peru` does not contain the string "Cusco".

**Rationale:** It is a widespread administrative practice to name a province, district, or region after its capital city (e.g., Quebec City/Quebec, Mexico City/Mexico). This pattern directly captures this strong heuristic.

### Pattern 2.3: Head Description Explicitly Names Tail

**Signal:** [Positive] — This pattern finds direct textual evidence of the relationship in the Head's own description.

**Confidence:** [High] — A direct statement like "X is the capital of Y" is one of the most reliable forms of evidence available.

**Verification Type:** [Semantic] — It requires matching the Tail's entity name to a noun phrase within the Head's description.

**Verification Query:** Does the Head's description contain a phrase like "capital of [Tail Name]"?

**Where to Look:** The Head's description text.

**Accept if:** The Head's description contains the phrase "capital of" (or similar, e.g., "capital city of") followed by a noun phrase that matches the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Barbados`): The description for the Head `Bridgetown` is: "Bridgetown is the **capital** and largest city **of Barbados**...". — Hard Negative contrast: For the same query, the description of `Bridgetown` does not mention the hard negative `Saint Lucia`.

**Rationale:** This pattern captures cases where the relationship is explicitly defined in the text, providing very strong, direct evidence.

### Pattern 2.4: Tail is a City

**Signal:** [Negative] — This pattern disqualifies candidates that are of the wrong entity type. A city has a capital relationship with a polity, not with another city.

**Confidence:** [High] — This is a fundamental ontological constraint. A city cannot be the polity for which another city is the capital.

**Verification Type:** [Semantic] — This requires identifying the candidate's type from its description.

**Verification Query:** Does the Tail's description identify it as a "city"?

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description contains the word "city".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cuzco`): The description is "Cuzco is a **city** in southeastern Peru...". — Correct answer contrast: The correct answer `Cusco Region` is described as a "region", not a city.

**Rationale:** This pattern enforces the type constraint that the Tail entity in a `(City, hasCapital_inv, Polity)` triple must be a polity, not another city. It is highly effective at pruning incorrect candidates like alternate spellings or nearby cities.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Already Has a Different Capital

**Signal:** [Negative] — This pattern enforces the functional property that a polity (usually) has only one capital. If a different capital is already known, the candidate is very likely incorrect.

**Confidence:** [High] — This is a very precise disqualifying condition. While some countries have multiple official capitals, this is rare, and in the context of this KG, the presence of an existing `hasCapital` edge is a strong negative signal.

**Verification Type:** [Deterministic] — This involves a direct check for a specific edge type and value in the graph.

**Verification Query:** Does the Tail have an outgoing `hasCapital` edge pointing to an entity that is not the Head?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail has an edge of the form `hasCapital -> SomeOtherEntity`, where `SomeOtherEntity` is not the same as the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Peru`): In the query for `Cusco`, the candidate `Peru` has the edge `- hasCapital -> \`Lima\``. Since `Lima` is not `Cusco`, this pattern fires. — Correct answer contrast: The correct answer `Cusco Region` has no outgoing `hasCapital` edge in the provided data.

**Rationale:** This pattern leverages the (near) functional nature of the `hasCapital` relation. A polity cannot have two different cities as its capital simultaneously in most contexts.

### Pattern 3.2: Head is Geographically Located in Tail

**Signal:** [Positive] — A capital city is physically located within the borders of the polity it serves. This structural link is strong evidence.

**Confidence:** [Medium] — This pattern is a strong positive signal, but its precision is limited because a city is located within a hierarchy of regions (e.g., district, province, country, continent), and not all are correct answers. However, its absence for a modern geographical entity is a strong negative sign.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge between the Head and Tail.

**Verification Query:** Does the Head have an outgoing `isLocatedIn` edge pointing to the Tail?

**Where to Check:** The Head's outgoing edges in the Entity Dictionary.

**Accept if:** The graph contains the edge `(Head, isLocatedIn, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Barbados`): For the query head `Bridgetown`, the dictionary shows `Bridgetown` has the edge `- isLocatedIn -> \`Barbados\``. — Hard Negative contrast: For the same query, the hard negative `Saint Lucia` has no incoming `isLocatedIn` edge from `Bridgetown`.

**Rationale:** This pattern captures the fundamental geographical constraint that a capital must be located inside its country or region. It is a highly common path for correct answers.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Historical Polity Capital

**Signal:** [Positive] — This pattern accounts for relationships with historical entities that may lack the typical structural (`isLocatedIn`) or textual signals associated with modern states.

**Confidence:** [Medium] — This principle correctly identifies a class of valid answers (e.g., empires, former confederations), but requires external historical knowledge to verify, making it less certain than direct KG evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical knowledge, was the Head city the capital of the Tail, which is a historical polity (e.g., an empire, kingdom, or former confederation)?

**Where to Apply:** This reasoning applies when the Tail is identified as a historical entity (e.g., "empire", "viceroyalty", "confederation") and lacks a modern geographical link like `isLocatedIn` to the Head.

**Accept if:** The Tail is a historical polity, and it is a known historical fact that the Head served as its capital.

**Concrete Example:**
- For `[Positive]`: Principle: "Cities can be capitals of historical states that are no longer geographically defined in the same way." — Correct answer type: For `(Cusco, hasCapital_inv, Inca Empire)`, the `Inca Empire` is a historical polity, and it is a well-known fact that Cusco was its capital. This relationship is valid despite the lack of an `isLocatedIn` edge. — Hard Negative contrast: `(Cusco, hasCapital_inv, United Provinces of the Río de la Plata)`. While the Tail is a historical polity, its capital was Buenos Aires, not Cusco. Adjudicating this requires specific historical knowledge.

**Rationale:** Standard structural patterns like `isLocatedIn` often fail for historical entities. This pattern provides a fallback based on domain knowledge of history, explaining why a city might be linked to an empire or former state that it is not "located in" in a modern sense.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; a strong, precise disqualifier.                        |
| 2    | 2.3        | [Positive] | [High]     | [Semantic]        | When the Head's description is available; provides direct evidence.        |
| 3    | 2.4        | [Negative] | [High]     | [Semantic]        | Always apply; strong type-based exclusion for candidates that are cities.  |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | When a candidate's name contains the Head's name; a strong heuristic.      |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | A common structural path, good supporting evidence.                        |
| 6    | 2.1        | [Positive] | [Medium]   | [Semantic]        | A general filter to ensure the candidate is a plausible polity type.       |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback for historical entities lacking modern `isLocatedIn` links. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (P3.1):** The most precise pattern is the negative structural check for a different capital. It is a near-perfect disqualifier.
- **Rank 2 (P2.3):** Direct textual evidence from the Head's description is the strongest form of positive proof.
- **Rank 3 (P2.4):** A negative type check on the Tail is a simple but highly precise way to eliminate incorrect candidates like other cities.
- **Rank 4 (P2.2):** The name-in-name heuristic is a very strong positive signal, slightly less certain than a direct textual statement but more precise than general structural paths.
- **Rank 5 (P3.2):** The `isLocatedIn` structural path is a strong indicator but has lower precision than the top patterns, as it can fire for multiple levels of a location hierarchy.
- **Rank 6 (P2.1):** The general type check on the Tail is a useful filter but is less precise than the more specific patterns above it.
- **Rank 7 (P4.1):** The General Knowledge pattern is ranked last as it is intended as a fallback for cases (like historical entities) where the more direct textual and structural signals are not present. It relies on external knowledge, making it less automatable and certain than KG-native signals.