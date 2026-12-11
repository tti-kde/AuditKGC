# Relation Analysis: `isLocatedIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location (e.g., a city). The Tail is either an entity (organization, event, landmark) located *within* the Head, or a larger geographical entity (region, province) that *contains* the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains Head Name

**Signal:** [Positive] — Organizations, teams, and administrative areas are often named after the city they are based in.

**Confidence:** [High] — This is a very strong and common naming convention, making it a reliable indicator of a close geographical relationship.

**Verification Type:** [Semantic] — This requires matching not just the literal name but also common linguistic variants (e.g., "Milan" and "Milano").

**Verification Query:** Does the Tail's name contain the Head's name or a common linguistic variant of it?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name includes the Head's name or a known variant. For the query `(Milan, isLocatedIn_inv, ?)`, this would be "Milan" or "Milano".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hockey Milano Rossoblu`): "Hockey **Milano** Rossoblu" — Hard Negative contrast: The name `Monza` does not contain "Milan" or "Milano".

**Rationale:** This pattern captures entities that are explicitly branded or identified with the Head location. It is a highly precise signal because such naming is intentional and denotes a primary association.

### Pattern 2.2: Tail Description Mentions Head Location

**Signal:** [Positive] — An entity's description is a primary source for its location, and an explicit mention is strong evidence.

**Confidence:** [High] — A direct statement of location in a curated description is one of the most reliable forms of evidence available.

**Verification Type:** [Semantic] — The pattern needs to interpret phrases like "based in", "located in", or "in" followed by the Head's name.

**Verification Query:** Does the Tail's definition text explicitly state it is located in, based in, or otherwise situated at the Head entity's location?

**Where to Look:** The Tail entity's description text.

**Accept if:** The Tail's description contains a phrase such as "in [Head Name]", "based in [Head Name]", or "located in [Head Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bocconi University`): "Bocconi University is a prestigious private university **in Milan, Italy**..." — Hard Negative contrast: The description for `Monza` states it is "located in the Lombardy region of Italy," which does not mention Milan.

**Rationale:** This pattern finds entities whose location is a key defining characteristic mentioned in their description. It is highly reliable and covers many cases where the entity's name does not include the location.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Located In Tail

**Signal:** [Positive] — This pattern captures the "is contained by" aspect of the ambiguous `isLocatedIn_inv` relation.

**Confidence:** [High] — This is a deterministic check of an existing graph edge. If the edge exists, it directly corresponds to a known correct answer type in the sample data.

**Verification Type:** [Deterministic] — The pattern checks for the literal existence of a specific edge type between the Head and Tail.

**Verification Query:** Does an edge `(Head, isLocatedIn, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing neighbors.

**Accept if:** The Head's neighbor list contains an outgoing `isLocatedIn` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Lombardy`): The `Milan` entity dictionary shows the neighbor: `- isLocatedIn -> Lombardy` — Hard Negative contrast: The `Milan` entity dictionary does not contain an edge `- isLocatedIn -> Monza`.

**Rationale:** The sample data shows that if `(Head, isLocatedIn, Tail)` is true (e.g., Milan is in Lombardy), then `(Head, isLocatedIn_inv, Tail)` is considered a correct answer. This pattern explicitly captures this data-specific anomaly, which contradicts the standard definition of an inverse relation but is necessary for correct prediction on this dataset.

### Pattern 3.2: Tail Event `happenedIn` Head Location

**Signal:** [Positive] — This pattern correctly associates historical events with the location where they occurred.

**Confidence:** [High] — This is a deterministic check of a specific, semantically related edge type. The `happenedIn` relation is a strong proxy for "located in" for event-type entities.

**Verification Type:** [Deterministic] — The pattern checks for the literal existence of a specific edge.

**Verification Query:** Does an edge `(Tail, happenedIn, Head)` exist in the graph?

**Where to Check:** The Head entity's incoming neighbors, specifically for the `happenedIn_inv` relation.

**Accept if:** The Head's neighbor list contains an incoming `happenedIn` edge from the Tail (represented as `happenedIn_inv -> Tail`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`Battle of Agnadello`): The `Milan` entity dictionary shows the neighbor: `- happenedIn_inv -> Battle of Agnadello` — Hard Negative contrast: `Monza` is a city, not an event, and has no `happenedIn` relationship with `Milan`.

**Rationale:** For entities that are events, the `happenedIn` relation is the correct way to express their geographical context. The dataset treats this as equivalent to `isLocatedIn` for the purpose of this query.

### Pattern 3.3: Head `owns` Tail

**Signal:** [Positive] — This pattern captures a specific structural relationship used in the graph to link a city to entities like sports clubs.

**Confidence:** [High] — This is a deterministic check of a specific edge that, while not semantically equivalent to "location," is used in this dataset as a strong indicator of the relationship.

**Verification Type:** [Deterministic] — The pattern checks for the literal existence of a specific edge.

**Verification Query:** Does an edge `(Head, owns, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing neighbors.

**Accept if:** The Head's neighbor list contains an outgoing `owns` edge pointing to the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`A.C. Milan`): The `Milan` entity dictionary shows the neighbor: `- owns -> A.C. Milan` — Hard Negative contrast: The `Milan` entity dictionary does not contain an edge `- owns -> Monza`.

**Rationale:** In this knowledge graph, the `owns` relation is sometimes used to connect a city to its major sports teams. This pattern captures that specific, high-precision structural clue.

### Pattern 3.4: Tail is a Container Location

**Signal:** [Negative] — This pattern identifies and disqualifies candidates that are peer locations (e.g., other cities) rather than entities located *within* the Head.

**Confidence:** [Medium] — It's a strong heuristic for disqualifying peer locations, but it must be ranked below positive patterns that handle valid container relationships (like Pattern 3.1).

**Verification Type:** [Deterministic] — The pattern checks for the existence of `isLocatedIn_inv` edges on the candidate Tail.

**Verification Query:** Does the Tail have any outgoing `isLocatedIn_inv` edges, indicating it is a container for other entities?

**Where to Check:** The Tail entity's outgoing neighbors.

**Accept if:** The Tail's neighbor list contains one or more `isLocatedIn_inv` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Monza`): The `Monza` entity dictionary shows the neighbor: `- isLocatedIn_inv -> Autodromo Nazionale Monza` — Correct answer contrast: `A.C. Milan` has no `isLocatedIn_inv` neighbors in its dictionary entry, indicating it is not a container location itself.

**Rationale:** The query seeks entities located *in* the Head. Other locations that are themselves containers (like other cities or provinces) are typically peers, not contents. A strong signal that a candidate is a peer location is that it contains other entities. This pattern filters out such candidates, improving precision.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Entity Type Plausibility

**Signal:** [Positive] — This pattern provides a signal when direct evidence is missing, favoring entity types that are plausibly located within a city.

**Confidence:** [Low] — This is a general heuristic and less reliable than direct textual or structural evidence, but it is useful as a fallback to distinguish between plausible and implausible candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and description, is the Tail an organization, institution, or specific landmark, rather than a general geographical region like a city or province?

**Where to Apply:** The Tail's name and description, to infer its ontological type.

**Accept if:** The Tail can be classified as an entity type that is typically located *within* a city (e.g., company, university, sports team, airport, battle), rather than being a peer geographical area (e.g., another city, province, or country).

**Concrete Example:**
- For `[Positive]`: Principle: "Organizations are located within cities, whereas other cities are peer locations." — Correct answer type: `Carrozzeria Touring` is a company, a type of entity that has a specific location within a city. — Hard Negative contrast: `Monza` is a city, making it a peer location to Milan, not an entity located within it.

**Rationale:** This pattern applies ontological reasoning. When other signals are sparse, it helps to favor candidates that are "things in a place" (like companies or universities) over candidates that are "other places" (like other cities). This is a crucial fallback for discriminating between, for example, a company in the Milan area and the nearby city of Monza.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; handles the "is contained by" case (e.g., Lombardy).   |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always check; handles events (e.g., Battle of Agnadello).                  |
| 3    | 3.3        | [Positive] | [High]     | [Deterministic]   | Always check; handles specific structural links like `owns` (e.g., A.C. Milan). |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | If no high-precision structural link is found, check for name match.       |
| 5    | 2.2        | [Positive] | [High]     | [Semantic]        | If name doesn't match, check description for explicit location mention.    |
| 6    | 3.4        | [Negative] | [Medium]   | [Deterministic]   | Apply as a filter to reject candidates that are peer locations (e.g., Monza). |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback heuristic when all other signals are absent or ambiguous. |

**Application order:** Apply patterns top-down. The high-precision, deterministic structural patterns (3.1, 3.2, 3.3) are ranked first as they are the most reliable indicators, each capturing a specific variant of the relation. The high-confidence textual patterns (2.1, 2.2) follow. The negative filter (3.4) is applied next to prune common false positives (peer locations) that were not accepted by the top-rank patterns. Finally, the general knowledge pattern (4.1) serves as a low-confidence fallback to reason about entity types when other evidence is unavailable.

**Priority rationale:**

- **Rank 1-3 (3.1, 3.2, 3.3):** These patterns check for specific, deterministic edges (`isLocatedIn`, `happenedIn`, `owns`) that are artifacts of this dataset's modeling but are 100% precise for the cases they cover. Their reliability places them at the top.
- **Rank 4-5 (2.1, 2.2):** These textual patterns are extremely strong positive signals. They are ranked just below the deterministic structural patterns because they require semantic matching, which is slightly less certain than a direct edge check.
- **Rank 6 (3.4):** This negative pattern is crucial for precision. It is placed after the main positive patterns because a candidate that is a container (like `Lombardy`) can still be a correct answer if it's a super-region of the Head (caught by Pattern 3.1). This pattern's role is to reject candidates that are *only* peer containers without a valid positive reason to be included.
- **Rank 7 (4.1):** The general knowledge pattern is ranked last because it is a heuristic, not a rule based on direct evidence. It provides a useful signal for otherwise ambiguous cases but should only be relied upon when more concrete textual or structural signals are absent.