# Relation Analysis: `participatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a military or political event (like a battle, war, or campaign), and the Tail is a political or military entity (like a country, empire, or organization) that took part in that event.

---

## 2. Textual Patterns

### Pattern 2.1: Participant Mentioned in Head's Description

**Signal:** [Positive] — The Head's description explicitly names the Tail (or its demonym) as a participant, which is direct evidence.

**Confidence:** [High] — A direct textual mention of participation is one of the strongest possible signals, though its absence is not a negative signal.

**Verification Type:** [Semantic] — This requires matching the Tail's name to potentially different phrasing in the description (e.g., "Prussian" for "Kingdom of Prussia").

**Verification Query:** Does the Head's description contain the name of the Tail entity or a clear adjectival form (demonym) indicating its involvement?

**Where to Look:** The Head entity's description text.

**Accept if:** The Head's description contains a noun or adjective that unambiguously refers to the Tail entity in the context of participation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Kingdom of Prussia`): The description for `Battle of the Göhrde` states it was a clash involving "[...] Prussian and Russian troops [...]". — Hard Negative contrast: The description does not mention `Austrian Empire`, a hard negative for the same query.

**Rationale:** Entity descriptions often summarize the key aspects of an event, including its main participants. When a candidate is explicitly named, it is highly likely to be a correct answer. This pattern is very precise but may not have full coverage, as not all descriptions list all participants.

### Pattern 2.2: Entity Type Constraint

**Signal:** [Positive] — This pattern enforces the fundamental semantic types of the relation: an event being participated in by a polity or organization.

**Confidence:** [Low] — This is a necessary but not sufficient condition. It serves as a basic filter to eliminate nonsensical candidates but does not distinguish between correct answers and plausible hard negatives, which are typically of the correct type.

**Verification Type:** [Semantic] — It requires interpreting entity names and descriptions to classify them as events or participants.

**Verification Query:** Does the Head's name or description indicate it is an event (e.g., contains "Battle", "War", "Campaign"), and does the Tail's name or description indicate it is a polity or organization (e.g., "Empire", "Kingdom", "Republic", "Hamas")?

**Where to Look:** The names and descriptions of the Head and Tail entities.

**Accept if:** The Head is identifiable as an event and the Tail is identifiable as a polity, state, or organization.

**Concrete Example:**
- For `[Positive]`: Correct answer (`German Empire`): The Head is `Battle of Amiens (1918)`, clearly an event. The Tail is `German Empire`, clearly a polity. — Hard Negative contrast: This pattern does not discriminate against hard negatives like `British Raj` for the same query, as it is also a polity. The pattern's value is in filtering out candidates of the wrong type entirely, such as a person or a city.

**Rationale:** This pattern establishes the basic type constraints of the `participatedIn_inv` relation. While it has low discriminative power against well-chosen hard negatives, it is a crucial first-pass filter to ensure semantic validity.

---

## 3. Structural Patterns

### Pattern 3.1: Co-participation in Super-Event

**Signal:** [Positive] — This suggests the Tail is a relevant actor in the same broader conflict as the Head, making its participation in the specific Head event more likely.

**Confidence:** [Medium] — This is a strong contextual signal, as battles are parts of larger wars. However, not all participants in a war participate in every single battle, so it's not a definitive link.

**Verification Type:** [Semantic] — It requires matching an entity name from the Tail's graph neighborhood with a name found in the Head's description text.

**Verification Query:** Does the Tail have an outgoing `participatedIn` edge to a larger conflict (a "Super-Event"), and is that Super-Event's name mentioned in the Head's description?

**Where to Check:** The Head's description text and the Tail's outgoing `participatedIn` edges.

**Accept if:** The Tail has an edge `(Tail, participatedIn, SuperEvent)` and the name of `SuperEvent` appears in the Head's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`First French Empire`): The description of `Battle of the Göhrde` mentions it "took place during the Napoleonic Wars". The entity `First French Empire` has the edge: `- participatedIn -> \`Napoleonic Wars\``. — Hard Negative contrast: For the query on `Battle of Amiens (1918)`, the hard negative `Kingdom of Italy` participated in "World War I", but the description of `Battle of Amiens (1918)` does not mention "World War I", instead specifying it was part of the "Hundred Days Offensive".

**Rationale:** This pattern leverages the hierarchical nature of military conflicts (battles within wars). If a candidate is known to have participated in the overarching war that the head battle belongs to, it is a very strong candidate for having participated in the battle itself.

### Pattern 3.2: Head `happenedIn` Tail

**Signal:** [Positive] — An event happening within a state's territory is a strong indicator of that state's involvement, either as a participant or as the location of the conflict.

**Confidence:** [Medium] — This signal is frequent but can be noisy. A conflict can occur in a territory without that territory's government being an active participant (e.g., an occupied territory). It often identifies the correct entity but also flags hard negatives that are merely locations.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `(Head, happenedIn, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's outgoing `happenedIn` edges.

**Accept if:** An edge `(Head, happenedIn, Tail)` is present.

**Concrete Example:**
- For `[Positive]`: Correct answer (`First French Empire`): The entity `Battle of the Göhrde` has the edge: `- happenedIn -> \`First French Empire\``. — Hard Negative contrast: For the same query, the hard negative `Austrian Empire` does not have a `happenedIn` edge from `Battle of the Göhrde`. (Note: This pattern also fires on the hard negative `Electorate of Brunswick-Lüneburg`, demonstrating its imperfect precision).

**Rationale:** This pattern captures the strong correlation between the location of a conflict and the participants. While not always accurate, as a location is not always a participant, it's a valuable and frequently available heuristic.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Granularity Mismatch (Military Unit vs. State)

**Signal:** [Negative] — This pattern provides a negative signal for candidates that are too specific, such as a military branch, when the expected participant is the overarching state.

**Confidence:** [High] — KGs often model both states and their armies. For large-scale conflicts, the state is almost always the canonical participant. Identifying a candidate as a sub-unit of a more appropriate entity is a reliable reason to disqualify it.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name indicate it is a military branch (e.g., contains "Army", "Forces", "Navy") of a state-level entity that would be a more appropriate participant?

**Where to Apply:** Entity names, to distinguish between a state (e.g., `Empire of Japan`) and its military component (e.g., `Imperial Japanese Army`).

**Accept if:** The Tail's name identifies it as a military sub-unit of a state, and that state is a plausible or known participant.

**Concrete Example:**
- For `[Negative]`: Principle: "For international conflicts, the state is the participant, not its individual military branches." — Hard Negative type: `Imperial Japanese Army` is a hard negative for the `Pacific War`. It is the army of the `Empire of Japan`, which is the correct state-level participant. — Correct answer contrast: `Empire of Japan` is the state-level entity and thus the correct level of granularity.

**Rationale:** This pattern resolves ambiguity in modeling granularity. KGs often contain entities at multiple levels of abstraction. For the `participatedIn` relation, the convention is to link events to the highest-level actor, which is the state or sovereign power, not its constituent military forces.

### Pattern 4.2: Granularity Mismatch (Location vs. Actor)

**Signal:** [Negative] — This pattern disqualifies candidates that are merely the geographic setting of an event rather than an active participant.

**Confidence:** [Medium] — The distinction between a location and a participant can sometimes be blurry (e.g., a city-state). However, for clear-cut cases like a region versus a militant group operating within it, this is a useful distinction.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and general knowledge, is the Tail entity a geographical area or territory that serves as a location, rather than a political or military actor with agency?

**Where to Apply:** Entity names and descriptions, to distinguish actors from settings.

**Accept if:** The Tail is a geographical region, and other plausible candidates exist that are political or military actors operating within that region.

**Concrete Example:**
- For `[Negative]`: Principle: "A location where a conflict occurs is not the same as an actor participating in it." — Hard Negative type: `Gaza Strip` is a hard negative for `Violence in the Israeli–Palestinian conflict 2007`. The conflict happened *in* the Gaza Strip, but the actors were entities like `Hamas` and `Israel`. — Correct answer contrast: `Hamas` is a political and military organization with agency, making it a valid participant.

**Rationale:** This pattern addresses the noise from location-based signals (like `happenedIn`). It provides a semantic check to disqualify entities that are settings rather than actors, improving precision by focusing on entities with agency.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply first; direct textual evidence is the most reliable signal.   |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to remove overly specific military units. |
| 3    | 3.1        | [Positive] | [Medium]   | [Semantic]        | Use to find candidates that are part of the same broader conflict.          |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use when the Head has a `happenedIn` link; a strong but noisy signal.      |
| 5    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply to correct for noise from Pattern 3.2 by filtering out locations.    |
| 6    | 2.2        | [Positive] | [Low]      | [Semantic]        | Apply as a basic sanity check to ensure candidates are of the correct type. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because explicit mention in a description is the most direct and trustworthy evidence available.
- **Pattern 4.1** is ranked second as it's a high-precision negative rule that resolves a common and difficult ambiguity (state vs. army) that structural signals alone cannot.
- **Pattern 3.1** (Co-participation) is ranked third because it leverages both structural and textual context to identify highly relevant candidates within the same overarching conflict, which is more precise than a simple location link.
- **Pattern 3.2** (`happenedIn`) is ranked next. It's a valuable structural heuristic but is known to be noisy, which is why it's ranked below the more context-aware patterns.
- **Pattern 4.2** is ranked fifth as its primary role is to mitigate the noise from Pattern 3.2 by semantically identifying and filtering out candidates that are just locations.
- **Pattern 2.2** is ranked last because it's a low-level type check. While essential, it offers the least discriminative power against the plausible hard negatives seen in the samples.