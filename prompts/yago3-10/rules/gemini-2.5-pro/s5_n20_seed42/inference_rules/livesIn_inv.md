# Relation Analysis: `livesIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location (e.g., city, state, country), and the Tail is an entity that resides in that location. This is the inverse of the `livesIn` relation, meaning it finds entities `X` for which the fact `(X, livesIn, Head)` is true.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Disqualify if Deceased in Location

**Signal:** [Negative] — A person cannot currently live in a location where they have died.

**Confidence:** [High] — This is a logical certainty. The `diedIn` relation is a terminal state that precludes the `livesIn` state.

**Verification Type:** [Deterministic] — The presence of a `diedIn` edge to the Head location is a binary, observable fact.

**Verification Query:** Does the Tail entity have a `diedIn` edge pointing to the Head entity?

**Where to Check:** The Tail entity's outgoing edges for the `diedIn` relation.

**Accept if:** The Tail has an edge `diedIn -> Head`.

**Concrete Example:**
- Hard Negative (`Vladimir Fock`): `- diedIn -> \`Saint Petersburg\`` — Correct answer contrast: The correct answer for the `Saint Petersburg` query, `Grigori Perelman`, does not have a `diedIn` edge pointing to `Saint Petersburg`.

**Rationale:** This pattern acts as a definitive filter. If an entity is recorded as having died in a specific location, they cannot simultaneously be living there. This is a highly reliable signal for disqualifying candidates.

### Pattern 3.2: Works At Institution in Location

**Signal:** [Positive] — People often live in the same city where their primary workplace is located.

**Confidence:** [High] — The link between a person's workplace and their residence is very strong, especially for academic and professional roles which are often geographically fixed.

**Verification Type:** [Semantic] — This pattern relies on a common neighbor (`X`) linked by specific relations (`worksAt`, `isLocatedIn_inv`), requiring structural interpretation.

**Verification Query:** Does the Tail entity have a `worksAt` edge to an entity `X`, which the Head entity also has an `isLocatedIn_inv` edge to?

**Where to Check:** The common neighbors between the Head and Tail, specifically looking for an institution linked via `worksAt` from the Tail and `isLocatedIn_inv` from the Head.

**Accept if:** The Tail has an edge `worksAt -> X` and the Head has an edge `isLocatedIn_inv -> X` for some entity `X`.

**Concrete Example:**
- Correct answer (`Leroy Cronin`): `- worksAt -> \`University of Glasgow\`` — Hard Negative contrast: For the `Glasgow` query, the hard negative `Gordon Plotkin` has a `graduatedFrom -> \`University of Glasgow\`` edge but not a `worksAt` edge, making the signal less indicative of current residence.

**Rationale:** This pattern identifies a strong proxy for residency. An entity working at an institution located in the Head city is very likely to live in that city. It successfully distinguishes correct answers from hard negatives who may have a historical connection (e.g., `graduatedFrom`) but not a current one.

### Pattern 3.3: Politician of Geographically Related Area

**Signal:** [Positive] — A politician's place of residence is often tied to the constituency they represent or the administrative region they govern.

**Confidence:** [Medium] — This is a strong indicator, but less direct than a workplace. A politician might represent one area but live in a nearby one, or represent a large area (like a country) while living in its capital.

**Verification Type:** [Semantic] — This pattern requires interpreting the geographic relationship between the Head location and the location the Tail is a politician of.

**Verification Query:** Does the Tail entity have an `isPoliticianOf` or `isLeaderOf` edge to a location `X` that either contains the Head, is contained by the Head, or has the Head as its capital?

**Where to Check:** The Tail's outgoing `isPoliticianOf`/`isLeaderOf` edges and the Head's `isLocatedIn`, `isLocatedIn_inv`, and `hasCapital_inv` edges.

**Accept if:** The Tail has an edge `isPoliticianOf/isLeaderOf -> X` and the Head has a corresponding geographic link to `X` (e.g., `(Head, isLocatedIn, X)`, `(Head, isLocatedIn_inv, X)`, or `(Head, hasCapital_inv, X)`).

**Concrete Example:**
- Correct answer (`Bob Ehrlich`): `- isPoliticianOf -> \`Maryland\`` — Hard Negative contrast: For the `(Annapolis, Maryland, livesIn_inv, ?)` query, hard negative `Ellen Silbergeld` lives in the same state (`Maryland`) but a different city (`Baltimore`) and is not a politician of the state, so this pattern does not fire for her. The pattern correctly associates `Bob Ehrlich` with `Annapolis` via his political role in the state of which Annapolis is the capital (`Annapolis, Maryland` has `hasCapital_inv -> Maryland`).

**Rationale:** This pattern captures the strong correlation between a political career and residency. It correctly identifies individuals who live in a location because of their political role, covering cases where a more direct signal like `worksAt` is not available.

### Pattern 3.4: Disqualify if Leader of Location

**Signal:** [Negative] — The dataset appears to treat the `isLeaderOf` relation as more specific than `livesIn`, making the `livesIn` fact redundant and thus incorrect for a head of state or government.

**Confidence:** [Medium] — This is a dataset-specific convention observed in the samples. It may not hold universally but is crucial for explaining the provided hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge between the Tail and the Head.

**Verification Query:** Does the Tail entity have an `isLeaderOf` or `isPoliticianOf` edge pointing directly to the Head entity?

**Where to Check:** The Tail entity's outgoing edges for `isLeaderOf` or `isPoliticianOf` relations pointing to the Head.

**Accept if:** The Tail has an edge `isLeaderOf -> Head` or `isPoliticianOf -> Head`.

**Concrete Example:**
- Hard Negative (`Salman bin Abdulaziz Al Saud`): `- isLeaderOf -> \`Saudi Arabia\`` — Correct answer contrast: For the `(Saudi Arabia, livesIn_inv, ?)` query, the correct answer `Zine El Abidine Ben Ali` is a politician of `Tunisia`, not `Saudi Arabia`, so this disqualifying pattern does not fire.

**Rationale:** This pattern captures an observed rule of mutual exclusivity in the dataset. If an entity is the primary leader of a country (e.g., King, President), the `isLeaderOf` relation is used, and the more general `livesIn` relation is considered incorrect. This prevents generating redundant facts.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Disqualify Non-Person Entities

**Signal:** [Negative] — The relation `livesIn` is semantically reserved for living beings, primarily people. Organizations are described by `isLocatedIn`.

**Confidence:** [High] — This is a fundamental ontological distinction. Applying `livesIn` to a company or organization is a category error.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; determining if an entity is a person versus an organization requires interpreting its name and description.

**Verification Query:** Based on its name and description, is the Tail entity an organization (e.g., a company, agency, or institution) rather than a person?

**Where to Apply:** The Tail entity's name and description. Look for keywords like "company," "organization," "Inc.," or a description of corporate activities. The absence of a `hasGender` property can also be an indicator.

**Accept if:** The Tail entity is identified as an organization.

**Concrete Example:**
- Principle: "The `livesIn` relation applies to people, while the `isLocatedIn` relation applies to organizations."
- Hard Negative type: The candidate `Bell Canada` is a hard negative for the query `(Quebec, livesIn_inv, ?)`. Its description clearly identifies it as a "telecommunications company."
- Correct answer contrast: All correct answers for this relation are individuals (e.g., `Justin Trudeau`, `Bob Ehrlich`), who are described as politicians, academics, etc., and often have a `hasGender` property.

**Rationale:** This pattern serves as a crucial, high-precision filter based on the semantic type of the entities. It prevents incorrect inferences by ensuring the Tail entity is of the correct type (person) for the `livesIn` relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative] | [High]     | [Semantic]        | Always apply first to filter out non-person candidates like companies.                                    |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply as a definitive disqualifier; a deceased person cannot be a current resident.                       |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply as the strongest positive signal when a candidate works at an institution within the Head location. |
| 4    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | Apply to disqualify leaders of the Head location, following the dataset's convention to avoid redundancy.  |
| 5    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Use as a strong positive signal when the candidate is a politician of a geographically related area.      |

**Application order:** Apply patterns top-down. The top two patterns are high-confidence negative filters to quickly prune incorrect candidates. Pattern 3.2 is the most reliable positive signal. Patterns 3.4 and 3.3 handle more nuanced cases related to political roles and dataset-specific conventions.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it's a fundamental type check. If the candidate is not a person, no other pattern matters.
- **Pattern 3.1** is ranked second as it's another definitive, logical disqualification. If a person is deceased in a location, they cannot live there.
- **Pattern 3.2** is ranked third because it provides the most direct and reliable positive evidence of current residency through a workplace link.
- **Pattern 3.4** is ranked fourth. It is a lower-confidence negative filter that captures a specific rule of this dataset (avoiding redundancy with `isLeaderOf`) and is crucial for resolving specific hard negatives.
- **Pattern 3.3** is ranked last. While a useful positive signal, it is a broader proxy for residency than `worksAt` and is best used when higher-ranked patterns do not provide a clear answer.