# Relation Analysis: `participatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an event (e.g., a battle, war, conflict), and the Tail is a geo-political or military entity (e.g., a country, empire, army, political faction) that took part in that event.

---

## 2. Textual Patterns

### Pattern 2.1: Participant Entity Type

**Signal:** [Positive] — This pattern identifies candidates that are the correct *type* of entity to be a participant in a conflict.

**Confidence:** [High] — Entities participating in wars and battles are almost exclusively states, political movements, or military organizations. This is a strong type constraint.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and description to determine its type, as there is no fixed vocabulary.

**Verification Query:** Does the Tail's name or description identify it as a state, empire, kingdom, republic, political organization, or military force?

**Where to Look:** The entity name and the first sentence of its description.

**Accept if:** The entity's name or definition contains keywords like "country", "empire", "kingdom", "republic", "state", "army", "forces", "government", "organization", or describes it as a political or military body.

**Concrete Example:**
- For `[Positive]`: Correct answer (`German Empire`): "German Empire was a historical state..." — Hard Negative contrast: A hypothetical hard negative like an individual person (e.g., `Winston Churchill`) or a simple location (e.g., `Amiens`) would fail this type check.

**Rationale:** This pattern acts as a fundamental filter, ensuring that only candidates of a plausible type are considered. Events are participated in by collective actors, not individuals or inanimate objects.

---

## 3. Structural Patterns

### Pattern 3.1: Head `happenedIn` Candidate

**Signal:** [Positive] — An event that happens within a country's borders strongly implies that country was involved, either as a combatant or as the territory being fought over, making it a highly relevant entity.

**Confidence:** [Medium] — This is a strong signal for involvement, but it doesn't distinguish between being a participant and being the location. In many cases, the location is also a participant (e.g., a country defending against an invasion), but sometimes it is not (e.g., a neutral country where a battle occurs).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `happenedIn` edge exist from the Head entity to the Tail candidate?

**Where to Check:** The Head entity's outgoing edges.

**Accept if:** The Head's neighbor list contains the entry `happenedIn -> {Tail}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Israel`): In Sample 4, the Head `Violence in the Israeli–Palestinian conflict 2007` has the edge `- happenedIn -> \`Israel\``. — Hard Negative contrast: For the same query, the candidate `Palestine Liberation Organization` does not have a direct `happenedIn` link from the Head.

**Rationale:** This pattern captures the direct geographical context of an event. If a battle or conflict is recorded as happening *in* a particular country or territory, that entity is a primary candidate for participation.

### Pattern 3.2: Component of a State-Level Participant

**Signal:** [Negative] — This pattern identifies candidates that are at the wrong level of granularity, such as a specific army when the nation-state is the more appropriate participant for a large-scale war.

**Confidence:** [High] — KGs often model entities at multiple levels of abstraction (e.g., `USA` and `US Army`). For large-scale events, the state-level entity is typically the correct participant, and its specific sub-components are considered incorrect duplicates or overly granular answers.

**Verification Type:** [Semantic] — Identifying a "component" relationship can involve various edges (`isLocatedIn`, `partOf`, etc.) and interpretation of entity names/descriptions.

**Verification Query:** Is the Tail candidate a specific military force (e.g., its name contains "Army", "Forces") of a larger state-level entity that is also a plausible or known participant?

**Where to Check:** The Tail candidate's outgoing edges (e.g., `isLocatedIn`) and its description.

**Accept if:** The candidate is a military unit and has a structural or descriptive link to a larger state entity that is a more appropriate answer for the event's scale.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Israel Defense Forces`): The entity `Israel Defense Forces` is the military of `Israel`. For the query `(Violence in the Israeli–Palestinian conflict 2007, participatedIn_inv, ?)`, `Israel` is a correct answer, making its specific army a less appropriate, overly granular answer. — Correct answer contrast: `Hamas` is a standalone political-military organization, not the official armed forces of a state-level entity that is also a correct answer.

**Rationale:** This pattern enforces a "correct scale" principle. It prevents the model from selecting both a country and its army as separate participants in a war, correctly identifying the more specific entity as the less-preferred answer.

### Pattern 3.3: Co-participation in Broader Conflicts

**Signal:** [Positive] — If a candidate participated in the same larger conflicts (e.g., "World War I", "Napoleonic Wars") as other known participants of the Head event, it indicates they were active in the same historical and military context.

**Confidence:** [Medium] — This is a strong signal of plausibility and helps group entities from the same historical era and alliance structure. However, participation in a larger war doesn't guarantee participation in every single battle of that war.

**Verification Type:** [Semantic] — This involves finding a shared "parent" event, which requires interpreting the meaning of the shared neighbor.

**Verification Query:** Does the Tail candidate have an outgoing `participatedIn` edge to a common "war" or "campaign" entity that other known participants of the Head event also participated in?

**Where to Check:** The outgoing `participatedIn` edges of the Tail candidate and other known correct answers.

**Accept if:** The Tail shares a `participatedIn -> {Event}` edge with one or more other correct answers for the same query.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Crimean Khanate`): For the query on `Battle of Keresztes`, the candidate `Crimean Khanate` has the edge `- participatedIn -> \`Long War (1591–1606)\``. Other correct answers like `Kingdom of Bohemia` and `Electorate of Saxony` also participated in this war, placing them all in the same conflict ecosystem. — Hard Negative contrast: For the query on `Battle of Amiens (1918)`, the hard negative `Kingdom of Italy` participated in WWI but its co-participation links are with different battles/fronts than the core participants of Amiens, making it less likely.

**Rationale:** This pattern uses transitivity to establish relevance. Entities that fight together (or against each other) in one context are more likely to be involved in related events. It's a powerful way to infer participation based on shared history.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Participant-Event Scale Matching

**Signal:** [Positive] — This pattern favors candidates whose organizational scale is appropriate for the scale of the event.

**Confidence:** [Medium] — This is a useful heuristic but requires some domain knowledge to judge the "scale" of both the event and the participant. It provides a good tie-breaker when structural signals are ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical knowledge, does the candidate's organizational scale (e.g., global empire, nation-state, regional faction, specific army corps) appropriately match the scale of the Head event (e.g., multi-continent war, regional battle, local skirmish)?

**Where to Apply:** The names and descriptions of the Head and Tail entities.

**Accept if:** The candidate is a nation-state for a major war, a national corps for a famous battle where it played a key role, or a specific faction for an internal conflict.

**Concrete Example:**
- For `[Positive]`: Principle: "Large-scale, multi-theater wars are primarily fought by nation-states or empires." — Correct answer type: For the `Pacific War`, a nation-state like the `United States` is an appropriate participant. — Hard Negative contrast: A specific army like the `Imperial Japanese Army` is generally too granular for a conflict of this scale; its parent entity, the `Empire of Japan`, is the more appropriate participant.

**Rationale:** This pattern refines the concept of a "participant" by considering historical context. It recognizes that while an army is part of a nation's war effort, in the context of a large-scale war, the nation itself is the entity considered to have "participated". This helps resolve ambiguity seen in cases like `British Empire` (correct) vs. `British Raj` (hard negative) for a specific WWI battle.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | Negative | High       | Semantic          | Always apply first to filter out candidates that are overly granular components of a better answer.       |
| 2    | 2.1        | Positive | High       | Semantic          | As a fundamental check to ensure the candidate is a valid type of entity (political/military actor).    |
| 3    | 3.1        | Positive | Medium     | Deterministic     | When the Head event has a direct `happenedIn` edge to the candidate; this is a very strong sign of relevance. |
| 4    | 4.1        | Positive | Medium     | Semantic          | To resolve ambiguity by matching the scale of the participant to the scale of the event.                  |
| 5    | 3.3        | Positive | Medium     | Semantic          | As a broader check to find plausible candidates that were active in the same historical/military context. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because it is a high-precision negative filter. Correctly identifying an overly specific candidate (e.g., an army instead of its country) is a powerful way to eliminate common hard negatives.
- **Pattern 2.1** is ranked second as it's a fundamental, high-confidence type check that should always be met.
- **Pattern 3.1** is ranked third because a direct structural link (`happenedIn`) is strong, explicit evidence of involvement, even if it's not perfectly decisive.
- **Pattern 4.1** is ranked fourth to apply domain reasoning about scale, which is crucial for resolving the granularity issues that Pattern 3.2 targets, but in a more general way.
- **Pattern 3.3** is ranked last because, while useful for establishing context and finding plausible candidates, it is the least precise. Many entities can share participation in a broad conflict without all being involved in a specific, smaller battle.