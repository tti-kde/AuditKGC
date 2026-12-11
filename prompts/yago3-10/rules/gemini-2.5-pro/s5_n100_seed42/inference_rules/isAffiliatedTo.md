# Relation Analysis: `isAffiliatedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity, a person involved in football (e.g., player, coach, manager), has or had a professional association with the Tail entity, a football organization (e.g., club or national team).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name in Head's Description

**Signal:** [Positive] — A person's biographical summary often explicitly lists their most significant professional affiliations.

**Confidence:** [High] — This is direct textual evidence of the relationship, making it highly reliable when present.

**Verification Type:** [Deterministic] — This pattern involves a direct substring match, which has a binary outcome.

**Verification Query:** Does the Head's description text contain the exact name of the Tail entity?

**Where to Look:** The Head entity's description field.

**Accept if:** The Tail's name is found as a substring within the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eintracht Frankfurt`): The description for Head `Jürgen Grabowski` is "Jürgen Grabowski is a former professional footballer who played as a midfielder for **Eintracht Frankfurt** and the German national team, known for his skillful playmaking and contributions to the sport..." — Hard Negative contrast: The name of the hard negative `Kickers Offenbach` does not appear in Jürgen Grabowski's description.

**Rationale:** The descriptions of professional athletes frequently summarize their careers by naming the key teams they were associated with. The presence of the Tail's name in the Head's description is a very strong indicator of a past or present affiliation.

### Pattern 2.2: Tail is Not a Sports Organization

**Signal:** [Negative] — This pattern disqualifies candidates that are of an incorrect semantic type for this relation.

**Confidence:** [High] — The `isAffiliatedTo` relation in this context is strictly between a person and a sports organization. An entity of another type, such as a city, is invalid.

**Verification Type:** [Semantic] — It requires interpreting the Tail's description to understand its entity type (e.g., city vs. club).

**Verification Query:** Does the Tail's description identify it as a geographical location (like a city) and lack any mention of it being a sports club or team?

**Where to Look:** The Tail entity's description field.

**Accept if:** The description contains phrases like "is the capital city of" or "is a city in" and does not contain phrases like "football club," "soccer club," or "national team."

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Adelaide City`): The description is "Adelaide City is the capital city of South Australia, known for its vibrant arts and culture scene, beautiful parklands, and historic architecture." — Correct answer contrast: The correct answer `Adelaide United FC` is described as a "professional soccer club based in Adelaide, South Australia," which is the correct entity type.

**Rationale:** This pattern enforces a strong type constraint. A person in football cannot be "affiliated to" a city in the same way they are to a club. This helps resolve ambiguity when entity names are similar (e.g., `Adelaide City` the place vs. `Adelaide City FC` the club).

---

## 3. Structural Patterns

### Pattern 3.1: Head `playsFor` Tail

**Signal:** [Positive] — The `playsFor` relation is a specific and very common type of affiliation.

**Confidence:** [High] — Across the samples, if a `(Head, playsFor, Tail)` edge exists, the `isAffiliatedTo` relation is almost always correct. It is the most reliable structural signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type between two nodes.

**Verification Query:** Does a `playsFor` edge exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head's neighbors include an edge `playsFor -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Sport Club Internacional`): The entity dictionary for Head `Elzo Coelho` shows the edge: `- playsFor -> \`Sport Club Internacional\`` — Hard Negative contrast: For the same query, the hard negative `Brazil national football team` does not have a `playsFor` edge from `Elzo Coelho` in the provided data.

**Rationale:** For a footballer, "playing for" a team is a primary form of affiliation. The `isAffiliatedTo` relation appears to be a super-relation of `playsFor`, making the existence of a `playsFor` edge a very strong positive signal.

### Pattern 3.2: Affiliation with Club in Same City

**Signal:** [Positive] — Players and coaches often move between different clubs within the same city during their careers.

**Confidence:** [Low] — This is a useful heuristic for generating plausible candidates, but it is not precise. A player can be based in a city with multiple clubs but only be affiliated with one, making other local clubs common hard negatives.

**Verification Type:** [Semantic] — This pattern requires finding a shared location, which may involve traversing `isLocatedIn` edges or matching city names in descriptions.

**Verification Query:** Does the Head have a known affiliation with another club that shares a `isLocatedIn` neighbor with the Tail?

**Where to Check:** Check the `isLocatedIn` neighbors of the Tail and of any other clubs the Head is known to be affiliated with.

**Accept if:** There exists a club `C1` and a location `L` such that `(Head, isAffiliatedTo, C1)`, `(C1, isLocatedIn, L)`, and `(Tail, isLocatedIn, L)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Karşıyaka S.K.`): For query `(Ramazan Kurşunlu, isAffiliatedTo, ?)`, the Head has an edge `playsFor -> \`Altay S.K.\``. `Altay S.K.` is based in Izmir, and `Karşıyaka S.K.` is also a prominent club in Izmir. — Hard Negative contrast: The hard negative `Denizlispor` is located in Denizli, a different city where Ramazan Kurşunlu has no other known affiliations.

**Rationale:** This pattern captures the real-world tendency for football professionals to have careers involving multiple clubs in the same metropolitan area. While not a definitive signal, it increases the likelihood of a candidate being correct, especially when more direct evidence is missing.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Non-Player Professional Roles

**Signal:** [Positive] — The term "affiliated" is broad and includes non-playing roles like coach, manager, or technical director.

**Confidence:** [Medium] — This correctly expands the definition of affiliation beyond just playing, but it can be difficult to verify from within the KG if descriptions are sparse, often requiring external knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of football careers, is the Head known to have served in a professional non-player capacity (e.g., manager, coach) for the Tail organization?

**Where to Apply:** This pattern is a fallback when a `playsFor` edge is absent but there is reason to suspect an affiliation, such as a shared location or a known career transition for the Head.

**Accept if:** There is credible external evidence or a strong inference from the Head's career trajectory (e.g., an older player) that they held a staff position at the Tail organization.

**Concrete Example:**
- For `[Positive]`: Principle: "Professional affiliation in football extends beyond playing to include coaching, managing, and other staff roles." — Correct answer type: A person like `Ramazan Kurşunlu` (a former player) can be affiliated with a club like `MKE Ankaragücü` in a coaching capacity, even if he never played for them. — Hard Negative contrast: A typical hard negative would be a club like `Fenerbahçe S.K. (football)`, with which Ramazan Kurşunlu has no known professional connection in any capacity.

**Rationale:** The `isAffiliatedTo` relation is more general than `playsFor`. This pattern is crucial for correctly identifying affiliations that arise from coaching, management, or other technical roles, which are common career paths for former players.

### Pattern 4.2: Nationality Match for National Teams

**Signal:** [Positive] — A player's nationality is a primary determinant for their eligibility and likely affiliation with a national team.

**Confidence:** [Medium] — This is a strong real-world rule, but its application can be complicated by dual citizenships, naturalized players, and incomplete nationality data in the KG.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Tail is a national football team, does the Head's nationality correspond to the country represented by the Tail?

**Where to Apply:** When the Tail entity is a national team, check the Head's nationality (from description, `wasBornIn` edge, or general knowledge) against the country of the team.

**Accept if:** The Tail's name is of the form "[Country] national football team" and the Head is known to be a citizen of that country.

**Concrete Example:**
- For `[Positive]`: Principle: "Football players are typically affiliated with the national team of their country of citizenship." — Correct answer type: `Gustavo Adolfo Cabrera`, a Guatemalan footballer, is a highly plausible candidate for affiliation with the `Guatemala national football team`. — Hard Negative contrast: The `Costa Rica national football team` is an unlikely affiliation for Cabrera, as he is not Costa Rican.

**Rationale:** This pattern leverages a fundamental rule of international sports. It is a powerful heuristic for identifying or validating affiliations with national teams, which may not always be captured by `playsFor` edges for every single player who was ever called up.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is the strongest positive signal.                 |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply if 3.1 fails; strong textual evidence.                               |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to prune candidates of the wrong semantic type (e.g., cities). |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Apply specifically when the candidate is a national team.                  |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback to find non-player affiliations (e.g., coaching).      |
| 6    | 3.2        | [Positive] | [Low]      | [Semantic]        | Use as a low-confidence heuristic when other signals are absent.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the `playsFor` relation is a direct, structural, and highly precise indicator of affiliation in this domain.
- **Pattern 2.1** is ranked second as it provides direct, deterministic textual evidence from the Head's own description, which is nearly as reliable as the structural link.
- **Pattern 2.2** is ranked third because it is a high-confidence negative filter that can efficiently prune entire classes of incorrect candidates (e.g., geographical locations), resolving common ambiguities.
- **Pattern 4.2** is ranked fourth. It is a domain-specific rule that is more precise than general heuristics, making it a strong choice for the specific case of national teams.
- **Pattern 4.1** is ranked fifth as it correctly broadens the scope of "affiliation" to include non-player roles. It is essential for coverage but ranked lower because it often requires external knowledge.
- **Pattern 3.2** is ranked last because it is the most heuristic and least precise pattern. While it can surface plausible candidates, it also has a higher risk of generating false positives (e.g., rival clubs in the same city) and should be used as a final, low-weight signal.