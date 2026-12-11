# Relation Analysis: `playsFor_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a sports team/club, and the Tail is a person (player) who plays for or has played for that team.

---

## 2. Textual Patterns

### Pattern 2.1: Player Disambiguator in Name

**Signal:** [Positive] — This pattern confirms the candidate entity is of the correct type (a player), which is a fundamental prerequisite for this relation.

**Confidence:** [High] — The presence of a disambiguation tag like "(footballer)" is an explicit, intentional marker of the entity's primary role.

**Verification Type:** [Deterministic] — This is a simple, literal substring check on the entity's name.

**Verification Query:** Does the Tail's name contain a disambiguation tag like "(footballer)" or "(Australian rules footballer)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains the substring "(footballer)".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Michael Howard (footballer)`): "Michael Howard (footballer)" — Hard Negative contrast: The name of hard negative `Ram Manohar Lohia` does not contain a profession tag, making its entity type less certain from the name alone.

**Rationale:** In knowledge graphs with many entities sharing the same name, a disambiguation tag is a highly reliable, human-curated signal that specifies the entity's context. This pattern leverages that explicit information to confirm the candidate is a person known for being a footballer.

---

## 3. Structural Patterns

### Pattern 3.1: `isAffiliatedTo_inv` Co-occurrence

**Signal:** [Positive] — The `isAffiliatedTo` relation is a semantic superset of `playsFor`, so its presence is a very strong indicator that the more specific `playsFor` relation might also exist.

**Confidence:** [High] — Across all sample cases, nearly every correct answer has a corresponding `isAffiliatedTo_inv` edge with the Head. It appears to be a nearly necessary condition.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, isAffiliatedTo_inv, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `isAffiliatedTo_inv` edge pointing to the Tail.

**Accept if:** The Tail candidate appears in the Head's neighbor list with the relation `isAffiliatedTo_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Carl Harris`): In the entry for `Afan Lido F.C.`, the neighbors include `- isAffiliatedTo_inv -> \`Carl Harris\``. — Hard Negative contrast: The hard negative `Ram Manohar Lohia` does not appear in `Afan Lido F.C.`'s neighbor list with an `isAffiliatedTo_inv` edge.

**Rationale:** A player who plays for a team is, by definition, affiliated with it. While affiliation can include non-playing roles (e.g., coaching, youth academy), the presence of this edge is the single strongest prerequisite for a `playsFor` relationship.

### Pattern 3.2: Lack of Affiliation

**Signal:** [Negative] — If a player is not even generally affiliated with a club, it is extremely unlikely they played for it. This pattern identifies candidates that fail this basic prerequisite.

**Confidence:** [High] — Since `playsFor` is a specific type of affiliation, the absence of any affiliation is a very strong disqualifying signal.

**Verification Type:** [Deterministic] — This pattern checks for the absence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, isAffiliatedTo_inv, Tail)` NOT exist in the graph?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Tail candidate does NOT appear in the Head's neighbor list with the relation `isAffiliatedTo_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ram Manohar Lohia`): The neighbor list for `Afan Lido F.C.` does not contain the edge `- isAffiliatedTo_inv -> \`Ram Manohar Lohia\``. — Correct answer contrast: All correct answers for this query, such as `Carl Harris`, have the `isAffiliatedTo_inv` edge, so this negative pattern does not fire on them.

**Rationale:** This pattern is the contrapositive of 3.1 and serves as a high-precision filter. It formalizes the rule that if the broader "affiliation" relationship is missing, the more specific "playsFor" relationship cannot hold.

### Pattern 3.3: Shared Geographic or League Context

**Signal:** [Positive] — A player's career often has geographic or league-based cohesion. Playing for other teams in the same region or league as the Head makes a candidate more plausible.

**Confidence:** [Medium] — This is a strong heuristic for filtering out clearly irrelevant candidates (e.g., a player who has only played in South America for a European team query), but it is less effective at distinguishing between candidates who all play in the same league.

**Verification Type:** [Semantic] — This requires identifying and comparing the locations or leagues of multiple different teams, which is a semantic task.

**Verification Query:** Does the Tail have `playsFor` edges to other teams that are known to be in the same country, state, or competitive league as the Head team?

**Where to Check:** The Tail's `playsFor` neighbors.

**Accept if:** The Tail has played for at least one other team that is geographically or organizationally close to the Head team.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mario Arnaldo Gómez`): For the query head `New Jersey City University`, the candidate's neighbors include `- playsFor -> \`New Jersey Stallions\``. This shows a career history in the same geographic area (New Jersey). — Hard Negative contrast: The hard negative `Juan Raudales` has neighbors like `- playsFor -> \`Atlético Choloma\`` and `- playsFor -> \`C.D. Motagua\``, which are teams in Honduras, making him a geographically implausible candidate for a New Jersey-based entity.

**Rationale:** This pattern leverages the domain reality that player transfers are not random; they are constrained by geography, league structures, and scouting networks. This makes career co-occurrence a useful, if imperfect, proxy for plausibility.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Player Caliber Inferred from Career History

**Signal:** [Positive] — A player's history of playing for other high-level teams (e.g., other top-division clubs, national teams) suggests they are of the caliber to play for the Head team, especially if it is also a high-level club.

**Confidence:** [Medium] — This is a powerful heuristic for distinguishing between otherwise similar candidates, but it requires external domain knowledge about football club and league hierarchies, which can be nuanced.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's career history (list of `playsFor` neighbors) include other teams that are generally known to be of a similar or higher competitive level than the Head team?

**Where to Apply:** The Tail's list of `playsFor` neighbors, interpreted with general knowledge of sports league tiers.

**Accept if:** The Tail has played for other teams known to be in the same or a higher competitive tier as the Head team, or has played for a national team.

**Concrete Example:**
- For `[Positive]`: Principle: "Players tend to play for clubs of a similar competitive caliber." — Correct answer type: For the head `FC Karpaty Lviv` (a top-tier Ukrainian club), a correct answer like `Serhiy Kuznetsov (footballer born 1982)` has played for `FC Sheriff Tiraspol` and `FC Vorskla Poltava`, clubs of a similar high level. — Hard Negative contrast: A hard negative like `Ihor Tistyk` has a career history that includes `FC Karpaty-2 Lviv` (a reserve team) and other clubs in lower divisions. This suggests a lower caliber, making him a less likely candidate to have played for the main `FC Karpaty Lviv` team.

**Rationale:** This pattern provides a way to rank candidates when simple structural signals (like affiliation) are present for multiple options. It uses domain knowledge about sports hierarchies as a proxy for player quality, which is often the deciding factor in whether a player makes it to a first team.

### Pattern 4.2: Sport Type Mismatch

**Signal:** [Negative] — This pattern enforces a fundamental logical constraint: a player can only play for a team of the same sport.

**Confidence:** [High] — A mismatch in the type of sport (e.g., soccer vs. cricket vs. Australian rules football) is a definitive disqualifier.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head team's name/type and the Tail's career history, is there a mismatch in the type of sport played?

**Where to Apply:** The Head entity name/type and the Tail's `playsFor` neighbors, interpreted with domain knowledge of different sports.

**Accept if:** The sport associated with the Head team is different from the sport associated with the teams the Tail has played for.

**Concrete Example:**
- For `[Negative]`: Principle: "An entity can only have a `playsFor` relationship with a team of the same sport." — Hard Negative type: For a query with head `St Kilda Football Club` (an Australian rules football club), a candidate like `William Barsby` (a professional cricketer who plays for `Leicestershire County Cricket Club`) would be invalid due to the sport mismatch. — Correct answer contrast: A correct answer like `Gilbert McAdam` is an Australian rules footballer, matching the sport of the Head team.

**Rationale:** This pattern uses domain knowledge to enforce a strict type constraint that might not be explicit in the graph schema. It is a crucial sanity check to filter out a wide range of nonsensical candidates that might be proposed by an embedding model based on superficial name similarity.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.2        | [Negative] | [High]     | [Semantic]        | Always apply first; a sport mismatch is a definitive disqualification.     |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply as a primary filter; lack of affiliation is a strong negative signal. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to all remaining candidates; this is the strongest positive prerequisite. |
| 4    | 2.1        | [Positive] | [High]     | [Deterministic]   | Use to confirm entity type and add confidence for affiliated candidates.   |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to rank candidates when multiple are affiliated (i.e., pass Pattern 3.1). |
| 6    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Use as a general heuristic to filter or boost candidates based on context. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (4.2 Sport Mismatch):** Highest precision. This is a fundamental, logical exclusion rule. If it fires, the candidate is invalid, regardless of any other signal.
- **Rank 2 (3.2 Lack of Affiliation):** Second highest precision. This is also a strong exclusion rule based on the principle that `playsFor` is a subset of `isAffiliatedTo`.
- **Rank 3 (3.1 `isAffiliatedTo_inv` Co-occurrence):** This is the most important positive signal and a prerequisite for most valid answers. It is ranked after the negative filters to narrow the search space first.
- **Rank 4 (2.1 Player Disambiguator):** A high-confidence but lower-coverage signal that confirms the entity type. It's less powerful than the direct affiliation link but very reliable when present.
- **Rank 5 (4.1 Player Caliber):** This pattern is specifically for resolving ambiguity when multiple candidates pass the affiliation check (Pattern 3.1). It has lower rank because it's a semantic judgment call, but it's crucial for discriminating between the hard negatives seen in the samples.
- **Rank 6 (3.3 Shared Context):** This is a useful, broad heuristic but less precise than player caliber. A player can have an international career, which would cause this pattern to fail, whereas the caliber pattern might still hold. It's best used as a lower-confidence signal.