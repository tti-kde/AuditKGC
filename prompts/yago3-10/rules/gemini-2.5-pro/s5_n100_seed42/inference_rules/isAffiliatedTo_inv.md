# Relation Analysis: `isAffiliatedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) is affiliated with the Head entity (an organization, typically a sports team). This is the inverse of the `isAffiliatedTo` relation, meaning `(Tail, isAffiliatedTo, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Sports Professional

**Signal:** [Positive] — This is a strong positive signal because the Head entities are sports organizations, and affiliations typically involve professional athletes, coaches, or managers.

**Confidence:** [High] — The vast majority of correct Tail entities are described as sports professionals. Candidates from other professions are almost always incorrect.

**Verification Type:** [Semantic] — This requires interpreting the Tail's description to identify their profession, which is not a simple keyword match.

**Verification Query:** Does the Tail's description identify them as a professional athlete, coach, or manager in a sport?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains phrases like "professional footballer", "soccer player", "basketball player", "coach", "manager", or similar role descriptions related to sports.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tommy Docherty`): "Tommy Docherty is a former professional football player and manager, best known for his time managing clubs such as Manchester United, Chelsea, and Scotland. He is a well-respected figure in the..." — Hard Negative contrast: The hard negative `Massimilian Porcello` for the same query context is described as a "renowned chef and restaurateur", which is not a sports profession.

**Rationale:** The `isAffiliatedTo` relation in this dataset context connects individuals to sports organizations. Therefore, the individual (Tail) must be professionally involved in that sport. This pattern acts as a strong domain filter.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence of `playsFor_inv`

**Signal:** [Positive] — This is a strong positive signal because playing for a team is a specific, strong form of affiliation.

**Confidence:** [High] — In the sample data, the vast majority of correct answers have a corresponding `playsFor_inv` edge from the Head. The `playsFor` relation is effectively a sub-relation of `isAffiliatedTo`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph, which is a binary check.

**Verification Query:** Does the Head have a `playsFor_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing edges in the Entity Dictionary.

**Accept if:** An edge of the form `(Head, playsFor_inv, Tail)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Serge Mputu Mbungu`): The dictionary entry for the Head `Al-Hilal Club (Omdurman)` contains the edge `- playsFor_inv -> \`\_\_Serge Mputu Mbungu\``. — Hard Negative contrast: The hard negative `Magid Mohamed` for the same query does not have a corresponding `playsFor_inv` edge from `Al-Hilal Club (Omdurman)`.

**Rationale:** If a person plays for a team, they are by definition affiliated with that team. This structural signal is a highly reliable indicator of the `isAffiliatedTo` relationship, even if the `isAffiliatedTo` edge itself is missing.

### Pattern 3.2: Shared Birth Location

**Signal:** [Positive] — This is a positive signal because players are often affiliated with clubs from their hometown, especially early in their careers.

**Confidence:** [Medium] — This pattern is highly precise when it fires, but it has low coverage as it only applies to a small subset of cases. It is a strong indicator but not universally applicable.

**Verification Type:** [Semantic] — This requires matching the location name from the `wasBornIn` edge to a substring within the Head entity's name.

**Verification Query:** Does the Tail have a `wasBornIn` edge pointing to a location whose name is part of the Head entity's name?

**Where to Check:** The Tail's outgoing edges for a `wasBornIn` relation, and the Head's entity name.

**Accept if:** The Tail has an edge `(Tail, wasBornIn, Location)` and the name of `Location` is a substring of the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Aleksandar Prijović`): The dictionary entry for `Aleksandar Prijović` shows `- wasBornIn -> \`\_\_St. Gallen\``. The Head entity is `FC St. Gallen`. — Hard Negative contrast: The hard negative `Muhamed Demiri` for the same query has `- wasBornIn -> \`\_\_Skopje\``, and "Skopje" is not related to "FC St. Gallen".

**Rationale:** The connection between a player's birthplace and a local club is a common pattern in the sports world (e.g., youth academies, first professional club). When this specific geographical link exists, it provides strong evidence for a potential affiliation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain Consistency

**Signal:** [Positive] — This is a positive signal as it enforces a fundamental logical constraint: a person's affiliation is relevant to their professional domain.

**Confidence:** [High] — It is exceptionally rare for a person to be affiliated with a professional sports team in a capacity completely unrelated to that sport. This pattern reliably filters out irrelevant candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a professional in the same sport that the Head entity (a sports team) participates in?

**Where to Apply:** The names and descriptions of the Head and Tail entities to determine their respective domains (e.g., football, basketball).

**Accept if:** The Head is a team in Sport X (e.g., "football club") and the Tail is a person described as a professional in Sport X (e.g., "footballer").

**Concrete Example:**
- For `[Positive]`: Principle: "People are affiliated with organizations relevant to their profession." — Correct answer type: For a Head like `FC St. Gallen` (a football club), a correct Tail like `Fabián Estay` is a professional footballer. — Hard Negative contrast: A hard negative like `Massimilian Porcello` is a chef, a profession unrelated to football, making an affiliation in this context highly unlikely.

**Rationale:** This pattern captures the basic ontological principle that affiliations are domain-specific. It serves as a crucial sanity check, especially when direct structural or textual signals are ambiguous. It generalizes Pattern 2.1 by reasoning about the domains themselves rather than just keywords.

### Pattern 4.2: Geographic and League Proximity

**Signal:** [Positive] — This is a positive signal that captures common career paths where players or managers stay within a specific national league or represent their home country.

**Confidence:** [Low] — This is a weak heuristic. Many professionals have international careers, so the absence of this signal is not meaningful. However, its presence can serve as a useful tie-breaker when other evidence is sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity share a nationality or a history of playing in the same national league as the Head entity?

**Where to Apply:** The Tail's description, `wasBornIn` edges, and other `isAffiliatedTo` edges to infer nationality and career history. Compare this with the Head's implicit location/league based on its name and context.

**Accept if:** The Head is a team from Country X, and the Tail is either a national of Country X or has a documented history of being affiliated with other teams in Country X.

**Concrete Example:**
- For `[Positive]`: Principle: "Professionals in sports often have careers concentrated within a single country's league or national team system." — Correct answer type: `Marcel Koller`, a Swiss manager who coached the Swiss national team, is a plausible affiliate for `FC St. Gallen`, a Swiss club. — Hard Negative contrast: A player whose entire career history is in South American leagues would be a less likely candidate for affiliation with a Swiss club than a player with European experience, all else being equal.

**Rationale:** This pattern provides a "soft" signal based on typical career trajectories that may not be captured by direct, single-hop graph connections. It is useful for ranking plausible candidates when stronger signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first; this is the most precise indicator of affiliation.     |
| 2    | 3.2        | Positive | Medium     | Semantic          | Apply when a player's birth city is known; highly precise when it matches. |
| 3    | 2.1        | Positive | High       | Semantic          | Apply as a primary filter based on the candidate's profession.             |
| 4    | 4.1        | Positive | High       | Semantic          | Apply to ensure the candidate's sport matches the team's sport.            |
| 5    | 4.2        | Positive | Low        | Semantic          | Use as a tie-breaker when stronger signals are absent or non-discriminating. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because the `playsFor` relation is a direct, structural, and highly precise subset of the `isAffiliatedTo` relation. Its presence is the strongest possible evidence.
- **Pattern 3.2 is ranked second** as it's another highly precise structural signal, though with much lower coverage. A birth-location match is very strong evidence when available.
- **Pattern 2.1 is ranked third** because it's a high-coverage textual filter that is essential for ensuring the candidate is in the correct professional domain (sports). It's less precise than the structural patterns because many hard negatives are also sports professionals.
- **Pattern 4.1 is ranked fourth** as it is the semantic generalization of 2.1. It ensures the specific *type* of sport matches, which is a crucial logical constraint but relies on more interpretation than direct keyword matching.
- **Pattern 4.2 is ranked last** because it is a weak heuristic based on typical career paths. It has the lowest precision and should only be used for ranking candidates when more definitive evidence is unavailable.