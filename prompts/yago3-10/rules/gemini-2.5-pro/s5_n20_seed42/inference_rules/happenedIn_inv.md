# Relation Analysis: `happenedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (an event) occurred within the geographic or political boundaries of the Head entity (a location). This is the inverse of the `happenedIn` relation, which links an event to a location.

---

## 2. Textual Patterns

N/A

**Rationale:** Textual patterns based on entity names and descriptions were found to be unreliable or non-discriminative. For example, an event's name or description containing a sub-location of the Head (e.g., `Battle of Lens` for the `Nord-Pas-de-Calais` region) was a positive signal in some cases but a negative signal in others, depending on the relative scale of the entities involved. No consistent, generalizable textual rule could be formulated that did not incorrectly exclude correct answers or favor hard negatives across the diverse sample cases. The core challenge of this relation lies in structural and semantic context, not simple text matching.

---

## 3. Structural Patterns

### Pattern 3.1: `isLocatedIn` as a Proxy for `happenedIn`

**Signal:** [Positive] — For an event entity, the `isLocatedIn` relation is semantically equivalent to `happenedIn`, so its presence is a strong positive signal.

**Confidence:** [High] — This is a direct structural assertion of a location for the event, which is the core meaning of the `happenedIn_inv` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type between the Tail and the Head.

**Verification Query:** Does the graph contain a direct `isLocatedIn` edge from the Tail entity to the Head entity?

**Where to Check:** The outgoing edges from the Tail candidate entity.

**Accept if:** The graph contains the triple `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle on the Marchfeld`): The sample data for query `(Lower Austria, happenedIn_inv, ?)` notes for this answer, `Existing relations with Head: [isLocatedIn_inv]`. This corresponds to the triple `(Battle on the Marchfeld, isLocatedIn, Lower Austria)`, which fires the pattern. — Hard Negative contrast: For the same query, the hard negative `Vienna Offensive` has no such `isLocatedIn` edge to `Lower Austria`.

**Rationale:** In many knowledge graphs, the predicates `happenedIn` and `isLocatedIn` are used interchangeably for events. If the graph already asserts that the Tail event `isLocatedIn` the Head location, this is strong evidence for the `happenedIn` relationship, even if the `happenedIn` edge itself is missing. This pattern has low coverage but high precision.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Congruence of Geographic Scale

**Signal:** [Positive] — This pattern supports candidates where the geographic scope of the event is a good match for the scale of the location.

**Confidence:** [Medium] — This is a powerful heuristic for resolving ambiguity but requires a semantic understanding of entity types (e.g., battle vs. campaign, city vs. region) and can be subjective.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the geographic scale of the Tail event (e.g., a localized battle, a regional campaign, a multi-national war) congruent with the scale of the Head location (e.g., a city, a province, a country)?

**Where to Apply:** The names and descriptions of the Head and Tail entities to assess their respective scales. A "battle" or "siege" is typically local. A "campaign" or "war" is typically regional or national. A "city" or "district" is local, while a "province," "state," or "country" is regional or national.

**Accept if:** The scale of the event and location are well-matched. For a regional Head, a candidate campaign is often a better fit than a candidate representing a single battle. For a city-level Head, a single battle is a good fit, while a large war may be too broad.

**Concrete Example:**
- For `[Positive]`: Principle: "The geographic scope of an event should match the scale of the location it is said to have happened in." — Correct answer type: For the query `(Nord-Pas-de-Calais, happenedIn_inv, ?)`, the correct answer `Flanders Campaign` is a large-scale military campaign, which is congruent with the large `Nord-Pas-de-Calais` region. — Hard Negative contrast: Hard negatives like `Battle of Lens` or `Siege of Lille (1708)` represent single, localized battles. While they occurred within the region, they are "too specific" when a candidate with a more appropriate regional scale (`Flanders Campaign`) is available.

**Rationale:** This pattern addresses the most common failure mode observed in the samples, where purely structural or textual signals incorrectly favor events that are too specific for a large regional query (e.g., a battle in a city when the query is for the whole state). By preferring candidates with a matching geographic scope, we can resolve ambiguity and select the most appropriate answer. This explains why specific battles are correct answers for `Lower Austria` (a state) when no broader campaigns are candidates, but are hard negatives for `Nord-Pas-de-Calais` (a region) when a campaign is a candidate.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                                                                                           |
| ---- | ---------- | -------- | ---------- | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first. If the graph explicitly states the event `isLocatedIn` the Head, this is a very strong signal.                                                      |
| 2    | 4.1        | Positive | Medium     | Semantic          | Apply when structural signals are absent or ambiguous. Use this to reason about the relative "fit" of candidates, especially to resolve "too specific" vs. "correct" ambiguity. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a `[Deterministic]` check for a direct, high-confidence structural link (`isLocatedIn`) that is semantically equivalent to the target relation for events. Its precision is very high, though its coverage may be low.
- **Pattern 4.1 is ranked second** because it is a `[Semantic]` heuristic that addresses the core ambiguity seen in the data: the "level of specificity" problem. It is essential for distinguishing between candidates when simple structural or textual patterns are misleading, but as a general knowledge heuristic, it is less precise than a direct structural assertion and serves as a powerful fallback and reasoning mechanism.