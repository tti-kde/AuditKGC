# Relation Analysis: `isLeaderOf`

## 1. Basic Properties

**Core Meaning:** The Head entity (a person) holds a primary leadership position (e.g., president, prime minister, monarch) in the Tail entity (a geopolitical entity like a country or a major organization).

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail

**Signal:** [Positive] — The Head's definition explicitly stating the leadership role over the Tail is direct and highly reliable evidence.

**Confidence:** [High] — A person's definition often summarizes their most notable roles, making this a very precise signal.

**Verification Type:** [Semantic] — The pattern looks for the meaning of leadership, not a fixed string; titles like "Prime Minister of", "President of", "King of" all match.

**Verification Query:** Does the Head's definition contain a phrase indicating a leadership role (e.g., "Prime Minister of", "President of") that includes the Tail's name?

**Where to Look:** The Head entity's definition text.

**Accept if:** The Head's definition contains a phrase matching the pattern "[Leadership Title] of [Tail Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hungary`): `Viktor Orbán`'s definition contains the exact phrase: "Prime Minister of Hungary" — Hard Negative contrast: The definition does not contain phrases like "Prime Minister of Székesfehérvár" or "Prime Minister of Eötvös Loránd University".

**Rationale:** This pattern directly verifies the relationship using curated descriptive text. When present, it is one of the most definitive signals available, as it captures the primary role that defines the Head's public identity in relation to the Tail.

---

## 3. Structural Patterns

### Pattern 3.1: `isPoliticianOf` Edge Exists

**Signal:** [Positive] — Being a politician of a country is a strong prerequisite or concurrent status for being its leader.

**Confidence:** [High] — This structural relationship is very closely related to `isLeaderOf` for geopolitical entities and is unlikely to co-occur by chance.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does an edge of type `isPoliticianOf` exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** The Head's neighbors include `isPoliticianOf -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hungary`): `Viktor Orbán`'s neighbors include: `- isPoliticianOf -> \`Hungary\`` — Hard Negative contrast: For the hard negative `Székesfehérvár`, the connecting edge from `Viktor Orbán` is `- wasBornIn -> \`Székesfehérvár\``, not `isPoliticianOf`.

**Rationale:** The `isPoliticianOf` relation establishes a formal political connection between a person and a country. While not every politician is a leader, the leader is almost always also considered a politician of that entity, making this a highly precise indicator.

### Pattern 3.2: Disqualifying Biographical Edge

**Signal:** [Negative] — The existence of a biographical link like birthplace or alma mater explains the connection between the Head and Tail in a way that is mutually exclusive with leadership.

**Confidence:** [High] — Relations like `wasBornIn` and `graduatedFrom` describe a personal history connection, not a formal leadership role. Their presence strongly suggests the relationship is not `isLeaderOf`.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific, disqualifying edge types.

**Verification Query:** Does an edge of type `wasBornIn` or `graduatedFrom` exist from the Head to the Tail?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** The Head's neighbors include `wasBornIn -> Tail` or `graduatedFrom -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Székesfehérvár`): `Viktor Orbán`'s neighbors include: `- wasBornIn -> \`Székesfehérvár\`` — Correct answer contrast: The correct answer `Hungary` is connected via `isPoliticianOf`, not a disqualifying biographical relation.

**Rationale:** This pattern effectively prunes candidates that are related to the Head through personal history rather than a formal, hierarchical role. It correctly identifies that a person is not the "leader" of their birthplace or university in this context.

### Pattern 3.3: Tail is a "Leadable" Entity

**Signal:** [Positive] — If an entity already has other leaders connected to it in the graph, it confirms it is the correct *type* of entity to be led.

**Confidence:** [Medium] — This pattern confirms the Tail's type-appropriateness (e.g., a country, which has leaders) but doesn't confirm that the specific Head is its leader. It's a strong filter but not definitive proof.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific incoming edge type on the Tail.

**Verification Query:** Does the Tail have at least one incoming edge of type `isLeaderOf_inv`?

**Where to Check:** The Tail entity's list of incoming edges.

**Accept if:** The Tail's neighbors include at least one `isLeaderOf_inv -> [Some Person]` edge.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hungary`): `Hungary`'s neighbors include: `- isLeaderOf_inv -> \`János Áder\`` and `- isLeaderOf_inv -> \`László Kövér\`` — Hard Negative contrast: The neighbor list for `Székesfehérvár` does not contain any `isLeaderOf_inv` edges, suggesting it is not an entity that has a "leader" in this graph's schema.

**Rationale:** This pattern acts as a structural type check. It filters out candidates that are not governable entities (like events, concepts, or smaller-scale locations) by verifying that the graph already models other leadership relationships for the Tail candidate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Leadership Role vs. Biographical Fact

**Signal:** [Positive] — This pattern favors candidates where the relationship implies formal authority, distinguishing it from personal history connections.

**Confidence:** [Medium] — This requires reasoning about the nature of social roles. It is a reliable principle but less direct than observing a specific edge or text snippet.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the relationship between the Head and Tail represent a formal position of authority, rather than a biographical detail like birthplace or education?

**Where to Apply:** The conceptual relationship between the Head (a person) and the Tail (a place or organization).

**Accept if:** The relationship is one of governance or formal authority over a geopolitical or organizational entity.

**Concrete Example:**
- For `[Positive]`: Principle: "A person's role as a national leader is distinct from their personal history." — Correct answer type: `Hungary` is a country, and being its Prime Minister is a formal leadership role. — Hard Negative contrast: `Székesfehérvár` is the city where Viktor Orbán was born, and `Eötvös Loránd University` is where he studied. These are biographical facts, not leadership roles over those entities.

**Rationale:** This pattern uses domain knowledge about social structures to differentiate relationship types. It is particularly useful when specific structural edges (like `wasBornIn`) are missing, allowing the system to infer that a birthplace is not a place one "leads" in this context. It provides a semantic fallback for the logic in Pattern 3.2.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | High       | Deterministic     | Always apply first to prune candidates with disqualifying biographical links. |
| 2    | 2.1        | [Positive] | High       | Semantic          | When the Head's definition is available and detailed.                      |
| 3    | 3.1        | [Positive] | High       | Deterministic     | When checking for strong structural evidence of a political relationship.      |
| 4    | 3.3        | [Positive] | Medium     | Deterministic     | As a filter to ensure the Tail is the correct type of "leadable" entity.   |
| 5    | 4.1        | [Positive] | Medium     | Semantic          | As a fallback when direct textual or structural evidence is ambiguous.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2** is ranked first because high-confidence negative patterns are extremely efficient for pruning the search space. Eliminating what is definitively wrong is a crucial first step.
- **Pattern 2.1** is ranked second as it represents explicit, direct textual evidence of the specific relationship, making it the most precise positive signal when available.
- **Pattern 3.1** is ranked third. It is also a high-confidence positive signal, but `isPoliticianOf` is a slightly broader condition than `isLeaderOf`, making it marginally less precise than the explicit text in 2.1.
- **Pattern 3.3** is ranked fourth. It's a valuable structural type-check that filters out incorrect candidate types but doesn't confirm the specific Head-Tail link, giving it medium priority.
- **Pattern 4.1** is ranked last. It provides a crucial semantic fallback that captures the core logic of the relation, but it should only be relied upon when more concrete, observable signals from the graph are unavailable.