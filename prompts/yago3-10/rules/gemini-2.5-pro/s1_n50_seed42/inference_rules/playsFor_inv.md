# Relation Analysis: `playsFor_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) plays for, or has played for, the Head entity (a sports team or club).

---

## 2. Textual Patterns

### Pattern 2.1: Historical Figure Exclusion

**Signal:** [Negative] — A historical figure from a pre-modern era cannot play for a modern sports club.

**Confidence:** [High] — This is a logical impossibility, making it a very reliable disqualifying signal.

**Verification Type:** [Semantic] — It requires interpreting the description to identify historical context, not just keyword matching.

**Verification Query:** Does the Tail's definition describe them as a historical figure (e.g., nobleman, ruler) active in an era before the existence of modern professional sports (e.g., before the 20th century)?

**Where to Look:** The Tail's entity description.

**Accept if:** The definition contains titles and date ranges indicating a pre-modern historical context.

**Concrete Example:**
- Hard Negative (`Henry I, Landgrave of Hesse`): "German nobleman who ruled as Landgrave of Hesse from 1293 until his death in 1308." — Correct answer contrast: All correct answers are contemporary individuals, and their descriptions, even when not about sports, do not place them in a distant historical period.

**Rationale:** This pattern identifies candidates that are ontologically and temporally incompatible with the relation. The existence of modern sports teams is a prerequisite for the `playsFor` relation, and historical figures from centuries ago are definitively excluded.

---

## 3. Structural Patterns

### Pattern 3.1: `isAffiliatedTo` Relation Co-occurrence

**Signal:** [Positive] — A player being formally affiliated with a club is very strong evidence they also play for that club.

**Confidence:** [High] — In the provided samples, this pattern holds for all correct answers and no hard negatives, suggesting a near-deterministic relationship between `isAffiliatedTo` and `playsFor` in this context.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge in the graph.

**Verification Query:** Does the Tail have an outgoing `isAffiliatedTo` edge that points to the Head entity?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** An edge of the form `isAffiliatedTo -> Head_Entity_Name` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dejan Vukićević`): `- isAffiliatedTo -> \`Pezoporikos Larnaca\`` — Hard Negative contrast: The hard negative `Željko Mrvaljević` has no `isAffiliatedTo` edges in its neighbor list.

**Rationale:** The `isAffiliatedTo` relation often co-occurs with `playsFor` for sports entities, representing a strong, explicit link between a player and a team. Its presence is a powerful positive signal.

### Pattern 3.2: Candidate Is a Player

**Signal:** [Positive] — The `playsFor_inv` relation requires the tail entity to be a player, which can be evidenced by them playing for other teams.

**Confidence:** [Medium] — This pattern correctly identifies the entity's type (a player) which is a necessary condition. However, it is not sufficient for confirmation, as many players will not have played for the specific Head team.

**Verification Type:** [Deterministic] — It checks for the existence of any `playsFor` edge, regardless of its target.

**Verification Query:** Does the Tail have at least one outgoing `playsFor` edge to any other entity?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** The Tail's neighbor list contains at least one `playsFor -> ...` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Marios Constantinou`): `- playsFor -> \`AEK Larnaca F.C.\`` — Hard Negative contrast: A hypothetical hard negative, such as an entity for a city or a book, would not have any outgoing `playsFor` edges. While all provided hard negatives are players, this pattern serves as a fundamental type filter against other entity types.

**Rationale:** This pattern establishes that the candidate is of the correct ontological type (a player) to be in a `playsFor` relationship. It's a crucial filter to exclude entities that are not athletes.

### Pattern 3.3: Shared Geographical Context

**Signal:** [Positive] — Players often play for multiple clubs within the same country or league, so having played for a team in the same geographical region as the Head is a positive signal.

**Confidence:** [Low] — This is a weak heuristic. While it can surface plausible candidates, many players from the same country will not have played for this specific team, as shown by the hard negative `Petros Filaniotis` who played for other Cypriot teams.

**Verification Type:** [Semantic] — It requires interpreting entity names to infer geographical proximity (e.g., "Cyprus", "Larnaca").

**Verification Query:** Does the Tail have a `playsFor` or `isAffiliatedTo` edge to a team that is geographically associated with the Head team (e.g., is the national team, or is based in the same country/city)?

**Where to Check:** The Tail's outgoing neighbors, looking for entity names that suggest a shared location.

**Accept if:** The Tail has a `playsFor` or `isAffiliatedTo` edge to an entity like `Cyprus national football team` or another team with a Cypriot city in its name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Savvas Constantinou`): `- playsFor -> \`Cyprus national football team\`` — Hard Negative contrast: The hard negative `Will Puddy` plays for English clubs (e.g., `Bath City F.C.`, `Cheltenham Town F.C.`), which have no clear geographical link to the Cypriot Head team.

**Rationale:** This pattern leverages the common real-world tendency for players' careers to have geographical clustering. It's useful for finding plausible candidates when stronger signals are absent but lacks precision for final confirmation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Consistency

**Signal:** [Positive] — The relation `playsFor_inv` connects a team to a person (an athlete), and this pattern uses common sense to verify this fundamental type constraint.

**Confidence:** [Medium] — This is a robust sanity check that can filter out nonsensical candidates. Its confidence is medium because entity descriptions can sometimes be misleading or incomplete, as seen in the sample data.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity names/descriptions, is the Head a sports organization and is the Tail a person who could plausibly be an athlete?

**Where to Apply:** Entity names and descriptions for both the Head and Tail.

**Accept if:** The Head's name or description indicates it is a sports club (e.g., contains "F.C.", "Club"), and the Tail is clearly a person from the modern era.

**Concrete Example:**
- For `[Positive]`: Principle: "The `playsFor` relation connects modern athletes to sports teams." — Correct answer type: Entities like `Dejan Vukićević` are described as a "football manager and former professional player," fitting the athlete type. — Hard Negative contrast: Entities like `Henry I, Landgrave of Hesse` are historical rulers from an era long before modern football, making them an impossible match based on general world knowledge.

**Rationale:** This pattern acts as a high-level semantic filter. It complements structural and textual patterns by catching mismatches that are obvious from a world-knowledge perspective but might not be explicitly encoded in the graph structure or text (e.g., temporal impossibility). It is particularly useful when descriptions are noisy but still provide enough context to rule out a candidate.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a positive hit is a very strong indicator.             |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-priority filter to disqualify historically impossible candidates. |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply as a fundamental type check to ensure the candidate is a player.     |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback type check when structural signals are sparse or noisy.  |
| 5    | 3.3        | [Positive] | [Low]      | [Semantic]        | Use as a low-confidence heuristic for candidate generation or weak evidence. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it checks for a direct, highly correlated structural link (`isAffiliatedTo`). Its deterministic nature and high accuracy in the samples make it the most precise signal.
- **Pattern 2.1** is ranked second. As a high-confidence negative filter, it can efficiently prune a class of impossible candidates with great reliability, making it more valuable than lower-confidence positive signals.
- **Pattern 3.2** is ranked third as it performs a fundamental, structural check on the candidate's type. It is a necessary but not sufficient condition, making it less precise than the top two patterns.
- **Pattern 4.1** is ranked fourth. It is the semantic counterpart to 3.2, providing a similar type-checking function but relying on interpretation rather than explicit graph structure, making it a good fallback.
- **Pattern 3.3** is ranked last because it is a low-precision heuristic. While it can identify plausible candidates based on geography, it is not a reliable confirmation signal and is easily overruled by other patterns.