# Relation Analysis: `livesIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (typically a person) lives in the Head entity (a location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Organization

**Signal:** [Negative] — This is a strong negative signal because the `livesIn` relation is semantically reserved for animate beings like people, whereas organizations are typically linked to locations via `isLocatedIn`.

**Confidence:** [High] — This reflects a fundamental ontological distinction between personhood and corporate identity that is rarely violated.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to identify its entity type, as keywords can vary.

**Verification Query:** Does the Tail's description contain keywords indicating it is a company, organization, or other non-person entity (e.g., "company", "provider", "firm", "university")?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords such as "company", "provider", "firm", "university", "institute", "F.C.", "Radio", or "Media".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Bell Canada`): "Bell Canada is a telecommunications **company** and one of the largest providers of telephone, internet, and television services in Canada." — Correct answer contrast: Correct answers like `Justin Trudeau` are described by their human roles, such as "politician," not as corporate entities.

**Rationale:** The `livesIn` relation is used for people's residences. Corporate and institutional entities use different relations, such as `isLocatedIn`, to specify their location. This pattern enforces this strong type constraint on the tail of the relation.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Died in Head Location

**Signal:** [Negative] — This is a strong disqualifier because a deceased person cannot currently be living in a location.

**Confidence:** [High] — This is a logically certain exclusion, assuming the `diedIn` data is accurate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does the Tail have a `diedIn` edge pointing to the Head entity?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, diedIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Vladimir Fock`): `- diedIn -> \`Saint Petersburg\`` — Correct answer contrast: The correct answer for the `Saint Petersburg` query, `Grigori Perelman`, does not have a `diedIn` edge.

**Rationale:** The `livesIn` relation implies a current state of residence. A person who has died in a location is, by definition, no longer living there. This provides a definitive reason to exclude a candidate.

### Pattern 3.2: Tail is Politician or Leader of Head

**Signal:** [Negative] — This is a negative signal because for national leaders, the more specific `isPoliticianOf` or `isLeaderOf` relation often supplants the general `livesIn` relation, making them strong competitors that confuse models.

**Confidence:** [Medium] — This pattern is highly effective for heads of state and national politicians (as seen in the `Saudi Arabia` sample) but may be less reliable for local politicians.

**Verification Type:** [Deterministic] — The pattern checks for the existence of specific edges between the Tail and Head.

**Verification Query:** Does the Tail have an `isPoliticianOf` or `isLeaderOf` edge pointing directly to the Head entity?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, isPoliticianOf, Head)` or `(Tail, isLeaderOf, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Salman bin Abdulaziz Al Saud`): `- isPoliticianOf -> \`Saudi Arabia\`` — Correct answer contrast: The correct answer, `Zine El Abidine Ben Ali`, is a politician of `Tunisia`, not the head entity `Saudi Arabia`.

**Rationale:** This pattern identifies candidates that have a very strong, formal, and specific relationship with the Head location. In many KGs, this specific relationship is preferred over the more general `livesIn`, making such candidates likely hard negatives.

### Pattern 3.3: Works At Institution in Head Location

**Signal:** [Positive] — This is a strong positive signal as a person's place of work is highly correlated with their place of residence.

**Confidence:** [High] — This is a very reliable indicator, especially for academic and professional roles that imply physical presence.

**Verification Type:** [Deterministic] — This pattern relies on a specific 2-hop path that can be directly verified in the graph.

**Verification Query:** Does the Tail have a `worksAt` edge to an institution which, in turn, has an `isLocatedIn` edge to the Head?

**Where to Check:** 2-hop paths starting from the Tail via the `worksAt` relation.

**Accept if:** There exists an entity `I` (institution) such that `(Tail, worksAt, I)` and `(I, isLocatedIn, Head)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Leroy Cronin`): `- worksAt -> \`University of Glasgow\`` — Hard Negative contrast: The head entity `Glasgow` has the neighbor `- isLocatedIn_inv -> \`University of Glasgow\``, confirming that the university is in the city. Hard negatives like `Gordon Plotkin` may have `graduatedFrom` the institution but do not currently `workAt` it according to the graph, making the signal weaker.

**Rationale:** A person's current employment at an institution physically located in a city is one of the strongest and most direct pieces of evidence for their residence in that city.

### Pattern 3.4: Lives In Sub-Location of Head

**Signal:** [Positive] — This pattern captures the hierarchical nature of locations (e.g., if one lives in a city, one also lives in the containing province/country).

**Confidence:** [Medium] — While logically sound, this pattern can sometimes fire on hard negatives if the KG is incomplete or has subtle distinctions. However, it is a fundamental pattern for location reasoning.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Tail have a `livesIn` edge to a location which, in turn, has an `isLocatedIn` edge to the Head?

**Where to Check:** 2-hop paths starting from the Tail via the `livesIn` relation.

**Accept if:** There exists an entity `L` (location) such that `(Tail, livesIn, L)` and `(L, isLocatedIn, Head)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Justin Trudeau`): `- livesIn -> \`Montreal\`` — Hard Negative contrast: The head entity `Quebec` has the neighbor `- isLocatedIn_inv -> \`Montreal\``, confirming that Montreal is in Quebec. Hard negatives like `Marie Malavoy` lack a known `livesIn` edge to a sub-location of Quebec in the provided data.

**Rationale:** This pattern formalizes the common-sense inference that living in a specific location (e.g., a city) implies residence in the broader administrative regions (e.g., state, country) that contain it. It is essential for completing location information up the hierarchy.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Political Exile

**Signal:** [Positive] — This is a positive signal that applies in specific cases where a political figure is known to have taken up residence in a foreign country after losing power.

**Confidence:** [Low] — This pattern requires significant external world knowledge about political history and is not easily automated, making it a low-confidence but sometimes necessary fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a known political figure who went into exile, and is the Head a country known to be their destination?

**Where to Apply:** The Tail's description and general world knowledge about political figures and international relations.

**Accept if:** The Tail is described as a former leader, especially one who left power under duress (e.g., "coup," "authoritarian rule"), and the Head is a plausible country of exile for that figure.

**Concrete Example:**
- For `[Positive]`: Principle: "Deposed political leaders often take up residence in foreign countries (exile)." — Correct answer type: `Zine El Abidine Ben Ali` is described as the former authoritarian president of Tunisia who left power in 2011, fitting the profile of a leader in exile. He is known to have lived in Saudi Arabia. — Hard Negative contrast: Hard negatives for the `Saudi Arabia` query, like `Salman bin Abdulaziz Al Saud`, are domestic leaders of Saudi Arabia, not foreign leaders living in exile there.

**Rationale:** This pattern captures complex real-world scenarios that are not represented by simple graph structures or textual keywords. It is crucial for solving cases like `(Saudi Arabia, livesIn_inv, Zine El Abidine Ben Ali)` where other signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively rule out deceased candidates.             |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply to filter out non-person candidates like organizations.        |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to rule out national leaders when the Head is their country.         |
| 4    | 3.3        | [Positive] | [High]     | [Deterministic]   | Apply as a primary method for confirming residence in cities with major institutions. |
| 5    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | Apply to infer residence in a broader region from a known specific location. |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback when other signals are absent, especially for political figures. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.1, 2.1, 3.2) should be used first as strong filters to prune the candidate list. Then, the high-confidence positive patterns (3.3, 3.4) should be used to identify the most likely candidates. The General Knowledge pattern (4.1) serves as a final check for special cases not covered by structural or textual data.

**Priority rationale:**

- **Rank 1 (3.1 - DiedIn):** This is ranked first due to its near-perfect precision as a logical exclusion.
- **Rank 2 (2.1 - Is Organization):** Ranked second, this is another high-precision filter based on fundamental entity types.
- **Rank 3 (3.2 - Is Politician Of):** This negative pattern is more specific than the first two but is highly effective at resolving ambiguity between `isPoliticianOf` and `livesIn` for national leaders.
- **Rank 4 (3.3 - WorksAt):** This is the highest-ranked positive pattern because current employment is a very strong and direct indicator of current residence.
- **Rank 5 (3.4 - LivesIn Sub-Location):** This pattern is fundamental to hierarchical location reasoning. It is ranked below `worksAt` because the `livesIn` relation itself can be noisy, but it's still a very strong signal.
- **Rank 6 (4.1 - Political Exile):** Ranked last, this pattern is a low-precision, low-coverage fallback for specific, knowledge-intensive cases where all other signals fail.