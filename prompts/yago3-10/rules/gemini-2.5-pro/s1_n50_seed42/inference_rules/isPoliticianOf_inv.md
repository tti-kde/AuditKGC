# Relation Analysis: `isPoliticianOf_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person who holds or has held a formal political position in the Head entity, which is a country or polity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is Described as a Politician

**Signal:** [Positive] — This is a direct textual confirmation of the core meaning of the relation.

**Confidence:** [High] — The presence of "politician" or a specific high-level political title in an entity's primary description is a very strong indicator.

**Verification Type:** [Semantic] — This pattern looks for a set of keywords related to a political career, not just a single literal string.

**Verification Query:** Does the Tail's description identify them as a "politician," "statesman," or mention a high-level political office (e.g., "President," "Prime Minister," "Minister")?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains keywords such as "politician," "statesman," "President," "Prime Minister," "Minister," or "leader."

**Concrete Example:**
- For `[Positive]`: Correct answer (`Donald Tusk`): "Donald Tusk is a Polish **politician** who served as the **President of the European Council** from 2014 to 2019. He was previously the **Prime Minister of Poland** from 2007 to 2014..." — Hard Negative contrast: The description for `Jadwiga Piłsudska` ("Polish aviator, military nurse...") lacks any of these political keywords.

**Rationale:** The relation `isPoliticianOf_inv` implies that the Tail is a politician. This pattern verifies that definitional attribute directly from the entity's description. While some hard negatives also satisfy this (e.g., `Bogdan Borusewicz`), it is a necessary condition for most correct answers and effectively filters out many irrelevant candidates.

### Pattern 2.2: Tail's Primary Role is Non-Political

**Signal:** [Negative] — This pattern identifies candidates whose primary defined role is incompatible with being a politician, making them unlikely answers.

**Confidence:** [High] — If an entity is primarily defined by a non-political profession and lacks any mention of a political career, it is a strong disqualifying signal.

**Verification Type:** [Semantic] — It requires interpreting the primary role from the description and checking for the absence of political terms.

**Verification Query:** Does the Tail's description identify them by a non-political profession (e.g., "director," "author," "aviator," "psychologist") while lacking any terms indicating a political role (e.g., "politician," "President," "Minister")?

**Where to Look:** The Tail entity's description.

**Accept if:** The description contains one or more non-political professions and does not contain any keywords from Pattern 2.1.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jerzy Kawalerowicz`): "Jerzy Kawalerowicz is a renowned Polish **film director and screenwriter**, known for his contributions to Polish cinema with his innovative and thought-provoking films." — Correct answer contrast: The description for `Ignacy Mościcki` ("Polish chemist, engineer, and **politician**...") contains a non-political role but also explicitly includes "politician," so this negative pattern would not fire.

**Rationale:** This pattern provides a strong exclusionary signal. It effectively filters out candidates who are associated with the Head country in a non-political capacity, such as artists, academics, or relatives of politicians, which are common sources of hard negatives.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is Leader of Head

**Signal:** [Positive] — Being the leader of a country is the most definitive form of being a politician of that country.

**Confidence:** [High] — The `isLeaderOf` relation is more specific and arguably more precise than `isPoliticianOf`. Its presence is an extremely strong positive signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an `isLeaderOf` edge pointing to the Head entity?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `isLeaderOf -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Donald Tusk`): `- isLeaderOf -> \`Poland\`` — Hard Negative contrast: The entity dictionary for `Bogdan Borusewicz` shows no `isLeaderOf` edge to `Poland`.

**Rationale:** This pattern identifies candidates who have held the highest political office. It is a highly precise, structural confirmation of the relationship, as a leader of a country is by definition a politician of that country.

### Pattern 3.2: Affiliation with a Political Party in the Head Country

**Signal:** [Positive] — Membership in a national political party is a direct indicator of political involvement in that nation.

**Confidence:** [High] — This 2-hop pattern structurally connects the person to the country via a political organization, which is strong evidence.

**Verification Type:** [Deterministic] — The pattern is based on a verifiable 2-hop path in the graph.

**Verification Query:** Does the Tail have an `isAffiliatedTo` edge to an entity `X`, where `X` has an `isLocatedIn` edge to the Head?

**Where to Check:** The Tail's outgoing edges for `isAffiliatedTo`, and the Head's incoming edges for `isLocatedIn_inv`.

**Accept if:** The Tail has an edge `isAffiliatedTo -> X` and the Head has an edge `isLocatedIn_inv -> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Donald Tusk`): `- isAffiliatedTo -> \`Civic Platform\``. The Head entity `Poland` has the neighbor `- isLocatedIn_inv -> \`Civic Platform\``, confirming the party is located in Poland. — Hard Negative contrast: `Jadwiga Piłsudska` has no `isAffiliatedTo` edges in her entity dictionary entry.

**Rationale:** This pattern establishes a formal political link between the candidate and the country. By verifying that the candidate is affiliated with a political party that is explicitly located in the Head country, it provides strong, structured evidence for the `isPoliticianOf` relation.

### Pattern 3.3: Candidate is Citizen of Head

**Signal:** [Positive] — Citizenship is a formal link to a country and often a prerequisite for holding political office.

**Confidence:** [Medium] — While many politicians are citizens, not all citizens are politicians, so this signal is less precise than leadership or party affiliation. It serves as strong supporting evidence.

**Verification Type:** [Deterministic] — This pattern checks for a single, observable edge.

**Verification Query:** Does the Tail have an `isCitizenOf` edge pointing to the Head entity?

**Where to Check:** The Tail's outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains the entry `isCitizenOf -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Władysław Gomułka`): `- isCitizenOf -> \`Poland\`` — Hard Negative contrast: The entity dictionary for `Jolanta Kwaśniewska` does not contain an `isCitizenOf -> Poland` edge.

**Rationale:** This pattern confirms a formal, legal tie between the candidate and the country. While not sufficient on its own, it strengthens the case for a candidate, especially when combined with other signals, and helps filter out individuals who may be associated with the country but are not citizens.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Holds a Formal National Political Office

**Signal:** [Positive] — This pattern uses domain knowledge to confirm the core semantic requirement of the relation: holding a formal government position.

**Confidence:** [High] — The principle is highly reliable, as the relation `isPoliticianOf` directly refers to holding a political office within a state's structure.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail known to have held a significant, formal national political office for the Head country (e.g., head of state, head of government, cabinet minister, member of the national legislature)?

**Where to Apply:** The Tail entity's identity and known history, particularly when KG data is sparse or ambiguous. This involves checking encyclopedic knowledge about the person's career.

**Accept if:** The person is widely recognized in reliable sources (like encyclopedias) as having held a major national political role in the Head country's government.

**Concrete Example:**
- For `[Positive]`: Principle: "The relation `isPoliticianOf` denotes a formal role in a country's governance, not just general political influence or association." — Correct answer type: Figures like `Donald Tusk` (Prime Minister) or `Ignacy Mościcki` (President) held formal, high-ranking offices within the Polish state. — Hard Negative contrast: An entity like `Jolanta Kwaśniewska` (First Lady) held a position of great social influence but did not hold a formal, constitutional office in the government itself, making her a less likely candidate for this specific relation.

**Rationale:** This pattern addresses cases where the KG's textual descriptions or structural links are insufficient. It uses the fundamental real-world meaning of "politician of a country" to distinguish between individuals who hold formal state power and those who are merely associated with the political sphere (e.g., activists, spouses, journalists).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; `isLeaderOf` is the most precise positive signal.      |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to filter out candidates with clearly non-political roles.     |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates with strong structural links via political parties. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | A core textual check, good for coverage when specific structures are absent. |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a supporting signal to confirm a formal link to the country.        |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a fallback when KG signals are sparse, ambiguous, or conflicting.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because `isLeaderOf` is a subset of `isPoliticianOf` and is the most precise structural evidence available.
- **Pattern 2.2** is ranked second as a high-precision negative filter. Eliminating obviously wrong candidates early is efficient and effective.
- **Pattern 3.2** is ranked third because the 2-hop path through a political party is a very strong and specific indicator of political activity within the target country.
- **Pattern 2.1** follows, providing broader coverage through textual definitions. It is less precise than the top structural patterns because its keywords can appear in descriptions of hard negatives, but it's a fundamental check.
- **Pattern 3.3** is ranked lower because citizenship (`isCitizenOf`) is a much weaker condition than leadership or party affiliation. It's a good supporting fact but not a primary discriminator.
- **Pattern 4.1** is last. As a General Knowledge pattern, it is essential for resolving ambiguity but should only be used when more direct, KG-based evidence is unavailable or inconclusive.