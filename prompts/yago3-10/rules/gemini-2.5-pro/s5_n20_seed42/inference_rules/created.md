# Relation Analysis: `created`

## 1. Basic Properties

**Core Meaning:** The Head entity is a person or organization responsible for the foundational work or conception of the Tail entity, which is typically a creative work (like a film or book) or an institution (like a college).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Creatable Entity

**Signal:** [Positive] — This pattern identifies that the candidate Tail belongs to a category of things that can be 'created', such as films, books, or institutions, which is a fundamental requirement for this relation.

**Confidence:** [High] — The type of the Tail entity is a very strong indicator. If the candidate is not a creatable entity, the relation is invalid.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its type (e.g., "film", "college", "novel").

**Verification Query:** Does the Tail's name or description identify it as a creative work, organization, or institution?

**Where to Look:** The Tail entity's name and the first sentence of its description.

**Accept if:** The name contains a type suffix like `(film)`, or the description contains keywords like "film", "novel", "college", "company", "school", "TV series".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eton College`): "Eton College is a prestigious and historic independent boarding school..." — Hard Negative contrast: For the query on `Henry VI of England`, the hard negative `Richard of York, 3rd Duke of York` is described as a "prominent English nobleman", which is a person, not a creatable entity in this context.

**Rationale:** This pattern establishes the basic ontological compatibility for the `created` relation. The creator (Head) must create something (Tail), and this pattern verifies the "something" is of a plausible type.

### Pattern 2.2: Direct Attribution in Tail's Description

**Signal:** [Positive] — A direct mention of the Head's name in the Tail's description in a creative context is strong evidence of the relationship.

**Confidence:** [High] — When present, this textual evidence explicitly states a connection that often corresponds to the `created` relation.

**Verification Type:** [Semantic] — It requires finding the Head's name and understanding the surrounding context (e.g., "directed by", "written by", "screenplay by").

**Verification Query:** Does the Tail's description contain the Head's name in a context implying a creative role (e.g., writer, director, founder)?

**Where to Look:** The full description of the Tail entity.

**Accept if:** The Head's name appears after phrases like "directed by", "written by", "screenplay by", "based on the novel by".

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Contender (2000 film)`): "The Contender (2000 film) is a political drama film directed by Rod Lurie..." — Hard Negative contrast: For the same query, the hard negative `Man About Town (2006 film)` is described as "directed by Mike Binder"; the Head entity `Rod Lurie` is not mentioned.

**Rationale:** This pattern captures explicit attribution within the knowledge base's text, which is a highly reliable signal, even if its coverage is not universal.

### Pattern 2.3: Tail is a Person

**Signal:** [Negative] — This pattern identifies candidates that are people, which are not 'created' in the sense of this relation (which is distinct from biological parentage).

**Confidence:** [High] — The `created` relation in this knowledge graph consistently links creators to works or institutions, not to other people.

**Verification Type:** [Semantic] — This involves checking the Tail's description for terms that identify a person.

**Verification Query:** Does the Tail's description identify it as a person (e.g., a nobleman, monarch, actor, wife)?

**Where to Look:** The Tail entity's description.

**Accept if:** The description contains role nouns for people, such as "nobleman", "monarch", "actor", "wife", "Duke", "King".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richard of York, 3rd Duke of York`): "Richard of York, 3rd Duke of York was a prominent English nobleman..." — Correct answer contrast: For the same query (`Henry VI of England`, `created`, ?), the correct answer `Eton College` is described as a "boarding school", not a person.

**Rationale:** This is a powerful and reliable exclusionary rule. The `created` relation is not used for familial or interpersonal relationships, which are covered by relations like `hasChild` or `isMarriedTo`.

---

## 3. Structural Patterns

### Pattern 3.1: Existing `directed` Relation

**Signal:** [Positive] — The presence of a `(Head, directed, Tail)` edge suggests a close creative involvement, making it more plausible that the Head also `created` (e.g., wrote) the Tail.

**Confidence:** [High] — In filmmaking, the director often has a primary creative role, and this relation frequently co-occurs with or implies the `created` relation.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, directed, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head's neighbor list contains the entry `directed -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`The Contender (2000 film)`): The `Rod Lurie` entity dictionary shows `directed -> The Contender (2000 film)`. — Hard Negative contrast: For the same query, the hard negative `Man About Town (2006 film)` has no such incoming edge from `Rod Lurie`.

**Rationale:** This structural pattern leverages the fact that creators are often also directors. It's a strong indicator of deep involvement beyond other roles like acting.

### Pattern 3.2: Existing `actedIn` Relation

**Signal:** [Negative] — This pattern suggests the Head's role in the Tail entity is that of a performer, which is distinct from the foundational role implied by `created`.

**Confidence:** [Medium] — While an individual can both act in and create a film, it is less common. In the absence of other positive signals, an `actedIn` link makes `created` less likely.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, actedIn, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head's neighbor list contains the entry `actedIn -> {Tail}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Cars 2`): The `Owen Wilson` entity dictionary shows `actedIn -> Cars 2`. — Correct answer contrast: For the same query, the correct answer `The Royal Tenenbaums` does not have an `actedIn` edge from `Owen Wilson` in the provided graph data.

**Rationale:** The graph uses distinct relations for different roles in a creative production. The presence of a specific role like `actedIn` makes the more general `created` relation less probable, serving as a good negative heuristic.

### Pattern 3.3: Existing Familial Relation

**Signal:** [Negative] — The presence of a familial relation like `hasChild` or `isMarriedTo` indicates a personal relationship, which is semantically incompatible with the `created` relation.

**Confidence:** [High] — This is a definitive disqualifier. The graph uses separate, specific relations for family ties.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges in the graph.

**Verification Query:** Does an edge of type `hasChild`, `hasChild_inv`, or `isMarriedTo` exist between the Head and the Tail?

**Where to Check:** The Head entity's outgoing and incoming edges.

**Accept if:** An edge like `hasChild -> {Tail}` or `isMarriedTo -> {Tail}` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richard of York, 3rd Duke of York`): The `Henry VI of England` entity dictionary shows `hasChild -> Richard of York, 3rd Duke of York`. — Correct answer contrast: For the same query, the correct answer `Eton College` has no familial relations with `Henry VI of England`.

**Rationale:** This pattern prevents leakage from one semantic domain (family) into another (creation). It's a crucial rule for maintaining ontological correctness.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator Role vs. Performer Role

**Signal:** [Positive] — This pattern favors candidates where the Head's primary professional identity aligns with a creator role (writer, founder) over a performer role (actor, musician).

**Confidence:** [Medium] — This is a useful heuristic for resolving ambiguity, especially when structural signals are sparse, but it requires interpretation as many individuals have multiple roles.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Head's description, is their primary professional identity that of a writer, director, or founder, rather than a performer?

**Where to Apply:** The Head entity's description. This pattern is most useful when comparing multiple plausible candidates (e.g., several films) for a Head who is known for multiple roles (e.g., actor-writer).

**Accept if:** The Head's description emphasizes roles like "screenwriter," "playwright," "author," "filmmaker," or "monarch" (in a founding context), suggesting a primary role aligned with creation.

**Concrete Example:**
- For `[Positive]`: Principle: "The `created` relation for films most often refers to the writer or originator of the story." — Correct answer type: A query like (`Howard E. Koch`, `created`, ?) is highly plausible for film candidates because his description is "renowned American screenwriter and playwright." — Hard Negative contrast: For the query (`Owen Wilson`, `created`, ?), the hard negatives are films he is known for `actedIn`. While Wilson is also a writer, his prominent role as an actor makes the `created` relation less certain for a random film he's associated with compared to a dedicated screenwriter.

**Rationale:** This pattern applies real-world knowledge about creative industries. The `created` relation often points to the origin of the intellectual property (the script, the book), which is a different role than performing or directing. This helps disambiguate cases where an individual has multiple types of contributions across different projects.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with familial relations.       |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Always apply to disqualify candidates that are people.                     |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | When a Tail's description explicitly names the Head as a creator.          |
| 4    | 3.1        | [Positive] | [High]     | [Deterministic]   | When a `directed` edge co-exists, strongly suggesting creative control.    |
| 5    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | When an `actedIn` edge exists, suggesting a different, non-creator role.   |
| 6    | 2.1        | [Positive] | [High]     | [Semantic]        | As a general filter to ensure the candidate is a creatable entity type.    |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback or tie-breaker based on the Head's primary professional role. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.3, 2.3):** These are high-confidence, deterministic or near-deterministic negative filters that correctly identify semantically invalid candidates (family members, people). Applying them first drastically prunes the search space.
- **Rank 3 & 4 (2.2, 3.1):** These are the strongest positive signals. Direct textual attribution (2.2) and the structural co-occurrence of `directed` (3.1) are highly reliable indicators of the `created` relation.
- **Rank 5 (3.2):** This is a strong negative heuristic based on role differentiation. It is ranked below the primary positive signals because a person can be both an actor and a creator, but it's a reliable way to down-rank candidates.
- **Rank 6 (2.1):** This is a fundamental positive check on the candidate's type. It's ranked lower because most hard negatives in the samples are already of the correct type (e.g., film), making it less discriminative *among* top candidates, but it's essential for correctness.
- **Rank 7 (4.1):** This general knowledge pattern is the most interpretive and is best used as a fallback to weigh evidence when more concrete textual or structural signals are ambiguous or absent.