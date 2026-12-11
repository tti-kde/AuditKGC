# Relation Analysis: `edited_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a film, and the Tail is a person who edited that film.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Film Editor

**Signal:** [Positive] — This pattern confirms that the candidate has the correct profession for the relationship.

**Confidence:** [High] — The relation `edited_inv` semantically requires the Tail to be a film editor. An entity whose description confirms this profession is a very strong candidate.

**Verification Type:** [Semantic] — This requires interpreting the definition to identify phrases related to the profession of film editing, not just a literal keyword match.

**Verification Query:** Does the Tail's definition describe them as a film editor or as someone who edits films?

**Where to Look:** The Tail's description text.

**Accept if:** The description contains phrases like "film editor", "edited films", "work on... films", or similar descriptions of a career in film editing.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mark Warner (film editor)`): "Mark Warner (film editor) is a highly skilled and experienced **film editor** known for his work on a variety of films across different genres." — Hard Negative contrast: The definition for `J. Terry Williams` is "renowned archaeologist and author," which has no connection to film editing.

**Rationale:** The `edited_inv` relation connects a film to its editor. Therefore, the most fundamental property of a correct candidate is that their profession is indeed "film editor". This pattern captures this essential type constraint.

### Pattern 2.2: Incompatible Profession in Tail Definition

**Signal:** [Negative] — The presence of a clear, non-film-related profession is strong evidence against the candidate.

**Confidence:** [High] — An entity defined by a profession like "architect" or "physicist" is extremely unlikely to be the editor of a film, even accounting for potential data noise.

**Verification Type:** [Semantic] — This requires identifying profession names in the text and judging their incompatibility with film editing.

**Verification Query:** Does the Tail's definition state a primary profession that is unrelated to filmmaking (e.g., scientist, architect, businessperson, athlete)?

**Where to Look:** The Tail's description text.

**Accept if:** The description contains keywords for professions clearly outside of the film industry, such as "archaeologist", "architect", "financial analyst", "physicist", "baseball player", "entrepreneur".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`J. Terry Williams`): "J. Terry Williams is a renowned **archaeologist and author**, known for his expertise in Native American history and culture..." — Correct answer contrast: The definitions for correct answers like `Mark Warner (film editor)` ("film editor") or `Harold D. Schuster` ("film director and editor") are directly related to filmmaking.

**Rationale:** This pattern acts as a powerful filter to eliminate candidates that are clearly of the wrong type. While KGs can be noisy, an explicit definition of a different, specific profession is a very strong negative signal.

### Pattern 2.3: Tail Name Suffix Disambiguator

**Signal:** [Positive] — The presence of a disambiguation suffix like "(film editor)" is a strong, explicit indicator of the entity's professional role.

**Confidence:** [Medium] — While a strong signal, many correct editors do not have this suffix in their name, and many hard negatives (who are also editors) do. It is a good but not definitive signal.

**Verification Type:** [Deterministic] — This is a simple, literal check for a substring in the entity's name.

**Verification Query:** Does the Tail's entity name contain the literal string "(film editor)" or "(editor)"?

**Where to Look:** The Tail's entity name.

**Accept if:** The name string contains the substring `(film editor)` or `(editor)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mark Warner (film editor)`): "Mark Warner **(film editor)**" — Hard Negative contrast: Many hard negatives like `J. Terry Williams` or `Raimondo Crociani` lack this professional designator in their name, indicating they are likely not film editors.

**Rationale:** In knowledge graphs, parenthetical suffixes are often used to disambiguate entities with the same name. A suffix like `(film editor)` is an explicit statement of the entity's type and profession, making it a reliable, though not universally present, positive signal.

---

## 3. Structural Patterns

N/A

**Rationale:** The provided samples show no common neighbors between the Head (film) and Tail (editor). Furthermore, the hard negatives are predominantly other film editors, meaning a basic structural check for outgoing `edited` edges on the candidate is not discriminative in this context. The most promising structural patterns, such as checking for collaborator cliques (e.g., editor working with the same director on other films), cannot be verified with the 1-hop neighbor information available in the provided Entity Dictionary. Therefore, reliable inference must depend on textual and general knowledge patterns.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Director-Editor Collaboration History

**Signal:** [Positive] — This pattern leverages the domain knowledge that directors often form long-term professional relationships with specific editors.

**Confidence:** [High] — A documented history of collaboration between a director and an editor is one of the strongest real-world predictors for that editor working on the director's next film.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general film knowledge, is the Tail (editor) known to have previously or subsequently collaborated with the director of the Head (film)?

**Where to Apply:** First, identify the director of the Head film (often available via a `directed_inv` edge or in the film's description). Then, consult general domain knowledge (e.g., film databases like IMDb, encyclopedias) to check the Tail's filmography for other films made with that same director.

**Accept if:** The Tail has a known history of working on other projects with the director of the Head film.

**Concrete Example:**
- For `[Positive]`: Principle: "Film directors frequently re-hire editors they trust, forming collaborative partnerships that can span many films." — Correct answer type: "For the film `Dolores Claiborne` (directed by Taylor Hackford), the correct editor `Mark Warner` also edited Hackford's film `The Devil's Advocate`. This prior collaboration makes him a highly plausible candidate." — Hard Negative contrast: "Other qualified editors who were candidates for `Dolores Claiborne`, such as `Don Zimmerman` or `Carol Littleton`, do not have a known history of collaboration with director Taylor Hackford, making them less likely choices for this specific project."

**Rationale:** This pattern is crucial for discriminating between multiple qualified candidates. When several candidates are plausible film editors (passing textual checks), evidence of a specific professional relationship with the film's director provides a powerful, targeted signal that KG-level textual or structural features alone cannot capture.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.2        | Negative | High       | Semantic          | Always apply first to prune candidates with clearly incorrect professions. |
| 2    | 2.1        | Positive | High       | Semantic          | Apply to remaining candidates to confirm they are the correct professional type. |
| 3    | 4.1        | Positive | High       | Semantic          | Apply to discriminate between multiple, otherwise qualified, editor candidates. |
| 4    | 2.3        | Positive | Medium     | Deterministic     | Use as a confirmatory signal or when definitions are ambiguous/missing.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 2.2 - Incompatible Profession):** This is ranked first because it is a high-precision negative filter. Eliminating candidates that are demonstrably the wrong type is the most efficient first step in the reasoning process.
- **Rank 2 (Pattern 2.1 - Tail is a Film Editor):** This is the positive counterpart to the first pattern and the most fundamental check for correctness. It ensures the candidate meets the basic semantic requirement of the relation.
- **Rank 3 (Pattern 4.1 - Director-Editor Collaboration):** This pattern is ranked third because it is the most powerful tool for discriminating *among* candidates who have already passed the basic profession checks. It addresses the core challenge presented by the hard negatives (i.e., "which of these editors is the right one?"). It is placed below the textual type checks because it requires more complex, often external, reasoning.
- **Rank 4 (Pattern 2.3 - Tail Name Suffix):** This pattern is ranked last. While useful and deterministic, it is less reliable than a full-text definition (Pattern 2.1) and less discriminative than the collaboration history (Pattern 4.1). It serves as a good, low-cost heuristic or a fallback signal.