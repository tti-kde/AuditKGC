# Relation Analysis: `isCitizenOf_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person who holds citizenship in the Head entity, which is a country.

---

## 2. Textual Patterns

### Pattern 2.1: Demonym in Tail's Description

**Signal:** [Positive] — A person's biography frequently mentions their nationality using a demonym, which directly links them to their country of citizenship.

**Confidence:** [High] — Demonyms are a direct textual reference to nationality and are strong indicators of citizenship.

**Verification Type:** [Semantic] — This requires mapping a country name (e.g., "South Sudan") to its corresponding demonym ("South Sudanese"), which is not a simple substring match.

**Verification Query:** "Does the Tail's description contain a demonym (e.g., 'South Sudanese') that corresponds to the Head entity's name (e.g., 'South Sudan')?"

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description contains the demonym of the Head country.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Riek Machar`): "Riek Machar is a **South Sudanese** politician and former rebel leader, known for his involvement in the country's civil war and his role as the former Vice President of South Sudan." — Hard Negative contrast: The description for `Agathe Uwilingiyimana` contains "Rwandan", not "South Sudanese".

**Rationale:** A person's nationality is a key piece of biographical information. The presence of the correct demonym in their description is strong evidence for the `isCitizenOf` relationship. This pattern correctly identifies strong candidates, even if it doesn't distinguish between all of them (e.g., it also fires for the hard negative `John Garang`).

### Pattern 2.2: Head Country Name in Tail's Description

**Signal:** [Positive] — A direct mention of the country in a person's biography, especially in the context of a formal role, is a strong indicator of citizenship.

**Confidence:** [High] — This signal is highly precise, as holding a formal title like "President of [Country]" or "Minister of [Country]" is almost always tied to citizenship.

**Verification Type:** [Deterministic] — This pattern checks for a literal substring match of the Head entity's name.

**Verification Query:** "Does the Tail's description contain the exact name of the Head entity?"

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description contains the Head entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Riek Machar`): "...his role as the former Vice President of **South Sudan**." — Hard Negative contrast: The description for `John Garang` mentions "Sudan" but not "South Sudan", failing to trigger this pattern.

**Rationale:** While a demonym (Pattern 2.1) is strong evidence, a direct mention of the country's name, particularly when describing a formal government position, is even more explicit and less ambiguous evidence of a formal relationship like citizenship.

---

## 3. Structural Patterns

### Pattern 3.1: `isPoliticianOf` Link

**Signal:** [Positive] — Being a politician of a country strongly implies citizenship, as it is a common legal requirement for holding public office.

**Confidence:** [High] — This is one of the strongest structural indicators for citizenship, short of the `isCitizenOf` relation itself.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** "Does the Tail have an `isPoliticianOf` edge pointing to the Head?"

**Where to Check:** The Tail's outgoing edges in the entity dictionary.

**Accept if:** An edge `(Tail, isPoliticianOf, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Riek Machar`): `- isPoliticianOf -> \`South Sudan\`` — Hard Negative contrast: `Agathe Uwilingiyimana` has an edge `- isPoliticianOf -> \`Rwanda\``, but not to `South Sudan`.

**Rationale:** A person serving as a politician for a specific country is almost certainly a citizen of that country. This structural link provides strong, explicit evidence for the citizenship relation.

### Pattern 3.2: Politician of a Different Country

**Signal:** [Negative] — Holding a political office in one country makes it highly unlikely that a person's primary citizenship is with a different country.

**Confidence:** [High] — While dual citizenship exists, holding political office is often restricted to citizens, making this a very strong disqualifying signal for citizenship in another nation.

**Verification Type:** [Deterministic] — This pattern checks for a specific edge pointing to any entity that is not the Head.

**Verification Query:** "Does the Tail have an `isPoliticianOf` edge pointing to any country other than the Head?"

**Where to Check:** The Tail's outgoing edges in the entity dictionary.

**Accept if:** An edge `(Tail, isPoliticianOf, OtherCountry)` exists, where `OtherCountry` is not the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Agathe Uwilingiyimana`): `- isPoliticianOf -> \`Rwanda\`` — Correct answer contrast: `Riek Machar` has an `isPoliticianOf` edge pointing to the Head (`South Sudan`), but not to any other country.

**Rationale:** This pattern serves as a powerful filter. If the graph asserts that a person is a politician of country X, it is strong evidence against them being a citizen of country Y.

### Pattern 3.3: Existing Citizenship of a Different Country

**Signal:** [Negative] — If the knowledge graph already asserts that a person is a citizen of a different country, it is a very strong reason to disfavor adding a new citizenship fact for the Head country.

**Confidence:** [High] — This is a direct contradiction of the proposed fact, assuming single citizenship is the default. It is the most precise negative signal available.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type to a different entity.

**Verification Query:** "Does the Tail have an `isCitizenOf` edge pointing to any country other than the Head?"

**Where to Check:** The Tail's outgoing edges in the entity dictionary.

**Accept if:** An edge `(Tail, isCitizenOf, OtherCountry)` exists, where `OtherCountry` is not the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Dian Fossey`): `- isCitizenOf -> \`Rwanda\`` — Correct answer contrast: The provided data for the correct answer `Riek Machar` shows no pre-existing `isCitizenOf` edges.

**Rationale:** This pattern leverages existing facts in the graph to prevent redundancy and contradiction. If a candidate's citizenship is already known and it's not the Head country, they should be excluded.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Role in Established State vs. Pre-State Movement

**Signal:** [Positive] — This pattern favors candidates whose primary described role is within the established government of the Head country, as this is less ambiguous than a role in a preceding movement.

**Confidence:** [Medium] — This requires a nuanced interpretation of a person's biography and historical context, which can be subjective but is useful for resolving ambiguity between strong candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on the Tail's description, was their primary political or public role associated with the formal government or institutions of the Head country, rather than a movement preceding the state's existence?"

**Where to Apply:** The Tail's description, interpreting their role in relation to the Head country's history and its establishment as a state.

**Accept if:** The Tail's description indicates they held a formal position (e.g., President, Minister, Vice President) within the government of the Head country itself.

**Concrete Example:**
- For `[Positive]`: Principle: "Citizenship is most strongly and unambiguously associated with individuals who participate in the formal governance of an established state." — Correct answer type: `Riek Machar` is described as "former Vice President of South Sudan," a formal role within the established state. — Hard Negative contrast: `John Garang` is described as a "revolutionary leader" in the "struggle for independence from Sudan." While a founder of South Sudan, his primary described role predates the state's formal government structure, making the link slightly more ambiguous from a KG perspective.

**Rationale:** The relation `isCitizenOf` represents a formal legal status. KG completion models may learn to associate this predicate more strongly with individuals who hold office *within* an established state, as this provides clearer evidence than association with a historical liberation movement. This pattern helps distinguish between figures from different eras of a country's history.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter candidates with known citizenship elsewhere.  |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply to filter candidates who are politicians of a different country.     |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to find candidates who are politicians of the head country.          |
| 4    | 2.2        | [Positive] | [High]     | [Deterministic]   | Apply if structural signals are absent; checks for country name in bio.    |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | A slightly broader textual check for the country's demonym in the bio.     |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker for strong candidates, like historical vs. modern figures. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.3, 3.2):** These are high-confidence, deterministic `[Negative]` patterns that act as powerful filters. Excluding candidates with known citizenship or political roles elsewhere is the most efficient first step. Pattern 3.3 is ranked higher as `isCitizenOf` is a more direct contradiction than `isPoliticianOf`.
- **Rank 3 (3.1):** This is the strongest `[Positive]` structural signal. A `(Tail, isPoliticianOf, Head)` link is nearly synonymous with citizenship for high office.
- **Rank 4 & 5 (2.2, 2.1):** These are strong `[Positive]` textual signals. The direct name match (2.2) is ranked higher than the demonym match (2.1) because it is more precise and deterministic.
- **Rank 6 (4.1):** This general knowledge pattern is ranked last because it is semantic and requires interpretation. It is most valuable as a tie-breaker when multiple candidates pass the higher-ranked checks, as seen with `Riek Machar` and `John Garang`.