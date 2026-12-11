# Relation Analysis: `created_inv`

## 1. Basic Properties

**Core Meaning:** The Head (a creative work, typically a film) was created by the Tail (a person, typically a writer).

---

## 2. Textual Patterns

### Pattern 2.1: "Writer" Disambiguator in Name

**Signal:** [Positive] — The entity name explicitly includes a `(writer)` disambiguation tag, which is a strong, direct indicator of the entity's primary role.

**Confidence:** [High] — This is an explicit, machine-readable type annotation within the entity's name, making it a highly reliable signal.

**Verification Type:** [Deterministic] — This pattern involves a simple, unambiguous substring match in the entity name.

**Verification Query:** Does the Tail's entity name contain the literal string "(writer)"?

**Where to Look:** The Tail's entity name.

**Accept if:** The Tail's name contains the substring `(writer)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Frank Butler (writer)`): "Frank Butler (writer)" — Hard Negative contrast: The name `Jack Conway (filmmaker)` does not contain "(writer)".

**Rationale:** The `(writer)` suffix is a form of explicit typing in the KG's naming convention. It directly confirms that the entity's primary function is writing, which aligns perfectly with the `created` relation's semantics for films (i.e., screenplay writing).

### Pattern 2.2: Creator Profession Keyword Match

**Signal:** [Positive] — The Tail's description contains keywords for professions that create film or theater scripts, making them a plausible creator.

**Confidence:** [Medium] — While this correctly identifies the right type of professional, it doesn't guarantee they worked on the specific film in the query. Several hard negatives also match this pattern.

**Verification Type:** [Semantic] — The pattern requires identifying job titles within a sentence, which is an act of interpretation.

**Verification Query:** Does the Tail's definition contain keywords related to scriptwriting, such as "screenwriter" or "playwright"?

**Where to Look:** The Tail's entity definition text.

**Accept if:** The definition contains keywords like `screenwriter` or `playwright`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Willard Mack`): "Willard Mack was a prolific American actor, playwright, and director" — Hard Negative contrast: The definition for `Joseph Farnham` describes him as a "sculptor," a profession unrelated to filmmaking.

**Rationale:** This pattern identifies candidates whose profession aligns with the act of "creating" a film's story or script. It's a strong filter for identifying plausible candidates from a general pool of entities.

### Pattern 2.3: Mismatched Creative Profession

**Signal:** [Negative] — The Tail's description identifies them as a creator in a domain completely unrelated to film or theater, making it highly unlikely they created a film.

**Confidence:** [High] — An explicit description of a profession like "sculptor" is a strong indicator that the person does not write screenplays.

**Verification Type:** [Semantic] — This pattern requires understanding professional roles from the definition text.

**Verification Query:** Does the Tail's definition describe their primary profession as a creator in a field unrelated to film or play writing (e.g., "sculptor", "painter")?

**Where to Look:** The Tail's entity definition text.

**Accept if:** The definition contains keywords for creative professions outside of writing for performance, such as `sculptor`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Joseph Farnham`): "Joseph Farnham is a renowned American sculptor" — Correct answer contrast: The definition for `Frank Butler (writer)` explicitly states he is a "screenwriter and playwright," which is directly related to creating films.

**Rationale:** This pattern serves as a strong exclusion rule. If a person's documented profession is in a different artistic domain, they are not a plausible candidate for having written a specific film.

---

## 3. Structural Patterns

### Pattern 3.1: Competing Creative Role Edge

**Signal:** [Negative] — The candidate is already linked to the Head via a different, competing creative role (e.g., director, composer), making it unlikely they are also the writer.

**Confidence:** [High] — In film production, roles like writer, director, and composer are distinct. The presence of an edge for one role is strong evidence against the entity also filling the "creator" (writer) role for the same work.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges between the Head and the Tail.

**Verification Query:** Does an edge exist between the Head and the Tail with a relation type indicating a different creative contribution, such as `directed_inv` or `wroteMusicFor_inv`?

**Where to Check:** The Head entity's list of neighbors.

**Accept if:** The Tail appears as a neighbor of the Head connected by a relation like `directed_inv` or `wroteMusicFor_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jack Conway (filmmaker)`): The Head `Untamed (1929 film)` has the edge `- directed_inv -> \`Jack Conway (filmmaker)\``. — Correct answer contrast: The entity dictionary for `Untamed (1929 film)` shows no existing edges to the correct answer `Willard Mack`.

**Rationale:** This is a powerful and precise negative pattern. It leverages the fact that the KG models different creative contributions with distinct relations. If a candidate is already credited as the director or composer, they are not the writer, and this pattern correctly disqualifies them.

### Pattern 3.2: Candidate has `created` Edges

**Signal:** [Positive] — The candidate has outgoing `created` edges to other works, confirming their structural role as a "creator" within the knowledge graph.

**Confidence:** [Medium] — This pattern confirms the candidate is the right type of entity (a creator), which helps filter out non-creators or creators in other domains (like directors or composers who would have different outgoing edges). However, it doesn't confirm they created the specific work in the query.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail have at least one outgoing `created` edge to any other entity?

**Where to Check:** The Tail entity's list of neighbors.

**Accept if:** The Tail's neighbor list contains one or more `created ->` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Willard Mack`): `- created -> \`A Free Soul\`` — Hard Negative contrast: The hard negative `William Axt` has 21 outgoing `wroteMusicFor` edges but zero `created` edges, indicating he is a composer, not a writer.

**Rationale:** This structural pattern validates the entity's type based on its connections. An entity that has created other works is a plausible creator for the current work. This pattern effectively distinguishes writers (with `created` edges) from directors (with `directed` edges) or composers (with `wroteMusicFor` edges).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator-Product Domain Alignment

**Signal:** [Positive] — The Tail's profession is consistent with the domain of the Head entity, based on general knowledge of creative industries.

**Confidence:** [Low] — This is a general heuristic that is less precise than specific keyword matches or structural links. It serves as a good fallback when more direct evidence is unavailable.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of creative professions, is the Tail's professional domain (as described in their definition) consistent with creating the type of work represented by the Head (e.g., a film)?

**Where to Apply:** The entity definitions of the Head and Tail. The Head is a film, so the Tail should be a professional involved in writing for film or stage.

**Accept if:** The Tail's profession is known to involve writing scripts for performance (e.g., screenwriter, playwright), which aligns with the creation of a film.

**Concrete Example:**
- For `[Positive]`: Principle: "Films are based on scripts, which are written by screenwriters or playwrights." — Correct answer type: An entity described as a "playwright" (`Willard Mack`) is a plausible creator of a film. — Hard Negative contrast: An entity described as a "composer" (`William Axt`) contributes music, but does not "create" the film's story or script in the sense implied by this relation.

**Rationale:** This pattern applies real-world knowledge about creative roles to assess plausibility. It generalizes beyond specific keywords found in the KG, providing a semantic sanity check that the creator's profession matches the product. It is most useful when textual descriptions are vague or structural information is sparse.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates with competing roles on this work. |
| 2    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply to disqualify candidates from completely unrelated professions.        |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to find high-confidence candidates with explicit `(writer)` tags.    |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use to confirm the candidate has a structural history as a "creator".      |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use to identify plausible candidates based on profession keywords.         |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Fallback when other signals are absent to check for general domain alignment. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a highly precise, deterministic exclusion rule based on the specific work in question. It directly leverages the KG's relational schema to identify competing roles.
- **Pattern 2.3** is ranked second as another high-confidence negative pattern. Disqualifying a "sculptor" from having "created" a film is a very reliable inference.
- **Pattern 2.1** is the highest-ranked positive pattern due to its precision. The `(writer)` tag is an explicit annotation that is more reliable than interpreting a full-text definition.
- **Pattern 3.2** provides structural evidence of the candidate's role type, making it a good confirmation signal that is more robust than just text. It correctly filters candidates who are directors or composers by their lack of `created` edges.
- **Pattern 2.2** is a broader, semantic version of 2.1 and 3.2. It has good coverage for identifying plausible candidates but lower precision, as many writers may not have worked on the specific film.
- **Pattern 4.1** is ranked last as it is the most general and abstract. It provides a common-sense check but lacks the precision of patterns based on specific KG data points. It is best used as a final check or when other signals are unavailable.