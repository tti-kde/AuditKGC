# Relation Analysis: `created_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a creator (e.g., a person or organization) of the Head entity (e.g., a creative work, product, or company).

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail

**Signal:** [Positive] — The Head's own description explicitly names the Tail as a key figure (e.g., director, writer), which is a very strong signal for creation.

**Confidence:** [High] — This is a direct textual confirmation of the relationship, making it highly reliable when present.

**Verification Type:** [Deterministic] — This is a direct string matching task.

**Verification Query:** Does the Head's definition text contain the Tail's full name?

**Where to Look:** The `Description` field of the Head entity.

**Accept if:** The Tail's name appears verbatim in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Woody Allen`): The definition for the Head `Deconstructing Harry` is "Deconstructing Harry is a 1997 comedy-drama film written and directed by Woody Allen...". — Hard Negative contrast: The definition does not mention `Lowell Ganz`, a hard negative candidate.

**Rationale:** A work's definition often credits its primary creator(s). This pattern captures the most direct form of textual evidence.

### Pattern 2.2: Founder of Company

**Signal:** [Positive] — This pattern identifies the specific case of people founding a company, a common form of the `created` relation.

**Confidence:** [High] — The combination of entity types (person creating a company) is a very specific and reliable indicator for this relation.

**Verification Type:** [Semantic] — It requires interpreting the entity types from their names and descriptions.

**Verification Query:** Does the Head's description indicate it is a company, and does the Tail's description indicate it is a person?

**Where to Look:** The `Description` fields of both the Head and Tail entities.

**Accept if:** The Head is described as a "company," "developer," or "studio," and the Tail is described as a person (e.g., "co-founder," "developer," "designer").

**Concrete Example:**
- For `[Positive]`: Correct answer (`Adrian Carmack`): The Head `Id Software` is a "video game development company". The Tail `Adrian Carmack` is described as a "co-founder of id Software". — Hard Negative contrast: The hard negative `Ion Storm` is also a "video game development company", not a person, so it cannot be a founder.

**Rationale:** This pattern correctly models that companies are typically founded by people, not by other companies or locations, which are common hard negatives in this context.

### Pattern 2.3: Tail is a Location

**Signal:** [Negative] — A geographical location cannot create a work or a company.

**Confidence:** [High] — This is a fundamental ontological constraint. If a candidate is a location, it can be safely disqualified.

**Verification Type:** [Semantic] — Requires identifying location-related keywords in the candidate's name or description.

**Verification Query:** Does the Tail's name or definition identify it as a city, state, country, or other geographical entity?

**Where to Look:** The `Description` and name of the Tail entity.

**Accept if:** The Tail's description contains terms like "city," "state," "country," or its name is clearly a location (e.g., ends in ", Texas").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richardson`): The description for `Richardson` is "Richardson is a global provider..." but it is also described as a city in other contexts and its neighbors are all locations. The hard negative `Richardson, Texas` is unambiguously a location. — Correct answer contrast: The correct answer `Adrian Carmack` is a person, not a location.

**Rationale:** This pattern provides a highly reliable way to filter out a common class of incorrect candidates that appear due to co-location (e.g., a company is located in a city).

### Pattern 2.4: Tail is a Fictional Character

**Signal:** [Negative] — Fictional characters do not create real-world entities like films or companies.

**Confidence:** [High] — This is a strong logical exclusion. An entity identified as fictional cannot be a creator.

**Verification Type:** [Deterministic] — The check relies on finding the explicit phrase "fictional character" in the description.

**Verification Query:** Does the Tail's definition explicitly state that it is a "fictional character"?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description contains the phrase "fictional character".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hal Law`): The description for `Hal Law` is "Hal Law is a fictional character in the science fiction novel...". — Correct answer contrast: The correct answer `Hal Yates` is a real person (despite an inaccurate description in the provided data).

**Rationale:** This pattern correctly identifies and excludes candidates that are ontologically incapable of being creators.

### Pattern 2.5: Tail Definition Mentions Head's Products

**Signal:** [Positive] — If a candidate creator's biography mentions creating iconic products made by the Head company, it strongly implies they were a creator at that company.

**Confidence:** [Medium] — This requires some world knowledge to connect the product to the company, but it's a strong semantic link when the Head is a company and the Tail is a person.

**Verification Type:** [Semantic] — It requires recognizing product names in the Tail's description and associating them with the Head company.

**Verification Query:** Does the Tail's definition mention specific works or products that are known to be creations of the Head entity?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description lists works (e.g., games, films) that are famously associated with the Head company.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Tom Hall`): The Head is `Id Software`. The Tail's (`Tom Hall`) definition says he is known for "work on influential games such as Doom, Wolfenstein 3D...". These are the flagship products of `Id Software`. — Hard Negative contrast: The hard negative `7th Level`'s definition mentions its own products ("The Lost Mind of Dr. Brain"), not those of `Id Software`.

**Rationale:** This pattern captures a powerful form of indirect evidence. A creator's legacy is often defined by the products they created, and this pattern leverages that biographical information.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Director of Head

**Signal:** [Positive] — In filmmaking, the director is a key creative role, and the `directed` relation is highly correlated with the `created` relation (which often covers writing/producing).

**Confidence:** [High] — While not always identical to "creator," a director is a very plausible creator. This structural link is a strong positive signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge of type `directed_inv` exist from the Head to the Tail?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head's neighbors include the entry `directed_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Woody Allen`): The Head `Deconstructing Harry` has the neighbor `directed_inv -> Woody Allen`. — Hard Negative contrast: The hard negative `Lowell Ganz` has no direct structural relationship with `Deconstructing Harry` in the provided data.

**Rationale:** This pattern leverages a known, highly correlated relationship (`directed`) to infer the target relationship (`created`). The presence of a `directed_inv` edge makes the candidate extremely likely to be correct.

### Pattern 3.2: Tail is a Known Creator

**Signal:** [Positive] — An entity that has created other things in the past is a plausible candidate for being a creator in the current query.

**Confidence:** [Medium] — This is a good prerequisite check. While many hard negatives are also creators, a candidate with no history of creation is unlikely to be correct.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges on the candidate entity.

**Verification Query:** Does the Tail have at least one outgoing `created` edge to any other entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include at least one edge of type `created -> ...`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Robert Altman`): The Tail `Robert Altman` has multiple outgoing `created` edges, such as `created -> Kansas City (film)`. — Hard Negative contrast: For the query on `Id Software`, the hard negative `Richardson` (a city) has no outgoing `created` edges, disqualifying it as a creator.

**Rationale:** This pattern establishes the candidate's "capability" as a creator. It's a useful filter, especially for distinguishing people/organizations from other entity types like locations that don't create things.

### Pattern 3.3: Tail is a Creation

**Signal:** [Negative] — An entity that is itself a creation (e.g., a film, a company) is a product or work, not a creator/agent.

**Confidence:** [High] — This is a strong ontological constraint. Creators are sources of the `created` relation, while creations are sinks. An entity cannot be both in the same context.

**Verification Type:** [Deterministic] — This pattern checks for the presence of an incoming `created_inv` edge on the candidate.

**Verification Query:** Does the Tail have at least one incoming `created_inv` edge from any other entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include at least one edge of type `created_inv -> ...`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ion Storm`): The Tail candidate `Ion Storm` has the neighbors `created_inv -> John Romero` and `created_inv -> Tom Hall`, indicating it is a creation. — Correct answer contrast: The correct answer `Adrian Carmack` has no incoming `created_inv` edges listed.

**Rationale:** This pattern effectively prevents the model from confusing a creation with a creator. It's a powerful and precise negative filter based on the fundamental directionality of the `created` relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausibility of Creator Role in a Domain

**Signal:** [Positive] — In domains like film, certain roles (writer, producer, director) are considered "creators," while others (actor) are typically not, even if they are essential to the work.

**Confidence:** [Low] — This is a nuanced, domain-specific heuristic. Many individuals have multiple roles, making this a soft preference rather than a hard rule.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head's domain (e.g., filmmaking), is the Tail's primary association with the Head more likely to be a creator role (writer, director) than a performer role (actor)?

**Where to Apply:** This reasoning applies when multiple candidates are people from the same creative industry (e.g., film), and structural/textual signals are ambiguous.

**Accept if:** The Tail is primarily known for a creator role (e.g., writer, director, producer), especially in relation to the Head. A candidate whose only link to the Head is as an actor is less likely to be a creator.

**Concrete Example:**
- For `[Positive]`: Principle: "In film, 'creation' is primarily attributed to writers, producers, and directors." — Correct answer type: `Woody Allen` is the archetypal writer-director of `Deconstructing Harry`. His role as creator is central. — Hard Negative contrast: `Billy Crystal` is a hard negative for `Deconstructing Harry`. While a creator on other projects, his specific involvement in this film was as an actor. This pattern de-prioritizes him in favor of the primary creator, Allen.

**Rationale:** This pattern provides a necessary tie-breaker for the most difficult cases, where all candidates are plausible people from the correct domain. It uses domain-specific knowledge about which roles map to the `created` relation to disambiguate between, for example, a film's writer and its actors.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Always; most precise positive signal.                                      |
| 2    | 3.3        | [Negative]            | [High]     | [Deterministic]   | Always; strong, precise exclusion for entities that are creations.         |
| 3    | 2.4        | [Negative]            | [High]     | [Deterministic]   | Always; strong, precise exclusion for fictional characters.                |
| 4    | 2.3        | [Negative]            | [High]     | [Semantic]        | Always; strong, precise exclusion for locations.                           |
| 5    | 3.1        | [Positive]            | [High]     | [Deterministic]   | When Head is a film/show; `directed_inv` is a very strong correlated signal. |
| 6    | 2.2        | [Positive]            | [High]     | [Semantic]        | When Head is a company; identifies the specific founder/person pattern.    |
| 7    | 2.5        | [Positive]            | [Medium]   | [Semantic]        | When Head is a company; links creators to the company via its products.    |
| 8    | 3.2        | [Positive]            | [Medium]   | [Deterministic]   | As a general filter; confirms the candidate has the "capability" to create. |
| 9    | 4.1        | [Positive]            | [Low]      | [Semantic]        | As a fallback to resolve ambiguity between plausible people in creative fields. |

**Application order:** Apply patterns top-down. The top-ranked patterns are highly precise positive signals or strong negative filters that can quickly confirm or deny a candidate. The middle-ranked patterns provide strong contextual evidence for specific scenarios (e.g., film directors, company founders). The lower-ranked patterns are broader, lower-precision heuristics useful for filtering and tie-breaking when stronger signals are absent.

**Priority rationale:**

- **Rank 1-4:** These are the most precise patterns. `2.1` is direct textual proof. `3.3`, `2.4`, and `2.3` are high-confidence negative filters based on fundamental logical or ontological constraints that eliminate entire categories of invalid candidates.
- **Rank 5-7:** These are high-confidence positive patterns for specific, common scenarios (`directed_inv` for films, founder/product patterns for companies). They are ranked below the universal negative filters because they have narrower applicability.
- **Rank 8:** `3.2` (Tail is a known creator) is a useful general prerequisite but is ranked lower because many hard negatives are also creators, limiting its precision for final decisions. It's more of a filter than a decider.
- **Rank 9:** `4.1` is a general knowledge pattern for fine-grained disambiguation. It is ranked last because it is the most subjective and should only be used when more concrete textual and structural signals fail to produce a clear answer.