# Relation Analysis: `created_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a person who created the Head entity, which is typically a creative work like a film or television show. "Created" in this context usually refers to roles like writer, screenwriter, or producer.

---

## 2. Textual Patterns

### Pattern 2.1: Creator Role in Description

**Signal:** [Positive] — The candidate's description explicitly states a role associated with creation (writing, producing), which is direct evidence for the relationship.

**Confidence:** [High] — Descriptions of professionals in the film industry are often centered on their primary roles, making keywords like "screenwriter" or "producer" highly reliable indicators.

**Verification Type:** [Semantic] — This requires interpreting job titles within the description, not just exact string matching.

**Verification Query:** Does the Tail's description contain keywords indicating a creator role, such as "screenwriter", "writer", "producer", or "filmmaker"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The description contains one or more of the keywords: "screenwriter", "writer", "producer", "filmmaker".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ronald Bass`): "Ronald Bass is a renowned American **screenwriter** and film **producer**, known for his work on numerous successful films such as "Rain Man," "My Best Friend's Wedding," and "Sleeping with the Enemy."" — Hard Negative contrast: `Carmine Coppola`'s description ("renowned American composer, conductor, and musician") lacks these creator keywords.

**Rationale:** The `created` relation specifically pertains to the genesis of a creative work, a role fulfilled by writers and producers. An entity's professional description is a primary source for identifying this role. While some creators might lack these specific keywords, their presence is a very strong positive signal.

---

## 3. Structural Patterns

### Pattern 3.1: Prolific Creator

**Signal:** [Positive] — A candidate who has created other works is more likely to be a creator in general, increasing their plausibility for the current query.

**Confidence:** [Medium] — This is a strong heuristic, as creators are often repeat players. However, some hard negatives can also be prolific creators who did not work on the specific film in question, and some correct answers might be first-time creators.

**Verification Type:** [Deterministic] — This is a binary check for the existence of one or more `created` edges.

**Verification Query:** Does the candidate Tail have at least one outgoing `created` edge to any other entity?

**Where to Check:** The candidate Tail's outgoing edges.

**Accept if:** The candidate has one or more `created` -> `...` edges.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kevin Smith`): `- created -> \`Chasing Amy\`` — Hard Negative contrast: `George Carlin` has no outgoing `created` edges in his entity dictionary entry.

**Rationale:** This pattern leverages the fact that creation is a specialized skill, and individuals who do it once are likely to do it again. The absence of any `created` edges for a candidate makes them less likely to be a creator, while the presence of such edges provides positive evidence.

### Pattern 3.2: Candidate is the Composer

**Signal:** [Negative] — The role of a composer is distinct from that of a creator (writer/producer). If a candidate is credited as the composer, they are very unlikely to also be the creator in the sense of this relation.

**Confidence:** [High] — The `wroteMusicFor` relation is specific and typically mutually exclusive with the `created` relation for a given film. This provides a reliable disqualifying signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge type.

**Verification Query:** Does the candidate Tail have a `wroteMusicFor_inv` edge pointing to the Head entity?

**Where to Check:** The candidate Tail's incoming edges from the Head entity.

**Accept if:** The candidate has an edge `wroteMusicFor_inv -> {Head}`. In the sample data, this is visible as the Head having a `wroteMusicFor_inv` edge to the candidate.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Jon Brion`): In `Magnolia (film)`'s entry: `- wroteMusicFor_inv -> \`Jon Brion\`` — Correct answer contrast: The correct answer `Paul Thomas Anderson` is not linked to `Magnolia (film)` via `wroteMusicFor_inv`.

**Rationale:** Film production involves highly specialized roles. A person credited with writing the music is almost never the same person credited with writing the screenplay or producing the film. This makes the `wroteMusicFor_inv` link a strong negative indicator for the `created_inv` relation.

### Pattern 3.3: Actor With No Creator History

**Signal:** [Negative] — An actor in the film who has no history of creating other works is unlikely to be the creator of this one. This distinguishes actors-only from actor-creators.

**Confidence:** [High] — This pattern is precise because it doesn't penalize creators who also act (e.g., Adam Sandler). It specifically targets candidates who are only actors, which are common hard negatives.

**Verification Type:** [Deterministic] — This pattern combines two observable graph conditions: the presence of an `actedIn_inv` edge and the absence of any `created` edges.

**Verification Query:** Does the candidate Tail have an `actedIn_inv` edge to the Head AND have zero outgoing `created` edges in their own neighbor list?

**Where to Check:** The candidate Tail's relationship with the Head, and the candidate Tail's own outgoing edges.

**Accept if:** The candidate has an `actedIn_inv` edge to the Head AND their entity dictionary entry shows no outgoing `created` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Julianne Moore`): In `Magnolia (film)`'s entry: `- actedIn_inv -> \`Julianne Moore\``, and her own entry shows no outgoing `created` edges. — Correct answer contrast: `Adam Sandler` has an `actedIn_inv` edge to `Happy Gilmore`, but his own entry shows `created -> \`Billy Madison\``, so the negative pattern does not fire.

**Rationale:** Many hard negatives are actors who appeared in the film. While some actors are also creators, a candidate who acts in the film but has no other `created` works in the graph is very likely just an actor, not the creator. This pattern effectively filters out a large class of common false positives.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Creator Role Plausibility

**Signal:** [Positive] — This pattern uses domain knowledge about the film industry to assess if a candidate's profession is consistent with the role of a creator.

**Confidence:** [Low] — This is a fallback pattern for when specific textual keywords or structural signals are absent. It provides a general semantic check but is less precise than direct evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of filmmaking, is the candidate Tail's primary profession, as inferred from their description, one that typically "creates" a film (e.g., writer, producer, showrunner)?

**Where to Apply:** The Tail entity's description. This pattern applies the general principle that films are created by writers and producers, not actors, composers, or cinematographers.

**Accept if:** The candidate's description identifies them as being in a profession that is semantically equivalent to a writer or producer, even if those exact words are not used.

**Concrete Example:**
- For `[Positive]`: Principle: "Films are 'created' by writers and producers." — Correct answer type: `Dennis Potter` is described as a "playwright, screenwriter, and novelist," which are canonical creator roles. — Hard Negative contrast: `Imelda Staunton` is described as an "actress," a role that contributes to but does not "create" a film in the sense of this relation.

**Rationale:** This pattern formalizes the core meaning of the `created` relation. It serves as a crucial semantic backstop when more deterministic signals are unavailable, such as for a first-time creator (who would have no `created` edges) or when an entity description uses non-standard terminology for a creator role.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | If candidate is the composer for the Head, strongly disqualify.            |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | If candidate is an actor in the Head with no other creation history, disqualify. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | If candidate's description includes "writer," "producer," etc., strongly support. |
| 4    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | If candidate has created other works, it's a good positive signal.         |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback, check if the candidate's profession is plausible for a creator. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (Pattern 3.2, 3.3):** These are high-confidence, deterministic negative patterns that identify clear disqualifiers based on mutually exclusive roles (composer) or a common false-positive profile (actor-only). They are ranked first for their high precision in pruning the candidate space.
- **Rank 3 (Pattern 2.1):** This is the strongest positive signal. The presence of explicit creator keywords in a professional's biography is direct and highly reliable evidence. It is ranked below the negative patterns only because disqualification is often a more powerful initial filter.
- **Rank 4 (Pattern 3.1):** This structural pattern provides good evidence (history of creation) but is less precise than the textual role description, as prolific creators can be hard negatives for a specific work they weren't involved in.
- **Rank 5 (Pattern 4.1):** This is the most general pattern, serving as a semantic fallback. It is ranked last because it relies on interpretation rather than explicit graph evidence and is therefore the least precise. It is essential for cases where other signals are sparse.