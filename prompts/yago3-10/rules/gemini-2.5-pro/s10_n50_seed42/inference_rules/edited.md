# Relation Analysis: `edited`

## 1. Basic Properties

**Core Meaning:** The Head (a person, typically a film professional) performed the film editing for the Tail (a film).

---

## 2. Textual Patterns

### Pattern 2.1: Candidate is Not a Film

**Signal:** [Negative] — This pattern identifies candidates that are not films, which is a fundamental type mismatch for the `edited` relation.

**Confidence:** [High] — If a candidate is verifiably not a film (e.g., it's a character, place, or organization), it cannot have been 'edited' in this context.

**Verification Type:** [Semantic] — This requires interpreting the candidate's description to determine its entity type, as names can be ambiguous.

**Verification Query:** Does the Tail's description identify it as something other than a film, such as a fictional character, organization, event, or place?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains phrases that explicitly define the entity as a non-film type (e.g., "is a fictional character", "is a non-profit organization", "is a luxury resort").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Octopussy`): "Octopussy is a fictional character created by Ian Fleming..." — Correct answer contrast: The description for `Murphy's War` identifies it as a "war film", which is a valid type for this relation.

**Rationale:** The object of the `edited` relation must be a creative work, specifically a film in this dataset. This pattern acts as a strong, high-precision filter to eliminate incorrectly typed candidates. Even if some descriptions in the dataset are flawed, this rule correctly captures the semantic constraint of the relation.

### Pattern 2.2: Shared Niche Keywords

**Signal:** [Positive] — The presence of shared, specific keywords between the editor's and the film's descriptions suggests a strong thematic or professional connection.

**Confidence:** [High] — This signal is very precise when it fires, as it points to a specific alignment in genre, nationality, or film style that is unlikely to be coincidental.

**Verification Type:** [Semantic] — It requires identifying and matching meaningful, non-generic terms related to filmmaking across two different descriptions.

**Verification Query:** Do the Head's and Tail's descriptions share specific, non-generic keywords related to nationality, genre, or film style (e.g., 'Italian', 'exploitation film', 'neorealist')?

**Where to Look:** The description fields for both the Head and the Tail entities.

**Accept if:** A specific, descriptive keyword (not common words like 'film' or 'American') is present in both descriptions.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Faster, Pussycat! Kill! Kill!`): The Head `Russ Meyer` is described as a filmmaker known for "exploitation films". The Tail `Faster, Pussycat! Kill! Kill!` is described as an "exploitation film". — Hard Negative contrast: The description for `Voyage to the Bottom of the Sea` is "science fiction television series", which does not share the "exploitation film" keyword with Russ Meyer's description.

**Rationale:** Film professionals often specialize. An editor known for a particular niche (e.g., Italian cinema, exploitation films) is significantly more likely to work on films within that same niche. This pattern captures that specialization, making it a highly discriminative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Film (Structural Type Check)

**Signal:** [Positive] — The presence of actors connected to the candidate via `actedIn_inv` edges is strong structural evidence that the candidate is a film or television production.

**Confidence:** [High] — While textual descriptions can be ambiguous or incorrect, the structural pattern of having associated actors is a very reliable indicator of a film entity.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the candidate's neighborhood.

**Verification Query:** Does the Tail candidate have at least one incoming edge of type `actedIn_inv`?

**Where to Check:** The Tail candidate's list of neighbors.

**Accept if:** The neighbor list contains one or more entries of the form `- actedIn_inv -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Murphy's War`): `- actedIn_inv -> Peter O'Toole` — Hard Negative contrast: A hypothetical non-film entity like a city or a concept would not have `actedIn_inv` neighbors. While most hard negatives in the samples are also films and pass this check, this pattern is crucial for filtering out fundamentally incorrect entity types that a less constrained model might propose.

**Rationale:** This pattern provides a robust, structural method for verifying the candidate's type. It serves as a necessary condition for the `edited` relation and is a valuable complement to textual analysis, especially when descriptions are sparse or misleading.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Frequent Collaborator Principle

**Signal:** [Positive] — In the film industry, editors often form long-term working relationships with specific directors. A candidate film is more likely to be correct if its director is a known collaborator of the head editor.

**Confidence:** [Medium] — This is a very strong heuristic for identifying likely candidates, but it is not a guarantee, as collaborators do not work together on every single project. It is highly effective for ranking but can still include some hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general film knowledge, is the Head (editor) known to be a frequent collaborator of the Tail candidate's director?

**Where to Apply:** First, identify the director of the Tail candidate from its `directed_inv` neighbor. Then, apply domain knowledge about filmmaking to assess if a known collaborative relationship exists between that director and the Head editor.

**Accept if:** The editor and the director have a well-known history of working together on multiple films.

**Concrete Example:**
- For `[Positive]`: Principle: "Editors often have long-term working relationships with specific directors." — Correct answer type: For the query `(Geraldine Peroni, edited, ?)`, a film like `The Player (film)` is a strong candidate because its director is `Robert Altman`, with whom Peroni frequently collaborated. — Hard Negative contrast: A film directed by a director with no known professional connection to Geraldine Peroni would be a much weaker candidate.

**Rationale:** This pattern captures a core principle of how creative teams are formed in filmmaking. It provides a powerful reasoning path when direct textual or structural links are absent. It explains why many of the correct answers for `Geraldine Peroni` are films by `Robert Altman`, and why many of the hard negatives are *also* Altman films (because the collaborator heuristic generates a strong but not perfectly precise set of candidates).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first as a high-precision disqualifier for non-film entities. |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply when descriptions are available; a very strong signal if it fires.   |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a primary heuristic to rank films directed by known collaborators. |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | Use as a robust, structural confirmation that the candidate is a film.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-confidence negative filter. Eliminating candidates that are fundamentally the wrong type is the most efficient first step.
- **Pattern 2.2 is ranked second** because when it fires, the shared niche keyword provides a very strong, specific link between the editor's specialty and the film's genre, making it highly discriminative.
- **Pattern 4.1 is ranked third** as it represents the most powerful general reasoning strategy for this domain. The collaborator principle can rank a large set of plausible candidates, providing strong signal where more direct textual evidence is missing.
- **Pattern 3.1 is ranked last** because, while it is a reliable type check, most candidates (including hard negatives) in a realistic scenario will be films. Therefore, its ability to discriminate between good and bad candidates is lower than the patterns ranked above it, and it serves primarily as a basic sanity check.