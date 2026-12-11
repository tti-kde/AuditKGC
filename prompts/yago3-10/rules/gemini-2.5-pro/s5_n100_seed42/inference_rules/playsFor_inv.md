# Relation Analysis: `playsFor_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a sports team) has had the Tail (a person) as a player on its roster.

---

## 2. Textual Patterns

### Pattern 2.1: Player Name Disambiguation

**Signal:** [Positive] — The entity name itself explicitly identifies the person's profession as a footballer, which is the expected type for this relation.

**Confidence:** [Medium] — This is a strong signal, but not infallible, as a player might be correctly identified as a footballer but still not have played for the specific Head team.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of a specific substring in the entity's name.

**Verification Query:** Does the Tail's name contain the substring "(footballer)"?

**Where to Look:** The full name of the Tail entity.

**Accept if:** The Tail's name includes a disambiguation tag like `(footballer)` or `(Australian rules footballer)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Michael Howard (footballer)`): "Michael Howard (footballer)" — Hard Negative contrast: The name `Ram Manohar Lohia` does not contain this disambiguating tag.

**Rationale:** In knowledge graphs, parentheses in entity names are often used to disambiguate entities with the same name but different professions or contexts. The presence of `(footballer)` is a deliberate annotation indicating the entity is a person known for being a footballer, which is a strong prerequisite for the `playsFor_inv` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Affiliation

**Signal:** [Positive] — The existence of an affiliation link between the team and the player is a very strong indicator of a professional relationship, which often includes playing for the team.

**Confidence:** [High] — In the sample data, this pattern holds for the vast majority of correct answers and is a key differentiator from hard negatives that are merely plausible players from the same league.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, isAffiliatedTo_inv, Tail)` exist in the graph?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head entity has an outgoing `isAffiliatedTo_inv` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mario Arnaldo Gómez`): For the Head `New Jersey City University`, its dictionary entry contains the edge `- isAffiliatedTo_inv -> \`Mario Arnaldo Gómez\``. — Hard Negative contrast: For the same Head, the hard negative `Juan Raudales` does not have a corresponding `isAffiliatedTo_inv` edge in the Head's neighbor list.

**Rationale:** The `isAffiliatedTo` relation is a broader semantic link than `playsFor`. It often acts as a superset, indicating any formal connection (player, coach, former player, etc.). If a player is affiliated with a club, it's highly probable they have played for them at some point, making this a very reliable positive signal.

### Pattern 3.2: Candidate has Non-Player Relations

**Signal:** [Negative] — The presence of outgoing edges related to academic, business, or political careers suggests the entity is not primarily a professional athlete, or is the result of an incorrect entity linking where a player was merged with a non-player of the same name.

**Confidence:** [High] — This pattern effectively identifies entities suffering from data quality issues (erroneous merges). Such entities are almost never correct answers.

**Verification Type:** [Deterministic] — This pattern checks for the presence of edges from a specific list of non-sporting relation types.

**Verification Query:** Does the Tail have any outgoing edges with relations like `graduatedFrom`, `influences`, `livesIn`, or `worksAt`?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The Tail has at least one outgoing edge with a relation from the set {`graduatedFrom`, `influences`, `livesIn`, `worksAt`}.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`T. Boone Pickens`): `- graduatedFrom -> \`Oklahoma State University–Stillwater\`` — Correct answer contrast: The entity `Yury Sevidov` has only `playsFor` and `isAffiliatedTo` edges, which are consistent with a football player's career.

**Rationale:** A professional athlete's graph representation should primarily consist of sports-related relations (`playsFor`, `isAffiliatedTo`, `hasWonPrize`). The presence of relations from completely different domains (academia, business, politics) is a strong indicator of an entity linking error and makes the candidate highly suspect.

### Pattern 3.3: Plays for a Reserve/Youth Team

**Signal:** [Positive] — Playing for a club's official reserve, B-team, or youth team is a direct and powerful indicator of a relationship with the main club.

**Confidence:** [High] — This is one of the strongest possible signals, as players from reserve squads are formally part of the club's structure and often move up to the first team.

**Verification Type:** [Semantic] — It requires recognizing naming conventions for reserve/youth teams (e.g., `-2`, `-3`, `II`, `B`, `U-21`), which is a semantic interpretation of entity names.

**Verification Query:** Does the Tail have a `playsFor` edge to an entity whose name indicates it is a reserve or youth team of the Head entity?

**Where to Check:** The outgoing `playsFor` edges of the Tail candidate.

**Accept if:** The Tail has a `playsFor` edge to a team `T`, and the name of `T` is a variation of the Head's name (e.g., `[Head Name] + '-2'`, `[Head Name] + ' U-19'`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Andriy Sahaydak`): `- playsFor -> \`FC Karpaty-2 Lviv\`` — The Head is `FC Karpaty Lviv`. The team name `FC Karpaty-2 Lviv` clearly indicates a reserve team. — Hard Negative contrast: The hard negative `Oleksiy Ivanov` plays for teams like `FC Arsenal Kyiv` and `FC Kharkiv`, none of which are reserve teams of `FC Karpaty Lviv`.

**Rationale:** Football clubs often have multiple teams at different levels (e.g., senior, reserve, under-21). A player's record with any of these teams constitutes a valid relationship with the parent club. This pattern captures this hierarchical club structure.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic / League Consistency

**Signal:** [Positive] — A player's career often follows a path within a specific country's league system. A candidate is more plausible if their career history aligns geographically with the head entity.

**Confidence:** [Medium] — This is a strong heuristic, especially for players early in their careers, but it is not absolute, as international transfers are common. It serves as a good fallback when more direct structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head team's identity (e.g., a Welsh club), does the Tail's career history (seen in its `playsFor` neighbors) show a pattern of playing for other clubs in the same national league system?

**Where to Apply:** Examine the Head entity's name/location to infer its country. Then, examine the Tail's `playsFor` neighbors and use general knowledge to see if they belong to the same footballing nation.

**Accept if:** The Head is a team from country X, and the Tail has multiple `playsFor` edges to other teams known to be from country X.

**Concrete Example:**
- For `[Positive]`: Principle: "Players often build their careers within a single national football system." — Correct answer type: For Head `Afan Lido F.C.` (a Welsh club), candidate `Mika Chunuonsee` is a plausible answer (in the absence of other signals) because he has played for other Welsh clubs like `Neath F.C.` and `Cardiff City F.C.`. — Hard Negative contrast: For the US-based Head `New Jersey City University`, candidate `Juan Raudales` is a poor fit because his career history is entirely within the Honduran football system.

**Rationale:** This pattern captures the common-sense notion of a "career trajectory." While not a deterministic rule, it provides a powerful semantic filter to distinguish between plausible candidates (those in the right "world") and implausible ones, especially when direct structural links are missing.

### Pattern 4.2: Sport Type Consistency

**Signal:** [Positive] — A player can only play for a team that participates in the same sport. This is a fundamental domain constraint.

**Confidence:** [High] — This is a binary, high-precision filter. A soccer player will not play for an Australian rules football team. Its main limitation is that it may not be very discriminative if all candidates are from the correct sport.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, do the Head (team) and Tail (player) participate in the same sport (e.g., association football vs. Australian rules football)?

**Where to Apply:** Use general knowledge and clues from entity names (e.g., "F.C." for association football, club location for Australian rules) and the player's career history to infer the sport for both Head and Tail.

**Accept if:** The inferred sport of the Head team matches the inferred sport of the Tail player.

**Concrete Example:**
- For `[Positive]`: Principle: "An athlete's sport must match the team's sport." — Correct answer type: For Head `St Kilda Football Club` (an Australian rules football team), a candidate like `Gilbert McAdam` is valid because his career history (`Brisbane Bears`) is in Australian rules football. — Hard Negative contrast: A candidate like `Andriy Sahaydak`, whose career is in association football (`FC Karpaty-2 Lviv`), would be an invalid choice for an Australian rules team.

**Rationale:** The term "football" is ambiguous globally. This pattern uses domain knowledge to enforce type consistency between the team and the player, preventing nonsensical inferences across different sports that happen to share a common name. It acts as a crucial high-level sanity check.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | Negative | High       | Deterministic     | Always apply first to reject candidates with clear data quality issues.    |
| 2    | 3.3        | Positive | High       | Semantic          | Apply to find high-precision candidates via reserve/youth team links.      |
| 3    | 3.1        | Positive | High       | Deterministic     | The most reliable and common positive signal; check for direct affiliation. |
| 4    | 4.2        | Positive | High       | Semantic          | Apply as a fundamental domain constraint to ensure sport types match.      |
| 5    | 2.1        | Positive | Medium     | Deterministic     | Use as a textual confirmation when stronger structural signals are ambiguous. |
| 6    | 4.1        | Positive | Medium     | Semantic          | Use as a fallback heuristic when direct structural links are absent.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-confidence rejection rule. Identifying and discarding candidates with clear data errors is the most precise action possible.
- **Pattern 3.3** is ranked second because playing for a reserve team is an almost definitive, direct piece of evidence for a relationship with the main club. Its precision is extremely high.
- **Pattern 3.1** is ranked third. The `isAffiliatedTo_inv` link is a very strong and common signal, slightly less direct than playing for a reserve team but with much broader coverage.
- **Pattern 4.2** is ranked fourth as a crucial, high-precision sanity check. A mismatch in sport type is a definitive "no," making it a fundamental filter.
- **Pattern 2.1** is ranked fifth. It's a useful, deterministic textual clue but is less reliable than the primary structural and domain-knowledge patterns.
- **Pattern 4.1** is ranked last because it is the most heuristic pattern. While useful for providing signal when other evidence is sparse, its reliance on broader career patterns makes it less precise than direct structural links.