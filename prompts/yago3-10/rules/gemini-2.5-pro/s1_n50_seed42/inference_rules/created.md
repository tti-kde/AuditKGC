# Relation Analysis: `created`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) is the primary creator of the Tail entity (a creative work, such as a film), often by fulfilling multiple key creative roles like director, writer, and editor.

---

## 2. Textual Patterns

### Pattern 2.1: Type Mismatch (Non-Creative Work)

**Signal:** [Negative] — This pattern identifies candidates that are not creative works, which is a fundamental type violation for this relation.

**Confidence:** [High] — Descriptions that explicitly state a candidate is an organization, person, or location are very reliable indicators that it cannot be 'created' by a filmmaker.

**Verification Type:** [Semantic] — It requires interpreting the description to identify the entity's type (e.g., "organization," "company").

**Verification Query:** Does the Tail's description identify it as a type of entity that is not a creative work, such as an organization, company, or person?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The description contains keywords indicating a non-creative work type, such as "organization", "company", "non-profit", etc.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Music of the Heart`): "Music of the Heart is a non-profit organization..." — Correct answer contrast: `Lone Star (1996 film)` is described as a "mystery drama," which is a creative work.

**Rationale:** The `created` relation, in this context, connects a creator to a creative work (a film). An entity that is explicitly an organization is not a valid object for this relation. This is a strong and reliable exclusionary rule.

### Pattern 2.2: Head Mentioned as Director

**Signal:** [Positive] — The Head being mentioned as the director in the Tail's description is a strong indicator of a creative connection.

**Confidence:** [Low] — While this signal is present in the correct answer, it also appears in several hard negatives, making it a necessary but not sufficient condition for the specific `created` relation.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of a specific phrase.

**Verification Query:** Does the Tail's description contain the phrase "directed by [Head Name]"?

**Where to Look:** The Tail's description text.

**Accept if:** The literal phrase "directed by" followed by the Head's full name is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lone Star (1996 film)`): "...mystery drama directed by John Sayles..." — Hard Negative contrast: `Fathers & Sons (film)` is described as "...drama film directed by Paul Mones," which does not mention the Head entity.

**Rationale:** This pattern confirms a direct creative link between the Head and Tail. However, since a director can direct many films, and `created` seems to imply a deeper involvement, this signal alone is not enough to confirm the relation but is a strong positive indicator.

---

## 3. Structural Patterns

### Pattern 3.1: Multiple Creative Roles

**Signal:** [Positive] — The presence of multiple distinct creative-role relations between the Head and Tail suggests a level of involvement that justifies the general `created` relation.

**Confidence:** [High] — This pattern is highly precise, as it correctly identifies the single correct answer while excluding hard negatives that have fewer connections, including those where the Head is the director.

**Verification Type:** [Deterministic] — It involves a direct count of specific, observable edges in the graph.

**Verification Query:** Does the Head have three or more of the following relations pointing to the Tail: `directed`, `edited`, `actedIn`?

**Where to Check:** The list of outgoing edges from the Head entity or the list of existing relations provided in the sample case.

**Accept if:** The number of qualifying relations between the Head and the Tail is 3 or more.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lone Star (1996 film)`): The sample case notes existing relations `[actedIn, edited, directed]`. The entity dictionary for `John Sayles` confirms these edges: `- directed -> \`Lone Star (1996 film)\``, `- edited -> \`Lone Star (1996 film)\``, `- actedIn -> \`Lone Star (1996 film)\``. — Hard Negative contrast: `Casa de los Babys` has only two such relations (`edited`, `directed`), and `Eight Men Out` has only one (`directed`).

**Rationale:** The data suggests that `created` is a super-relation used when a person has a very high degree of creative control over a work, represented here by holding at least three distinct creative roles. This distinguishes the "creator" from someone who filled just one or two roles.

### Pattern 3.2: At Least One Creative Role

**Signal:** [Positive] — The existence of any primary creative link (like `directed` or `edited`) is a prerequisite for the more comprehensive `created` relation.

**Confidence:** [Medium] — This pattern effectively filters out irrelevant candidates but is not precise enough to distinguish the correct answer from other works by the same director.

**Verification Type:** [Deterministic] — This is a check for the existence of one or more specific edges.

**Verification Query:** Does the Head have at least one of the following relations pointing to the Tail: `directed`, `edited`, `actedIn`?

**Where to Check:** The list of outgoing edges from the Head entity.

**Accept if:** At least one of the specified relations exists between the Head and the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lone Star (1996 film)`): Has `directed`, `edited`, and `actedIn` relations from `John Sayles`. — Hard Negative contrast: `Fathers & Sons (film)` has no listed relations with `John Sayles` and its dictionary entry shows no incoming edges from him.

**Rationale:** If the Head has no documented creative involvement in the Tail, it is highly unlikely they "created" it. This pattern serves as a strong initial filter to identify a set of plausible candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Auteur Principle

**Signal:** [Positive] — This pattern uses domain knowledge of filmmaking to identify situations where a single creator has comprehensive control, which aligns with the `created` relation.

**Confidence:** [Medium] — This principle is a strong heuristic in film studies but relies on interpreting descriptions, which can be less precise than observing explicit graph edges. It's most useful when structural data is sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of filmmaking, is the Head known as an "auteur" or multi-disciplinary creator (e.g., writer-director), and is the Tail a work where such a person would likely have had comprehensive creative control?

**Where to Apply:** The Head's description for evidence of multiple creative talents (e.g., "filmmaker, screenwriter, and author") and the Tail's context.

**Accept if:** The Head is described as a multi-talented creator, and the Tail is a film project consistent with that person's body of work, implying a high degree of personal creative input beyond a single role.

**Concrete Example:**
- For `[Positive]`: Principle: "In filmmaking, the term 'creator' often refers to an 'auteur'—a director who is also deeply involved in other creative aspects like writing and editing, thus imposing a personal vision on the work." — Correct answer type: `John Sayles` is described as a "filmmaker, screenwriter, and author," fitting the auteur profile. `Lone Star (1996 film)` is a work where he held multiple key roles, making it a product of his comprehensive vision. — Hard Negative contrast: A film where the Head was only a "director for hire" on a script written by others would not fit this principle as strongly, even if the Head directed it.

**Rationale:** This pattern provides a semantic explanation for why the number of roles (Pattern 3.1) is so important. It captures the real-world concept of an "auteur," which the `created` relation appears to model. It is useful when explicit `edited` or `wrote` edges are missing but the Head's profile suggests they likely performed those roles.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | The most precise signal; apply first to find candidates with many creative roles. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-confidence filter to remove candidates of the wrong type.      |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | A broader structural filter to identify all plausible candidates.          |
| 4    | 2.2        | [Positive] | [Low]      | [Deterministic]   | A weak but useful signal to confirm a direct mention of creative involvement. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | A fallback for when structural data is sparse but descriptions are rich.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most precise and discriminative pattern observed in the data, correctly separating the true answer from all hard negatives, including structurally similar ones.
- **Pattern 2.1** is ranked second as a highly reliable negative filter. Removing incorrect types early is an efficient way to narrow the search space.
- **Pattern 3.2** is ranked third. It's a fundamental structural check that is less precise than 3.1 but essential for establishing a baseline of creative involvement.
- **Pattern 2.2** is ranked fourth. It is a textual signal that is less reliable than the structural patterns because the Head can be mentioned as a director in works they didn't "create" in this specific sense.
- **Pattern 4.1** is ranked last. As a General Knowledge pattern, it provides valuable semantic context but is less direct and more interpretive than observable graph structure or text. It serves as a useful fallback or for sense-making when other signals are ambiguous.