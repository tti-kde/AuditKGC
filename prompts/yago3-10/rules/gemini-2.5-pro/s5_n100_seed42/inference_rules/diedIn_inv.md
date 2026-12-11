# Relation Analysis: `diedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a geographical location where the Tail, a person, died. This is the inverse of `diedIn`, so it represents the fact `(Tail, diedIn, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Person Born in Location

**Signal:** [Negative] — This pattern identifies candidates who are strongly associated with the Head location through birth, which often serves as a "near miss" distractor for the death location. While people can die where they were born, in this dataset it is more often a characteristic of a hard negative.

**Confidence:** [Low] — This pattern is not definitive, as one correct answer (`Bigode`) was born and died in the same city. However, it fires on multiple hard negatives and no other correct answers, making it a useful, albeit weak, negative signal.

**Verification Type:** [Deterministic] — This pattern relies on checking for the existence of a specific edge type, which is a binary condition.

**Verification Query:** Does the Tail have a `wasBornIn` edge pointing to the Head entity?

**Where to Check:** The Tail's outgoing edges, or equivalently, the Head's list of incoming `wasBornIn_inv` neighbors.

**Accept if:** An edge `(Tail, wasBornIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Theodore Wharton` for query `Milwaukee`): `Milwaukee`'s neighbor list includes `- wasBornIn_inv -> Theodore Wharton`. — Correct answer contrast: `Monte Blue` (correct for `Milwaukee`) has the edge `wasBornIn -> Indianapolis`, not `Milwaukee`.

**Rationale:** People often move away from their birthplace. An entity being born in a location makes them a plausible, semantically close candidate for any relation involving that location, which is why models may predict them. However, unless other evidence is present, `wasBornIn` is a distinct life event from `diedIn`, and their co-occurrence at the same location is not guaranteed. This pattern captures this common "near-miss" scenario.

### Pattern 3.2: Strong Regional Association

**Signal:** [Negative] — This pattern identifies candidates with strong life associations (political, educational) to the broader region of the Head city. This creates semantic proximity that makes them strong distractors, but the association is not death.

**Confidence:** [Medium] — This pattern successfully identifies several hard negatives that are politicians or graduates from institutions in the same state/country as the Head city. It appears to be a reliable indicator of a "near-miss" candidate.

**Verification Type:** [Semantic] — This pattern requires identifying a class of "life-activity" relations (like `isPoliticianOf`, `graduatedFrom`, `livesIn`) and a "super-location" relationship, which is a semantic interpretation of the graph structure.

**Verification Query:** Does the Tail have an outgoing edge (e.g., `isPoliticianOf`, `livesIn`) to a location entity `X`, for which the Head also has an outgoing `isLocatedIn` edge to `X`?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail, looking for a common location entity (like a state or country).

**Accept if:** There exists a common neighbor `X` between the Head and Tail, such that `(Tail, R, X)` and `(Head, isLocatedIn, X)`, where `R` is a relation like `isPoliticianOf`, `livesIn`, or `graduatedFrom`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Scott Walker (politician)` for query `Milwaukee`): `Scott Walker (politician)` has the edge `- isPoliticianOf -> Wisconsin`. `Milwaukee` has the edge `- isLocatedIn -> Wisconsin`. The shared neighbor `Wisconsin` via this path makes this a strong distractor. — Correct answer contrast: `John D. MacDonald` (correct for `Milwaukee`) has no neighbors that are also super-locations of `Milwaukee`.

**Rationale:** This pattern captures a common failure mode for embedding-based models, which is to select candidates that are semantically very close but incorrect. A politician is strongly tied to their state, and a city in that state is thus related, but `isPoliticianOf` is not `diedIn`. By flagging this specific structure, we can filter out these plausible but incorrect candidates.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Deceased Person

**Signal:** [Positive] — The relation `diedIn` can only apply to a person who is deceased. Evidence of this status is a strong positive signal.

**Confidence:** [High] — This is a logical necessity for the relation. If the information is present in the entity's description, it is a very reliable signal. Its absence does not rule out a candidate, but its presence is highly indicative.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; determining if someone is deceased from a text description requires interpretation of tense, keywords, and historical context.

**Verification Query:** Does the Tail's name or description contain information suggesting they are deceased?

**Where to Apply:** The Tail's entity description and name. Look for past-tense verbs ("was an actor"), explicit mentions of death ("until his death in..."), or a historical context (e.g., 18th-century duke) that implies the person is no longer living.

**Accept if:** The Tail's description uses past tense, mentions death, or places the person in a historical period that makes it certain they are deceased.

**Concrete Example:**
- For `[Positive]`: Principle: "A person must be deceased to have a death location." — Correct answer type: `Francesco III d'Este, Duke of Modena`'s description states he ruled "until his death in 1780", which is a definitive positive signal. — Hard Negative contrast: A contemporary, living person (e.g., `Dave Eggers`, described with "is an American author...") would be a very unlikely candidate, as they cannot have a death location.

**Rationale:** This pattern captures a fundamental precondition for the `diedIn` relation that is independent of graph structure. It's a powerful filter, especially for distinguishing historical figures from contemporary ones who may be associated with a location for other reasons.

### Pattern 4.2: Type Constraint

**Signal:** [Positive] — This pattern enforces the basic semantic types of the relation's arguments.

**Confidence:** [High] — The relation `diedIn_inv` definitionally connects a location to a person. This is a strict requirement.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; identifying an entity as a "person" or "location" requires interpreting its name and description.

**Verification Query:** Is the Head entity a geographical location and is the Tail entity a person?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head's name or description identifies it as a city, town, or other geographical place, and the Tail's name or description identifies it as a person.

**Concrete Example:**
- For `[Positive]`: Principle: "The `diedIn_inv` relation connects a location (Head) to a person (Tail)." — Correct answer type: For the query `(Milwaukee, diedIn_inv, ?)`, the correct answer `Monte Blue` is a person ("American actor"), which fits the schema. — Hard Negative contrast: A candidate like `Milwaukee Bucks` (a sports team) would be invalid because it is an organization, not a person, even though it is strongly associated with `Milwaukee`.

**Rationale:** This pattern serves as a fundamental sanity check. While all candidates in the provided samples are people, this rule is crucial for filtering out invalid candidates of other types (organizations, events, concepts) that might be semantically close to the Head location.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 4.1        | [Positive] | High       | Semantic          | As a primary filter: if the candidate is not a deceased person, they are very unlikely to be a correct answer. |
| 2    | 3.2        | [Negative] | Medium     | Semantic          | To disqualify candidates with strong, but non-death-related, regional associations.                       |
| 3    | 3.1        | [Negative] | Low        | Deterministic     | To down-rank candidates who were born in the Head location, as this is a frequent "near-miss" pattern.      |
| 4    | 4.2        | [Positive] | High       | Semantic          | As a basic sanity check: the Head must be a location and the Tail must be a person.                       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1 (Deceased Person)** is ranked first because it's a logical prerequisite. A candidate must be deceased to have a death location. This is the highest-precision filter if the information is available.
- **Pattern 3.2 (Strong Regional Association)** is ranked second. It is a powerful negative pattern for identifying and filtering out common "near-miss" hard negatives where a candidate is linked to a region through life activities rather than death.
- **Pattern 3.1 (Person Born in Location)** is ranked third. It's another useful negative pattern for filtering distractors, but it's ranked lower than 3.2 because it has a known counterexample in the data (`Bigode`), making it less precise.
- **Pattern 4.2 (Type Constraint)** is ranked last. While it has high confidence, its discriminative power against the provided hard negatives is zero (since they are all people). It serves as a fundamental, low-level sanity check that should always be true but provides little value in ranking plausible candidates.