# Relation Analysis: `wasBornIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) was born in the Tail entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Location

**Signal:** [Positive] — This is a fundamental type constraint for the relation; the object of `wasBornIn` must be a location.

**Confidence:** [High] — A person can only be born in a geographical place. This is a necessary condition.

**Verification Type:** [Semantic] — We are checking for the concept of a location, which can be expressed in many ways, not just a fixed set of keywords.

**Verification Query:** Does the Tail's name or definition indicate it is a geographical location (e.g., city, town, country)?

**Where to Look:** The Tail entity's definition and name.

**Accept if:** The definition contains keywords like "city", "town", "capital", "country", "state", "port", or the name itself is a known type of location.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cetinje`): "Cetinje is a historic **town** located in Montenegro..." — Hard Negative contrast: This pattern is not discriminative for the given hard negatives as they are all locations (e.g., `Marseille` is a "port **city**"). However, it would correctly filter out a candidate that is a person or an organization.

**Rationale:** This pattern establishes the basic ontological constraint for the tail of the `wasBornIn` relation. While it doesn't distinguish between plausible location candidates, it is a critical first-pass filter to ensure type correctness.

---

## 3. Structural Patterns

### Pattern 3.1: Competing `diedIn` Relation

**Signal:** [Negative] — The existence of a `diedIn` link to the candidate location makes it highly unlikely to also be the (missing) `wasBornIn` location.

**Confidence:** [High] — While not impossible for a person to die where they were born, in knowledge graphs these are typically distinct facts. If one is present, it is a strong distractor for the other.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Head, diedIn, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head has a `diedIn` edge pointing to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Marseille`): The Head entity `Alexander I of Yugoslavia` has the edge: `- diedIn -> \`Marseille\`` — Correct answer contrast: The Head entity has no `diedIn` edge pointing to the correct answer, `Cetinje`.

**Rationale:** This pattern identifies a "competing relation". The `diedIn` and `wasBornIn` relations concern mutually exclusive life events for a person with respect to a single location. The presence of one strongly disfavors the other as the missing fact.

### Pattern 3.2: Child Born in Location

**Signal:** [Negative] — If the Head's child was born in the Tail location, it creates a plausible but often incorrect association, making it a strong distractor.

**Confidence:** [Medium] — This is a common "path confusion" error. While a parent and child could be born in the same city, this two-hop path is a frequent source of incorrect predictions in KG completion models.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph.

**Verification Query:** Does the Head have a `hasChild` edge to an entity `X`, which in turn has a `wasBornIn` relation from the Tail candidate (i.e., `(X, wasBornIn, Tail)`)?

**Where to Check:** 2-hop paths starting from the Head with a `hasChild` edge.

**Accept if:** A common neighbor `X` exists such that the path `Head -hasChild-> X <-wasBornIn- Tail` is present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Belgrade`): `Alexander I of Yugoslavia` has the edge `- hasChild -> \`Peter I of Serbia\``. The entity `Belgrade` has the edge `- wasBornIn_inv -> \`Peter I of Serbia\``, which corresponds to the fact `(Peter I of Serbia, wasBornIn, Belgrade)`. — Correct answer contrast: No such path exists for `Cetinje`; the Head's child was not born there.

**Rationale:** This pattern effectively identifies and down-weights candidates that are relevant to the Head's family members rather than the Head themselves. It's a powerful heuristic for disentangling the life events of closely related entities.

### Pattern 3.3: Head is a Ruler, Tail is a Capital

**Signal:** [Positive] — Monarchs and national leaders are often born in current or former capital cities of their realm or related territories.

**Confidence:** [Medium] — This is a strong heuristic that increases plausibility but is not a definitive rule. It helps narrow down likely candidates.

**Verification Type:** [Semantic] — It requires identifying a "ruler" from the Head's description/title and a "capital" from the Tail's incoming edges.

**Verification Query:** Does the Head's description identify them as a ruler (e.g., "king", "queen", "emperor"), and does the Tail have an incoming `hasCapital_inv` edge from a political entity?

**Where to Check:** The Head's description and the Tail's incoming `hasCapital_inv` edges.

**Accept if:** The Head is identified as a ruler and the Tail is identified as a capital via a `hasCapital_inv` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Cetinje`): The Head `Alexander I of Yugoslavia` is described as a "king". The Tail `Cetinje` has the edge `- hasCapital_inv -> \`Kingdom of Montenegro\``. — Hard Negative contrast: This pattern also fires for other capitals like `Belgrade` and `Warsaw`. However, it correctly excludes non-capitals like `Marseille` and `Sinaia`, thus increasing the relative score of plausible candidates. The final distinction requires more specific knowledge (see Pattern 4.1).

**Rationale:** This pattern captures the strong correlation between political power and location significance. It leverages the graph structure (`hasCapital_inv`) to identify locations of high political importance, which are plausible birthplaces for national leaders.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geo-political Coherence

**Signal:** [Positive] — This pattern favors candidates that are geographically and politically consistent with the Head entity's known affiliations, such as nationality or the realm they ruled.

**Confidence:** [High] — For historical figures, their association with a nation, kingdom, or empire is a primary aspect of their identity, and their birthplace is very likely to fall within that entity's historical borders.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical and geographical knowledge, is the Tail location situated within the geo-political entity (e.g., country, empire) strongly associated with the Head entity's name, title, or era?

**Where to Apply:** The Head's name and title (e.g., "of Yugoslavia") and the Tail's location (e.g., "in Montenegro"), interpreted with external historical knowledge.

**Accept if:** The Tail location was part of the political/geographical entity associated with the Head during their lifetime.

**Concrete Example:**
- For `[Positive]`: Principle: "A person with a title like 'King of X' is likely to be born in a location that was part of territory X." — Correct answer type: `Cetinje` is in Montenegro. Montenegro was a constituent part of the Kingdom of Yugoslavia. The Head is `Alexander I of Yugoslavia`. The geo-political context aligns perfectly. — Hard Negative contrast: Locations like `Marseille` (France), `Saint Petersburg` (Russia), and `Warsaw` (Poland) were never part of Yugoslavia, making them highly implausible. `Belgrade` (Serbia) is also plausible under this rule, marking it as a very strong distractor that requires other patterns to resolve.

**Rationale:** This pattern provides crucial context that is often missing from the graph's explicit structure. It leverages the rich semantic information present in entity names and titles to make a strong inference about geographical plausibility, which is central to the `wasBornIn` relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates with competing `diedIn` relations.  |
| 2    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to prune candidates that are the birthplace of the Head's child.     |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | Apply to remaining candidates to check for geo-political coherence.        |
| 4    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Use as a positive signal if the Head is a ruler and the Tail is a capital. |
| 5    | 2.1        | [Positive] | [High]     | [Semantic]        | As a final sanity check to ensure the candidate is a location.             |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic exclusion rule based on a competing relation. It is the most precise signal available.
- **Pattern 3.2** is ranked second as it's another precise, deterministic exclusion rule that targets a common and structurally identifiable "confused relative" error.
- **Pattern 4.1** is ranked third because it is the most powerful positive signal, especially when direct structural links are sparse. It uses high-level reasoning to drastically narrow the field of plausible candidates. It is placed after the negative filters to operate on a cleaner set of candidates.
- **Pattern 3.3** is ranked fourth. It's a useful positive structural heuristic but is less precise than the geo-political check, as many leaders are not born in capitals and many capitals could be candidates. It serves as good supporting evidence.
- **Pattern 2.1** is ranked last because it's a fundamental type-check. While essential, it has low discriminative power among the already-strong candidates provided in this task, so it serves as a baseline requirement rather than a primary decision driver.