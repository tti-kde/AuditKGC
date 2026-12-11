# Relation Analysis: `isPoliticianOf_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is a person who holds or has held a political position for the geographical entity represented by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Political Role

**Signal:** [Positive] — This is a direct confirmation that the candidate has the correct professional profile (politician) for this relation.

**Confidence:** [High] — The relation `isPoliticianOf` by definition connects a politician to a place, so the candidate must be a politician.

**Verification Type:** [Semantic] — The description may use a variety of terms (e.g., "president," "governor," "minister," "statesman") that all indicate a political role.

**Verification Query:** Does the Tail's description contain keywords indicating a political profession, such as "politician", "president", "prime minister", "governor", "senator", "leader", or "minister"?

**Where to Look:** The Tail's entity description.

**Accept if:** The description contains one or more keywords for a political role.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bruce Sundlun`): "Bruce Sundlun was a politician and businessman who served as the Governor of Rhode Island from 1991 to 1995." — Hard Negative contrast: `Gamini Fonseka`'s description is "a legendary Sri Lankan actor, film director, and producer," which indicates a non-political profession.

**Rationale:** The target of the `isPoliticianOf_inv` relation must be a person who is a politician. A description explicitly stating this is a very strong positive signal.

### Pattern 2.2: Explicit Geographic Link in Description

**Signal:** [Positive] — This directly states that the candidate's political career is tied to the specific geographical entity in the query.

**Confidence:** [High] — This is the most direct textual evidence possible, explicitly linking the candidate's political role to the Head entity.

**Verification Type:** [Semantic] — This allows for minor variations in phrasing, like "President of Iran" or "served as Iran's President".

**Verification Query:** Does the Tail's description explicitly mention their political role in the context of the Head entity's name?

**Where to Look:** The Tail's entity description.

**Accept if:** The description contains a phrase linking a political role to the Head entity's name (e.g., "Governor of Rhode Island", "President of Sri Lanka").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bruce Sundlun`): "...served as the Governor of Rhode Island from 1991 to 1995." — Hard Negative contrast: `Jack Markell`'s description states he "served as the Governor of Delaware," which correctly links him to a different location, making him an invalid candidate for Rhode Island.

**Rationale:** A politician's biography will almost always specify the jurisdiction of their office. An explicit match is extremely reliable.

### Pattern 2.3: Non-Person Candidate

**Signal:** [Negative] — This pattern identifies candidates that cannot be correct because they are not people.

**Confidence:** [High] — The `isPoliticianOf` relation's domain is a person. Any other entity type is invalid by definition.

**Verification Type:** [Semantic] — Determining the entity type requires interpreting the description (e.g., "is a county," "is a peninsula").

**Verification Query:** Does the Tail's description identify it as a geographical location, an organization, or an abstract concept rather than a person?

**Where to Look:** The Tail's entity description.

**Accept if:** The description indicates the candidate is not a person.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Providence County, Rhode Island`): "Providence County, Rhode Island is a county located in the state of Rhode Island..." — Correct answer contrast: `Lincoln Chafee`'s description identifies him as a "former politician and diplomat," which is a person.

**Rationale:** This pattern enforces a fundamental type constraint of the relation. A politician must be a person.

---

## 3. Structural Patterns

### Pattern 3.1: Is Leader Of Head

**Signal:** [Positive] — Being the leader of a country or region is a very specific and high-level instance of being a politician of that entity.

**Confidence:** [High] — The `isLeaderOf` relation is a strong sub-property of `isPoliticianOf`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `isLeaderOf` edge to the Head entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** An edge `isLeaderOf -> {Head}` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Isaias Afwerki`): `- isLeaderOf -> \`Eritrea\`` — Hard Negative contrast: The hard negative `Meles Zenawi` has an edge `- isLeaderOf -> \`Kaká\`` and `- isPoliticianOf -> \`Ethiopia\`` but no `isLeaderOf` edge to `Eritrea`.

**Rationale:** A head of state or government (`isLeaderOf`) is by definition a top politician of that state (`isPoliticianOf`). This structural link is a very strong confirmation.

### Pattern 3.2: Shared Location Context

**Signal:** [Positive] — This pattern connects the candidate to the Head entity's geography through a relevant intermediate entity like a city, political party, or university.

**Confidence:** [Medium] — This provides a strong contextual link between the candidate's life/career and the Head entity, which is highly correlated with the relation.

**Verification Type:** [Semantic] — This pattern involves a 2-hop path and requires checking multiple relation types (`wasBornIn`, `isAffiliatedTo`, etc.).

**Verification Query:** Does the Tail have an outgoing edge (such as `wasBornIn`, `livesIn`, `isAffiliatedTo`, `graduatedFrom`) to an entity `X`, which in turn has an incoming `isLocatedIn_inv` edge from the Head?

**Where to Check:** The neighbor lists of the Tail and the Head.

**Accept if:** A path `Tail -> {relation} -> X` and `Head -> isLocatedIn_inv -> X` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ata'ollah Mohajerani`): `- isAffiliatedTo -> \`Executives of Construction Party\`` — The Head `Iran` has the corresponding edge `- isLocatedIn_inv -> \`Executives of Construction Party\``. — Hard Negative contrast: The hard negative `Mohamed Morsi` is affiliated with `Muslim Brotherhood`, for which there is no `isLocatedIn_inv` edge from `Iran` in the provided data.

**Rationale:** A politician's life and career are geographically anchored. Structural links to parties, cities, or universities located within the Head entity's geography strongly suggest the candidate's activities are relevant to that polity.

### Pattern 3.3: Is Citizen Of Head

**Signal:** [Positive] — Citizenship is often a prerequisite for holding political office, making this a relevant, though not perfectly discriminative, signal.

**Confidence:** [Low] — While many politicians are citizens, many non-politician citizens also exist, so this signal has low precision by itself. It is useful for filtering out foreign nationals.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `isCitizenOf` edge to the Head entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** An edge `isCitizenOf -> {Head}` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Douglas Devananda`): `- isCitizenOf -> \`Sri Lanka\`` — Hard Negative contrast: `Fidel Castro` is a hard negative for the `Sri Lanka` query, and he does not have an `isCitizenOf` edge to `Sri Lanka`. This pattern helps filter him out, but it does not distinguish `Douglas Devananda` from other Sri Lankan citizens like `Gamini Fonseka`.

**Rationale:** This pattern captures a common legal requirement for political office. Its main strength is in ruling out candidates who are citizens of other countries, rather than confirming a specific candidate among many fellow citizens.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Historical Plausibility

**Signal:** [Positive] — This pattern uses domain knowledge to ensure the candidate's political career is temporally consistent with the Head entity's existence.

**Confidence:** [High] — A person cannot be a politician of a polity that did not exist during their political career. This is a strong logical constraint.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical knowledge, did the Tail's political career overlap with the period when the Head entity existed as a distinct political unit?

**Where to Apply:** The Tail's description (for dates or eras) and general historical knowledge about the Head entity.

**Accept if:** The candidate's active political period aligns with the Head entity's historical timeline.

**Concrete Example:**
- For `[Positive]`: Principle: "A politician of a historical entity must have been active during that entity's existence." — Correct answer type: For the query `(Yugoslavia, isPoliticianOf_inv, Josip Broz Tito)`, general knowledge confirms that Tito's leadership (1943-1980) occurred when Yugoslavia was a country. — Hard Negative contrast: `Filip Vujanović` is a hard negative. His political career peaked as President of Montenegro from 2003, after Yugoslavia had been dissolved. This temporal mismatch disqualifies him.

**Rationale:** This pattern is crucial for queries involving historical entities (e.g., `Yugoslavia`, `New Mexico Territory`). It provides a powerful logical filter that textual and structural signals within the graph might miss, preventing anachronistic inferences.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | Negative | High       | Semantic          | Always apply first to filter out fundamentally incorrect candidate types.  |
| 2    | 2.2        | Positive | High       | Semantic          | When a candidate's description explicitly links them to the Head entity.   |
| 3    | 3.1        | Positive | High       | Deterministic     | When a candidate has a direct `isLeaderOf` edge to the Head.               |
| 4    | 2.1        | Positive | High       | Semantic          | Always apply to ensure the candidate has the correct professional role.      |
| 5    | 4.1        | Positive | High       | Semantic          | Especially for historical entities, to check for temporal consistency.     |
| 6    | 3.2        | Positive | Medium     | Semantic          | When direct textual or `isLeaderOf` links are absent, check for colocation. |
| 7    | 3.3        | Positive | Low        | Deterministic     | As a weak supporting signal or to filter out non-citizens.                 |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.3):** The non-person check is a fundamental, high-precision filter that immediately removes a large class of invalid candidates.
- **Rank 2 (2.2):** An explicit textual link in the description is the most direct and reliable evidence possible.
- **Rank 3 (3.1):** The `isLeaderOf` structural link is a very strong sub-property and is nearly as reliable as an explicit textual statement.
- **Rank 4 (2.1):** Confirming the candidate is a politician is a necessary condition and a core part of the relation's definition.
- **Rank 5 (4.1):** Historical plausibility is a high-precision logical check that can override other signals, making it very valuable when applicable, particularly where graph data is sparse.
- **Rank 6 (3.2):** Shared location context is a robust structural heuristic that is more discriminative than simple citizenship.
- **Rank 7 (3.3):** Citizenship is the weakest signal; it has low precision because many citizens are not politicians, but it is useful as a final check or weak evidence.