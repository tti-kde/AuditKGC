# Relation Analysis: `diedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) passed away in the Tail entity (a geographic location).

---

## 2. Textual Patterns

### Pattern 2.1: Professional Hub Match

**Signal:** [Positive] — This is a positive signal because people in certain professions often congregate, live, and ultimately die in cities that are global or national centers for that profession.

**Confidence:** [Medium] — This is a strong indicator when explicit structural links are missing, but it relies on semantic interpretation of descriptions and is not universally applicable to all professions.

**Verification Type:** [Semantic] — This requires interpreting the professional role of the Head and the industrial/cultural identity of the Tail from their descriptions, which is not a literal string match.

**Verification Query:** Does the Head's description mention a profession, and does the Tail's description mention being a center for that same professional industry (e.g., entertainment, politics, finance)?

**Where to Look:** The entity descriptions for both the Head and the Tail.

**Accept if:** The Head's description identifies them as part of a specific industry (e.g., "actress"), and the Tail's description identifies it as a hub for that industry (e.g., "entertainment industry").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Los Angeles` for head `Mildred Harris`): "Los Angeles is a sprawling metropolis located in Southern California, known for its diverse population, **entertainment industry**..." — Hard Negative contrast: The description for `Philadelphia` mentions "historic city", "cultural heritage", and "culinary scenes", but lacks any mention of the entertainment industry, making the link to the actress `Mildred Harris` weaker.

**Rationale:** This pattern captures the real-world tendency for individuals to live and die in locations central to their careers, especially in fields like entertainment or politics. It is particularly useful for cases like Sample 3 (`Mildred Harris`) and Sample 5 (`Cochin Haneefa`) where direct structural links are absent in the provided data.

---

## 3. Structural Patterns

### Pattern 3.1: Birthplace Exclusion

**Signal:** [Negative] — This is a negative signal because a person's birthplace is a very common hard negative candidate, and people often move away from their birthplace over their lifetime.

**Confidence:** [High] — Across the samples, the `wasBornIn` location consistently appears as a hard negative, making this a reliable filter to down-rank or exclude candidates.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge type between the Head and the Tail.

**Verification Query:** Does the Head have a `wasBornIn` edge pointing to the Tail?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** An edge `(Head, wasBornIn, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Boston` for head `Arthur Woods`): `wasBornIn -> Boston` — Correct answer contrast: The correct answer, `Washington, D.C.`, has no `wasBornIn` relationship with `Arthur Woods`. This pattern correctly identifies hard negatives in samples 1, 3, 4, and 5.

**Rationale:** This pattern is highly effective because people frequently move for education, work, or retirement. The birthplace is often a location from their distant past, not their final location. This provides a strong, precise signal to disqualify otherwise plausible-seeming candidates.

### Pattern 3.2: Shared Affiliation Location

**Signal:** [Positive] — This is a positive signal because it indicates a direct, tangible connection between the person's life (their work, affiliations) and the candidate location.

**Confidence:** [High] — This pattern is based on a concrete 2-hop path through a shared entity, which is a very strong indicator of a meaningful relationship. It is more precise than simply sharing a broader context like a country.

**Verification Type:** [Deterministic] — This pattern checks for a specific graph structure involving a common neighbor and predefined relation types.

**Verification Query:** Does the Head have an outgoing `worksAt`, `playsFor`, or `isAffiliatedTo` edge to an entity that is also a neighbor of the Tail?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail.

**Accept if:** The Head and Tail share a common neighbor, where the path is `Head -> [worksAt|playsFor|isAffiliatedTo] -> Common_Neighbor <- [isLocatedIn_inv|hasCapital_inv] <- Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Casablanca` for head `Zakaria Zerouali`): `Zakaria Zerouali`: `- playsFor -> \`Raja Casablanca\`` and `Casablanca`: `- isLocatedIn_inv -> \`Raja Casablanca\`` — Hard Negative contrast: The hard negative `Rabat` has no common neighbors with `Zakaria Zerouali`, so this structural path does not exist.

**Rationale:** This pattern formalizes the strong intuition that a person is likely to die in a city that hosts an institution they were closely affiliated with, such as their employer, political party, or sports team. It is one of the most precise positive signals available.

### Pattern 3.3: Shared Country Context

**Signal:** [Positive] — This is a positive signal because people are most likely to die within their country of citizenship or primary residence.

**Confidence:** [Medium] — While a strong heuristic, it is less precise than a shared affiliation (Pattern 3.2) because a country contains many cities. It is most useful for pruning candidates from entirely different countries.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path through a shared country entity.

**Verification Query:** Does the Head have an `isCitizenOf` edge to a country entity that the Tail has an `isLocatedIn` edge to?

**Where to Check:** The outgoing edges from the Head and the Tail.

**Accept if:** A path `Head -> isCitizenOf -> Country <- isLocatedIn <- Tail` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich` for head `Wolfgang Pauli`): `Wolfgang Pauli`: `- isCitizenOf -> \`Switzerland\`` and `Zürich`: `- isLocatedIn -> \`Switzerland\`` — Hard Negative contrast: The hard negative `Munich` is located in Germany. `Wolfgang Pauli` is a citizen of Austria and Switzerland, but not Germany, so this path does not exist for `Munich`.

**Rationale:** This pattern serves as a valuable "sanity check." It establishes a baseline geographic plausibility. If a person is a citizen of a certain country, candidate cities within that country are more likely to be correct than those outside of it, all else being equal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Major Metropolis Principle

**Signal:** [Positive] — This is a positive signal because major cities often have concentrations of specialized resources (like advanced healthcare) or are the culmination of a person's life and career, making them a likely final location.

**Confidence:** [Low] — This is a soft heuristic and not a deterministic rule. It is best used as a tie-breaker or when more concrete textual or structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a significantly larger or more prominent national/regional metropolis compared to other candidates, particularly the Head's birthplace?

**Where to Apply:** This reasoning applies when comparing a major city candidate against smaller regional towns or the Head's birthplace, especially when the Head is a notable figure.

**Accept if:** The Tail is a major metropolitan center known for advanced infrastructure (e.g., healthcare, industry), and this status provides a plausible reason for the person to be there at the end of their life, especially if other candidates are smaller or less developed.

**Concrete Example:**
- For `[Positive]`: Principle: "Notable individuals often spend their final years or receive end-of-life care in major metropolitan centers." — Correct answer type: For `Cochin Haneefa`, `Chennai` is a major South Indian metropolis and a hub for both the film industry and advanced medical facilities. — Hard Negative contrast: His birthplace, `Kochi`, and other candidates like `Thrissur` are smaller cities. While they have film industry connections, `Chennai`'s status as a primary hub and major metropolis makes it a more plausible location for a famous actor's end-of-life care.

**Rationale:** This pattern provides a logical fallback for cases where the KG data is sparse (e.g., Samples 3 and 5). It uses common-sense reasoning about why a person might be in a particular city at the end of their life, considering factors like access to services or the gravitational pull of cultural and economic centers.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out the Head's birthplace.                    |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | When a candidate shares a specific institutional neighbor with the Head.   |
| 3    | 2.1        | [Positive] | [Medium]   | [Semantic]        | When structural links are missing but descriptions show a professional link. |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | As a general check for geographic plausibility (shared country).           |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback or tie-breaker, favoring major metropolitan areas.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative filter that reliably removes common hard negatives, significantly narrowing the search space.
- **Pattern 3.2** is ranked second as it is the most precise positive signal. A 2-hop path through a shared, specific institution is extremely strong evidence.
- **Pattern 2.1** is ranked third. It captures a similar "professional connection" idea as 3.2 but operates on semantic text, making it slightly less precise but essential for cases where the graph structure is incomplete.
- **Pattern 3.3** is ranked fourth. It provides a useful, but less specific, positive signal than the affiliation-based patterns. Sharing a country is weaker evidence than sharing an employer.
- **Pattern 4.1** is ranked last as it is the most general and least precise heuristic. It should only be used for tie-breaking or when no other signals are present.