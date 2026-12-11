# Relation Analysis: `hasChild_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a parent of the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Regnal Name and Number

**Signal:** [Positive] — This pattern identifies a direct ancestor based on a common monarchical naming convention.

**Confidence:** [High] — The convention of incrementing Roman numerals for successive rulers of the same name is a very strong and reliable indicator of direct lineage.

**Verification Type:** [Deterministic] — This is a string and number comparison that can be resolved without ambiguity.

**Verification Query:** Does the Tail's name match the Head's name except for a Roman numeral, and is the Tail's numeral one less than the Head's numeral?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Head and Tail share an identical base name (e.g., "Roger of Sicily"), and the Head's name contains Roman numeral `N` while the Tail's name contains Roman numeral `N-1`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Roger I of Sicily`): "The Head `Roger II of Sicily` and the Tail `Roger I of Sicily` share the base name 'Roger of Sicily'. The Tail's numeral (I) is one less than the Head's numeral (II)." — Hard Negative contrast: "The Hard Negative `William I of Sicily` has a different base name ('William' vs. 'Roger')."

**Rationale:** This pattern formalizes the common dynastic succession rule where a child inherits the parent's name and is given the next sequential Roman numeral. For the `hasChild_inv` (is parent of) relation, the parent will have the lower number.

---

## 3. Structural Patterns

### Pattern 3.1: Exclude Children

**Signal:** [Negative] — This pattern identifies candidates that are children of the Head, which logically disqualifies them from being a parent.

**Confidence:** [High] — The relationship "is child of" is the direct inverse of "is parent of". An entity cannot be both the child and parent of another entity.

**Verification Type:** [Deterministic] — The check involves looking for a specific, existing edge in the graph.

**Verification Query:** Does an edge `(Head, hasChild, Tail)` exist in the graph?

**Where to Check:** The Head entity's outgoing neighbor list for the `hasChild` relation.

**Accept if:** The candidate Tail entity appears as the object of a `(Head, hasChild, Tail)` triple.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Constance, Queen of Sicily`): The entity dictionary for `Roger II of Sicily` shows the disqualifying edge: `- hasChild -> \`Constance, Queen of Sicily\`` — Correct answer contrast: "For the correct answer `Roger I of Sicily`, the edge `(Roger II of Sicily, hasChild, Roger I of Sicily)` does not exist in the graph."

**Rationale:** This pattern leverages the explicit `hasChild` relation to prune candidates that are in the wrong generational direction. It is a highly precise exclusion rule.

### Pattern 3.2: Exclude Grandchildren

**Signal:** [Negative] — This pattern identifies candidates that are grandchildren of the Head, which logically disqualifies them from being a parent.

**Confidence:** [High] — Similar to the "Exclude Children" pattern, this is a definitive logical exclusion based on generational distance.

**Verification Type:** [Deterministic] — The check involves finding a specific 2-hop path in the graph.

**Verification Query:** Does there exist an entity X such that there is an edge `(Head, hasChild, X)` and an edge `(X, hasChild, Tail)`?

**Where to Check:** 2-hop paths starting from the Head entity, following two consecutive `hasChild` edges.

**Accept if:** A path of the form `Head -hasChild-> X -hasChild-> Tail` exists for some intermediate entity `X`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`William II of Sicily`): A disqualifying path exists via `X = William I of Sicily`. The entity dictionaries show:
  - `Roger II of Sicily`: `- hasChild -> \`William I of Sicily\``
  - `William I of Sicily`: `- hasChild -> \`William II of Sicily\``
— Correct answer contrast: "For the correct answer `Roger I of Sicily`, no such intermediate entity `X` can be found to form this path."

**Rationale:** This pattern identifies a `grandchild` relationship by chaining two `hasChild` relations. A grandchild cannot be the parent of its grandparent, making this a reliable negative signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic/Title Consistency

**Signal:** [Positive] — This pattern suggests that a parent is likely to be associated with the same primary realm or title as their child, especially in a dynasty.

**Confidence:** [Medium] — While common in monarchies, this is not a universal rule. Children can be granted different titles or rule different territories. It serves as a strong heuristic when other signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name or description indicate they held a title or were associated with the same primary geographical region as the Head?

**Where to Apply:** Entity names and descriptions, looking for shared toponyms (e.g., "of Sicily") or descriptions of ruling the same kingdom.

**Accept if:** The Tail's name or description contains the same geographical qualifier or title base as the Head's, suggesting they belong to the same direct line of succession for a specific realm.

**Concrete Example:**
- For `[Positive]`: Principle: "In a dynastic system, titles tied to a specific territory are often passed from parent to child." — Correct answer type: "The correct answer `Roger I of Sicily` shares the 'of Sicily' epithet with the head `Roger II of Sicily`, indicating a direct dynastic link to the same kingdom." — Hard Negative contrast: "Hard negatives like `Tancred of Hauteville` and `Robert Guiscard` are associated with different places ('Hauteville', 'Apulia'), making them less likely to be the direct parent of the King of Sicily."

**Rationale:** This pattern uses domain knowledge about dynastic inheritance to infer lineage. When multiple ancestors are candidates, the one who held the same core title as the Head is the most probable parent. This helps distinguish the direct line from uncles or patriarchs of the wider family.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to definitively exclude candidates that are children.   |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply to definitively exclude candidates that are grandchildren.    |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When a candidate shares a regnal name with the Head.                       |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a general signal, especially to distinguish between multiple ancestors. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (Pattern 3.1 - Exclude Children):** This is ranked first because it is a perfect-precision negative filter based on a logical contradiction. If a candidate is a child, it can never be a parent.
- **Rank 2 (Pattern 3.2 - Exclude Grandchildren):** This is ranked second for the same reason. It is a definitive logical exclusion based on generational distance.
- **Rank 3 (Pattern 2.1 - Regnal Name and Number):** This is the highest-ranked positive pattern due to its high precision and deterministic nature. When it fires, it is an extremely strong indicator of a direct parent-child relationship in a monarchy.
- **Rank 4 (Pattern 4.1 - Geographic/Title Consistency):** This pattern is ranked last as it is a semantic heuristic. While useful for distinguishing between various ancestors (e.g., parent vs. great-uncle), it is less precise than the logical exclusions and the deterministic naming convention. It serves as a valuable fallback when other patterns do not apply.