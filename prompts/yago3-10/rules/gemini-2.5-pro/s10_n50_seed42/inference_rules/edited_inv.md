# Relation Analysis: `edited_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a film that was edited by the Tail, which is a person. This is the inverse of the `edited` relation, meaning `(Tail, edited, Head)` is the underlying fact.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Film Editor

**Signal:** [Positive] — This is a direct signal that the candidate has the correct profession for the `edited_inv` relation.

**Confidence:** [High] — While some entity descriptions are incomplete, a candidate explicitly described as a "film editor" is a very strong match for a relation about film editing.

**Verification Type:** [Semantic] — The pattern looks for the concept of "editor" which can be expressed in multiple ways (e.g., "film editor", "edited numerous films").

**Verification Query:** Does the Tail's definition describe them as a "film editor" or "editor"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains phrases like "film editor", "editor", or mentions their work in editing.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anne V. Coates`): "Anne V. Coates is a highly acclaimed British **film editor**, known for her work on numerous iconic films..." — Hard Negative contrast: The description for `Anurag Basu` is "renowned Indian film director, screenwriter, and producer," which does not mention editing, making him a less likely candidate.

**Rationale:** The relation `edited_inv` connects a film to its editor. A candidate whose profession is explicitly stated as "film editor" in their description is highly likely to be a correct answer, assuming they are not ruled out by more specific patterns.

### Pattern 2.2: Tail Name Contains "(film editor)" Suffix

**Signal:** [Positive] — The suffix is an explicit, unambiguous type annotation indicating the candidate's profession.

**Confidence:** [High] — This naming convention is a deliberate and reliable way to disambiguate entities and state their primary role.

**Verification Type:** [Deterministic] — This is a simple, literal substring match against the entity's name.

**Verification Query:** Does the Tail's entity name contain the exact substring " (film editor)"?

**Where to Look:** The Tail entity's name.

**Accept if:** The entity name string contains ` (film editor)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mark Warner (film editor)`): "Mark Warner **(film editor)**" — Hard Negative contrast: This pattern also fires on other candidates of the correct type, like `Don Zimmerman (film editor)`. This indicates that while the pattern confirms the candidate is a valid *type* of answer, it does not uniquely identify the correct one and must be used with other signals.

**Rationale:** The `(film editor)` suffix is a strong, explicit signal that the candidate belongs to the correct class of entities for this relation. While it may not distinguish between the correct editor and other editors for the same film, it is a crucial filter for identifying plausible candidates.

### Pattern 2.3: Tail Has a Competing Profession

**Signal:** [Negative] — This pattern identifies candidates whose profession is specified as something other than film editing, making them less likely to be the editor.

**Confidence:** [Medium] — A person can have multiple roles (e.g., director and editor), but if their description is detailed and *only* mentions other roles like "director" or "producer", it's evidence against them being the editor.

**Verification Type:** [Semantic] — It requires interpreting the description to see if a non-editing role is presented as the primary or sole profession.

**Verification Query:** Does the Tail's definition describe a role in filmmaking (like director, producer, actor) while omitting any mention of "editor" or "editing"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains keywords like "director", "producer", "actor", or "screenwriter" but lacks "editor" or "editing".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Anurag Basu`): "Anurag Basu is a renowned Indian film **director, screenwriter, and producer**..." — Correct answer contrast: The correct answer for the same query, `Akiv Ali`, is described as a "Bollywood film **editor and director**," explicitly including the required role.

**Rationale:** This pattern identifies candidates who are associated with the film industry but likely in a capacity other than editor. This is a useful negative signal, especially when structural evidence is sparse. Its confidence is medium because descriptions can be incomplete.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Has Outgoing `edited` Edges

**Signal:** [Positive] — This is the most direct structural evidence that the candidate is a film editor.

**Confidence:** [High] — The existence of `edited` edges to other films is a reliable, verifiable indicator of the candidate's profession, often more accurate than incomplete text descriptions.

**Verification Type:** [Deterministic] — This is a direct check for the presence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `edited` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of the form `edited -> [some film]`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anne V. Coates`): `- edited -> Aces High (film)` — Hard Negative contrast: For the query on `Life in a... Metro`, the hard negative `Anurag Basu` has no outgoing `edited` edges in his neighbor list (`- directed -> Life in a... Metro`, `- hasGender -> male`, `- hasWonPrize -> Filmfare Awards`), making him an invalid candidate for an editor role.

**Rationale:** A person cannot be an answer for the `edited_inv` relation if they are not an editor. The most reliable structural proof of being an editor is having `edited` relations to other films in the knowledge graph. This is a fundamental prerequisite.

### Pattern 3.2: Competing Structural Role

**Signal:** [Negative] — This pattern identifies candidates who are already connected to the Head film in a different, non-editing capacity.

**Confidence:** [High] — If a person is already identified as the director or an actor in a film, it is highly improbable they are also the editor unless a separate `edited` relation also exists. This provides a strong basis for exclusion.

**Verification Type:** [Deterministic] — This involves checking for a specific incoming edge from the candidate to the Head entity.

**Verification Query:** Does the Head entity have an incoming edge from the Tail with a relation type other than `edited_inv` (e.g., `directed_inv`, `actedIn_inv`)?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains an edge pointing to the Tail candidate with a type like `directed_inv`, `actedIn_inv`, `created_inv`, or `wroteMusicFor_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Anurag Basu`): In the query for `(Life in a... Metro, edited_inv, ?)`, the Head entity `Life in a... Metro` has the neighbor `- directed_inv -> Anurag Basu`. This shows he directed the film, making it very unlikely he was also the editor. — Correct answer contrast: The correct answer, `Akiv Ali`, has no such pre-existing structural link to `Life in a... Metro`.

**Rationale:** This pattern leverages the principle of mutually exclusive roles. A person's established role in a film's production (e.g., director) is strong evidence against them holding a different, unstated role (e.g., editor).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Chronological Plausibility

**Signal:** [Positive] — This pattern supports candidates whose professional careers align chronologically with the production of the film.

**Confidence:** [Medium] — This is a strong heuristic, as editors must be professionally active when a film is made. However, careers can be long or have gaps, so it's not an absolute rule, making it a medium-confidence signal.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Was the Tail professionally active around the year the Head film was released?

**Where to Apply:** Infer the release year of the Head film (often from its name, e.g., `(1944 film)`). Infer the Tail's active years by examining the years of other films they edited (via their `edited` neighbors).

**Accept if:** The Head film's release year falls within or is reasonably close to the range of years of other films edited by the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "A film is edited by someone who was active at the time of its production." — Correct answer type: For `Boom Town (film)` (1940), the correct editor `Blanche Sewell` has credits like `The Wizard of Oz (1939 film)` and `Broadway Melody of 1936`, confirming she was active in the correct time period. — Hard Negative contrast: A hypothetical editor whose credits are all from the 21st century would be an impossible candidate for a 1940 film. This principle helps filter out anachronistic choices.

**Rationale:** This pattern applies real-world logic about time and careers to constrain the set of plausible candidates. It is particularly useful when multiple candidates are of the correct type (film editor) but only one was active in the relevant era, providing a signal that purely structural or textual patterns might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | Negative | High       | Deterministic     | Always apply first to prune candidates with a known, competing role.       |
| 2    | 3.1        | Positive | High       | Deterministic     | As a primary filter; the candidate must be a structurally confirmed editor. |
| 3    | 2.2        | Positive | High       | Deterministic     | To confirm editor type if the name is explicitly tagged.                   |
| 4    | 2.1        | Positive | High       | Semantic          | To confirm editor type using description text when available.              |
| 5    | 4.1        | Positive | Medium     | Semantic          | As a tie-breaker or filter when multiple plausible editors exist.          |
| 6    | 2.3        | Negative | Medium     | Semantic          | To weakly penalize candidates whose descriptions suggest other roles.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-precision negative filter. Disqualifying a candidate based on a competing structural role (`directed_inv`, etc.) is one of the most reliable inferences that can be made.
- **Pattern 3.1** is ranked second as it's the most reliable positive signal for establishing the candidate's required profession. Graph structure (`edited` edges) is more dependable than text.
- **Patterns 2.2 and 2.1** are ranked next. They also confirm the candidate's profession but rely on text (name and description), which can be less complete or reliable than graph structure. The deterministic name tag (2.2) is slightly more reliable than the semantic description (2.1).
- **Pattern 4.1** is ranked lower because it is a heuristic. Chronological plausibility is a powerful filter but is less definitive than direct structural or textual evidence of a person's role. It's best used to refine a list of already-plausible candidates.
- **Pattern 2.3** is ranked last because it is the least certain. Relying on the *absence* of a term in a description is risky due to data incompleteness. It provides a weak signal that should only be considered when all other patterns are inconclusive.