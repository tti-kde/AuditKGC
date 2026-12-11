# Relation Analysis: `actedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity (a film or TV show) had the Tail entity (a person) as a member of its cast.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Actor by Description

**Signal:** [Positive] — This is a fundamental requirement for the relation; the candidate must be a performer to have acted in a work.

**Confidence:** [High] — The description of a person is a primary source for their profession. If it states they are an actor/actress, they are a plausible candidate.

**Verification Type:** [Semantic] — This requires interpreting the description to identify roles like "actor," "actress," "comedian," or "performer."

**Verification Query:** Does the Tail's description contain keywords indicating they are a professional performer (e.g., "actor", "actress", "comedian")?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords such as "actor", "actress", "comedian", "performer", or phrases like "known for his/her roles in".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mark Wahlberg`): "Mark Wahlberg is a versatile **actor**, producer, and former rapper, known for his roles in films such as 'Boogie Nights,' 'The Departed,' and 'Ted.'" — Hard Negative contrast: The description for `Pat Conroy` is "...American **author** known for his novels...". He is not described as an actor.

**Rationale:** The `actedIn_inv` relation connects a work to a person who acted in it. Therefore, a fundamental check is whether the candidate is described as a performer. This pattern effectively filters out candidates whose profession is something other than acting, such as writers or directors.

### Pattern 2.2: Head's Description Mentions Tail

**Signal:** [Positive] — A film's description explicitly naming a cast member is direct, high-quality evidence.

**Confidence:** [High] — This is a direct textual confirmation of the relationship, akin to a citation.

**Verification Type:** [Deterministic] — This pattern checks for a literal string match of the Tail's name within the Head's description.

**Verification Query:** Does the Head's description contain the Tail's full entity name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains the name of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Robert Forster`): The description for `Cover Me Babe` states, "...starring George Maharis and **Robert Forster**." — Hard Negative contrast: The description for `Cover Me Babe` does not contain the names of hard negatives like `Clint Eastwood` or `Bill Maher`.

**Rationale:** The summary or description of a film or TV show often lists its principal cast members. Finding the candidate's name in the head entity's description is one of the strongest possible positive signals.

### Pattern 2.3: Tail is Non-Performer by Description

**Signal:** [Negative] — This pattern identifies candidates whose profession is explicitly non-performing, which makes them unlikely to be actors in the film.

**Confidence:** [High] — Hard negatives are frequently individuals involved in the film's creation (writing, directing) but not its cast. Explicitly identifying them as such is a strong negative signal.

**Verification Type:** [Semantic] — It requires identifying job titles that are typically not performance-based.

**Verification Query:** Does the Tail's description identify them with a non-performing role (e.g., "screenwriter", "director", "author") and lack any mention of a performing role?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords like "screenwriter", "director", "producer", or "author" AND does NOT contain keywords like "actor", "actress", or "performer".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Alfred Shaughnessy`): "Alfred Shaughnessy is a British television **screenwriter and producer**..." The description does not mention acting. — Correct answer contrast: The description for `Lionel Jeffries` (a correct answer for the same query) states he is an "**actor**, director, and screenwriter," so this negative pattern would not fire.

**Rationale:** This pattern is the inverse of 2.1 and is highly effective at disqualifying common hard negatives, which are often people credited on a film in a non-acting capacity.

### Pattern 2.4: Name Suffix "(actor)"

**Signal:** [Positive] — The suffix is an explicit, unambiguous annotation of the person's profession.

**Confidence:** [High] — This is a form of structured data embedded in the entity name itself, making it a very reliable signal.

**Verification Type:** [Deterministic] — This is a simple, literal check for a suffix in the entity's name string.

**Verification Query:** Does the Tail's name end with the string " (actor)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name string contains the suffix ` (actor)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`David Warner (actor)`): The entity name is literally "David Warner (actor)". — Hard Negative contrast: The name of hard negative `Michael Verhoeven` does not contain this suffix.

**Rationale:** In many KGs, suffixes like `(actor)` or `(screenwriter)` are used to disambiguate entities with the same name. The presence of `(actor)` is a very strong and precise signal that the person is a performer and thus a plausible candidate.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Non-Acting Role Edge

**Signal:** [Negative] — If the graph already states that a candidate is the creator or director of the work, it's a strong indicator that their primary role is not acting, making them a common type of hard negative.

**Confidence:** [Medium] — This is a strong negative heuristic, but exceptions exist (e.g., actor-directors like Clint Eastwood or Sam Peckinpah). However, it correctly identifies many hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does an edge of type `created_inv` or `directed_inv` exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The Head has an outgoing edge to the Tail with the relation `created_inv` or `directed_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Joe Dante`): The entity dictionary for `Small Soldiers` shows the edge: `- directed_inv -> \`Joe Dante\`` — Correct answer contrast: Correct answers for `Small Soldiers`, like `Kirsten Dunst` or `Denis Leary`, do not have a `directed_inv` or `created_inv` edge from the Head.

**Rationale:** This pattern leverages existing graph structure to identify candidates whose primary contribution to the work was in a non-acting capacity. While not universally true (actor-directors are an exception), it's a highly precise filter for a common class of hard negatives.

### Pattern 3.2: Prolific Actor

**Signal:** [Positive] — A candidate with many existing `actedIn` edges is a prolific actor, making them a more plausible candidate for any given film than someone with few or no acting credits.

**Confidence:** [Medium] — This is a strong heuristic for identifying professional actors, but it doesn't provide evidence for their involvement in the *specific* Head entity.

**Verification Type:** [Semantic] — "Many" is a relative threshold; a reasonable starting point is more than 5.

**Verification Query:** Does the Tail have more than 5 outgoing `actedIn` edges to other entities?

**Where to Check:** The Tail entity's neighbor list, specifically the count for the `actedIn` relation.

**Accept if:** The count of the Tail's outgoing `actedIn` edges is greater than 5.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bill Paxton`): The entity dictionary for `Bill Paxton` shows "Top relations: **actedIn(20)**". — Hard Negative contrast: The hard negative `Pat Conroy` has no `actedIn` edges listed; his top relation is `created(2)`.

**Rationale:** This structural pattern serves as a proxy for identifying established actors. Candidates who are already known to be actors (as evidenced by numerous `actedIn` edges) are more likely to be correct answers than those who are not. It complements textual patterns by using graph structure to establish professional identity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Compatibility

**Signal:** [Positive] — This pattern enforces the fundamental rule that actors act in creative works.

**Confidence:** [Low] — This is a broad, necessary condition, not a sufficient one. It helps filter out nonsensical candidates but doesn't distinguish between plausible actors. Its main role is as a fallback when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a creative work (like a film or TV show) and is the Tail a person known to be a performer?

**Where to Apply:** Entity names and descriptions, interpreted through the lens of general world knowledge.

**Accept if:** The Head is identifiable as a performance medium (film, TV show, play) and the Tail is identifiable as a person whose profession is acting/performing.

**Concrete Example:**
- For `[Positive]`: Principle: "The `actedIn_inv` relation connects a performance medium to a performer." — Correct answer type: For a query like `(The Perfect Storm (film), actedIn_inv, ?)` a candidate like `George Clooney` is a valid type, as he is a world-famous actor and `The Perfect Storm` is a well-known film. — Hard Negative contrast: A candidate like `Alfred Shaughnessy` is a person, but is known in the domain as a screenwriter, not an actor, making him a less compatible type for this relation.

**Rationale:** This pattern captures the core semantic and ontological constraints of the relation. It is most useful in cases with sparse data, where entity descriptions or graph connections are minimal (e.g., for the `Little Noises` sample), forcing reliance on general knowledge about what types of entities can participate in this relationship.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Positive] | [High]     | [Deterministic]   | Always apply first; this is direct textual evidence.                       |
| 2    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply early to filter candidates with a known non-acting role.             |
| 3    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply early to filter candidates described exclusively in non-acting roles. |
| 4    | 2.4        | [Positive] | [High]     | [Deterministic]   | High-precision check for an explicit `(actor)` tag in the name.            |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | Core check to confirm the candidate is a performer by their description.   |
| 6    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use as a structural heuristic to gauge if the candidate is a prolific actor. |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | Fallback when other textual/structural signals are weak or absent.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **P2.2** is ranked first because it represents direct, explicit textual evidence from the Head entity's description, making it the most precise positive signal.
- **P3.1** and **P2.3** are ranked next as they are highly precise negative filters that effectively prune common hard negatives (e.g., directors, writers). The structural pattern (3.1) is ranked slightly higher as graph facts are often more curated than free text.
- **P2.4** is ranked fourth as the `(actor)` suffix is a deterministic and highly reliable signal embedded directly in the entity's name.
- **P2.1** and **P3.2** are the core "is this person an actor?" checks, based on description and graph structure, respectively. They are powerful and have broad coverage but are less specific than the patterns above them.
- **P4.1** is ranked last as it is the most general principle. It is essential for basic sanity-checking and for cases with sparse data, but it has the lowest discriminative power among plausible candidates.