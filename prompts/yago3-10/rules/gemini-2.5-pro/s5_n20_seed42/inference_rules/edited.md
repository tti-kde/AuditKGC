# Relation Analysis: `edited`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically a film editor, director, or producer) performed the film editing for the Tail entity (a film).

---

## 2. Textual Patterns

### Pattern 2.1: Head is an Editor

**Signal:** [Positive] — The Head entity's description explicitly mentioning the role of "editor" is strong evidence of their capability and profession, making it more likely they edited the film.

**Confidence:** [Medium] — While a strong signal, not all editors have this keyword in their description (e.g., `R.E. Dearing`, `Ronald Sanders`), so it has incomplete coverage.

**Verification Type:** [Semantic] — This checks for the concept of being an editor, which could be phrased in various ways, not just a literal string match.

**Verification Query:** Does the Head's definition contain the word "editor" or a close synonym?

**Where to Look:** The Head entity's description text.

**Accept if:** The description contains the substring "editor".

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Tunnel (1935 film)` for Head `Charles Frend`): `Charles Frend` description: "Charles Frend was a British film director and **editor** known for his work..." — Hard Negative contrast: For the query with Head `R.E. Dearing`, whose description is "science fiction author", this pattern does not fire, requiring other signals.

**Rationale:** This pattern directly verifies if the Head entity is known for the professional role implied by the `edited` relation. It's a straightforward and reliable signal when present.

### Pattern 2.2: Incompatible Tail Type

**Signal:** [Negative] — The `edited` relation in this context applies to creative works like films. If a candidate entity is clearly not a film, it should be disqualified.

**Confidence:** [High] — This is a fundamental type constraint. An entity that is a company, concept, or game cannot be the object of a film editing action.

**Verification Type:** [Semantic] — It requires interpreting the Tail's description to determine its ontological type, not just a keyword match.

**Verification Query:** Does the Tail's name or description indicate it is a concept, company, person, place, or game rather than a creative work like a film?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The description explicitly identifies the entity as a non-film type (e.g., "cleaning service company", "fictional character", "music duo", "murder mystery game").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Maid to Order`): "Maid to Order is a professional cleaning service company that offers a range of cleaning services..." — Correct answer contrast: The description for `Hiroshima mon amour` identifies it as a "French-Japanese film", which is a compatible type.

**Rationale:** This pattern acts as a strong filter to remove nonsensical candidates that may be proposed by an embedding model due to spurious textual similarities. It enforces a core ontological constraint of the relation.

### Pattern 2.3: Tail Name Disambiguated as Film

**Signal:** [Positive] — The presence of suffixes like `(film)` or `(YYYY film)` in an entity's name is a strong, explicit indicator that the entity represents a film.

**Confidence:** [Medium] — This is a very reliable signal when present, but many films in the dataset do not have this disambiguation in their name (e.g., `Existenz`, `48 Hrs.`), so its coverage is limited.

**Verification Type:** [Deterministic] — This pattern involves a simple, unambiguous check for specific substrings in the entity name.

**Verification Query:** Does the Tail's name contain the substring "(film)" or a four-digit year followed by " film)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The entity name matches the pattern `* (film)` or `* (#### film)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Dead Zone (film)`): The name contains the suffix "(film)". — Hard Negative contrast: For the same query (`Ronald Sanders`, `edited`, ?), the hard negative `Childstar` does not have this suffix, making it a less likely candidate based on this pattern.

**Rationale:** This pattern leverages a common naming convention in knowledge graphs for disambiguating entities. It's a simple but effective heuristic for identifying film entities.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Director/Creator of Tail

**Signal:** [Negative] — The dataset consistently shows that if a person is credited as a film's director or creator, they are not also credited as its editor. These roles appear to be mutually exclusive in this graph.

**Confidence:** [High] — In all sample cases where the Head has a `directed` or `created` edge to a candidate, that candidate is a hard negative. This is a very strong disqualifying signal.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges in the graph between the Head and the candidate Tail.

**Verification Query:** Does an edge of type `directed` or `created` exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge `(Head, directed, Tail)` or `(Head, created, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`The Big Blockade` for Head `Charles Frend`): The `Charles Frend` entity dictionary entry contains: `- directed -> \`The Big Blockade\``. — Correct answer contrast: For the correct answer `The Tunnel (1935 film)`, the `Charles Frend` entity has no outgoing edges to it, so the pattern does not fire.

**Rationale:** This pattern captures an implicit modeling choice in the knowledge graph where creative roles (director, creator, editor) are treated as distinct and non-overlapping for a given film. This provides a highly precise rule for elimination.

### Pattern 3.2: Head Collaborated with Tail's Director

**Signal:** [Positive] — Film professionals often collaborate on multiple projects. If the Head has previously worked with the director of the candidate film (on a different project), it increases the likelihood they also worked together on the candidate film.

**Confidence:** [High] — This pattern reflects real-world collaboration networks and is a strong indicator of a professional relationship. It is more specific and reliable than generic textual hints.

**Verification Type:** [Semantic] — This pattern identifies a multi-hop path that represents a "collaboration", which is a semantic concept.

**Verification Query:** Does the Tail candidate's director also have a 'directed' relationship with a film that the Head is known to have directed or created?

**Where to Check:** The neighbors of the Head, the neighbors of the Tail, and the neighbors of the Head's neighbors.

**Accept if:** There exists a `Film_A` and a `Director_X` such that the graph contains `(Head, {directed or created}, Film_A)`, `(Film_A, directed_inv, Director_X)`, and `(Tail, directed_inv, Director_X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hard Times (1975 film)` for Head `Roger Spottiswoode`):
  - `Roger Spottiswoode` entry: `- created -> \`48 Hrs.\``
  - `48 Hrs.` entry: `- directed_inv -> \`Walter Hill (director)\``
  - `Hard Times (1975 film)` entry: `- directed_inv -> \`Walter Hill (director)\``
  This path shows the Head (`Roger Spottiswoode`) collaborated with the candidate's director (`Walter Hill`) on another film (`48 Hrs.`).
  — Hard Negative contrast: For the hard negative `The Children of Huang Shi`, its director is `Roger Spottiswoode` himself. This case is handled by Pattern 3.1 and does not satisfy the structure of this collaborative pattern.

**Rationale:** This pattern models a common real-world scenario: people who have worked together before are likely to work together again. It is a powerful predictive signal for discovering new links based on established professional networks within the graph.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of textual and structural patterns provides strong and complementary signals for this relation. Textual patterns handle entity type checking (Pattern 2.2), and structural patterns model collaboration and role exclusivity (Patterns 3.1, 3.2). These KG--observable signals are sufficient, and a separate general knowledge pattern is not required as it would largely overlap with the semantic textual pattern for type checking.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to disqualify candidates with existing director/creator roles. |
| 2    | 2.2        | Negative | High       | Semantic          | Always apply to disqualify candidates that are not a compatible type (e.g., not a film). |
| 3    | 3.2        | Positive | High       | Semantic          | Apply to find strong positive evidence based on collaborator networks.     |
| 4    | 2.1        | Positive | Medium     | Semantic          | Apply when Head's description is available to confirm their profession.    |
| 5    | 2.3        | Positive | Medium     | Deterministic     | Use as a heuristic when the candidate's name is explicitly disambiguated. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative filter based on a consistently observed structural constraint in the sample data. It is the most precise disqualifier.
- **Pattern 2.2** is ranked second. It is also a high-confidence negative filter that enforces a fundamental ontological constraint. It is ranked just below 3.1 because it is semantic and may be slightly less precise than the deterministic structural check.
- **Pattern 3.2** is ranked third as the strongest positive pattern. It identifies a specific, meaningful collaboration structure that is a better indicator of a correct answer than simple textual features.
- **Pattern 2.1** is ranked fourth. It provides good positive evidence by verifying the Head's profession but has lower coverage than the structural patterns and is less specific than the collaboration pattern.
- **Pattern 2.3** is ranked last. It is a useful but relatively weak heuristic based on a naming convention that is not universally applied, making it the least precise of the patterns.