# Relation Analysis: `happenedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location, and the Tail is an event that occurred in that location. This is the inverse of `happenedIn`, so the query `(Head, happenedIn_inv, ?Tail)` seeks a `Tail` for which the triple `(Tail, happenedIn, Head)` is true.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Location Mismatch

**Signal:** [Negative] — The entity definition provides strong evidence that the event occurred in a different, specific location, making it unlikely to have also occurred in the Head location.

**Confidence:** [High] — An explicit, conflicting location in a description is a very reliable disqualifier, assuming the description is accurate.

**Verification Type:** [Semantic] — This requires interpreting natural language phrases like "took place in" rather than just matching keywords.

**Verification Query:** Does the Tail's definition state that the event occurred in a specific geographic location that is not the Head entity?

**Where to Look:** The Tail entity's definition text.

**Accept if:** The definition contains a phrase explicitly naming a location for the event, and that location is different from the Head.

**Concrete Example:**
- Hard Negative (`Cabanagem`): "Cabanagem was a social and political movement that took place in the Brazilian state of Pará from 1835 to 1840..." — Correct answer contrast: The definition for `Constitutionalist Revolution` ("...a political movement that advocates for strict adherence to the principles and provisions outlined in a country's constitution.") is generic and does not name a conflicting specific location.

**Rationale:** If an event's description explicitly localizes it to a different place (e.g., "the state of Pará"), it is a strong signal against it having happened in the queried location (e.g., `Minas Gerais`), unless it was a widespread event, which would likely be described as such.

---

## 3. Structural Patterns

### Pattern 3.1: Event Has Participants

**Signal:** [Positive] — This pattern helps distinguish historical/political events, which are plausible for this relation, from other event types like sports competitions.

**Confidence:** [Medium] — This is a strong filter for event *type*, but it does not distinguish between different historical events, many of which can be hard negatives.

**Verification Type:** [Deterministic] — The presence or absence of a specific edge type is a direct, binary check on the graph structure.

**Verification Query:** Does the Tail have at least one outgoing `participatedIn_inv` edge?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains one or more edges of the type `participatedIn_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Constitutionalist Revolution`): `- participatedIn_inv -> \`Brazilian Army\`` — Hard Negative contrast: The entity dictionary for `2008 FINA Swimming World Cup` shows no `participatedIn_inv` edges.

**Rationale:** The query involves a large administrative region (`Minas Gerais`), making large-scale historical or political events the most likely candidates. Such events (revolutions, wars) are characterized by having participants (armies, political factions), which are captured by the `participatedIn_inv` relation. Events like sports competitions typically lack this structural feature.

### Pattern 3.2: Shared Super-Location

**Signal:** [Positive] — This pattern establishes a basic, necessary condition of geographic containment or proximity.

**Confidence:** [Low] — This signal has low precision as many entities within a country will share this property, but its absence is a strong negative indicator. It serves as a basic sanity check.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph, which is a binary condition.

**Verification Query:** Does the Head have an `isLocatedIn` edge to an entity `X` that the Tail also has a `happenedIn` edge to?

**Where to Check:** The neighbor lists for both the Head and the Tail entity.

**Accept if:** A common neighbor `X` is found, connected to the Head by `isLocatedIn` and to the Tail by `happenedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Constitutionalist Revolution`): `Minas Gerais` has `- isLocatedIn -> \`Brazil\`` and `Constitutionalist Revolution` has `- happenedIn -> \`Brazil\``. — Hard Negative contrast: `Tenente revolts` does not have a `happenedIn -> \`Brazil\`` edge in its neighbor list, so this pattern does not fire, making it a less likely candidate relative to those that satisfy the pattern.

**Rationale:** For an event to have happened in a sub-region (Head, e.g., `Minas Gerais`), it must have also happened in the super-region (e.g., `Brazil`). This pattern confirms that the candidate event and the head location exist within the same broader geographical context. While not highly discriminative, it filters out candidates that are completely unrelated geographically.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Commensurate Geographic Scope

**Signal:** [Positive] — This pattern favors events whose geographic scale is appropriate for the scale of the Head location.

**Confidence:** [Medium] — This requires some domain knowledge about the nature of events and places, but it's a powerful heuristic for resolving ambiguity between otherwise plausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Tail event's type and the Head location's type, is the event's geographic scale a plausible match for the location?

**Where to Apply:** The entity names and definitions, considering the type of event (e.g., revolution, war, sports tournament) and the type of location (e.g., city, state, country).

**Accept if:** The Tail event's typical scale matches the Head location's scale. For a state-level Head, a multi-state or national event is a good candidate, while a single-city event is a poorer match.

**Concrete Example:**
- For `[Positive]`: Principle: "Major historical events often affect entire administrative regions like states, whereas commercial or sporting events are typically localized to cities or venues." — Correct answer type: `Constitutionalist Revolution` was a major civil conflict in Brazil, making it plausible that it affected the state of `Minas Gerais`. — Hard Negative contrast: The `2008 FINA Swimming World Cup` is a series of competitions held in specific cities. Its scope is too granular to be a good match for an entire state.

**Rationale:** The `happenedIn` relation often implies a correspondence in scale. A revolution happens "in" a country, while a concert happens "in" a venue. When direct evidence is sparse, reasoning about the typical geographic scope of an event type provides a strong signal to distinguish between candidates that are all broadly located in the same area (e.g., all in Brazil).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Negative] | [High]     | [Semantic]        | Always apply first; an explicit location mismatch is a strong disqualifier. |
| 2    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | To distinguish historical/political events from other event types.         |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | To rank plausible historical events by comparing their scope to the location. |
| 4    | 3.2        | [Positive] | [Low]      | [Deterministic]   | As a low-precision sanity check for basic geographic context.              |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is a high-confidence negative filter. Explicit textual evidence that an event happened elsewhere is the strongest reason to discard a candidate.
- **Pattern 3.1 is ranked second** as it provides a deterministic structural filter that effectively removes a large class of common hard negatives (e.g., sporting events) by checking for a feature (participants) common to the target event type (historical conflicts).
- **Pattern 4.1 is ranked third** to provide more nuanced ranking among the candidates that pass the first two filters. It uses domain reasoning about scale to distinguish between, for example, a local revolt and a national one, which is crucial when the Head is a large region like a state.
- **Pattern 3.2 is ranked last** because it has the lowest precision. While necessary for establishing context, many correct and incorrect candidates will share a super-location, so it's best used as a final, weak confirmation or a basic filter for geographically nonsensical candidates.