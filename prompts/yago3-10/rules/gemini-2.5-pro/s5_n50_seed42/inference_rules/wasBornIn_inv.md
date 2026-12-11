# Relation Analysis: `wasBornIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person) was born in the Head entity (a location).

---

## 2. Textual Patterns

N/A — The primary textual signal is that the Head is a location and the Tail is a person. However, in the provided samples, all candidates are people, making this a necessary but not discriminative condition for ranking candidates. Other textual cues, like nationality mentioned in descriptions (e.g., "Polish politician"), are present in both correct answers and hard negatives, offering no reliable contrast.

---

## 3. Structural Patterns

### Pattern 3.1: Local Affiliation

**Signal:** [Positive] — An affiliation with an organization explicitly named after the Head location is a very strong indicator of a deep, personal connection to that place, such as being born there.

**Confidence:** [High] — This pattern is very specific and relies on a direct name match, making it a highly precise signal when it appears, though its coverage may be low.

**Verification Type:** [Deterministic] — The check is a direct, case-sensitive substring match between entity names, which has a binary outcome.

**Verification Query:** Does the Tail candidate have an outgoing edge to any entity whose name contains the full name of the Head entity?

**Where to Check:** The names of all 1-hop neighbors of the Tail candidate.

**Accept if:** The name of the Head entity is found as a substring within the name of any of the Tail's neighbors.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Semir Slomić`): `- isAffiliatedTo -> \`FK Budućnost Banovići\`` — Hard Negative contrast: For the same query (`Banovići`, `wasBornIn_inv`, ?), the hard negative `Jusuf Hatunić` has no neighbor whose name contains "Banovići". His neighbors include `F.K. Partizan`, `FK Rad`, and `FK Sloboda Tuzla`.

**Rationale:** This pattern identifies a strong "hometown" connection. People, especially athletes or local figures, often have affiliations (e.g., play for a team, belong to a club) named after their place of origin. This provides a direct and reliable structural link.

### Pattern 3.2: Shared Geographic Context

**Signal:** [Positive] — A person born in a city is very likely to be a citizen of, or politically affiliated with, the larger country or state that city is located in.

**Confidence:** [Medium] — This pattern is a strong indicator of plausibility and helps filter out geographically unrelated candidates. However, it often fires for multiple hard negatives from the same region, making it less precise than other signals.

**Verification Type:** [Semantic] — This pattern requires identifying a "location" neighbor for the Head and a "geo-political affiliation" neighbor for the Tail, which is a semantic interpretation of the edge types.

**Verification Query:** Does the Tail candidate share a common neighbor with the Head entity, where that neighbor represents a country or major administrative region?

**Where to Check:** The 1-hop neighborhood of both the Head and Tail entities. Specifically, `isLocatedIn` edges for the Head and `isCitizenOf`, `isPoliticianOf` edges for the Tail.

**Accept if:** There exists an entity `N` (e.g., a country) such that `(Head, isLocatedIn, N)` and `(Tail, R, N)` where `R` is a relation like `isCitizenOf` or `isPoliticianOf`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ronald Ross`): The query is (`Almora`, `wasBornIn_inv`, ?). `Almora` has `- isLocatedIn -> \`India\``. `Ronald Ross` has `- isCitizenOf -> \`India\``. They share the neighbor `India`. — Hard Negative contrast: For the query (`Żyrardów`, `wasBornIn_inv`, ?), the hard negative `Michał Sławuta` has no common neighbors with `Żyrardów`, failing to establish a link to `Poland`.

**Rationale:** This pattern models the common-sense connection between a person's birthplace and their nationality or regional identity. It works by finding a common ancestor in a geographical hierarchy (City -> Country <- Person).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Exclusive Birthplace

**Signal:** [Negative] — This pattern enforces the real-world constraint that a person can only have one birthplace.

**Confidence:** [High] — This is a fundamental and universally true constraint. If a candidate's birthplace is verifiably known to be different from the Head entity, they can be definitively excluded.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; this requires looking up and interpreting biographical information that may not be present in the graph.

**Verification Query:** Based on general knowledge (including the entity's description or external sources), is the Tail candidate known to have been born in a location that is different from the Head entity?

**Where to Apply:** The Tail candidate's description or external biographical knowledge.

**Accept if:** There is reliable evidence that the Tail entity was born in a location `L`, where `L` is not the Head entity.

**Concrete Example:**
- For `[Negative]`: Principle: "A person has a single, unique birthplace." — Hard Negative type: For the query (`Żyrardów`, `wasBornIn_inv`, ?), the candidate `Jerzy Buzek` is a hard negative. General knowledge (e.g., his Wikipedia page) states he was born in Smilovice, which is not Żyrardów. This pattern fires, providing strong evidence against him. — Correct answer contrast: The correct answer, `Leszek Miller`, was born in Żyrardów, so this disqualifying condition does not apply to him.

**Rationale:** This pattern is crucial for pruning incorrect candidates when the knowledge graph is incomplete. The graph may lack a `wasBornIn` edge for a candidate, but if external knowledge can provide one to a different location, that candidate can be confidently rejected.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a positive hit is a very strong signal for a candidate.  |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to disqualify candidates definitively.    |
| 3    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Use to assess plausibility when higher-ranked patterns do not fire.        |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Local Affiliation)** is ranked first because it represents a direct, explicit, and unambiguous link between the person and the location via a named entity. Its precision is expected to be the highest.
- **Pattern 4.1 (Exclusive Birthplace)** is ranked second. As a negative pattern based on a fundamental real-world constraint, it is extremely reliable for disqualifying candidates. It is placed below 3.1 because positive evidence is often more useful for finding the correct answer than negative evidence is for eliminating wrong ones.
- **Pattern 3.2 (Shared Geographic Context)** is ranked last. While useful for establishing a pool of plausible candidates, the sample data shows it frequently applies to hard negatives as well as correct answers. It serves as a good heuristic or fallback signal when the more precise patterns above do not apply.