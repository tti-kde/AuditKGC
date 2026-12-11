# Relation Analysis: `directed_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a creative work (e.g., film, TV series), and the Tail is the person who directed that work. This is the inverse of the `directed` relation, meaning if `(Tail, directed, Head)` is true, then `(Head, directed_inv, Tail)` is also true.

---

## 2. Textual Patterns

### Pattern 2.1: Director Named in Work's Definition

**Signal:** [Positive] — The Head entity's own description explicitly names the Tail as the director, which is direct evidence.

**Confidence:** [High] — This is a direct textual statement of the fact being queried. It is highly reliable when present.

**Verification Type:** [Deterministic] — This pattern relies on a direct name match within the definition text.

**Verification Query:** Does the Head's definition text contain the phrase "directed by" followed by the Tail entity's name?

**Where to Look:** The definition text of the Head entity.

**Accept if:** The Head's definition contains a substring that literally matches "directed by [Tail's Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tony Richardson`): In the definition of `Look Back in Anger (film)`, the text states "...is a 1959 British drama film **directed by Tony Richardson**...".
- Hard Negative contrast: The definition does not mention any of the hard negatives (`John Osborne`, `Mary Ure`, `Michael Anderson (director)`, etc.) as being the director.

**Rationale:** This pattern captures cases where the relationship is explicitly documented in the description of the work itself. It is the most direct form of textual evidence possible and is therefore highly precise, though its coverage may be limited.

### Pattern 2.2: Candidate Is a Director

**Signal:** [Positive] — The relation requires the Tail to be a director, so candidates whose profession is "director" or "filmmaker" are plausible.

**Confidence:** [High] — This is a fundamental type constraint for the tail of this relation. While many candidates (including hard negatives) may satisfy this, it is essential for filtering out clearly incorrect types like actors or writers.

**Verification Type:** [Semantic] — This pattern requires interpreting the candidate's description to identify their profession, looking for keywords like "director" or "filmmaker".

**Verification Query:** Does the Tail's definition identify them as a "director" or "filmmaker"?

**Where to Look:** The definition text of the Tail candidate.

**Accept if:** The Tail's definition contains keywords such as "director" or "filmmaker".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Buzz Kulik`): "Buzz Kulik was an American film and television **director**..."
- Hard Negative contrast: `Mary Ure` (from Sample 3) is described as a "talented Scottish **actress**...". Her definition lacks any mention of directing, making her an unsuitable candidate. Similarly, `John Osborne` is a "playwright, screenwriter, and actor".

**Rationale:** This pattern enforces a strong semantic type constraint on the candidate. The director of a work must be a person whose role is a director. This is a necessary, though not sufficient, condition that effectively prunes many irrelevant candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is an Actor in the Work

**Signal:** [Negative] — An entity who is an actor in a work is a distinct role from the director, making it highly unlikely they are also the director (unless explicitly stated).

**Confidence:** [High] — The `actedIn_inv` relation represents a different and typically mutually exclusive role on a film production.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an `actedIn_inv` edge exist from the Head entity to the Tail candidate?

**Where to Check:** The existing edges between the Head and the Tail candidate.

**Accept if:** The graph contains the triple `(Head, actedIn_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Mary Ure`): For the query on `Look Back in Anger (film)`, the sample data shows an existing relation: `Existing relations with Head: [actedIn_inv]`.
- Correct answer contrast: For the same query, the correct answer `Tony Richardson` has no `actedIn_inv` edge with the Head.

**Rationale:** This pattern identifies candidates who have a known, different role in the creative work. An actor in a film is not the director, so this relationship serves as a strong disqualifier.

### Pattern 3.2: Candidate is a Proven Director

**Signal:** [Positive] — A candidate is more likely to be the director of the Head entity if they are known to have directed other works.

**Confidence:** [Medium] — The presence of outgoing `directed` edges confirms the candidate's role as a director, but it doesn't guarantee they directed this specific work. Graph incompleteness can also cause this signal to be absent for a valid director.

**Verification Type:** [Deterministic] — This pattern checks for the existence of any outgoing `directed` edge from the candidate.

**Verification Query:** Does the Tail candidate have at least one outgoing `directed` edge to any other entity?

**Where to Check:** The neighbor list of the Tail candidate entity.

**Accept if:** The Tail's neighbor list contains at least one `directed ->` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hrishikesh Mukherjee`): His neighbor list shows `- directed -> Abhimaan (1973 film)`, `- directed -> Chupke Chupke`, and others.
- Hard Negative contrast: `John Osborne` has `created` edges but no `directed` edges, indicating he is a creator (writer) but not a director. This pattern would not fire for him, correctly reducing his score.

**Rationale:** This pattern provides structural evidence that a candidate functions as a director within the knowledge graph. It reinforces the textual "is a director" pattern (2.2) and helps distinguish between directors and other creative roles like writers who might have `created` edges instead.

### Pattern 3.3: Candidate is the Creator of the Work

**Signal:** [Negative] — The `created` relation often refers to the writer of the source material (e.g., a novel or play), which is a different role from the film's director.

**Confidence:** [Low] — This is an ambiguous signal. While it often points to a non-director (writer), a director can sometimes also be credited as a creator. It is treated as a weak negative signal because it introduces a high-potential-for-confusion alternative.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge.

**Verification Query:** Does a `created_inv` edge exist from the Head entity to the Tail candidate?

**Where to Check:** The existing edges between the Head and the Tail candidate.

**Accept if:** The graph contains the triple `(Head, created_inv, Tail)`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`John Osborne`): For the query on `Look Back in Anger (film)`, the sample data shows `Existing relations with Head: [created_inv]`. Osborne wrote the play, but did not direct the film.
- Correct answer contrast: The correct answer for that query, `Tony Richardson`, does not have a `created_inv` link. The pattern correctly disfavors `John Osborne`. (Note: This pattern would incorrectly disfavor `Vinayan` in Sample 4, which is why its confidence is low and it should be ranked low).

**Rationale:** This pattern identifies candidates who are creators, a role that is often distinct from directing. In the context of film adaptations, the creator is typically the author of the source material. While a director can also be a creator, the presence of this edge more often points to a different person, making it a weak negative signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic and Industry Consistency

**Signal:** [Positive] — Directors often work within a specific national film industry (e.g., Hollywood, Bollywood, Malayalam cinema). A candidate whose professional context matches the work's context is more plausible.

**Confidence:** [Medium] — This is a strong heuristic, as directors frequently work within their primary industry. However, international co-productions and directors working abroad are common exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and entity descriptions, do the Head entity (the work) and the Tail candidate (the director) belong to the same national film industry or a plausible collaborative context (e.g., US director on a UK production)?

**Where to Apply:** The descriptions of the Head and Tail entities, looking for geographic indicators ("Indian filmmaker," "British drama," "American director") or industry-specific terms.

**Accept if:** The geographic or industry context of the Tail candidate is consistent with the context of the Head entity.

**Concrete Example:**
- For `[Positive]`: Principle: "Directors often work within a specific national cinema."
- Correct answer type: In Sample 2, the Head `Alaap` is an Indian film, and the correct Tail `Hrishikesh Mukherjee` is an "Indian film director". The contexts match.
- Hard Negative contrast: If a candidate were, for example, a French New Wave director, they would be an inconsistent and thus unlikely choice for directing a mainstream Bollywood film from the 1970s.

**Rationale:** This pattern uses domain knowledge about how the film industry is structured. It serves as a powerful semantic filter to assess the plausibility of a candidate, especially when multiple candidates are textually and structurally similar. It helps narrow the field to directors from the relevant cinematic tradition.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Positive | High       | Deterministic     | Always apply first; if it fires, the candidate is very likely correct.     |
| 2    | 3.1        | Negative | High       | Deterministic     | Always apply as a strong disqualifier for candidates who are actors.       |
| 3    | 2.2        | Positive | High       | Semantic          | Apply as a fundamental type check; candidates failing this are invalid.    |
| 4    | 3.2        | Positive | Medium     | Deterministic     | Use to provide structural confirmation that a candidate is a director.     |
| 5    | 4.1        | Positive | Medium     | Semantic          | Use as a broad filter to check for plausible industry/geographic matches.  |
| 6    | 3.3        | Negative | Low        | Deterministic     | Apply as a weak negative signal to down-rank creators who are not directors. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because it represents explicit textual evidence of the answer, making it the highest-precision signal.
- **Pattern 3.1** is ranked second as it is a high-precision negative rule. A competing, distinct role like an actor is a strong reason for disqualification.
- **Pattern 2.2** is ranked third because it enforces a mandatory semantic type constraint. A candidate *must* be a director. It is fundamental.
- **Pattern 3.2** is ranked fourth as it provides structural proof for the claim in 2.2. It's ranked below the textual check because graph data can be incomplete.
- **Pattern 4.1** is ranked fifth. It's a powerful semantic heuristic for pruning the candidate space to a plausible context (e.g., correct film industry), which is crucial when many candidates are directors.
- **Pattern 3.3** is ranked last because it is the most ambiguous. It's a low-confidence negative signal useful for breaking ties by down-ranking writers, but it can be incorrect and should be easily overridden by positive signals.