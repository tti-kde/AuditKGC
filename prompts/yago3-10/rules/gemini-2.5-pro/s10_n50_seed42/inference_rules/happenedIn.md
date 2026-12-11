# Relation Analysis: `happenedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (an event, such as a battle, war, or campaign) took place within the geographical or political boundaries of the Tail entity (a location, such as a city, region, country, or historical state).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name in Head Name

**Signal:** [Positive] — An event is often named after the primary location where it occurred.

**Confidence:** [High] — This is a very strong and direct signal based on common naming conventions for historical events.

**Verification Type:** [Deterministic] — This is a simple substring match which is either true or false.

**Verification Query:** Does the Head entity's name contain the Tail entity's name as a substring?

**Where to Look:** The full string of the Head entity name and the Tail entity name.

**Accept if:** The Tail entity's name is found within the Head entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Somalia`): The Head name "War in **Somalia** (2009–present)" contains the Tail name "Somalia". — Hard Negative contrast: The Head name "War in Somalia (2009–present)" does not contain the string "Puntland".

**Rationale:** Events like wars are frequently named for the country or region in which they are fought. This pattern directly captures this common naming convention, making it a highly reliable indicator.

### Pattern 2.2: Tail Name in Head Definition

**Signal:** [Positive] — The description of an event almost always specifies its location, often mentioning the modern name of the place.

**Confidence:** [High] — An event's definition is designed to provide key context, and location is a primary piece of that context.

**Verification Type:** [Semantic] — This requires matching entity names, which may include variations like "modern-day Lyon" for the entity `Lyon`.

**Verification Query:** Does the Head entity's definition contain the name of the Tail entity?

**Where to Look:** The description text of the Head entity.

**Accept if:** The Head's description text contains a phrase that matches or refers to the Tail entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lyon`): The definition of `Battle of Lugdunum` is "Battle of Lugdunum was a significant battle that took place in 197 AD between the Roman armies of Septimius Severus and his rival Clodius Albinus near the city of Lugdunum (modern-day **Lyon**, France)..." — Hard Negative contrast: The definition of `Battle of Lugdunum` does not mention "Moesia".

**Rationale:** The textual description of an event is a primary source of information. When it explicitly names a location, it is one of the most reliable signals available for the `happenedIn` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Location Hierarchy Path

**Signal:** [Positive] — Events are often located in a specific place (e.g., a city), which is itself located in a larger region (e.g., a country). This pattern identifies the larger region.

**Confidence:** [High] — This pattern follows a logical transitive property of location (`Event -> isLocatedIn -> City -> isLocatedIn -> Country` implies `Event -> happenedIn -> Country`).

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph, which is a binary check.

**Verification Query:** Does the Head have an `isLocatedIn` edge to an intermediate entity `X`, which in turn has an `isLocatedIn` edge to the Tail (or, equivalently, the Tail has an `isLocatedIn_inv` edge from `X`)?

**Where to Check:** The 1-hop neighbors of the Head and Tail entities.

**Accept if:** A common neighbor `X` is found such that `Head -isLocatedIn-> X` and `Tail -isLocatedIn_inv-> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`France`): `Battle of Lugdunum`: `- isLocatedIn -> \`Lyon\`` — `France`: `- isLocatedIn_inv -> \`Lyon\``. The intermediate entity is `Lyon`. — Hard Negative contrast: The hard negative `Italy` has no `isLocatedIn_inv` edge from `Lyon`.

**Rationale:** This pattern formalizes the common-sense reasoning that if a battle happened in Lyon, and Lyon is in France, then the battle happened in France. It is a highly precise structural inference rule.

### Pattern 3.2: Location Contains Participants

**Signal:** [Positive] — If sub-regions of a larger geographical area are participants in an event, it is strong evidence that the event happened in that larger area.

**Confidence:** [High] — This pattern identifies the main theater of a conflict by observing which smaller entities within it were involved.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path involving two different relation types.

**Verification Query:** Does the Head share any neighbors `X` with the Tail, where the path is `Head -participatedIn_inv-> X` and `Tail -isLocatedIn_inv-> X`?

**Where to Check:** The 1-hop neighbors of the Head and Tail entities.

**Accept if:** A common neighbor `X` is found such that `Head` has a `participatedIn_inv` edge to `X`, and `Tail` has an `isLocatedIn_inv` edge to `X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Somalia`): `War in Somalia (2009–present)`: `- participatedIn_inv -> \`Puntland\`` — `Somalia`: `- isLocatedIn_inv -> \`Puntland\``. The intermediate entity `Puntland` is a participant located within `Somalia`. — Hard Negative contrast: The hard negative `Ethiopia` does not have an `isLocatedIn_inv` edge from `Puntland`, `Galmudug`, or other known participants of the war.

**Rationale:** This pattern effectively identifies the location of a conflict by finding a containing region that encompasses the conflict's participants. It is particularly useful for civil wars or regional conflicts where participants are also sub-regions of a country.

### Pattern 3.3: Candidate is Primarily a Participant

**Signal:** [Negative] — An entity that is a participant in many events but is not itself a geographical container is likely an actor, not the location, especially for a specific battle.

**Confidence:** [Medium] — This is a strong heuristic for distinguishing political actors from geographical settings, but it can fail when a country is both the location and the primary participant (e.g., a war fought entirely on its own soil).

**Verification Type:** [Semantic] — This requires comparing the prevalence of different relation types for an entity, which is an interpretive task.

**Verification Query:** Is the Tail entity's primary role in the graph that of a participant in events, rather than a geographical container?

**Where to Check:** The Tail entity's neighbor list, specifically looking at the counts and types of outgoing relations like `participatedIn` versus `isLocatedIn_inv`.

**Accept if:** The Tail entity has a high number of outgoing `participatedIn` edges and a low number (or zero) `isLocatedIn_inv` edges, suggesting it is an actor, not a location.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Prussia`): `Prussia` has `participatedIn(43)` as a top relation. For the query `(Battle of Wilhelmsthal, happenedIn, ?)`, `Prussia` was a participant, but the battle occurred in `Germany`. — Correct answer contrast: The correct answer `Germany` has `isLocatedIn_inv(633)` as its top relation, clearly marking it as a geographical container.

**Rationale:** Many hard negatives are participants in an event, not the location itself. This pattern helps to disqualify candidates that are clearly defined in the graph as political/military actors rather than geographical stages.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Historical Location Mapping

**Signal:** [Positive] — Events that occurred in historical states can be mapped to modern-day countries that now encompass that territory.

**Confidence:** [Medium] — This is a reliable principle, but its application depends on having the knowledge to map historical territories to modern ones, which may not always be present in the graph.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a modern geographical entity (e.g., country) that is known to contain the historical location of the Head event?

**Where to Apply:** Apply when the Head is a historical event and candidates include modern countries. The reasoning connects historical polities (e.g., `Electorate of Brunswick-Lüneburg`) to their modern geographical successors (e.g., `Germany`).

**Accept if:** The event is known from history to have taken place within the modern boundaries of the Tail entity, even if the contemporary actors were different historical states.

**Concrete Example:**
- For `[Positive]`: Principle: "Historical battles are located in the modern countries that contain the battlefield." — Correct answer type: For `(Battle of Wilhelmsthal, happenedIn, ?)`, the correct answer `Germany` is correct because Wilhelmsthal is a location in modern Germany, even though the battle in 1762 involved entities like `Prussia` and `Landgraviate of Hesse-Kassel`. — Hard Negative contrast: `Kingdom of Great Britain` was a participant, but the battle did not take place on its territory, so the modern successor (United Kingdom) is not a valid location.

**Rationale:** This pattern is crucial for bridging the gap between historical political maps and modern geography. Textual and structural signals might point to historical states that no longer exist; this pattern correctly identifies the modern country where the event "happenedIn".

### Pattern 4.2: Geographical Scope Matching

**Signal:** [Positive] — The geographical scale of the location should be appropriate for the scale of the event.

**Confidence:** [Low] — This is a soft heuristic used for ranking candidates rather than making a definitive judgment, as the "correct" scope can be subjective.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity's geographical scale (city, region, country, continent) logically match the scale of the event implied by the Head's name (e.g., "Battle", "War", "Front", "World War")?

**Where to Apply:** Use as a ranking principle when multiple plausible location candidates of different sizes are found.

**Accept if:** The Tail's scope is a good match for the Head's scope. For example, a "Front" or "World War" matches a continent or large region, while a "Battle" matches a city or small area.

**Concrete Example:**
- For `[Positive]`: Principle: "Large-scale events happen in large-scale locations." — Correct answer type: For `(Eastern Front (World War I), happenedIn, ?)`, a correct answer is `Eastern Europe`. The term "Front" implies a vast area, which matches the continental scale of "Eastern Europe". — Hard Negative contrast: `Galicia (Eastern Europe)` is a hard negative because, while part of the Eastern Front was in Galicia, it is too specific to be the location for the *entire* front. It is a less appropriate scope.

**Rationale:** This pattern helps to resolve ambiguity when multiple nested locations are candidates (e.g., city, province, country). It provides a logical way to rank candidates by preferring the one whose scale best fits the event, preventing overly specific or overly broad answers from being chosen.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 2.1        | [Positive]            | [High]     | [Deterministic]   | Always; highest precision textual signal. |
| 2    | 2.2        | [Positive]            | [High]     | [Semantic]        | Always; strong confirmation from entity definition. |
| 3    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always; precise structural inference for location hierarchy. |
| 4    | 3.2        | [Positive]            | [High]     | [Deterministic]   | Always; precise structural inference for regional conflicts. |
| 5    | 3.3        | [Negative]            | [Medium]   | [Semantic]        | As a filter to prune candidates that are actors, not locations. |
| 6    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | When event is historical and candidates are modern countries. |
| 7    | 4.2        | [Positive]            | [Low]      | [Semantic]        | As a ranking heuristic when multiple plausible candidates exist. |

**Application order:** Apply patterns top-down. The high-confidence deterministic and semantic patterns (2.1, 2.2, 3.1, 3.2) should be used first to identify strong candidates. The negative pattern (3.3) is a crucial filter to remove common hard negatives. The General Knowledge patterns (4.1, 4.2) are best used as fallbacks or for ranking when the primary signals are ambiguous or yield multiple results.

**Priority rationale:**

- **Rank 1-4 (2.1, 2.2, 3.1, 3.2):** These patterns represent the most direct and reliable evidence. Textual inclusion (2.1, 2.2) and precise structural paths (3.1, 3.2) have very high precision and are based on explicit information in the graph.
- **Rank 5 (3.3):** This negative pattern is ranked high because it effectively removes a large class of common hard negatives (participants mistaken for locations). Pruning bad candidates early is highly valuable.
- **Rank 6 (4.1):** This pattern addresses a specific, important case (historical vs. modern geography) that the more direct patterns might miss. It's ranked below the primary signals because it requires external or deeper domain knowledge.
- **Rank 7 (4.2):** This pattern is a general heuristic for ranking, not a strict rule for inclusion or exclusion. It is ranked last because it is the most subjective and should only be used to break ties or refine a list of candidates already generated by higher-priority patterns.