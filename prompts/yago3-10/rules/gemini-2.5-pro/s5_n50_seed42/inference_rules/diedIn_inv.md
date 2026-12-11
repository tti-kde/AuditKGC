# Relation Analysis: `diedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location where the Tail, a person, died. This is the inverse of the `diedIn` relation, so `(Head, diedIn_inv, Tail)` is equivalent to `(Tail, diedIn, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Mention of Death

**Signal:** [Positive] — The description explicitly states the person is deceased, which is a necessary precondition for the `diedIn` relation.

**Confidence:** [High] — A direct mention of death is a very strong and reliable signal, even if it doesn't specify the location.

**Verification Type:** [Semantic] — This requires interpreting phrases related to death, not just matching a single keyword.

**Verification Query:** Does the Tail's description contain a phrase that indicates the person is deceased (e.g., "until his death", "died in")?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains phrases like "until his death", "died on", or similar constructs confirming the person is no longer alive.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Francesco III d'Este, Duke of Modena`): "...ruled as Duke of Modena and Reggio from 1737 until his death in 1780." — Hard Negative contrast: The description for `Gian Galeazzo Visconti` ("powerful Italian nobleman and ruler of Milan during the 14th century...") does not contain any mention of his death.

**Rationale:** This pattern directly confirms the most important prerequisite for this relation: that the person is deceased. While it is a sparse signal, its presence is highly indicative that the candidate is valid in principle, separating them from candidates who are likely still alive.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Geographic or Institutional Context

**Signal:** [Positive] — This pattern indicates the person had a documented, strong connection to the location (or an institution within it), making it a plausible place of death.

**Confidence:** [Medium] — This establishes a plausible link based on recorded facts in the graph, which is a stronger signal than general affinity, but it does not confirm death. It appears in both correct answers and some hard negatives, but its absence makes a candidate less likely.

**Verification Type:** [Semantic] — The specific relations can vary but semantically connect a person to a place (e.g., `isAffiliatedTo`, `isCitizenOf`, `graduatedFrom`).

**Verification Query:** Do the Head and Tail share a common neighbor entity `N`, where the path from the Head to `N` is a location-based relation (like `isLocatedIn` or `isLocatedIn_inv`) and the path from the Tail to `N` is a life-event relation (like `isAffiliatedTo`, `playsFor`, `isCitizenOf`, `graduatedFrom`)?

**Where to Check:** The 1-hop neighbors of both the Head and Tail entities.

**Accept if:** A common neighbor `N` exists that connects the Head (location) and Tail (person) through plausible linking relations.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bigode` for head `Belo Horizonte`): `Belo Horizonte` is linked to `Clube Atlético Mineiro` via `isLocatedIn_inv`, and `Bigode` is linked to the same club via `isAffiliatedTo`.
  - `Belo Horizonte`: `- isLocatedIn_inv -> \`\_\_Clube Atlético Mineiro\``
  - `Bigode`: `- isAffiliatedTo -> \`\_\_Clube Atlético Mineiro\``
- Hard Negative contrast: For the same query, the hard negative `Jorge Furtado` has no neighbors in common with `Belo Horizonte`, indicating a lack of a strong, documented connection to the city within the graph.

**Rationale:** This pattern identifies candidates who have a documented history with the location in question, such as being a citizen of the country, playing for a local team, or attending a local university. This establishes a concrete, non-trivial link that makes them more plausible candidates than individuals with no such connection.

### Pattern 3.2: Presence of `livesIn` Edge

**Signal:** [Negative] — The `livesIn` relation implies the person is currently alive, which is mutually exclusive with having a `diedIn` location.

**Confidence:** [High] — The semantics of `livesIn` are fundamentally incompatible with being deceased. This is a strong disqualifying signal.

**Verification Type:** [Deterministic] — This is a simple check for the existence of a specific edge type.

**Verification Query:** Does the Tail have an outgoing `livesIn` edge?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** The Tail's neighbor list includes a `livesIn -> [Location]` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Scott Walker (politician)`): `- livesIn -> \`\_\_Wauwatosa, Wisconsin\`` — The presence of this edge indicates he is alive, thus he cannot be a correct answer for `diedIn_inv`.
- Correct answer contrast: None of the correct answers, such as `Monte Blue` or `Maureen Stapleton`, have a `livesIn` edge in their neighbor list.

**Rationale:** A person cannot simultaneously be living in a place and have died. The `livesIn` relation is strong evidence that the person is considered alive within the knowledge graph's scope, making them an invalid candidate for any `diedIn` relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Historical Figure Inference

**Signal:** [Positive] — Identifying a candidate as a historical figure makes them a valid candidate for being deceased, a necessary precondition for the `diedIn` relation.

**Confidence:** [Medium] — This is a reliable way to infer that a person is deceased, but it does not link them to the specific location. It is useful for filtering out contemporary, living individuals when explicit graph signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name or description contain indicators that they belong to a historical period inconsistent with being alive today (e.g., titles like "Duke of...", professions like "silent film star", or dates/events from more than ~120 years ago)?

**Where to Apply:** The Tail's name and description, using general knowledge about history and human lifespans.

**Accept if:** The candidate is described in a context that places their main activity period well in the past (e.g., 18th-century ruler, silent film era actor).

**Concrete Example:**
- For `[Positive]`: Principle: "Individuals whose primary era of activity was more than a century ago are deceased." — Correct answer type: `Monte Blue` is described as a "silent film star." The silent film era ended in the late 1920s, so he is certainly deceased. — Hard Negative contrast: `Dave Eggers` is an author of "contemporary literature" and `Scott Walker (politician)` served as governor in the 2010s; these are contemporary figures who are likely alive.

**Rationale:** This pattern uses world knowledge about history and lifespans to determine if a person could plausibly be deceased. This is critical when textual tense is ambiguous (e.g., "historical present") and structural signals like `livesIn` are missing. It helps satisfy the "is deceased" precondition for the `diedIn` relation.

### Pattern 4.2: Professional/Geographic Affinity

**Signal:** [Positive] — A person's profession or nationality can create a strong, implicit link to a location, making it a plausible place of death even without an explicit graph connection.

**Confidence:** [Low] — This is a highly inferential heuristic that serves as a fallback when other signals are absent. Its low confidence reflects the weak nature of the connection.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is there a strong affinity between the Tail's profession or nationality and the Head location?

**Where to Apply:** The Head and Tail entity names and descriptions, reasoning about real-world connections.

**Accept if:** The Tail's profession or nationality is strongly associated with the Head's country or region (e.g., a Brazilian football coach and a major Brazilian city).

**Concrete Example:**
- For `[Positive]`: Principle: "People often live and die in locations relevant to their career or country of origin." — Correct answer type: `Telê Santana` is a "legendary Brazilian football coach," and the Head, `Belo Horizonte`, is a major city in Brazil with prominent football clubs. The shared nationality and professional context create a plausible link. — Hard Negative contrast: For the query head `Milwaukee`, the candidate `A. Merritt` (American author) has no special affinity for the city beyond being from the same country, making the link much weaker than the Brazil-specific example.

**Rationale:** This pattern captures real-world context that may not be encoded in the graph. For example, a person's career or nationality can make certain locations far more plausible as a place of death than others. It provides a soft signal of plausibility when more direct evidence is unavailable.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates who are known to be alive.     |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when a candidate's description explicitly mentions their death.      |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply to infer a candidate is deceased based on their historical context.    |
| 4    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Apply when a concrete graph path connects the person and location.         |
| 5    | 4.2        | [Positive] | [Low]      | [Semantic]        | Apply as a fallback to assess plausibility based on general world knowledge. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-confidence, deterministic negative filter. Identifying a candidate as living (`livesIn` edge) immediately and reliably disqualifies them, making it the most efficient first check.
- **Pattern 2.1** is ranked second because it provides explicit, high-confidence textual evidence ("until his death") that the person is deceased, satisfying a key precondition. It is ranked below 3.2 only because it is a positive signal and less common.
- **Pattern 4.1** is ranked third as it provides a reliable, general-knowledge-based method to infer a candidate is deceased (e.g., a "silent film star"). This is a crucial step when explicit textual or structural signals about being alive/dead are missing.
- **Pattern 3.1** is ranked fourth. It identifies a concrete, structural link between the person and the location. While this connection is a good positive signal, it's ranked below patterns that establish the "deceased" precondition, as many living people also have such links (e.g., `Scott Walker`).
- **Pattern 4.2** is ranked last because it is the most subjective and lowest-confidence signal. It relies on broad, implicit reasoning about real-world affinities and should only be used to find a plausible link when all more concrete patterns have failed to provide a signal.