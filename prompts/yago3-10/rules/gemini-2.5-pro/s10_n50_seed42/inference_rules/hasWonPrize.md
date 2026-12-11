# Relation Analysis: `hasWonPrize`

## 1. Basic Properties

**Core Meaning:** The Head entity (typically a person or group) has been given the Tail entity (an award, prize, medal, or honor) in recognition of an achievement.

---

## 2. Textual Patterns

### Pattern 2.1: Gender Mismatch in Award Title

**Signal:** [Negative] — This is a strong disqualifier, as awards with gendered titles are exclusive to that gender.

**Confidence:** [High] — The presence of terms like "Actor" or "Actress" in an award title is a definitive, non-negotiable criterion.

**Verification Type:** [Deterministic] — This pattern relies on a direct string match for gendered keywords in the Tail's name against the Head's known gender.

**Verification Query:** Does the Tail entity's name contain a gender-specific term (e.g., "Actor", "Actress", "Best Female") that does not match the Head entity's gender?

**Where to Look:** The Tail entity name and the Head entity's gender property or description.

**Accept if:** The Tail name contains a gendered keyword (e.g., "Actor", "Male") and the Head is female, OR the Tail name contains a gendered keyword (e.g., "Actress", "Female") and the Head is male.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Academy Award for Best Actor`): The title contains "Actor". — Correct answer contrast: For the query with Head `Ingrid Bergman` (female), this is a mismatch. Her correct awards like `Tony Award` or `César Award` do not have conflicting gendered titles.

**Rationale:** This pattern identifies clear logical contradictions. A person cannot win an award designated for the opposite gender. This is a highly precise and reliable rule for pruning incorrect candidates.

### Pattern 2.2: Candidate is Not an Award

**Signal:** [Negative] — If a candidate entity is not a prize or honor, it cannot be a valid tail for this relation.

**Confidence:** [High] — This pattern identifies a fundamental type mismatch between the candidate and the relation's expected object type.

**Verification Type:** [Semantic] — It requires interpreting the candidate's description to determine its entity type, as opposed to a simple keyword match.

**Verification Query:** Does the Tail's description explicitly identify it as something other than an award, prize, or honor (e.g., a song, a film, a person)?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The candidate's description defines it as a different type of entity, such as "is a song", "is a film", or "is an author".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Touch It`): "Touch It is a song by American singer Ariana Grande..." — Correct answer contrast: For the query with Head `Missy Elliott`, the correct answer `Grammy Award` has a description that starts with "Grammy Award is a prestigious accolade...", clearly identifying it as an award.

**Rationale:** The `hasWonPrize` relation requires the tail entity to be a prize. This pattern fires when a candidate is demonstrably not a prize, making it a definitive negative signal. This often occurs when an embedding model confuses other relations (like `created`) with `hasWonPrize`.

---

## 3. Structural Patterns

### Pattern 3.1: Head Created Candidate

**Signal:** [Negative] — An entity cannot win an award that it itself created; this indicates a different relationship, such as `created` or `authored`.

**Confidence:** [High] — The presence of a `created` edge is a strong structural indicator that the relationship is not `hasWonPrize`.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a specific edge type between the Head and the candidate Tail.

**Verification Query:** Is there a `created` edge from the Head entity to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge of type `created` exists from the Head to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Touch It`): In the `Missy Elliott` entity dictionary entry: `- created -> \`Touch It\`` — Correct answer contrast: For the query with Head `Missy Elliott`, no such edge exists to the correct answer `Grammy Award`.

**Rationale:** This pattern captures a common confusion where a model might associate a creator with their creation. Structurally identifying the relationship as `created` provides strong evidence to disqualify the candidate for the `hasWonPrize` relation.

### Pattern 3.2: Relative Won Prize

**Signal:** [Negative] — This pattern identifies candidates that are likely surfaced due to proximity in the graph (a relative won the award) rather than the head entity winning it.

**Confidence:** [Medium] — While not impossible for family members to win the same award, in the context of hard negatives, this pattern is a strong heuristic for model confusion.

**Verification Type:** [Deterministic] — It checks for a specific 2-hop path through a family-relationship edge.

**Verification Query:** Does a 2-hop path exist where the Head is linked to another person (X) via `isMarriedTo` or `hasChild`, and that person (X) is a winner of the Tail award?

**Where to Check:** The neighbors of the Head (for `isMarriedTo`, `hasChild` edges) and the neighbors of the Tail (for `hasWonPrize_inv` edges).

**Accept if:** There exists an entity `X` such that `(Head, isMarriedTo, X)` or `(Head, hasChild, X)` AND `(Tail, hasWonPrize, X)` are true.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`César Award`): `Halle Berry` entry: `- isMarriedTo -> \`Olivier Martinez\``. `César Award` entry: `- hasWonPrize_inv -> \`Olivier Martinez\``. — Correct answer contrast: For the query with Head `Halle Berry`, her correct awards like `Golden Globe Award` do not list her relatives as winners in the provided data.

**Rationale:** Embedding models often rank entities highly if they are close in the graph. This pattern identifies and penalizes a common source of such "near-miss" hard negatives, where the award is associated with the Head's family circle but not the Head themselves.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain/Medium Mismatch

**Signal:** [Negative] — This pattern acts as a filter based on the principle that individuals are most likely to win awards relevant to their primary field of work.

**Confidence:** [Medium] — While cross-domain awards happen, a clear mismatch between a person's profession (e.g., film acting) and an award's domain (e.g., live theatre) is strong evidence against the candidate.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail award's domain (e.g., theatre, literature, music) different from the Head entity's primary profession or field of achievement described in their definition?

**Where to Apply:** The descriptions of both the Head and Tail entities. Compare the Head's profession (e.g., "actress... in films") with the Tail's scope (e.g., "live Broadway theatre").

**Accept if:** There is a clear mismatch between the domain of the Head's work and the domain of the award.

**Concrete Example:**
- For `[Negative]`: Principle: "Awards are typically given for achievements within a specific artistic or scientific medium." — Hard Negative type: The `Tony Award` is for "live Broadway theatre". The Head, `Halle Berry`, is described as an "actress... known for her roles in films". A film actress is unlikely to win a major theatre award without a corresponding theatrical career mentioned. — Correct answer contrast: Halle Berry's correct awards, like `Golden Globe Award` and `Emmy Award`, are for "film and television", which directly matches her described profession.

**Rationale:** This pattern leverages domain knowledge to identify implausible candidates that simple keyword matching might miss. It is particularly useful for discriminating between different types of arts or science awards when the Head has a specialized career.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Deterministic]   | When the award title is explicitly gendered (e.g., "Best Actor/Actress").  |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | When a `created` edge exists from the Head to the candidate.               |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | When the candidate's description clearly identifies it as not being an award. |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | When the award's domain (e.g., theatre) mismatches the Head's field (e.g., film). |
| 5    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | When a candidate award was won by a close relative of the Head.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.1):** Gender Mismatch is ranked first due to its absolute, deterministic nature. It is based on a fundamental, logical constraint and has the highest precision.
- **Rank 2 (3.1):** Head Created Candidate is ranked second. It is also a deterministic, high-precision rule based on a strong structural contradiction. It is slightly less frequent than gender mismatches.
- **Rank 3 (2.2):** Candidate is Not an Award is ranked third. While semantic, it identifies a fundamental type mismatch with high confidence and is a strong disqualifier, similar to the structural pattern 3.1.
- **Rank 4 (4.1):** Domain/Medium Mismatch is ranked next. It is a powerful heuristic but is semantic and requires interpretation, making it slightly less precise than the top-ranked deterministic rules. It is a crucial filter for plausible-but-incorrect candidates.
- **Rank 5 (3.2):** Relative Won Prize is ranked last. It is a valuable heuristic for a specific type of model error (confusion by graph proximity) but is less of a fundamental rule about the world than the other patterns. It is applied as a final check to prune these specific hard negatives.