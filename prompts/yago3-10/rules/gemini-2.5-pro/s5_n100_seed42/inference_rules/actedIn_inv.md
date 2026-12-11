# Relation Analysis: `actedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an actor who performed in the Head entity, which is a creative work like a film or television show.

---

## 2. Textual Patterns

### Pattern 2.1: Actor Role Confirmation

**Signal:** [Positive] — This pattern confirms the candidate entity is of the correct semantic type (a performer) to have an `actedIn` relationship.

**Confidence:** [High] — An entity described as an actor is a highly plausible candidate, as this is the primary type constraint for the relation.

**Verification Type:** [Semantic] — This requires interpreting the description to find roles like "actor," "actress," "comedian," or "performer," which can be stated in various ways.

**Verification Query:** Does the Tail's description identify them as an actor, actress, comedian, or performer?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords indicating a performing role, such as "actor", "actress", "comedian", "performer".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bill Paxton`): "Bill Paxton was an American actor and filmmaker known for his roles in popular films..." — Hard Negative contrast: The description for `Pat Conroy` identifies him as an "American author," not an actor, making him an invalid candidate type.

**Rationale:** The relation `actedIn_inv` connects a creative work to a person who acted in it. Therefore, the candidate Tail must be an actor or performer. This pattern validates this fundamental type requirement using the entity's definition.

### Pattern 2.2: Exclusive Creator Role Filter

**Signal:** [Negative] — This pattern identifies candidates who are associated with the creative work but in a non-acting capacity, which is a strong reason for disqualification.

**Confidence:** [High] — If an entity is described exclusively as a creator (e.g., writer, director) for a work, they are very unlikely to also be an actor in it unless explicitly stated.

**Verification Type:** [Semantic] — This requires interpreting the description to determine if the primary role is creative and if any acting role is conspicuously absent.

**Verification Query:** Does the Tail's description identify them exclusively as a creator (e.g., author, director, producer, screenwriter) without mentioning any acting or performing role?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords like "author", "director", "producer", or "screenwriter" AND lacks keywords like "actor", "actress", or "performer".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Pat Conroy`): "Pat Conroy was an American author known for his novels that often explored themes of family, love, and the complexities of the human experience in the American South." — Correct answer contrast: The description for `Don McKellar` ("Canadian actor, filmmaker, and screenwriter") mentions both acting and creating, so this negative pattern would not fire on him.

**Rationale:** Many hard negatives are people involved in the film's production but not as actors. This pattern effectively filters out candidates like the original author or director who did not also perform in the film, which is a common source of error.

---

## 3. Structural Patterns

### Pattern 3.1: Has `actedIn` Edges

**Signal:** [Positive] — The presence of outgoing `actedIn` edges to other works is a strong, objective confirmation that the candidate entity is an actor.

**Confidence:** [High] — This is a very reliable indicator of the candidate's type and function within the knowledge graph, as entities with `actedIn` edges are, by definition, actors.

**Verification Type:** [Deterministic] — This pattern involves a simple, binary check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `actedIn` edge to any other entity?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The list of neighbors for the Tail entity contains one or more outgoing edges of the type `actedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bill Paxton`): `- actedIn -> \`A Simple Plan (film)\`` — Hard Negative contrast: The entity `Pat Conroy` has no `actedIn` edges; its neighbors are connected via `created` (e.g., `- created -> \`Conrack\``), indicating a different role.

**Rationale:** This pattern provides a structural confirmation that the candidate is an actor. An entity that has acted in other films is a plausible candidate to have acted in the Head film. This is more robust than just a textual description, as it is based on verified facts within the graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Nationality and Language Match

**Signal:** [Positive] — This pattern increases confidence in a candidate based on the real-world convention that films are often cast with actors from the country of production.

**Confidence:** [Medium] — This is a strong heuristic, especially for non-English language films, but it is not a strict rule, as international co-productions and casting are common.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail's nationality or primary work location consistent with the Head film's country of origin or language?

**Where to Apply:** The entity descriptions and properties (like `wasBornIn`, `isCitizenOf` for the Tail, and `isLocatedIn` or descriptive text for the Head) to infer nationality and production country.

**Accept if:** The nationality of the actor (e.g., "French actress") or their birthplace/citizenship aligns with the film's country of origin (e.g., "French musical film").

**Concrete Example:**
- For `[Positive]`: Principle: "Films are typically cast with actors from the country of production." — Correct answer type: For the Head `The Young Girls of Rochefort` ("a 1967 French musical film"), correct answers like `Catherine Deneuve` ("French actress"), `Danielle Darrieux` ("French actress"), and `Michel Piccoli` ("French actor") align with this principle. — Hard Negative contrast: An actor known to work exclusively in a different national cinema (e.g., Bollywood) would be a very low-plausibility candidate for a French film.

**Rationale:** This pattern leverages domain knowledge about the film industry to assess candidate plausibility. When a film is strongly associated with a specific country (e.g., a French or Italian film), the likelihood of its actors being of the same nationality is very high. This provides a useful signal when structural or textual data is ambiguous.

### Pattern 4.2: Genre and Style Compatibility

**Signal:** [Positive] — This pattern uses domain knowledge to assess if an actor's typical roles are compatible with the genre of the film, increasing their plausibility.

**Confidence:** [Medium] — While many actors are versatile, strong genre associations are common and provide a useful heuristic. However, actors sometimes take roles against type, so this is not a definitive rule.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of film genres, is the Tail actor's typical style or genre compatible with the genre of the Head film?

**Where to Apply:** The entity descriptions of both the Head and Tail to identify genre keywords (e.g., "comedy," "drama," "action") and actor specializations (e.g., "comedian," "dramatic actor").

**Accept if:** The genre of the Head film aligns with the known acting style or common film genres of the Tail actor.

**Concrete Example:**
- For `[Positive]`: Principle: "Actors are often cast in genres where they have a proven track record or established persona." — Correct answer type: For the Head `Block-Heads` ("a comedy film"), a correct Tail is `Stan Laurel`, who is described as a "legendary... comedian." The genre match is perfect. — Hard Negative contrast: A classically trained dramatic actor known for serious Shakespearean roles would be a less plausible candidate for a slapstick comedy like `Block-Heads` than the film's actual cast.

**Rationale:** This pattern captures the common-sense notion that casting is not random. Directors cast actors who fit the roles and the overall tone of the film. Assessing this compatibility provides a powerful plausibility filter that is independent of the graph's structure.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | [Negative] | [High]     | [Semantic]        | As a primary filter to disqualify candidates in non-acting production roles. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | To confirm a candidate is an actor using objective graph structure.         |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | To confirm a candidate is an actor using their definition.                   |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To assess plausibility based on nationality/language alignment.            |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | To assess plausibility based on genre compatibility.                       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.2** is ranked first because it is a high-precision negative filter. Correctly identifying and removing candidates who are definitively the wrong type (e.g., an author who didn't act) is the most efficient way to narrow the search space.
- **Pattern 3.1** is ranked second. It is a deterministic, high-confidence check for the candidate's fundamental role as an actor. It is ranked below the negative filter but above the semantic textual check due to its objective nature.
- **Pattern 2.1** is ranked third. It serves the same purpose as 3.1 but relies on semantic interpretation of text, making it slightly less precise than a deterministic edge check. It is crucial for candidates who may be actors but have a sparsely connected graph profile.
- **Pattern 4.1** is ranked fourth. This general knowledge heuristic (nationality) is a powerful tool for assessing plausibility, often more rigid than genre, but it is still a heuristic with exceptions and thus ranked below the more definitive type-checking patterns.
- **Pattern 4.2** is ranked last. Genre compatibility is a useful signal but is the most "fuzzy" of the patterns, as actors can be versatile and genres can be subjective. It serves as a final plausibility check when other signals are weak or tied.