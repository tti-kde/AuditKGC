# Relation Analysis: `isAffiliatedTo`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically a footballer) has a professional affiliation with the Tail (an organization, typically a football club or national team).

---

## 2. Textual Patterns

### Pattern 2.1: Malformed Entity Name

**Signal:** [Negative] — This pattern identifies entities that are likely data entry errors or duplicates, which are not correct answers.

**Confidence:** [High] — The presence of HTML-encoded characters is a strong, objective indicator of a data quality issue, not a meaningful entity name.

**Verification Type:** [Deterministic] — This is a simple string match for a fixed set of characters, with no interpretation needed.

**Verification Query:** Does the Tail's name contain HTML-encoded characters such as `&amp;`?

**Where to Look:** The Tail entity name.

**Accept if:** The entity name contains a substring like `&amp;`, `&lt;`, or `&gt;`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Brighton &amp; Hove Albion F.C.`): "Brighton &amp; Hove Albion F.C." — Correct answer contrast: The correct entity `Brighton & Hove Albion F.C.` does not contain the `&amp;` encoding.

**Rationale:** This pattern catches malformed entity names that are often duplicates or errors in the dataset. Correct entities typically have clean, human-readable names.

### Pattern 2.2: Non-Organizational Entity

**Signal:** [Negative] — This pattern disqualifies candidates that are not organizations, which is the required entity type for the Tail of this relation.

**Confidence:** [High] — If an entity's primary definition is that of a geographical location, it cannot be an organization a person is affiliated with in a professional capacity.

**Verification Type:** [Semantic] — It requires interpreting the description to understand the entity's fundamental type (city vs. club).

**Verification Query:** Does the Tail's description identify it as a geographical place (e.g., city, country) rather than a sports organization?

**Where to Look:** The Tail entity description.

**Accept if:** The description contains phrases like "capital city", "city of", or "country of" and lacks terms like "club", "team", or "association".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Adelaide City`): "Adelaide City is the capital city of South Australia..." — Correct answer contrast: The correct entity `Adelaide United FC` is described as a "professional soccer club based in Adelaide", clearly identifying it as an organization, not the city itself.

**Rationale:** The `isAffiliatedTo` relation connects a person to an organization. This pattern correctly filters out entities that are geographical locations but happen to share a name with a sports team, a common source of ambiguity.

### Pattern 2.3: Sports Organization Type Check

**Signal:** [Positive] — The Tail entity being a sports organization is a fundamental requirement for this relation.

**Confidence:** [Medium] — While this is a necessary condition, many hard negatives are also valid sports organizations, so this pattern provides a baseline score rather than a definitive answer.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to identify its type.

**Verification Query:** Does the Tail's description identify it as a football club, soccer club, sports club, or national team?

**Where to Look:** The Tail entity description.

**Accept if:** The description contains keywords such as "football club", "soccer club", "sports club", "national football team", or "F.C.".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eintracht Frankfurt`): "Eintracht Frankfurt is a professional football club..." — Hard Negative contrast: The hard negative `Adelaide City` is described as a "capital city", failing this check.

**Rationale:** This pattern establishes that the candidate Tail is of the correct semantic type (a sports organization). It's a strong positive signal compared to candidates of the wrong type (e.g., cities, persons), though it doesn't distinguish between different valid sports clubs.

---

## 3. Structural Patterns

### Pattern 3.1: `playsFor` Relation Exists

**Signal:** [Positive] — The existence of a `playsFor` edge is a very strong indicator of the broader `isAffiliatedTo` relationship.

**Confidence:** [High] — In all sample cases where this edge exists for a correct answer, it confirms the affiliation. It appears to be a sub-relation or a direct synonym in this dataset.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a `playsFor` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The graph contains the triple `(Head, playsFor, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Jürgen Grabowski`): `playsFor -> Eintracht Frankfurt` — Hard Negative contrast: For the hard negative `Kickers Offenbach`, the dictionary entry for `Jürgen Grabowski` shows no `playsFor` edge to it.

**Rationale:** The `playsFor` relation is a more specific type of affiliation. Its presence is strong, direct evidence for the more general `isAffiliatedTo` relation. This is the most reliable signal when present.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatched National Team

**Signal:** [Negative] — This pattern leverages the domain rule that a player can typically only represent the national team of their own country.

**Confidence:** [High] — A player's affiliation with a foreign *national team* (as opposed to a foreign club) is almost always incorrect, making this a very reliable disqualifier.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a national football team for a country other than the Head's nationality?

**Where to Apply:** The Head's nationality (inferred from other affiliations or name) and the Tail's identity as a national team.

**Accept if:** The Head is known to be of Nationality X (e.g., by affiliation with `Nationality X national football team`), and the Tail is `Nationality Y national football team`, where X is not Y.

**Concrete Example:**
- For `[Negative]`: Principle: "A football player represents the national team of their country of citizenship." — Hard Negative type: The hard negative `Costa Rica national football team` is an invalid affiliation for `Gustavo Adolfo Cabrera`, who is Guatemalan and plays for the `Guatemala national football team`. — Correct answer contrast: The correct affiliation for `Gustavo Adolfo Cabrera` is the `Guatemala national football team`.

**Rationale:** This pattern encodes a fundamental and near-universal rule in international sports. It is extremely effective at pruning incorrect national team candidates and provides a strong signal that is independent of graph structure or textual descriptions of clubs.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; this is the strongest positive signal.                  |
| 2    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter to reject malformed candidates.           |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to reject candidates of the wrong type.   |
| 4    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply when the candidate is a national team to check for nationality mismatch. |
| 5    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Use as a general scoring signal or when higher-ranked patterns are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** The `playsFor` link is the most direct and reliable evidence of affiliation in the graph. Its presence is almost a guarantee.
- **Rank 2 (Pattern 2.1):** This is a deterministic, high-precision negative filter that cleans up data quality issues before any semantic analysis.
- **Rank 3 (Pattern 2.2):** This is another high-precision negative filter that removes semantically incorrect candidates (e.g., a city instead of a club) with high confidence.
- **Rank 4 (Pattern 4.1):** This general knowledge rule is extremely reliable for the specific case of national teams, acting as a powerful, domain-specific negative filter.
- **Rank 5 (Pattern 2.3):** This is a foundational positive signal that ensures the candidate is of the correct type. It is ranked last because it has lower precision than the negative filters (many incorrect candidates are still sports organizations) and is less definitive than the `playsFor` link.