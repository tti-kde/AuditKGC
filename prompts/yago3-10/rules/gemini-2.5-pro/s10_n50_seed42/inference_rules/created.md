# Relation Analysis: `created`

## 1. Basic Properties

**Core Meaning:** The Head, typically a person or group with a creative or founding role, was directly responsible for bringing the Tail entity (a work, artifact, or organization) into existence.

---

## 2. Textual Patterns

### Pattern 2.1: Head is a Creator

**Signal:** [Positive] — This indicates the Head is the right type of entity to be the subject of a `created` relation.

**Confidence:** [High] — The `created` relation almost exclusively originates from entities described as having creative or founding roles.

**Verification Type:** [Semantic] — This requires interpreting the Head's description for roles like "filmmaker," "writer," "composer," etc., which is a semantic task.

**Verification Query:** Does the Head's description contain keywords indicating a creative or founding profession (e.g., "writer", "director", "composer", "producer", "filmmaker", "founder", "artist", "playwright", "monarch")?

**Where to Look:** The Head entity's description text.

**Accept if:** The description contains one or more keywords related to creation or founding.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anurag Kashyap`): "Anurag Kashyap is a prominent Indian **filmmaker**, **screenwriter**, **producer**, and **actor**..." — Hard Negative contrast: While all sample Heads are creators, a hypothetical hard negative from another domain, like a business entity (`Comcast`), would lack these personal creative role descriptions.

**Rationale:** This pattern establishes that the Head entity has the appropriate agency to create something. It's a fundamental check for the relation's domain.

### Pattern 2.2: Tail Name Disambiguated as a Work

**Signal:** [Positive] — The naming convention explicitly identifies the entity as a creative work, a common target for the `created` relation.

**Confidence:** [Medium] — This pattern is highly reliable when it fires, but not all created works follow this naming convention, so its coverage is partial.

**Verification Type:** [Deterministic] — This is a simple check for a specific substring pattern in the entity's name.

**Verification Query:** Does the Tail's name end with a suffix like `(film)`, `(.... film)`, or `(TV series)`?

**Where to Look:** The Tail entity's name.

**Accept if:** The name matches a regular expression like `.* \(.*film\)$` or `.* \(TV series\)$`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`That Championship Season (1982 film)`): "That Championship Season (1982 film)" — Hard Negative contrast: The hard negative `Fairmount Park` from Sample 1 does not contain such a disambiguating suffix.

**Rationale:** Knowledge graphs often use parenthetical suffixes to disambiguate entities, especially for works like films. The presence of `(film)` or `(TV series)` is a strong, explicit indicator that the entity is a creative work and thus a plausible object of the `created` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Head Directed Tail

**Signal:** [Positive] — The `directed` relation is a specific and primary form of creation for films, making it a very strong indicator for the more general `created` relation.

**Confidence:** [High] — If a person directed a film, they are considered one of its primary creators. This is a highly precise signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `(Head, directed, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge of type `directed` exists from the Head to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`That Championship Season (1982 film)`): In the `Jason Miller (playwright)` entry: `- directed -> \`That Championship Season (1982 film)\`` — Hard Negative contrast: The hard negative `Monsignor (film)` has an `actedIn` edge from the head (`- actedIn -> \`Monsignor (film)\``), which represents a different, non-creator role.

**Rationale:** The `created` relation is a super-relation that encompasses more specific creative acts. The `directed` relation is one of the strongest forms of creation in the context of filmmaking and is almost always a valid reason to infer `created`.

### Pattern 3.2: Head Acted In Tail

**Signal:** [Negative] — Acting in a film is a performative role, which is distinct from the creative/founding role implied by `created`. While an actor can also create, this specific edge points to a conflicting role.

**Confidence:** [High] — This is a strong negative signal because `actedIn` defines a different type of contribution than `created`. If a more primary creative link like `directed` also exists, it would be caught by a higher-priority positive pattern.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge.

**Verification Query:** Does a `(Head, actedIn, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** An edge of type `actedIn` exists from the Head to the Tail candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`How I Won the War`): In the `John Lennon` entry: `- actedIn -> \`How I Won the War\`` — Correct answer contrast: For the correct answer `Magical Mystery Tour (film)`, there is no `actedIn` edge from `John Lennon` in the provided data.

**Rationale:** This pattern helps distinguish between different types of involvement in a creative project. The `created` relation implies origination (writing, directing, founding), whereas `actedIn` implies participation as a performer. These are typically mutually exclusive roles in the context of high-level "creation".

### Pattern 3.3: Tail is a Creatable Entity Type

**Signal:** [Positive] — This indicates the Tail is the right kind of entity to be an object of the `created` relation, as evidenced by other creators being linked to it.

**Confidence:** [Medium] — This is a strong heuristic that the Tail is a "work," but it doesn't confirm the specific Head created it. It's a good signal for candidate plausibility.

**Verification Type:** [Semantic] — It requires identifying a class of relations (`created_inv`, `directed_inv`, etc.) as indicators of a "creatable" entity.

**Verification Query:** Does the Tail entity have incoming edges from creative roles (e.g., `created_inv`, `directed_inv`, `wroteMusicFor_inv`, `edited_inv`) from any entity?

**Where to Check:** The Tail entity's incoming edges.

**Accept if:** The Tail has at least one incoming edge from a known creative role.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Satya (film)`): `- created_inv -> \`Sandeep Chowta\``, `- created_inv -> \`Saurabh Shukla\``, `- directed_inv -> \`Ram Gopal Varma\`` — Hard Negative contrast: The hard negative `Richard of York, 3rd Duke of York` has only relational edges like `hasChild_inv` and `isMarriedTo`, indicating it is a person, not a created work.

**Rationale:** This pattern uses the graph structure to infer the ontological type of the Tail. If an entity is the target of relations like `directed_inv` or `wroteMusicFor_inv`, it is structurally marked as a creative work, making it a plausible candidate for the `created` relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Inappropriate Creation Type

**Signal:** [Negative] — This pattern uses basic world knowledge to disqualify candidates that are ontologically impossible to "create" in the context of this relation.

**Confidence:** [High] — The principle that a single person does not "create" another person, a country, or a continent is a fundamental and reliable piece of world knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail an entity type that cannot be "created" by a person in this context (e.g., another person, a country, a continent, a natural object)?

**Where to Apply:** The Tail entity's name and description, interpreted with general world knowledge about entity types.

**Accept if:** The Tail is identified as a person, a large geopolitical entity (country, continent), or a natural feature.

**Concrete Example:**
- For `[Negative]`: Principle: "The `created` relation applies to artifacts, works, and organizations, not to other people or sovereign nations." — Hard Negative type: `Germany` (from Sample 3) is a country and cannot be "created" by `Harry Alan Towers`. `Richard of York, 3rd Duke of York` (from Sample 2) is a person and cannot be "created" by `Henry VI of England`. — Correct answer contrast: `Eton College` is an organization and `The Castle of Fu Manchu` is a film; both are valid types of creations.

**Rationale:** This pattern provides a powerful, high-precision filter that eliminates entire categories of invalid candidates. It relies on common-sense ontology that may not be explicitly encoded in the graph structure or textual descriptions, preventing nonsensical inferences.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | To find definitive evidence of creation through the specific `directed` act. |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | To filter out ontologically impossible candidates like people or countries.  |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | To disqualify candidates where the Head has a conflicting role (`actedIn`).    |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | As a foundational check that the Head is a valid creator type.             |
| 5    | 3.3        | [Positive] | [Medium]   | [Semantic]        | To confirm the Tail is a "creatable" type based on its other relationships. |
| 6    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | As a textual hint to boost confidence if the Tail's name indicates a work. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** This is the most precise positive pattern. A `directed` edge is a direct, verifiable, and unambiguous act of creation, making it the strongest evidence.
- **Rank 2 (4.1):** This is the most powerful negative filter. It uses fundamental world knowledge to eliminate entire classes of nonsensical candidates with high precision, preventing major category errors.
- **Rank 3 (3.2):** This is another high-precision negative filter based on a specific, conflicting role (`actedIn`). It is ranked below 4.1 because it is more specific to the film domain, whereas 4.1 is universally ontological.
- **Rank 4 (2.1):** This is a fundamental sanity check on the Head's type. It's ranked below the high-precision filters because it characterizes the relation's domain rather than discriminating between specific candidates in the given samples.
- **Rank 5 (3.3):** This pattern is a strong positive heuristic for identifying valid Tail *types* but is less precise than a direct link to the Head (like 3.1). It provides good evidence when direct links are missing.
- **Rank 6 (2.2):** This textual pattern is useful but ranked last because it depends on an inconsistent naming convention. It's a good confirmatory signal but has lower coverage than the structural and semantic type checks.