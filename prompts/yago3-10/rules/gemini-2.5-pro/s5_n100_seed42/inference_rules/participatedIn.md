# Relation Analysis: `participatedIn`

## 1. Basic Properties

**Core Meaning:** The Head entity (a country, organization, or political entity) was an active belligerent or formal participant in the Tail entity (a conflict, war, battle, or military operation).

---

## 2. Textual Patterns

### Pattern 2.1: Participant Mentioned in Event Description

**Signal:** [Positive] — A direct mention of the Head entity (or its direct alias/leader) in the Tail's description is very strong evidence of participation.

**Confidence:** [High] — This pattern constitutes direct, explicit evidence from the knowledge base, making it highly reliable when present.

**Verification Type:** [Semantic] — This requires matching the Head entity name (e.g., "Francoist Spain") with related concepts in the Tail's description (e.g., "General Francisco Franco").

**Verification Query:** Does the Tail's description contain the name of the Head entity, or the name of a leader or group strongly and uniquely associated with the Head entity?

**Where to Look:** The full text of the Tail entity's description.

**Accept if:** A match is found between the Head entity's identity and a noun phrase in the Tail's description.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Siege of Madrid`): "Siege of Madrid was a major battle that took place during the Spanish Civil War from 1936 to 1939, where Nationalist forces led by **General Francisco Franco** attempted to capture the capital city of..." — Hard Negative contrast: The description for `Battle of Majorca` ("...a naval battle that took place in 1114 between the fleets of the Republic of Pisa and the Almoravid dynasty...") does not mention `Francoist Spain` or related figures.

**Rationale:** The descriptions of events often list the primary participants. If the Head is mentioned, it is almost certainly a participant. This is the most direct form of textual evidence.

### Pattern 2.2: Tail is a Historical Conflict

**Signal:** [Positive] — The `participatedIn` relation connects entities to events, specifically conflicts. Candidates that are not conflicts are invalid.

**Confidence:** [Low] — This is a necessary but not sufficient condition. Most hard negatives are also historical conflicts, so this pattern has low discriminative power but is essential for filtering out candidates of the wrong semantic type.

**Verification Type:** [Semantic] — This requires interpreting the Tail's name and description to classify its type.

**Verification Query:** Does the Tail's name or description identify it as a real-world historical military or political conflict (e.g., war, battle, crusade, rebellion, coup, operation)?

**Where to Look:** The Tail entity's name and description.

**Accept if:** The Tail's name contains keywords like "War", "Battle", "Siege", "Crusade", "Rebellion", "Conflict", "Invasion", "Operation", or its description defines it as such an event.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Angolan Civil War`): "Angolan Civil War is a prolonged **conflict** that took place in Angola from 1975 to 2002..." — Hard Negative contrast: The hard negative `Settling Accounts` is described as "a process in which financial transactions are reconciled and finalized," which is not a military conflict.

**Rationale:** This pattern serves as a fundamental type check for the Tail entity. While not highly discriminative among plausible candidates, it effectively eliminates entire categories of incorrect answers.

---

## 3. Structural Patterns

### Pattern 3.1: Location-Only Connection

**Signal:** [Negative] — The presence of this pattern is evidence against the candidate, as it suggests the Head is merely the location of the event, not an active participant.

**Confidence:** [High] — The sample data shows that when the only direct link between a Head and a Tail is that the event happened in the Head's territory, it is often a hard negative.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edge types.

**Verification Query:** Does the Tail have a `happenedIn` or `isLocatedIn` edge pointing directly to the Head entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** An edge of the form `Tail -[happenedIn]-> Head` or `Tail -[isLocatedIn]-> Head` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Battle of Kraśnik`): `- happenedIn -> \`Congress Poland\`` and `- isLocatedIn -> \`Congress Poland\`` — Correct answer contrast: For the query `(Congress Poland, participatedIn, ?)`, the correct answer `Second Boer War` has no `happenedIn` or `isLocatedIn` edge pointing to `Congress Poland`.

**Rationale:** An event happening *in* a country does not automatically mean that country's state apparatus was a belligerent. The country may simply be the battlefield for other warring parties, or the conflict may pre-date or post-date the existence of the Head entity as a state. This pattern reliably identifies this common source of false positives.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Temporal Overlap

**Signal:** [Positive] — An entity must exist at the time of an event to participate in it. This is a fundamental constraint.

**Confidence:** [High] — When dates are available, this is a highly reliable filter. A lack of temporal overlap is a strong disqualifier.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and date information in the entity names or descriptions, did the Head entity exist as a political or organizational entity during the time period of the Tail event?

**Where to Apply:** Entity names and descriptions, looking for explicit dates or date ranges (e.g., "(1964-present)", "from 1939 to 1975").

**Accept if:** The lifespan of the Head entity as a state or organization has a non-zero overlap with the dates of the Tail event.

**Concrete Example:**
- For `[Positive]`: Principle: "An entity can only participate in an event if it exists at the same time." — Correct answer type: For `(Francoist Spain, participatedIn, Siege of Madrid)`, `Francoist Spain` (est. 1939) was formed as a direct result of the conflict that included the `Siege of Madrid` (1936-1939), making the temporal connection valid. — Hard Negative contrast: For `(Francoist Spain, participatedIn, Battle of Majorca)`, the battle is described as taking place in 1114, centuries before `Francoist Spain` existed. This temporal mismatch makes participation impossible.

**Rationale:** This pattern applies a basic rule of logic and causality. It is extremely effective at pruning candidates that are historically anachronistic, which is a common issue in KG completion tasks involving historical entities.

### Pattern 4.2: Plausible Geopolitical Alignment

**Signal:** [Positive] — Nations and organizations typically join conflicts on the side of their allies or ideological partners.

**Confidence:** [Medium] — This requires external domain knowledge about historical alliances (e.g., Cold War blocs, WWII sides), but it provides a powerful reasoning framework when direct evidence is sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of history and geopolitics, was the Head entity plausibly aligned with one of the major factions involved in the Tail conflict?

**Where to Apply:** For conflicts with well-known opposing factions (World Wars, Cold War proxy wars). Identify the factions from the Tail's description or known participants.

**Accept if:** The Head is known to be an ally of, or ideologically aligned with, a key participant or faction in the Tail conflict.

**Concrete Example:**
- For `[Positive]`: Principle: "Nations tend to fight alongside their allies." — Correct answer type: For `(Cuba, participatedIn, Angolan Civil War)`, Cuba's Cold War alignment with the Soviet Union makes its participation alongside the Soviet-backed MPLA faction (a participant in the war) highly plausible. — Hard Negative contrast: For `(Cuba, participatedIn, War on Terror)`, the "War on Terror" was a US-led initiative. Given the historical antagonism between the US and Cuba, direct participation by Cuba on the US side is geopolitically implausible.

**Rationale:** This pattern captures the underlying political logic of why a country joins a conflict. It is particularly useful for distinguishing between many plausible candidates by assessing which ones had a motive and alliance structure that would lead to participation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always; a direct mention in the description is the strongest evidence.      |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always; strongly disfavors candidates linked only by geography.             |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | When date information is available; acts as a hard constraint.             |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a fallback when direct signals are absent, especially for proxy wars.   |
| 5    | 2.2        | [Positive] | [Low]      | [Semantic]        | As a basic sanity check to filter out candidates of the wrong semantic type. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because a direct textual mention in the event's description is the most precise and reliable positive signal available.
- **Pattern 3.1 is ranked second** because it is a high-precision negative pattern that effectively identifies a common failure mode where a candidate is merely the location of an event, not a participant. Its negative signal should be given strong weight.
- **Pattern 4.1 is ranked third** because temporal consistency is a fundamental, non-negotiable requirement for participation. Its absence is a definitive exclusion criterion, making it a critical filter.
- **Pattern 4.2 is ranked fourth** as a powerful, but more inferential, method. It uses domain knowledge about alliances to reason about plausibility when more direct evidence is lacking.
- **Pattern 2.2 is ranked last** because it is a low-precision type-check. While essential for basic filtering, it offers little discrimination between plausible candidates (correct answers and hard negatives), most of which are already conflicts.