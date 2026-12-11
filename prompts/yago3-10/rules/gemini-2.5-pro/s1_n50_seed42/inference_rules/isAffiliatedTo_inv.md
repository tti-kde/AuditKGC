# Relation Analysis: `isAffiliatedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a team or organization) has the Tail (a person) as an affiliate. For this specific case, it means the Tail, a basketball player, played for or was part of the Head, a basketball team.

---

## 2. Textual Patterns

N/A

**Rationale for Omission:** Textual signals are not discriminative for this relation. The Head entity is `San Mig Super Coffee Mixers`, a team in the Philippine Basketball Association (PBA). Both the correct answers and the hard negatives are basketball players with strong ties to the PBA, as evidenced by their graph neighbors and, in some cases, their descriptions. Keywords like "basketball," "PBA," or "Philippines" appear in both groups, making them unsuitable for distinguishing correct from incorrect candidates. Furthermore, many entity descriptions are misleading or incorrect (e.g., identifying a player as a "jazz saxophonist" or "YouTuber"), making them an unreliable source for patterns.

---

## 3. Structural Patterns

### Pattern 3.1: Explicit National League Affiliation

**Signal:** [Positive] — An explicit, direct affiliation with the national governing body (`Philippine Basketball Association`) is a strong indicator that the player operates within the correct ecosystem, making them a more plausible candidate than players who are only linked via individual teams.

**Confidence:** [High] — This pattern is based on a specific, deterministic edge check. While its coverage is not 100%, it has a very low false-positive rate in the sample data (fires on 5/11 correct answers vs. 1/5 hard negatives), making it a highly precise signal when present.

**Verification Type:** [Deterministic] — The pattern requires checking for the existence of a single, specific edge, which is a binary condition.

**Verification Query:** Does the Tail have an `isAffiliatedTo` edge pointing to the entity `Philippine Basketball Association`?

**Where to Check:** The Tail entity's 1-hop neighbors.

**Accept if:** The Tail's neighbor list contains the edge `isAffiliatedTo -> \`Philippine Basketball Association\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Dennis Hopson`): `- isAffiliatedTo -> \`Philippine Basketball Association\`` — Hard Negative contrast: `Willie Miller (basketball)` is affiliated with many PBA *teams* (e.g., `- isAffiliatedTo -> \`Alaska Aces (PBA)\``) but lacks the direct affiliation to the main league entity itself.

**Rationale:** In this graph, some players are linked to individual teams, while others are also linked to the overarching league. This direct link to the league entity appears to be a non-random property that is more common among players who were "imports" or had certain types of careers, correlating strongly with the correct answers.

### Pattern 3.2: Diverse League Affiliations

**Signal:** [Positive] — A player having affiliations across multiple international leagues suggests they are a "journeyman" or "import" player, a common profile for foreign players in leagues like the PBA. This makes them a plausible candidate for affiliation with the Head team.

**Confidence:** [Medium] — This pattern successfully identifies a large majority of the correct answers (9/11) by capturing a relevant real-world concept ("import players"). However, its confidence is medium because it is a semantic pattern that can be ambiguous and also fires on at least one hard negative.

**Verification Type:** [Semantic] — This pattern requires interpreting the names of the affiliated entities to judge whether they represent geographically and organizationally diverse basketball leagues.

**Verification Query:** Does the Tail have `isAffiliatedTo` edges that point to teams or leagues from at least two distinct major basketball regions (e.g., North America, Europe, Asia)?

**Where to Check:** The Tail entity's `isAffiliatedTo` neighbors.

**Accept if:** The set of neighbors connected via `isAffiliatedTo` contains entity names indicative of multiple different national or continental leagues (e.g., "LNB Pro A", "Turkish Basketball League", "Philippine Basketball Association").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Darnell Hinson`): `- isAffiliatedTo -> \`Dutch Basketball League\``, `- isAffiliatedTo -> \`LNB Pro A\``, `- isAffiliatedTo -> \`Polish Basketball League\``, `- isAffiliatedTo -> \`Philippine Basketball Association\`` — Hard Negative contrast: `Mark Isip`'s affiliations are almost exclusively with teams within the Philippines/PBA (e.g., `- isAffiliatedTo -> \`Barako Bull Energy\``, `- isAffiliatedTo -> \`Meralco Bolts\``), indicating a geographically concentrated career.

**Rationale:** This pattern acts as a proxy for identifying "import" players. PBA teams have a limited number of slots for such players. Players with a history of moving between international leagues fit this profile. In contrast, hard negatives are often local stars whose careers were concentrated in the PBA, making them affiliated with rival teams.

---

## 4. General Knowledge Patterns

N/A

**Rationale for Omission:** The core distinction needed is between players who played for the `San Mig Super Coffee Mixers` franchise (under any of its names) and those who played for other PBA teams. This information is not available in the provided graph samples. The most relevant general knowledge principle—that PBA teams employ a mix of local and "import" players—is already effectively captured and proxied by the structural patterns (specifically Pattern 3.2). Creating a separate general knowledge pattern would be redundant or would require external information beyond the scope of the provided data.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | As a primary, high-precision check. If a candidate has a direct edge to the national league, it is a strong positive signal. |
| 2    | 3.2        | [Positive] | [Medium]   | [Semantic]        | As a secondary, broader check, especially if Pattern 3.1 does not fire. It identifies "import" player profiles. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-precision signal. The presence of the specific `isAffiliatedTo -> \`Philippine Basketball Association\`` edge is a strong, unambiguous piece of evidence that correlates highly with correct answers and has a low false-positive rate in the samples.

- **Pattern 3.2 is ranked second** because, while it has wider coverage, it is a semantic pattern and therefore less precise than a deterministic edge check. It effectively captures the real-world concept of "import" players but can occasionally fire on hard negatives that also fit this profile, making it a powerful but slightly less reliable signal than Pattern 3.1.