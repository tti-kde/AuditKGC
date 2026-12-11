# Relation Analysis: `edited`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically a film editor) performed the film editing for the Tail entity (a film).

---

## 2. Textual Patterns

### Pattern 2.1: Head's Role as Editor

**Signal:** [Positive] — This is a prerequisite; a person must be an editor to perform the `edited` action.

**Confidence:** [High] — A person's professional description is a very reliable indicator of their capabilities and role.

**Verification Type:** [Semantic] — It requires interpreting the description for roles like "editor" or actions like "editing", which may be phrased in various ways.

**Verification Query:** Does the Head's description identify them as a film "editor" or mention the activity of "editing"?

**Where to Look:** The Head entity's description text.

**Accept if:** The description contains keywords such as "editor" or "editing".

**Concrete Example:**
- For `[Positive]`: Correct answer (`From Russia with Love (film)`): The Head entity `Peter R. Hunt`'s description states he is a "British film editor" and mentions his work "editing 'Dr. No' and 'From Russia...'".
- Hard Negative contrast: This pattern applies to the Head entity. For this query, the Head is fixed and satisfies the condition. If a query head were an actor with no mention of editing, this pattern would not fire, correctly reducing confidence in any `edited` candidates.

**Rationale:** The `edited` relation requires the Head to have the specific skill and role of an editor. This is often explicitly mentioned in their biographical description, making it a foundational check.

### Pattern 2.2: Tail Entity is a Film

**Signal:** [Positive] — The `edited` relation, in this context, applies to films or similar media, not other entity types like people or music groups.

**Confidence:** [High] — This is a strong type constraint. Editing is performed on a creative work.

**Verification Type:** [Semantic] — It requires interpreting the name or description to determine if the entity is a film.

**Verification Query:** Does the Tail's name or description indicate that it is a film?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains a suffix like `(film)` or its description contains the word "film".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Thunderball (film)`): Its name contains `(film)` and its description calls it a "spy film".
- Hard Negative contrast: The Hard Negative `Red Sun` is described as a "Japanese rock band", which is not a film and therefore cannot be edited in this context.

**Rationale:** This pattern acts as a fundamental type check on the candidate tail entity. It effectively filters out candidates that are categorically incorrect, such as music groups, people, or locations.

### Pattern 2.3: Explicit Mention in Biography

**Signal:** [Positive] — A direct statement in the Head's biography about editing the Tail is extremely strong evidence.

**Confidence:** [High] — This is a direct textual assertion of the relation, often mentioning the most notable works of an individual.

**Verification Type:** [Semantic] — It requires matching a name from the description text to the candidate entity's name, which may involve partial matches or variations.

**Verification Query:** Does the Head's description contain a phrase indicating they edited an entity with a name matching the Tail?

**Where to Look:** The Head entity's description.

**Accept if:** The Head's description contains a phrase like "editing [Tail Name]" or "editor of [Tail Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`From Russia with Love (film)`): The Head `Peter R. Hunt`'s description contains the phrase "...editing 'Dr. No' and 'From Russia...'". The text "From Russia" is a clear partial match for the Tail entity name.
- Hard Negative contrast: The description of `Peter R. Hunt` does not mention `Death Hunt` in the context of editing.

**Rationale:** Biographies often highlight a person's key achievements and roles. If a film is mentioned as having been edited by the person, it is one of the most reliable signals available.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying Alternative Role (`directed`)

**Signal:** [Negative] — The presence of a `directed` relation between the Head and Tail suggests a different primary role for that project, making the `edited` relation less likely.

**Confidence:** [High] — In the sample data, this is a perfect separator. While a person can direct and edit the same film, it is less common, and in this dataset, it serves as a strong negative signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does a `(Head, directed, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has an outgoing `directed` edge to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`On Her Majesty's Secret Service (film)`): The Head `Peter R. Hunt`'s neighbor list shows the edge: `- directed -> \`On Her Majesty's Secret Service (film)\``.
- Correct answer contrast: For the correct answer `Thunderball (film)`, there is no `directed` edge from `Peter R. Hunt` in the provided data.

**Rationale:** This pattern captures the common-sense idea that a person usually has one primary creative role on a film project. If the graph already states that `Peter R. Hunt` was the director of a film, it is strong evidence against him also being the editor for that same film, at least within the context of this dataset.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Thematic and Genre Compatibility

**Signal:** [Positive] — This pattern leverages the domain knowledge that creative professionals often work on multiple projects within the same genre or series.

**Confidence:** [Medium] — This is a strong heuristic but not a guarantee, as people can work across different genres. Its main value is providing a signal when direct textual or structural evidence is missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity belong to a genre or thematic series that is also prominently featured in the Head's biography?

**Where to Apply:** The descriptions of the Head and Tail entities, looking for shared keywords related to genre (e.g., "thriller", "spy film") or series (e.g., "James Bond").

**Accept if:** The Tail's description indicates a genre or series that is a known specialty of the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Creative professionals often build a career within a specific genre or franchise."
- Correct answer type: `Thunderball (film)` is described as part of the "James Bond series", and the Head `Peter R. Hunt`'s biography states he is "best known for his work on the James Bond film series". This shared theme creates a strong connection. Similarly, `Desperate Hours` is a thriller, a genre compatible with the Head's work on spy thrillers.
- Hard Negative contrast: `Too Hot to Handle (1960 film)` is a "romantic comedy", a genre that is a significant departure from the Head's established work in spy and action films, making it a less plausible candidate.

**Rationale:** When direct evidence is sparse, this pattern provides a way to reason about likely connections. An editor known for action films is more likely to edit another action film than a romantic comedy. This helps to rank plausible candidates like `Desperate Hours` and `Thunderball` above less plausible ones like `Too Hot to Handle`.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Positive]            | [High]     | [Semantic]        | When the Head's biography is available and might mention specific works.   |
| 2    | 3.1        | [Negative]            | [High]     | [Deterministic]   | To disqualify candidates where the Head has a different, known primary role. |
| 3    | 2.2        | [Positive]            | [High]     | [Semantic]        | As a fundamental type-check to ensure the candidate is a film.             |
| 4    | 2.1        | [Positive]            | [High]     | [Semantic]        | As a fundamental type-check to ensure the Head is an editor.               |
| 5    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a fallback when other signals are absent, to gauge semantic similarity. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.3 is ranked first** because an explicit mention in a biography is the most direct and reliable form of evidence.
- **Pattern 3.1 is ranked second** because it is a high-confidence, deterministic negative signal that effectively prunes the candidate list by identifying disqualifying alternative relationships.
- **Patterns 2.2 and 2.1 are ranked third and fourth** as they are essential, high-confidence type-checking rules. They ensure the Head and Tail are of the correct types for the relation to be valid, filtering out categorically incorrect options.
- **Pattern 4.1 is ranked last** because it is based on a "soft" semantic signal (genre/theme). While useful for providing coverage for cases that lack other evidence (like `Desperate Hours`), it is less precise than the other patterns and serves best as a fallback heuristic.