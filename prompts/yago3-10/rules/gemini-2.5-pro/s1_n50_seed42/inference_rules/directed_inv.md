# Relation Analysis: `directed_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a creative work (e.g., a film), and the Tail is the person who directed that work.

---

## 2. Textual Patterns

### Pattern 2.1: Director Named in Work's Description

**Signal:** [Positive] — The Head's description explicitly states the director's name, which is the strongest possible textual evidence.

**Confidence:** [High] — This is a direct, unambiguous statement of the relationship.

**Verification Type:** [Deterministic] — This pattern relies on a specific and literal phrase match.

**Verification Query:** Does the Head's description contain the phrase "directed by" immediately followed by the Tail's name?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains the substring "directed by {Tail_name}".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Roland Emmerich`): "The Day After Tomorrow is a 2004 American science fiction disaster film directed by Roland Emmerich..." — Hard Negative contrast: The description does not contain "directed by Roger Young (director)" or any other hard negative's name.

**Rationale:** The description of a creative work often includes credits for key roles like the director. When present, this information is highly reliable.

### Pattern 2.2: Candidate's Profession is Director

**Signal:** [Positive] — This pattern verifies that the candidate has the correct professional role (director) to be eligible for this relationship.

**Confidence:** [Medium] — This is a necessary but not sufficient condition. It helps filter out candidates with incorrect roles (like actors) but does not distinguish between multiple director candidates.

**Verification Type:** [Semantic] — The term "director" can appear in various contexts, requiring interpretation.

**Verification Query:** Does the Tail's name or description contain the word "director"?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains the suffix "(director)" OR its description contains the word "director".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Roland Emmerich`): "Roland Emmerich is a German film director..." — Hard Negative contrast: The description for `Sela Ward` states she is an "American actress," which does not match. This pattern correctly filters out actors but not other directors like `Roger Young (director)`.

**Rationale:** Only individuals who are directors can direct a film. This pattern serves as a fundamental type-check, eliminating many irrelevant candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurring `created_inv` Edge

**Signal:** [Positive] — The presence of a `created_inv` edge strongly suggests the candidate had a primary creative role, which often overlaps with directing.

**Confidence:** [High] — In the context of films, the director is frequently also credited as a creator or producer. This is a strong structural correlate.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Head have a `created_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An edge of the form `(Head, created_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Roland Emmerich`): The sample data shows `Existing relations with Head: [created_inv]`. The Entity Dictionary for `The Day After Tomorrow` confirms this with the edge: `- created_inv -> \`Roland Emmerich\``. — Hard Negative contrast: The hard negatives do not have this relationship. For instance, `Sela Ward` has an `actedIn_inv` edge, and `Roger Young (director)` has no direct edges from the Head.

**Rationale:** The roles of "creator" and "director" are often held by the same person for a given film. This structural co-occurrence is a highly reliable proxy for the `directed_inv` relation.

### Pattern 3.2: Disqualifying `actedIn_inv` Edge

**Signal:** [Negative] — A candidate who acted in the film is almost never also the director, making this a strong disqualifying signal.

**Confidence:** [High] — The roles of actor and director are typically distinct for a given project. Finding an `actedIn_inv` edge is a reliable indicator that the candidate is not the director.

**Verification Type:** [Deterministic] — This pattern checks for a specific, observable edge that indicates a conflicting role.

**Verification Query:** Does the Head have an `actedIn_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An edge of the form `(Head, actedIn_inv, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Sela Ward`): The sample data shows `Existing relations with Head: [actedIn_inv]`. The Entity Dictionary for `The Day After Tomorrow` confirms this with the edge: `- actedIn_inv -> \`Sela Ward\``. — Correct answer contrast: The correct answer, `Roland Emmerich`, does not have an `actedIn_inv` edge from the Head.

**Rationale:** This pattern leverages role exclusion. If the graph states a person acted in a film, it is strong evidence they did not direct it, effectively pruning the search space.

### Pattern 3.3: Candidate Has Outgoing `directed` Edges

**Signal:** [Positive] — This pattern structurally confirms that the candidate is a director by observing that they have directed other works.

**Confidence:** [Medium] — Similar to the textual pattern 2.2, this confirms the candidate's role but does not prove they directed this specific Head entity. It's a good filter.

**Verification Type:** [Deterministic] — This pattern checks for the existence of at least one edge of a specific type.

**Verification Query:** Does the Tail have at least one outgoing `directed` edge to any entity?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail's neighbor list contains one or more `directed` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Roland Emmerich`): `- directed -> \`Stargate (film)\`` (and many others). — Hard Negative contrast: The entity `Sela Ward` has no outgoing `directed` edges; her neighbors are connected via `actedIn`, `isMarriedTo`, etc.

**Rationale:** This pattern provides structural evidence of the candidate's profession. A person with a history of directing is a plausible candidate, whereas a person with no such history (e.g., an actor) is not.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Thematic and Genre Consistency

**Signal:** [Positive] — This pattern leverages domain knowledge that directors often specialize in or are known for particular genres, which should align with the genre of the film in question.

**Confidence:** [Medium] — While not universally true, genre specialization is a strong heuristic for distinguishing between multiple plausible director candidates when more direct evidence is unavailable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of film, does the Tail (a director) have a known specialization or filmography that aligns with the genre of the Head (a film)?

**Where to Apply:** Compare the genre mentioned in the Head's description (e.g., "science fiction disaster film") with the specialization mentioned in the Tail's description (e.g., "known for... science fiction and disaster film genres").

**Accept if:** The Tail's described specialization or body of work thematically matches the genre of the Head entity.

**Concrete Example:**
- For `[Positive]`: Principle: "Directors often have a signature style or specialize in specific film genres." — Correct answer type: `Roland Emmerich` is described as being "known for his work in the science fiction and disaster film genres," which is a perfect match for `The Day After Tomorrow`, a "science fiction disaster film." — Hard Negative contrast: `Roger Young (director)` is known for "historical dramas and biblical epics," a genre that does not align with the Head entity, making him an unlikely candidate.

**Rationale:** This pattern provides a crucial tie-breaker when multiple candidates are directors. It moves beyond simple role-checking to semantic matching, reflecting how a human expert would reason about the problem. It is especially useful when textual mentions (2.1) or strong structural correlates (3.1) are missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a direct mention in the description is definitive.     |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply when 2.1 fails; a `created_inv` edge is a very strong structural signal. |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply to all candidates to prune those with conflicting roles (e.g., actors). |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use to differentiate between multiple director candidates based on genre.      |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use as a general filter to confirm the candidate's role is "director".     |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a structural filter to confirm the candidate has a history of directing. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it represents direct, explicit textual evidence of the relationship, making it the most precise signal available.
- **Pattern 3.1** is ranked second as it identifies a very strong structural correlate (`created_inv`). While not as direct as a textual mention, it's highly reliable.
- **Pattern 3.2** is ranked third. As a high-confidence negative pattern, it is extremely effective at pruning the search space by eliminating candidates with conflicting roles.
- **Pattern 4.1** is ranked fourth because it provides the necessary semantic reasoning to distinguish between multiple plausible candidates (i.e., several directors), which lower-ranked patterns cannot do.
- **Patterns 2.2 and 3.3** are ranked last. They are valuable for basic type-checking (ensuring the candidate is a director) but have low precision for identifying the *correct* director among several options. They establish plausibility rather than confirming the specific fact.