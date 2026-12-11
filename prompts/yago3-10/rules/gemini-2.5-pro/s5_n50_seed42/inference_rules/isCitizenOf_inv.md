# Relation Analysis: `isCitizenOf_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person who is a citizen of the Head entity, which is a country or a historical state.

---

## 2. Textual Patterns

### Pattern 2.1: Demonym in Description

**Signal:** [Positive] — The presence of a country's demonym in a person's description is a very strong indicator of their citizenship.

**Confidence:** [High] — This pattern is highly reliable, although some hard negatives may also exhibit this signal due to incompleteness in the knowledge graph (e.g., a known Pakistani actor for whom the citizenship fact is missing).

**Verification Type:** [Semantic] — This requires matching the demonym (e.g., "Pakistani", "Brazilian"), which is a semantic interpretation of the Head entity name.

**Verification Query:** Does the Tail's description contain the adjectival form (demonym) of the Head entity's name?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The description contains a word like "Pakistani", "Brazilian", "Sri Lankan", "Polish", etc., corresponding to the Head country.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Haseena Moin`): "Haseena Moin is a renowned **Pakistani** dramatist, playwright, and screenwriter..." — Hard Negative contrast: For the query `(Sri Lanka, isCitizenOf_inv, ?)`, the hard negative `Tony Hoare`'s description is "Tony Hoare is a **British** computer scientist...", which lacks the "Sri Lankan" demonym.

**Rationale:** A person's nationality is a primary identifier and is almost always mentioned in their biographical summary, making this a highly reliable and high-coverage signal.

---

## 3. Structural Patterns

### Pattern 3.1: Politician of Country

**Signal:** [Positive] — Holding a political office in a country almost universally requires citizenship of that country.

**Confidence:** [High] — This is a very strong, almost definitional signal. If a person is a politician of a country, they are a citizen.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, unambiguous edge in the graph.

**Verification Query:** Does the Tail have an `isPoliticianOf` edge pointing to the Head entity?

**Where to Check:** The outgoing edges of the Tail entity.

**Accept if:** An edge of the form `(Tail, isPoliticianOf, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Juscelino Kubitschek`): `- isPoliticianOf -> \`Brazil\`` — Hard Negative contrast: For the query `(Brazil, isCitizenOf_inv, ?)`, the hard negative `Castro Alves` has no `isPoliticianOf` edge to `Brazil`. His neighbors are: `diedIn`, `graduatedFrom`, `hasGender`, `influences`, `influences_inv`.

**Rationale:** This pattern leverages a related, highly correlated relation. The `isPoliticianOf` relation is a more specific type of connection that implies the more general `isCitizenOf` relation.

### Pattern 3.2: Location-Based Connection (Lives In / Born In)

**Signal:** [Positive] — A person living in or being born in a location within a country is a strong indicator of citizenship, though not a guarantee.

**Confidence:** [Medium] — This is a strong heuristic but can have false positives, such as expatriates who live in a country without being citizens (`Roger Woolger` in Brazil) or people born in a country but holding other citizenship (`Tony Hoare` born in Sri Lanka).

**Verification Type:** [Deterministic] — This pattern relies on matching specific nodes and edges in the graph.

**Verification Query:** Does the Tail have a `livesIn` or `wasBornIn` edge to a location entity `X`, which in turn has an incoming `isLocatedIn_inv` edge from the Head?

**Where to Check:** The 1-hop neighbors of the Tail (for `livesIn`/`wasBornIn`) and the 1-hop neighbors of the Head (for `isLocatedIn_inv`).

**Accept if:** A common neighbor `X` is found such that `(Tail, livesIn | wasBornIn, X)` and `(Head, isLocatedIn_inv, X)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Haseena Moin`): `- livesIn -> \`Karachi\`` — The Head `Pakistan` has the corresponding edge: `- isLocatedIn_inv -> \`Karachi\``. — Hard Negative contrast: For the query `(Congress Poland, isCitizenOf_inv, ?)`, the hard negative `André-Louis Debierne` has `wasBornIn -> Paris` and `diedIn -> Paris`. The Head `Congress Poland` has no neighbors related to `Paris`, so no common location is found.

**Rationale:** People are most often citizens of the country where they were born and/or currently reside. This structural path formalizes that common-sense connection.

### Pattern 3.3: Affiliated with National Organization

**Signal:** [Positive] — Affiliation with a national-level organization, such as a national sports team or a country-specific political party, strongly suggests citizenship.

**Confidence:** [Medium] — This is a good signal, especially for athletes and politicians, but less general than location. The organization must be clearly national.

**Verification Type:** [Deterministic] — This pattern checks for a specific structural path involving an intermediate entity.

**Verification Query:** Does the Tail have an `isAffiliatedTo` edge to an entity `X` (e.g., a national team or party), which in turn has an incoming `isLocatedIn_inv` edge from the Head?

**Where to Check:** The neighbors of the Tail and Head entities.

**Accept if:** A path `Tail -[isAffiliatedTo]-> X <-[isLocatedIn_inv]- Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anderson Varejão`): `- isAffiliatedTo -> \`Brazil national basketball team\`` — The Head `Brazil` has the corresponding edge: `- isLocatedIn_inv -> \`Brazil national basketball team\``. — Hard Negative contrast: For the query `(Brazil, isCitizenOf_inv, ?)`, the hard negative `Roger Woolger` has no `isAffiliatedTo` edges that connect to an entity located in Brazil.

**Rationale:** Similar to the location pattern, this captures a strong real-world correlation. Representing a country in sports or being part of its national political fabric usually requires citizenship.

### Pattern 3.4: Born in the Capital

**Signal:** [Positive] — Being born in the capital city of a country or historical state is an indicator of a strong connection that may imply citizenship.

**Confidence:** [Low] — This is a weaker variant of the location pattern (3.2) and is prone to the same exceptions. It serves as a fallback when a direct `isLocatedIn` link is missing but a `hasCapital` link exists.

**Verification Type:** [Deterministic] — This pattern checks for a specific path through a shared capital city node.

**Verification Query:** Does the Tail have a `wasBornIn` edge to an entity `X`, where the Head has a `hasCapital` edge to the same entity `X`?

**Where to Check:** The outgoing edges of the Tail and Head entities.

**Accept if:** A common neighbor `X` is found such that `(Tail, wasBornIn, X)` and `(Head, hasCapital, X)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Marie Curie`): `- wasBornIn -> \`Warsaw\`` — The Head `Congress Poland` has the corresponding edge: `- hasCapital -> \`Warsaw\``. — Hard Negative contrast: For the query `(Congress Poland, isCitizenOf_inv, ?)`, the hard negative `Anatol Stern` also has `wasBornIn -> Warsaw`, but the correct answer `Marie Curie` also has this property. A better contrast is `André-Louis Debierne`, who was born in `Paris`, not `Warsaw`.

**Rationale:** This pattern is useful for historical entities where administrative boundaries (`isLocatedIn`) might be less consistently defined than the capital city. It provides a signal where other location patterns might fail.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental types of entities involved in a citizenship relation.

**Confidence:** [Low] — This is a basic sanity check and has low discriminative power among plausible candidates (which are typically all people), but it is essential for filtering out nonsensical options.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and the entity descriptions, is the Head a geopolitical state (like a country) and is the Tail a person?

**Where to Apply:** The entity names and descriptions.

**Accept if:** The Head entity is described as a country, state, or nation, and the Tail entity is described with a profession or role indicating they are a person.

**Concrete Example:**
- For `[Positive]`: Principle: "The `isCitizenOf` relation connects a person to a geopolitical entity." — Correct answer type: For `(Brazil, isCitizenOf_inv, Paulo Coelho)`, `Brazil` is a country and `Paulo Coelho` is a person (author). — Hard Negative contrast: A candidate like `University of São Paulo` would be invalid because it is an academic institution, not a person.

**Rationale:** This pattern captures the core selectional restrictions of the relation. While simple, it prevents category errors and ensures that only valid types of entities are considered as potential answers.

### Pattern 4.2: Temporal Consistency for Historical States

**Signal:** [Negative] — This pattern uses chronological reasoning to disqualify candidates for citizenship of historical states.

**Confidence:** [High] — If the chronological overlap is impossible, this is a definitive disqualification.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the Tail's biographical information (e.g., birth/death dates from the description) and the Head's known historical period, did the Tail's life fail to overlap with the period of the Head's existence?

**Where to Apply:** Entity descriptions, looking for dates or historical context (e.g., "19th century", "existed from 1918 to 1939").

**Accept if:** The Tail person died before the Head state was established, or was born after the Head state ceased to exist.

**Concrete Example:**
- For `[Negative]`: Principle: "A person cannot be a citizen of a state that did not exist during their lifetime." — Hard Negative type: For a query like `(Second Polish Republic, isCitizenOf_inv, ?)`, which existed 1918-1939, a person who died in 1910 would be an impossible candidate. — Correct answer contrast: The correct answer `Władysław Horodecki` (1863-1930) lived during the existence of the Second Polish Republic.

**Rationale:** This pattern introduces crucial real-world temporal logic that is often absent from the graph structure itself. It is particularly vital for queries involving historical entities, preventing anachronistic inferences.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Tail is a politician of the Head country.                         |
| 2    | 4.2        | [Negative] | [High]     | [Semantic]        | As a filter for historical Head entities to prune impossible candidates.   |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Tail's description contains the demonym of the Head country.      |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When the Tail is affiliated with a national-level organization in the Head. |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When the Tail was born in or lives in a location within the Head country.  |
| 6    | 3.4        | [Positive] | [Low]      | [Deterministic]   | As a fallback, when the Tail was born in the Head's capital city.          |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a basic sanity check that the Head is a state and the Tail is a person. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Politician of Country)** is ranked first because it is nearly a logical entailment of citizenship, offering the highest precision.
- **Pattern 4.2 (Temporal Inconsistency)** is ranked second as a high-precision negative filter. Eliminating impossible candidates early is highly efficient, especially for historical queries.
- **Pattern 2.1 (Demonym)** is ranked third. It has very high precision and broad coverage, making it the most powerful general-purpose positive signal.
- **Pattern 3.3 (Affiliation)** is ranked next as it is a specific, and thus fairly reliable, structural signal, stronger than the general location heuristic.
- **Pattern 3.2 (Location)** is a broader heuristic. It has good coverage but lower precision than the patterns above it, as evidenced by several hard negatives that fire this pattern.
- **Pattern 3.4 (Born in Capital)** is a weaker, more specific version of the location pattern, so it is ranked lower.
- **Pattern 4.1 (Type Constraint)** is ranked last. It is a fundamental prerequisite but offers the least discriminative power among plausible candidates, serving as a baseline check.