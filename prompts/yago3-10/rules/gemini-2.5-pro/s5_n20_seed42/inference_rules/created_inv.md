# Relation Analysis: `created_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a work or organization, and the Tail is the person or group of people who created it.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Location or Organization

**Signal:** [Negative] — This is a strong type-constraint violation, as creations like films or software companies are made by people, not by geographical locations or other organizations.

**Confidence:** [High] — This pattern identifies candidates that are fundamentally the wrong type of entity to be a creator, making it a very reliable negative signal.

**Verification Type:** [Semantic] — It requires interpreting the Tail's description to determine if it represents a location, company, or other organization instead of a person.

**Verification Query:** "Is the Tail entity described as a location, city, company, or organization rather than a person?"

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description identifies it as a geographical location (e.g., "city", "state"), a company, a university, or another type of organization.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Richardson`): "Richardson, Texas is a vibrant city located in the Dallas-Fort Worth metroplex..." — Correct answer contrast: The description for `Adrian Carmack` identifies him as a "co-founder" and "artist," clearly a person.

**Rationale:** The `created_inv` relation connects a creation to its creator. In the context of films, software, and companies, the creators are people. Locations and organizations are not creators in this sense, so candidates of this type can be confidently rejected.

### Pattern 2.2: Tail is a Fictional Character

**Signal:** [Negative] — A fictional character cannot create a real-world entity like a film or a company.

**Confidence:** [High] — This is a definitive exclusion criterion based on the nature of the entity.

**Verification Type:** [Deterministic] — This pattern checks for the explicit phrase "fictional character," which is a clear and unambiguous signal.

**Verification Query:** "Does the Tail's description explicitly state it is a fictional character?"

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description contains the phrase "fictional character".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hal Law`): "Hal Law is a fictional character in the science fiction novel 'The Hitchhiker's Guide to the Galaxy'..." — Correct answer contrast: The description for the correct answer `Hal Yates` identifies him as a "chef and restaurateur," a real-world profession.

**Rationale:** This pattern correctly identifies and excludes entities that exist only in fiction and therefore cannot have a creator role for real-world artifacts present in the knowledge graph.

### Pattern 2.3: Tail Description Mentions Creating the Head

**Signal:** [Positive] — This is direct textual evidence of the specific relationship between the Tail and the Head.

**Confidence:** [High] — A direct mention of the Head entity in the Tail's description in a creative context (e.g., "founder of [Head]") is the strongest possible textual signal.

**Verification Type:** [Semantic] — It requires matching the Head entity's name within the Tail's description and understanding the context.

**Verification Query:** "Does the Tail's description contain the name of the Head entity in a context of founding, creating, or designing it?"

**Where to Look:** The Tail's description text.

**Accept if:** The Tail's description text contains the name of the Head entity, especially following phrases like "co-founder of," "creator of," or "designer of."

**Concrete Example:**
- For `[Positive]`: Correct answer (`Adrian Carmack`): "Adrian Carmack is a co-founder of id Software..." — Hard Negative contrast: The description for the hard negative `Ion Storm` does not mention `Id Software`.

**Rationale:** This pattern captures explicit statements of the creation relationship within the entity definitions. While not always present (low recall), it is extremely precise when it fires.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is the Director of the Head

**Signal:** [Positive] — For creative works like films, the director is very frequently also a creator (e.g., writer or producer).

**Confidence:** [Medium] — This is a strong heuristic, as directors are central to a film's creation. However, the dataset sometimes distinguishes between directing and creating (writing/producing), as seen in the `Wild Poses` sample, so it's not a perfect one-to-one mapping.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** "Does an edge `(Head, directed_inv, Tail)` exist in the graph?"

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The Head has a `directed_inv` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Woody Allen`): The entity `Deconstructing Harry` has the edge `- directed_inv -> \`\_\_Woody Allen\``. — Hard Negative contrast: The hard negative `Lowell Ganz` has no `directed_inv` edge from `Deconstructing Harry`.

**Rationale:** The presence of a `directed_inv` edge from a film (Head) to a person (Tail) indicates a primary creative role. This structural link is a strong, though not infallible, proxy for the `created_inv` relationship.

### Pattern 3.2: Tail is a Creator of Other Works

**Signal:** [Positive] — An entity that has created other works is a plausible creator, confirming it belongs to the correct class of entities for this relation.

**Confidence:** [Medium] — This pattern is effective at identifying entities with a history of creation, which is a necessary property of a candidate. However, it doesn't link the candidate to the specific Head, and many hard negatives are also prolific creators.

**Verification Type:** [Deterministic] — This pattern checks for the existence of at least one outgoing `created` edge from the Tail.

**Verification Query:** "Does the Tail have at least one outgoing `created` edge to any entity?"

**Where to Check:** The Tail entity's list of neighbors.

**Accept if:** The Tail's neighbor list contains one or more outgoing `created` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Robert Altman`): The `Robert Altman` entity has the edge `- created -> \`\_\_Thieves Like Us (film)\``. — Hard Negative contrast: The hard negative `Glenda Jackson` is an actress with many `actedIn` edges but no `created` edges in her neighbor list.

**Rationale:** This pattern verifies that the candidate has the functional role of a "creator" within the graph. It helps to filter out candidates who are related to the Head in other ways (e.g., actors) but are not creators themselves.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator-Creation Type Compatibility

**Signal:** [Positive] — This pattern enforces a fundamental ontological constraint that the creator's type must be compatible with the creation's type.

**Confidence:** [High] — The principle that specific types of creations require specific types of creators is universally applicable and highly reliable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Tail a plausible type of creator for the Head's type of creation?"

**Where to Apply:** The names and descriptions of the Head and Tail entities to infer their types and the compatibility between them.

**Accept if:** The Tail is a person or group of people whose profession or skills are relevant to creating the Head. For example, if the Head is a film, the Tail should be a person known as a writer, director, or producer. If the Head is a software company, the Tail should be a founder, developer, or entrepreneur.

**Concrete Example:**
- For `[Positive]`: Principle: "Software companies are founded by people with technical or entrepreneurial skills." — Correct answer type: For the Head `Id Software`, a correct Tail like `John D. Carmack` is described as a "pioneering video game developer," which is a perfectly compatible creator type. — Hard Negative contrast: A hard negative like `Richardson` (a city) is not a person and thus cannot be a founder, violating the type compatibility principle.

**Rationale:** This pattern uses common-sense reasoning about the world to validate a candidate. It serves as a robust fallback when more direct textual or structural evidence is missing, ensuring that candidates are at least semantically plausible. It generalizes several textual signals into a single, powerful principle.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Positive] | [High]     | [Semantic]        | Always check first; provides direct, high-precision evidence.              |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to reject non-person candidates.          |
| 3    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply as a high-precision filter to reject fictional characters.           |
| 4    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | For film/media Heads, check for a `directed_inv` link as a strong signal.  |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use to confirm the candidate is a "creator" type, especially for non-films. |
| 6    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a general semantic check, especially if other signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.3** is ranked first because it represents direct textual confirmation of the specific relationship, making it the most precise signal available.
- **Patterns 2.1 and 2.2** are ranked next as they are high-precision negative filters that can quickly eliminate entire classes of incorrect candidates (locations, organizations, fictional characters) based on fundamental type mismatches.
- **Pattern 3.1** is ranked fourth because the `directed_inv` relation is a very strong structural proxy for creation in the context of films, though it is not universally applicable to all creation types and has occasional exceptions.
- **Pattern 3.2** is ranked lower because confirming a candidate is a "creator" in general is less specific than linking them as the director of the specific Head. It's a good heuristic but less precise than the patterns above it.
- **Pattern 4.1** is ranked last. While having high confidence in its principle, it relies on general semantic interpretation, making it a fallback for when more concrete, observable evidence from the graph (text or structure) is unavailable or inconclusive.