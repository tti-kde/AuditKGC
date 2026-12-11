# Relation Analysis: `edited_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person, typically a film editor, who edited the Head entity, which is typically a film. This is the inverse of the `edited` relation, so it finds the editor (`Tail`) for a given film (`Head`).

---

## 2. Textual Patterns

### Pattern 2.1: Role and Type Plausibility

**Signal:** [Positive] — This pattern validates that the Head and Tail entities have the correct semantic types for an editing relationship (film and editor).

**Confidence:** [High] — The `edited` relation almost exclusively connects a person in an editing role to a film. This is a fundamental type constraint.

**Verification Type:** [Semantic] — The roles can be described in various ways (e.g., "film editor," "worked on editing"; "film," "movie").

**Verification Query:** Does the Tail's definition identify them as a film editor and the Head's definition identify it as a film?

**Where to Look:** The `Description` field for both the Head and the Tail entities.

**Accept if:** The Tail's definition contains a phrase like "film editor" AND the Head's definition contains a word like "film" or "movie".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hervé de Luze`): Tail description: "Hervé de Luze is a French **film editor**..." and Head description: "`Les plus belles escroqueries du monde` is a French **film** anthology...". — Hard Negative contrast: This pattern also fires for all provided hard negatives (e.g., `Sam O'Steen` is a "film editor"), making it a necessary but not sufficient condition for distinguishing among plausible candidates.

**Rationale:** This pattern acts as a strong type filter, ensuring that candidates are plausible for the given relation. While it doesn't discriminate between the specialized hard negatives provided, it is essential for filtering out irrelevant entities in a broader search space.

### Pattern 2.2: Shared Nationality or Language

**Signal:** [Positive] — This pattern favors candidates from the same national film industry as the film itself, which is a common collaboration pattern.

**Confidence:** [Medium] — While filmmaking is international, many productions heavily utilize local talent. This is a strong heuristic but not a strict rule.

**Verification Type:** [Semantic] — Nationality can be indicated by explicit mentions ("French," "Italian"), country names, or language of the entity's name.

**Verification Query:** Does the Tail's definition mention a nationality or country of origin that matches the nationality or country of origin mentioned in the Head's definition or implied by its name?

**Where to Look:** The `Description` and `Name` fields for the Head and Tail entities.

**Accept if:** A shared nationality keyword (e.g., "French") or country name is found in the descriptions of both the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hervé de Luze`): The Head's description states it is a "**French** film anthology" and the Tail's description identifies him as a "**French** film editor". — Hard Negative contrast: `Sam O'Steen` is described with "Hollywood," implying American, which does not match. `Nino Baragli` is described as an "Italian film editor." Note that this pattern also fires for the hard negative `Françoise Bonnot` ("French film editor"), which limits its precision.

**Rationale:** This pattern leverages the strong tendency for film collaborations to occur within a specific national context. It's a reliable signal for narrowing down the pool of international candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Shared National Context via Awards

**Signal:** [Positive] — This pattern connects the film's country of origin to the editor's recognition within that same country's film industry, suggesting prominence and likelihood of collaboration.

**Confidence:** [Medium] — Winning a country's national film award is a strong indicator of being a key figure in that industry, but it's an indirect signal for a specific film collaboration.

**Verification Type:** [Semantic] — This pattern requires mapping a specific award (e.g., "César Award") to its corresponding country ("France"), which is a form of semantic interpretation.

**Verification Query:** Does the Head have an `isLocatedIn` edge to a country, and does the Tail have a `hasWonPrize` edge to an award primarily associated with that same country?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** The Head is linked to a country `C` via `isLocatedIn`, and the Tail is linked to an award `A` via `hasWonPrize`, where `A` is the national film award of country `C`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hervé de Luze`): The Head `Les plus belles escroqueries du monde` has the edge `- isLocatedIn -> France`. The Tail `Hervé de Luze` has the edge `- hasWonPrize -> César Award`. The César Award is the national film award of France. — Hard Negative contrast: `Nino Baragli` has `- hasWonPrize -> David di Donatello` (Italian award), which would also match the Head's `- isLocatedIn -> Italy` edge, making this pattern helpful but not perfectly decisive. Other hard negatives like `Sam O'Steen` and `Françoise Bonnot` lack a `hasWonPrize` edge in the provided data.

**Rationale:** This structural pattern provides a more concrete link than just shared nationality. It identifies candidates who are not just of the same nationality but are also recognized leaders in the relevant national film industry, making them more likely collaborators on a film from that country.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Frequent Collaborator Principle

**Signal:** [Positive] — This pattern leverages the strong real-world tendency for directors and editors to form long-term partnerships across multiple films.

**Confidence:** [High] — Identifying a candidate as a director's go-to editor is one of the most reliable predictors for this type of relation in the film domain.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail known from general domain knowledge to be a frequent or primary collaborator of a director or creator credited on the Head film?

**Where to Apply:** First, identify directors/creators of the Head film from its `directed_inv` or `created_inv` neighbors. Then, use domain knowledge of film history to assess if the Tail has a well-known, recurring professional relationship with one of those creators.

**Accept if:** The Tail is widely recognized as a key, long-term collaborator of a director of the Head film.

**Concrete Example:**
- For `[Positive]`: Principle: "Editors and directors often form career-long partnerships." — Correct answer type: The Head film, `Les plus belles escroqueries du monde`, lists `Roman Polanski` as a director (via `directed_inv`). The Tail, `Hervé de Luze`, is famously Roman Polanski's primary editor for most of his films since the 1980s. This strong, well-known association makes him a highly probable candidate for any Polanski film. — Hard Negative contrast: While `Sam O'Steen` also worked with Polanski, it was on a smaller number of earlier films, making the association less defining than de Luze's. `Françoise Bonnot` and the Italian editors are not known as frequent Polanski collaborators.

**Rationale:** This pattern captures powerful real-world associations that are often the root cause of high scores in embedding-based models, even if the direct evidence in the graph is sparse or, as in this case, factually imperfect (the film predates the collaboration). It is the most precise signal for explaining why `Hervé de Luze` is the chosen answer over other plausible candidates.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | Positive | High       | Semantic          | When Head has known directors/creators; check if Tail is their key collaborator. |
| 2    | 3.1        | Positive | Medium     | Semantic          | When Head has a location and Tail has won awards; check for national alignment.  |
| 3    | 2.2        | Positive | Medium     | Semantic          | When Head and Tail have nationality/language cues in their descriptions.     |
| 4    | 2.1        | Positive | High       | Semantic          | Always, as a basic type-check for plausibility.                            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 4.1 is ranked first** because the "frequent collaborator" principle is the most precise and powerful predictor in the film domain. It directly explains the specific pairing of an editor and a director's film, which is the core of the relation. It successfully distinguishes the correct answer from all hard negatives.
- **Pattern 3.1 is ranked second** as it provides a strong structural proxy for being a prominent figure in the relevant national industry. It is more specific than simple nationality matching but less direct than the collaborator pattern.
- **Pattern 2.2 is ranked third** because shared nationality is a good general heuristic. It has broader applicability than the award pattern but is less precise, as it can fire on multiple candidates from the same country.
- **Pattern 2.1 is ranked last** in terms of discriminative power. While it has high confidence, it serves as a fundamental type-check that all plausible candidates satisfy. It filters out irrelevant entities but does not help rank the strong candidates provided.