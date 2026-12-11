# Relation Analysis: `isCitizenOf_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a country or political entity, and the Tail is a person who is a citizen of that Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Tail's Description Contains Head's Demonym

**Signal:** [Positive] — The presence of the Head country's demonym (e.g., "Pakistani" for Pakistan) in the Tail's description is strong evidence of their citizenship.

**Confidence:** [High] — This is a very common and reliable indicator, as nationality is a primary identifier for people. While some hard negatives also show this (likely due to incomplete ground truth), its presence is a powerful positive signal.

**Verification Type:** [Semantic] — This requires matching a country name (Head) to its corresponding demonym (e.g., Brazil -> Brazilian), which is a semantic mapping.

**Verification Query:** Does the Tail's description contain the demonym corresponding to the Head entity's name?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** The demonym for the Head country is found in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ayesha Jalal`): "Ayesha Jalal is a prominent **Pakistani-American** historian, author, and academic..." — Hard Negative contrast: The description for `Ralph Randles Stewart` is "renowned **American** botanist", which does not contain "Pakistani" and suggests a different citizenship.

**Rationale:** A person's nationality is a key piece of their biographical information and is frequently mentioned in their description using the corresponding demonym. This pattern directly captures that explicit statement of nationality.

### Pattern 2.2: Tail's Description Contains a Conflicting Demonym

**Signal:** [Negative] — The presence of a demonym for a different country, without mentioning the Head's demonym, is strong evidence against the candidate.

**Confidence:** [High] — If a person is explicitly identified by a different nationality, it is very unlikely they are also a citizen of the Head country, unless dual citizenship is also mentioned (e.g., "Pakistani-American").

**Verification Type:** [Semantic] — This requires mapping demonyms to countries and identifying a conflict with the Head entity.

**Verification Query:** Does the Tail's description contain a demonym for a country other than the Head, and does it NOT contain the demonym for the Head?

**Where to Look:** The first sentence of the Tail's description.

**Accept if:** A demonym for a country other than the Head is found, and the Head's demonym is absent.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Roger Woolger`): "**British** psychotherapist, author, and expert..." — Correct answer contrast: The description for `Paulo Coelho` (correct for Brazil) is "**Brazilian** author...", which matches the head.

**Rationale:** This pattern acts as a strong exclusion criterion. While a person can have multiple citizenships, a description that mentions only one (which is not the one in the query) makes the queried citizenship highly improbable.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Politician of the Head

**Signal:** [Positive] — A person holding a political office in a country is almost certainly a citizen of that country.

**Confidence:** [High] — The `isPoliticianOf` relation is a very strong proxy for citizenship, often a legal requirement for holding office. Hard negatives that exhibit this are likely missing `isCitizenOf` edges in the graph.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Tail and the Head.

**Verification Query:** Does the Tail have an `isPoliticianOf` edge pointing to the Head?

**Where to Check:** The Tail's outgoing edges.

**Accept if:** An edge `(Tail, isPoliticianOf, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Chandrika Kumaratunga`): `- isPoliticianOf -> \`\_\_Sri Lanka\`` — Hard Negative contrast: `Tony Hoare` (hard negative for Sri Lanka) has no `isPoliticianOf` edge in his neighbor list.

**Rationale:** This structural pattern captures a functional relationship that implies citizenship. It is more precise than co-occurrence or location-based patterns because holding political office is a formal role tied directly to the state.

### Pattern 3.2: Conflicting Citizenship without Textual Support

**Signal:** [Negative] — If the Tail already has a documented citizenship to another country and no textual evidence supports citizenship in the Head country, it should be disqualified.

**Confidence:** [High] — This combines a hard structural fact (`isCitizenOf` edge) with the absence of a textual signal to form a high-precision negative filter. It correctly handles dual citizens (who would have textual support) while rejecting those with a single, different nationality.

**Verification Type:** [Semantic] — It requires checking a structural edge (`isCitizenOf`) and then semantically interpreting the Tail's description to check for the absence of the Head's demonym.

**Verification Query:** Does the Tail have an `isCitizenOf` edge to a country other than the Head, AND does the Tail's description NOT contain the demonym of the Head country?

**Where to Check:** The Tail's outgoing `isCitizenOf` edges and the Tail's description text.

**Accept if:** The Tail has an `isCitizenOf` edge to a different country, and its description lacks the Head's demonym.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ralph Randles Stewart`): `- isCitizenOf -> \`\_\_United States\`` and his description "American botanist..." does not mention "Pakistani". — Correct answer contrast: `Ayesha Jalal` is a correct answer for Pakistan and has an edge `- isCitizenOf -> \`\_\_United States\``, but this pattern does NOT fire because her description "Pakistani-American..." provides the required textual support.

**Rationale:** This pattern is highly effective at discriminating against candidates who are citizens of other countries. It avoids incorrectly penalizing dual citizens by including a check for textual evidence of the second (queried) citizenship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic type constraints of the relation.

**Confidence:** [High] — It is definitionally true that citizenship is a relationship between a person and a geopolitical entity. This is a necessary condition.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Head a geopolitical entity (like a country or historical state) and is the Tail a person?

**Where to Apply:** Entity names and descriptions.

**Accept if:** The Head is a country/state and the Tail is a person.

**Concrete Example:**
- For `[Positive]`: Principle: "The `isCitizenOf` relation connects a person to a geopolitical entity." — Correct answer type: `Marie Curie` (a person) can be a citizen of `Congress Poland` (a historical state). — Hard Negative contrast: A candidate like `Warsaw` (a city) cannot be a citizen of `Congress Poland`; it is a location within it.

**Rationale:** This pattern serves as a basic sanity check to ensure that candidates are of the correct semantic type. While the provided hard negatives already satisfy this, it's a crucial rule for filtering a larger, more diverse pool of candidates.

### Pattern 4.2: Temporal Consistency for Historical States

**Signal:** [Positive] — For a person to be a citizen of a historical state, their lifespan must have overlapped with the state's period of existence.

**Confidence:** [Medium] — This is a necessary logical condition, but it is not sufficient, as other people may have lived at the same time and place without being citizens. It is a good filter but not a definitive positive signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head entity's history and the Tail's biography, did the Tail's life overlap with the period when the Head entity existed as a state?

**Where to Apply:** The Head entity's identity (e.g., `Congress Poland`) and the Tail's biographical information (birth/death dates, often in the description or inferred from context).

**Accept if:** The Tail person was alive during the period the Head state existed.

**Concrete Example:**
- For `[Positive]`: Principle: "A person can only be a citizen of a state that existed during their lifetime." — Correct answer type: `Marie Curie` (born 1867) was alive during the existence of `Congress Poland` (1815-1915), making her citizenship plausible. — Hard Negative contrast: A modern Polish figure like Robert Lewandowski (born 1988) could not have been a citizen of `Congress Poland`, so he would be correctly disqualified as a candidate.

**Rationale:** This pattern uses common-sense temporal reasoning to prune the candidate space, which is especially important when dealing with historical entities. It prevents anachronistic inferences that textual or simple structural patterns might otherwise allow.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Semantic]        | Always apply first to prune candidates with confirmed, conflicting citizenship. |
| 2    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply to prune candidates whose descriptions strongly suggest another nationality. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | When a Tail is a politician of the Head, infer citizenship with high confidence. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | The most broadly applicable positive signal; use when high-precision patterns don't fire. |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a logical filter, especially when the Head is a historical state.       |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fundamental sanity check on candidate types.                          |

**Application order:** Apply patterns top-down. The high-precision negative patterns (3.2, 2.2) should be used first to filter out clearly incorrect candidates. Then, the high-precision positive pattern (3.1) should be checked. If no signal is found, the more general positive textual pattern (2.1) is the primary tool. The general knowledge patterns (4.2, 4.1) serve as logical backstops and sanity checks, especially for historical entities or unfiltered candidate pools.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** This is ranked first because it combines a hard structural fact (`isCitizenOf` edge) with textual analysis, making it an extremely precise and reliable negative filter.
- **Rank 2 (Pattern 2.2):** This is a purely textual negative filter. It's highly precise but ranked just below 3.2 because a formal graph edge is slightly stronger evidence than a descriptive string.
- **Rank 3 (Pattern 3.1):** This is the highest-precision positive pattern. The `isPoliticianOf` relation is a near-perfect indicator of citizenship. It is ranked below the negative filters because pruning the search space is often the most efficient first step.
- **Rank 4 (Pattern 2.1):** This is the most valuable general-purpose positive pattern due to its high coverage. It's ranked below the more precise patterns because it can occasionally fire on hard negatives (which may be missing labels).
- **Rank 5 (Pattern 4.2):** This temporal check is a necessary logical constraint but doesn't affirmatively identify a citizen among several plausible candidates. It's a filter, not a primary selection tool.
- **Rank 6 (Pattern 4.1):** This type constraint is fundamental but offers the least discriminative power on the already-filtered hard negatives provided in the samples. It's ranked last as a basic prerequisite.