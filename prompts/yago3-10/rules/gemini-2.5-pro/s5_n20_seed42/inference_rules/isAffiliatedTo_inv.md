# Relation Analysis: `isAffiliatedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an organization (typically a sports team) with which the Tail (a person, typically an athlete) has an affiliation.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Name Prefix

**Signal:** [Positive] — A shared prefix like "fr/" indicates a common national or linguistic context (e.g., France), increasing the likelihood of an affiliation between a person and a team from that context.

**Confidence:** [Medium] — This pattern is highly precise when it applies due to its deterministic nature, but its coverage is low as it depends on a specific naming convention that is not universally present.

**Verification Type:** [Deterministic] — This is a simple, binary string-matching rule.

**Verification Query:** "Do the Head and Tail entity names both start with the same two letters followed by a '/' character?"

**Where to Look:** The beginning of the Head and Tail entity names.

**Accept if:** Both the Head's name and the Tail's name start with the same prefix pattern (e.g., "fr/").

**Concrete Example:**
- For `[Positive]`: Correct answer (`fr/Kris Morlende`): "fr/Kris Morlende" — Hard Negative contrast: The name of the hard negative `Malick Badiane` does not start with the "fr/" prefix shared by the head entity `fr/FC Mulhouse Basket`.

**Rationale:** In some datasets, prefixes are used to namespace entities, often by country. When a person and an organization share the same country-specific prefix, it strongly suggests a geographical or national connection that makes an affiliation plausible, especially when other signals are sparse.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Plays For Head

**Signal:** [Positive] — A player "playing for" a team is a very specific and strong form of affiliation.

**Confidence:** [High] — This pattern has high recall, as most affiliations in the sample data correspond to a `playsFor` relationship. While some hard negatives also exhibit this pattern (indicating incomplete data or a subtle distinction not captured), its presence is the single most reliable positive indicator.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between two nodes.

**Verification Query:** "Does the Tail have a `playsFor` edge pointing to the Head?"

**Where to Check:** The Tail entity's list of outgoing edges in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains an edge `playsFor -> {Head_entity_name}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tommy Docherty`): `- playsFor -> \`Sydney FC Prague\`` — Hard Negative contrast: The hard negative `Massimilian Porcello` has no `playsFor` edge to `Sydney FC Prague`. Its dictionary entry shows `playsFor` edges to other clubs: `- playsFor -> \`Arminia Bielefeld\``, `- playsFor -> \`Karlsruher SC\``, `- playsFor -> \`VfL Osnabrück\``.

**Rationale:** The `playsFor` relation is semantically a sub-relation of `isAffiliatedTo`. Therefore, if a player (Tail) `playsFor` a club (Head), it is almost certain they are also affiliated with that club. This provides direct, strong evidence for the query relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Athlete of the Correct Sport

**Signal:** [Positive] — An affiliation is most likely between entities of compatible types; a football club is affiliated with footballers, not basketball players or scientists.

**Confidence:** [Low] — This is a necessary but not sufficient condition. It serves as a basic filter to ensure semantic coherence but has low discriminative power against the provided hard negatives, which are typically also athletes of the correct type.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on the Tail's graph neighborhood, is the Tail an athlete whose sport matches the sport of the Head organization?"

**Where to Apply:** The Tail's `isAffiliatedTo` and `playsFor` neighbors. The Head's name and description determine its sport (e.g., "FC" or "football" implies football; "Basket" or "B.C." implies basketball).

**Accept if:** The Tail's neighbors are predominantly sports teams and leagues corresponding to the Head's sport.

**Concrete Example:**
- For `[Positive]`: Principle: "An athlete's affiliations are primarily with teams and leagues within their sport." — Correct answer type: For a query about `Al-Hilal Club (Omdurman)` (a football club), a correct answer like `Ajibade Omolade` is described as a musician, but his graph neighbors (`El-Kanemi Warriors F.C.`, `Enyimba International F.C.`, etc.) are all football clubs, correctly identifying him as a footballer. — Hard Negative contrast: A hypothetical candidate like a research scientist would have affiliations with universities or labs, not football clubs, and would be filtered out by this pattern.

**Rationale:** This pattern uses the collective evidence of a candidate's graph neighborhood to infer their profession. This is more robust than relying on the entity's description, which can be noisy, incorrect, or generic (e.g., "entrepreneur"). It ensures the candidate is of a plausible type for the given affiliation, even if more specific signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first. This is the most direct and highest-coverage signal.   |
| 2    | 2.1        | [Positive]            | [Medium]   | [Deterministic]   | Apply when Pattern 3.1 does not fire. Highly precise but low coverage.     |
| 3    | 4.1        | [Positive]            | [Low]      | [Semantic]        | Apply as a general sanity check or when no other signals are available.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because the `playsFor` relationship is the most direct and common form of evidence for `isAffiliatedTo` between a player and a team. It has the highest recall across the samples.
- **Pattern 2.1 is ranked second** because it is a deterministic and highly precise signal when it applies. Its low coverage makes it a secondary pattern, but its presence is a very strong indicator, especially in cases where structural data like `playsFor` is missing.
- **Pattern 4.1 is ranked last** because it functions as a broad semantic filter. While useful for eliminating completely irrelevant candidates, it does not effectively distinguish between correct answers and the provided hard negatives, which are almost always of the correct semantic type (i.e., athletes of the same sport). It is best used as a fallback or a confirmation of plausibility.