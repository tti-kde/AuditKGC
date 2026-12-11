# Relation Analysis: `directed`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person, typically a filmmaker) was the director of the Tail entity (a creative work, typically a film).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Confirms Director

**Signal:** [Positive] — The Tail entity's own description explicitly names the Head as the director, which is the strongest form of textual confirmation.

**Confidence:** [High] — This pattern relies on a direct, unambiguous statement within the entity's definition, making it highly reliable when present.

**Verification Type:** [Semantic] — This requires matching the Head's name within the Tail's definition text, which may involve variations or abbreviations.

**Verification Query:** Does the Tail's definition contain the phrase "directed by" followed by the Head's name?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The Tail's definition contains a phrase like "directed by [Head entity name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Meet Dave`): "Meet Dave is a 2008 science fiction comedy film directed by Brian Robbins, starring Eddie Murphy as the titular character..." — Hard Negative contrast: The definition for `Camp Cucamonga` does not contain the phrase "directed by Brian Robbins".

**Rationale:** An entity's description is a primary source of its core attributes. If the description of a film explicitly names its director, this information is very likely to be accurate and is a direct confirmation of the `directed` relationship.

### Pattern 2.2: Candidate is Not a Film or TV Production

**Signal:** [Negative] — This pattern identifies candidates that are of an incorrect semantic type to be the object of a `directed` relation.

**Confidence:** [High] — The `directed` relation in this context applies specifically to creative works like films. Entities like universities, companies, or books are categorically incorrect.

**Verification Type:** [Semantic] — This requires interpreting the Tail's definition to determine its fundamental type (e.g., university, company, person).

**Verification Query:** Does the Tail's definition describe it as something other than a film, TV show, or similar creative work?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The definition clearly identifies the entity as a type that cannot be "directed," such as a university, person, location, or company.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`New York University`): "New York University is a prestigious private research university located in New York City..." — Correct answer contrast: The definition for `Tower of Terror (film)` identifies it as a "made-for-TV movie," which is a correct entity type.

**Rationale:** This pattern enforces a strong type constraint on the tail of the relation. A director directs a film, not a university or a person. This is a fundamental check that can quickly eliminate many nonsensical candidates.

### Pattern 2.3: Head Definition Confirms Directing Tail

**Signal:** [Positive] — The Head's biographical description explicitly lists the Tail as one of the films they directed.

**Confidence:** [Medium] — This is a strong signal when present, but director biographies are often not exhaustive and may only list their most famous works, leading to low coverage.

**Verification Type:** [Semantic] — Requires matching the Tail's name within the Head's definition text.

**Verification Query:** Does the Head's definition mention directing the Tail entity by name?

**Where to Look:** The definition text of the Head entity.

**Accept if:** The Head's definition contains a phrase like "directed [Tail entity name]" or lists the Tail entity in a list of directed works.

**Concrete Example:**
- For `[Positive]`: Correct answer (`What's New Pussycat?`): The description for `Clive Donner` states he is "known for his work in the 1960s and 1970s, including films such as "What's New Pussycat?"..." — Hard Negative contrast: The description for `Clive Donner` does not mention `Scrooge (1951 film)`.

**Rationale:** Similar to Pattern 2.1, this is a direct confirmation of the relationship from a primary text source. It is ranked lower only because director bios are less likely to be complete than a film's primary metadata, making the signal less frequently available.

---

## 3. Structural Patterns

### Pattern 3.1: Film Directed by Someone Else

**Signal:** [Negative] — The graph explicitly states that the Tail entity was directed by a different person, which is a strong disqualifier.

**Confidence:** [High] — This pattern identifies a direct contradiction. A film typically has a limited number of directors, so if the graph already records a different director, the Head is very unlikely to also be a director.

**Verification Type:** [Deterministic] — This involves a simple check for a specific edge type (`directed_inv`) pointing to a different entity.

**Verification Query:** Does the Tail have an incoming `directed_inv` edge from an entity that is not the Head?

**Where to Check:** The neighbor list of the Tail entity for `directed_inv` edges.

**Accept if:** An edge `(Tail, directed_inv, P)` exists, where the entity `P` is not the same as the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Flying Elephants`): The neighbors for `Flying Elephants` include `- directed_inv -> \`Frank Butler (writer)\``. Since `Frank Butler (writer)` is not `George Marshall (director)`, this pattern fires. — Correct answer contrast: Correct answers like `Advance to the Rear` do not have a `directed_inv` edge pointing to someone other than `George Marshall (director)`.

**Rationale:** This is a powerful and highly precise negative pattern that leverages the uniqueness constraint of the director role. If the correct director is already in the graph, any other candidate is almost certainly wrong.

### Pattern 3.2: Head Acted In Candidate Film

**Signal:** [Negative] — The Head is an actor in the candidate film, which suggests a different primary role. For individuals who are both actors and directors, this often points to a film they acted in but did not direct.

**Confidence:** [Medium] — This is a useful heuristic, as many hard negatives are films where the director had a different role (e.g., actor). However, it fails for prolific actor-directors who perform both roles in the same film (e.g., Bruce Lee), so it is not a definitive disqualifier.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an edge in the graph.

**Verification Query:** Does an `(Head, actedIn, Tail)` edge exist in the graph?

**Where to Check:** The neighbor list of the Head entity for an outgoing `actedIn` edge to the Tail.

**Accept if:** The edge `(Head, actedIn, Tail)` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`I'm No Angel`): The neighbors for `Gregory Ratoff` include `- actedIn -> \`I'm No Angel\``. — Correct answer contrast: The neighbors for `Gregory Ratoff` do not show an `actedIn` edge to the correct answer `Song of Russia`.

**Rationale:** This pattern captures a common source of confusion. When a person is both an actor and a director, they often act in far more films than they direct. Therefore, evidence of an `actedIn` role, in the absence of stronger positive signals for `directed`, is evidence against the `directed` relation.

### Pattern 3.3: Head Created Candidate Film

**Signal:** [Positive] — The Head is listed as a creator (e.g., writer) of the Tail film, which indicates a deep creative involvement that often co-occurs with directing.

**Confidence:** [Medium] — This is a good indicator of a strong connection, as creators/writers sometimes also direct their own work. However, "created" is a broader term and does not guarantee a directing role, as seen in cases where the creator is not the director.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an edge in the graph.

**Verification Query:** Does an `(Head, created, Tail)` edge exist in the graph?

**Where to Check:** The neighbor list of the Head entity for an outgoing `created` edge to the Tail.

**Accept if:** The edge `(Head, created, Tail)` is present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Game of Death`): The neighbors for `Bruce Lee` include `- created -> \`Game of Death\``. — Hard Negative contrast: The neighbors for `Bruce Lee` do not show a `created` edge to the hard negative `Heart of Dragon`.

**Rationale:** The `created` relation signifies a foundational role in the film's genesis. While distinct from directing, the roles are often held by the same person (e.g., writer-director). Its presence increases the likelihood that the Head also directed the film, especially for auteurs.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The combination of textual and structural patterns provides strong, verifiable signals for this relation. Textual patterns (2.1, 2.2) confirm the director's name and the entity type, while structural patterns (3.1, 3.2, 3.3) effectively use existing graph relations to either disqualify candidates or provide positive evidence. These KG-observable signals are sufficient, and general knowledge reasoning beyond type-checking is not required to achieve high accuracy.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively reject candidates known to be directed by someone else. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Always apply to reject candidates of the wrong semantic type (e.g., not a film). |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply to find high-confidence candidates confirmed by their own description. |
| 4    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Use as a strong negative signal when a different role (actor) is specified.      |
| 5    | 2.3        | [Positive] | [Medium]   | [Semantic]        | Use to find candidates mentioned in the director's own biography.           |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a final positive signal if the Head is also credited as a creator.  |

**Application order:** Apply patterns top-down. The top two patterns are high-precision negative filters to quickly reduce the candidate space. Pattern 2.1 is the most reliable positive signal. The lower-ranked patterns (3.2, 2.3, 3.3) serve as medium-confidence heuristics to score remaining candidates when the top patterns do not fire.

**Priority rationale:**

- **Pattern 3.1 (Film Directed by Someone Else)** is ranked first because it leverages explicit, contradictory facts in the graph (`directed_inv`) and is the most precise disqualifier.
- **Pattern 2.2 (Candidate is Not a Film)** is ranked second. It is also a high-precision disqualifier based on fundamental type constraints, which is a prerequisite for the relation to be valid.
- **Pattern 2.1 (Tail Definition Confirms Director)** is the highest-ranked positive pattern because a film's description explicitly naming its director is the most direct and reliable textual evidence available.
- **Pattern 3.2 (Head Acted In Candidate Film)** is a medium-confidence negative pattern. It's ranked below the high-confidence patterns because it has known exceptions but is effective at pruning a common class of hard negatives.
- **Pattern 2.3 (Head Definition Confirms Directing Tail)** is ranked next. It's a good positive signal but is less comprehensive than checking the tail's definition (2.1), making it a secondary confirmation.
- **Pattern 3.3 (Head Created Candidate Film)** is ranked last. It provides a positive signal of deep involvement, but the `created` relation is broader than `directed` and less discriminative than the other patterns. It's best used to slightly increase the score of a candidate.