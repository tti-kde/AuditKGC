# Relation Analysis: `participatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a polity, state, or organized group) was a combatant or official participant in the Tail entity (a military conflict or historical event).

---

## 2. Textual Patterns

### Pattern 2.1: Head Mentioned as Participant in Tail's Definition

**Signal:** [Positive] — This provides direct textual evidence that the Head was a participant in the Tail event.

**Confidence:** [High] — A direct mention in the definition is very strong, unambiguous evidence.

**Verification Type:** [Semantic] — The check requires matching the Head entity's name, which may appear in a slightly different form (e.g., "Flanders" for "County of Flanders").

**Verification Query:** Does the Tail's definition mention the Head entity name (or a close synonym) as a participant in the event?

**Where to Look:** The definition text of the Tail candidate entity.

**Accept if:** The Tail's definition contains a noun phrase that matches the Head entity name or a well-known variant.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Roosebeke`): "Battle of Roosebeke was a significant battle fought on November 27, 1382, between the forces of the Kingdom of France and the **County of Flanders** during the Hundred Years' War." — Hard Negative contrast: The definition for `Battle of Sluys` is "...between England and France," which does not mention the `County of Flanders`.

**Rationale:** This pattern identifies explicit statements of participation within the entity's description. It is the most direct form of evidence available in the text, making it highly precise, though its coverage may be limited if definitions are not exhaustive.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Event Happened In Head's Territory

**Signal:** [Positive] — If a military event occurs within a polity's territory, it is highly probable that the polity was involved.

**Confidence:** [Medium] — This is a strong correlation, but not absolute. A territory can sometimes be a neutral battleground for external powers, leading to false positives.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge `(Tail, happenedIn, Head)` exist in the graph?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** The Tail has a `happenedIn` edge pointing to the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Bouvines`): `- happenedIn -> \`County of Flanders\`` — Hard Negative contrast: The `Battle of Nicopolis` entity dictionary shows `- happenedIn -> \`Bulgaria\``, not `County of Flanders`.

**Rationale:** This pattern leverages the strong real-world correlation between the location of a conflict and the participants. A polity is rarely passive when a battle is fought on its own soil. This captures many correct answers, though it can be noisy if the Head is just a location and not a combatant.

### Pattern 3.2: Overlord Participation

**Signal:** [Positive] — If a polity is a constituent part of a larger entity (e.g., an empire), and that larger entity participated in an event, the constituent polity is also likely to have participated.

**Confidence:** [Medium] — This reflects feudal or political obligations (e.g., a count providing troops for his emperor's war). However, it's not a guarantee, as not all parts of an empire participate in every conflict.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure.

**Verification Query:** Does the Head have an `isLocatedIn` edge to a common neighbor `M`, and does the Tail have a `participatedIn_inv` edge to that same common neighbor `M`?

**Where to Check:** The 1-hop neighbors of both the Head and the Tail for a common neighbor `M` connected by these specific relation types.

**Accept if:** There exists an entity `M` such that the edges `(Head, isLocatedIn, M)` and `(Tail, participatedIn_inv, M)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`First Crusade`): The common neighbor is `Holy Roman Empire`. The graph contains `County of Flanders`: `- isLocatedIn -> \`Holy Roman Empire\`` and `First Crusade`: `- participatedIn_inv -> \`Holy Roman Empire\``. — Hard Negative contrast: For `Fifth Battle of Ypres`, a common neighbor with `County of Flanders` is `Ghent`, but the connecting edges are `County of Flanders`: `- hasCapital -> \`Ghent\`` and `Fifth Battle of Ypres`: `- happenedIn -> \`Ghent\``, which does not match the required pattern structure.

**Rationale:** This pattern models the inheritance of military obligations within a political hierarchy. It is particularly useful for events like Crusades where large coalitions, such as the Holy Roman Empire, participated, implying the involvement of their constituent states.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Temporal Inconsistency

**Signal:** [Negative] — This pattern identifies and disqualifies anachronistic candidates.

**Confidence:** [High] — An entity cannot participate in an event that occurred before it existed or after it ceased to exist. This is a definitive exclusion criterion.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical knowledge, did the Tail event occur outside the historical time period when the Head polity existed as an active political entity?

**Where to Apply:** Use dates in entity names (e.g., `(1535)`) or general knowledge about the historical eras of the Head and Tail entities to check for chronological plausibility.

**Accept if:** The Tail event is known to have occurred in an era where the Head entity was not a relevant political actor.

**Concrete Example:**
- For `[Negative]`: Principle: "A political entity can only participate in events that occur during its historical period of existence." — Hard Negative type: `Fifth Battle of Ypres` occurred in 1918 (WWI). The `County of Flanders` was a medieval polity that did not exist as a sovereign or semi-sovereign actor in the 20th century. — Correct answer contrast: Events like `First Crusade` (1096-1099) or `Battle of Roosebeke` (1382) fall squarely within the active period of the historical `County of Flanders`.

**Rationale:** This pattern applies fundamental chronological reasoning to eliminate impossible pairings. It is a powerful filter that structural or simple textual patterns might miss, especially when a historical location name (like Ypres in Flanders) is shared across vastly different time periods.

### Pattern 4.2: Mismatch in Political Scale

**Signal:** [Negative] — This pattern disfavors candidates where a small, regional polity is linked to a massive, long-duration conflict typically associated with larger nation-states.

**Confidence:** [Low] — This is a heuristic based on common KG abstraction levels. It is not a strict rule, as smaller polities can play pivotal roles, but it helps resolve ambiguity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a very large-scale conflict (e.g., a century-long war) where the Head, a smaller regional polity, is unlikely to be listed as a primary named participant compared to larger kingdoms or empires?

**Where to Apply:** Compare the geopolitical scale of the Head entity (e.g., county, duchy) with the scale and duration of the Tail event (e.g., regional battle vs. continental war).

**Accept if:** The Tail is a conflict of a much larger scale (e.g., "Hundred Years' War") than the typical conflicts where a regional power like the Head (e.g., "County of Flanders") would be a named principal.

**Concrete Example:**
- For `[Negative]`: Principle: "In large-scale, long-duration wars, KGs often only list the highest-level belligerents (kingdoms, empires) as direct participants, even if their constituent regions were involved." — Hard Negative type: The `Hundred Years' War` is primarily recorded as a conflict between the `Kingdom of England` and `Kingdom of France`. While the `County of Flanders` was a key theater, it is not typically listed as a top-level belligerent in the same way. — Correct answer contrast: `Battle of Roosebeke` was a specific battle where the `County of Flanders` was a primary combatant against France.

**Rationale:** This pattern addresses the issue of granularity in knowledge representation. It helps explain why a polity that was factually involved in a massive war might lack a direct `participatedIn` link, because the KG curators chose to represent participation at the level of kingdoms or empires.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative] | [High]     | [Semantic]        | Always apply first as a definitive filter for anachronistic candidates.     |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | When the Tail's definition is available and detailed.                      |
| 3    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | As a primary structural signal when a `happenedIn` link exists.            |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As a complementary structural signal, especially for coalition-based events. |
| 5    | 4.2        | [Negative] | [Low]      | [Semantic]        | As a tie-breaker to disfavor participation in very large-scale conflicts.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it is a high-confidence, definitive negative filter. Anachronism is a non-negotiable disqualifier.
- **Pattern 2.1** is ranked second due to its high precision. Direct textual evidence of participation is the strongest positive signal, even if its coverage is low.
- **Pattern 3.1** is ranked third. It is a strong, frequently occurring structural signal (`happenedIn`) that provides good evidence of participation, though it is less certain than a direct textual mention.
- **Pattern 3.2** is ranked fourth as it provides a valid, but more indirect, line of structural reasoning than Pattern 3.1. It is a good complementary pattern for cases not covered by the `happenedIn` link.
- **Pattern 4.2** is ranked last. It is a low-confidence heuristic designed to handle specific ambiguities related to the scale of events (e.g., `Hundred Years' War`). It should only be used to refine scores or break ties when stronger signals are absent or conflicting.