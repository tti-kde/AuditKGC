# Relation Analysis: `isMarriedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity and the Tail entity are spouses in a marital relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Marriage Keyword in Definition

**Signal:** [Positive] — A direct statement of marriage in a biographical definition is strong, explicit evidence for the relationship.

**Confidence:** [High] — This pattern describes the relationship directly, leaving little room for ambiguity.

**Verification Type:** [Semantic] — It requires parsing the definition and matching the entity name, which may have variations (e.g., titles).

**Verification Query:** Does the Head's definition mention marrying the Tail, or does the Tail's definition mention marrying the Head, using keywords like "marriage to", "married", "wife of", or "husband of"?

**Where to Look:** The `Description` field of the Head and Tail entities.

**Accept if:** The definition of either the Head or the Tail contains a phrase explicitly stating a marriage between the two.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Peter III of Aragon`): The definition for `Constance of Sicily, Queen of Aragon` states she "...was the daughter of King Manfred of Sicily and married Peter III of Aragon." — Hard Negative contrast: The definition of `James I of Aragon` does not contain a phrase about marrying `Constance of Sicily, Queen of Aragon`.

**Rationale:** An entity's definition often summarizes its most important relationships. An explicit mention of marriage is a highly reliable signal, as it's a defining life event.

### Pattern 2.2: Spouse Name Co-occurrence in Definition

**Signal:** [Positive] — The mention of one person in the other's biography, even without the word "marriage," indicates a significant relationship that is often a marriage.

**Confidence:** [Medium] — The relationship could be for other reasons (e.g., professional collaboration, family), but it's a strong indicator of a close bond worth investigating.

**Verification Type:** [Semantic] — This requires matching the entity name within the text of the definition.

**Verification Query:** Does the Head's definition contain the Tail's name, or does the Tail's definition contain the Head's name?

**Where to Look:** The `Description` field of the Head and Tail entities.

**Accept if:** The name of the Head entity appears in the Tail's definition, or vice-versa.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Clint Eastwood`): The definition for `Sondra Locke` states she is "...best known for her collaborations with Clint Eastwood...". — Hard Negative contrast: The definition for `Sondra Locke` does not mention the name of the hard negative `Geoffrey Lewis (actor)`.

**Rationale:** Public figures who are married are often discussed in relation to each other in their biographies. While the context might be professional, as in the example, this frequent association is a strong hint of a significant personal relationship like marriage.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Marriage Relation

**Signal:** [Positive] — This indicates the knowledge graph has a consistent, reciprocal entry for the marriage, which is the strongest form of confirmation.

**Confidence:** [High] — If the graph asserts that the Tail is married to the Head, it's a direct confirmation of the query.

**Verification Type:** [Deterministic] — This is a direct lookup of a specific edge in the graph.

**Verification Query:** Does the Tail have an `isMarriedTo` edge pointing back to the Head?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbors include the edge `isMarriedTo -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Eddie Fisher (singer)`): The dictionary entry for `Eddie Fisher (singer)` includes the edge `- isMarriedTo -> Debbie Reynolds`. — Hard Negative contrast: The dictionary entry for the hard negative `Carrie Fisher` does not have an `isMarriedTo -> Debbie Reynolds` edge; instead, it has `hasChild_inv -> Debbie Reynolds`.

**Rationale:** The `isMarriedTo` relation is inherently symmetric. A well-formed knowledge graph will store this relationship in both directions. The presence of the inverse edge is therefore extremely strong evidence.

### Pattern 3.2: Shared Children

**Signal:** [Positive] — Co-parenting a child is very strong evidence of a spousal or long-term partnership.

**Confidence:** [Medium] — This is a strong signal when present, but its absence is not meaningful as not all couples have children, or the children may not be recorded in the graph.

**Verification Type:** [Semantic] — This pattern requires finding a common entity connected by the same relation type from both the Head and Tail.

**Verification Query:** Do the Head and Tail both have a `hasChild` edge pointing to the same entity?

**Where to Check:** The `hasChild` outgoing edges for both the Head and the Tail.

**Accept if:** There exists an entity `C` such that the Head has an edge `hasChild -> C` and the Tail also has an edge `hasChild -> C`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Countess Augusta Reuss of Ebersdorf`): The dictionary entry for `Francis, Duke of Saxe-Coburg-Saalfeld` shows `- hasChild -> Leopold I of Belgium`. The entry for `Countess Augusta Reuss of Ebersdorf` also shows `- hasChild -> Leopold I of Belgium`. — Hard Negative contrast: The hard negative `Louise of Orléans` also has a child `Leopold I of Belgium`, but she does not share any children with the head `Francis, Duke of Saxe-Coburg-Saalfeld`.

**Rationale:** In many contexts (historical nobility, modern families), having a common child is a defining feature of a marital union. This structural pattern formalizes that real-world connection.

### Pattern 3.3: Same Gender

**Signal:** [Negative] — This pattern identifies candidates that are highly unlikely to be correct based on the strong heterosexual norm observed across all marriage examples in this dataset.

**Confidence:** [High] — In this dataset, there are no examples of same-sex marriage, making this a very reliable exclusion criterion.

**Verification Type:** [Deterministic] — This pattern checks for the presence of identical `hasGender` edges on both entities.

**Verification Query:** Do the Head and the Tail have a `hasGender` edge pointing to the same gender entity?

**Where to Check:** The `hasGender` outgoing edges for both the Head and the Tail.

**Accept if:** The Head has an edge `hasGender -> G` and the Tail has an edge `hasGender -> G` for the same gender entity `G` (e.g., `male` or `female`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`William L. Kirk`): The head `Robin Olds` has the edge `- hasGender -> male`. The hard negative `William L. Kirk` also has the edge `- hasGender -> male`. — Correct answer contrast: The correct answer `Ella Raines` has the edge `- hasGender -> female`, which is different from the head's gender, so the pattern does not fire.

**Rationale:** This pattern leverages a strong observed constraint in the data. While not universally true in the real world, it functions as a powerful and precise filter for this specific knowledge graph.

### Pattern 3.4: Familial Relation Exclusion

**Signal:** [Negative] — This pattern rules out candidates who are in a different, mutually exclusive familial relationship with the head, such as a parent or child.

**Confidence:** [High] — Marriage is socially and biologically exclusive of parent-child relationships.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type between the Head and Tail.

**Verification Query:** Does a `hasChild` or `hasChild_inv` edge exist between the Head and the Tail?

**Where to Check:** The neighbor list of the Head entity.

**Accept if:** The Head has an edge `hasChild -> Tail` or `hasChild_inv -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Carrie Fisher`): The dictionary entry for the head `Debbie Reynolds` includes the edge `- hasChild -> Carrie Fisher`. — Correct answer contrast: No such `hasChild` or `hasChild_inv` edge exists between `Debbie Reynolds` and the correct answer, `Eddie Fisher (singer)`.

**Rationale:** This pattern encodes a fundamental rule of family structures. A person cannot be both a child and a spouse to another person. This is an extremely reliable way to disqualify common hard negatives.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Inferred Gender Opposition

**Signal:** [Positive] — This pattern applies a common-sense heuristic based on naming conventions to approximate the high-precision gender check when explicit graph data is unavailable.

**Confidence:** [Medium] — While many names are strongly associated with a specific gender, there are exceptions, and names can be ambiguous or unisex.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on common English naming conventions, does the Head's name suggest one gender (e.g., male) and the Tail's name suggest the opposite gender (e.g., female)?

**Where to Apply:** The entity names of the Head and Tail, applying general knowledge about common first names.

**Accept if:** One entity has a typically masculine name and the other has a typically feminine name.

**Concrete Example:**
- For `[Positive]`: Principle: "In many Western cultures, marriage has historically been between a man and a woman, and their first names often reflect this." — Correct answer type: For a head entity with a typically female name like `Debbie Reynolds`, a candidate with a typically male name like `Eddie Fisher` is a plausible spouse. — Hard Negative contrast: A candidate with a typically female name like `Carrie Fisher` or `Connie Stevens` would be considered less likely to be a spouse under this heuristic.

**Rationale:** This pattern serves as a valuable fallback when the high-precision structural pattern `Same Gender` (3.3) cannot be applied due to missing `hasGender` tags in the graph. It captures the same underlying principle using name-based heuristics instead of explicit graph edges.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.4        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate candidates in a direct familial relationship. |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply to eliminate same-gender candidates, a strong filter in this KG. |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The strongest positive confirmation; if this fires, the candidate is likely correct. |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | A high-precision signal when an explicit marriage is mentioned in the text. |
| 5    | 3.2        | [Positive] | [Medium]   | [Semantic]        | Strong evidence when a shared child is found; confirms a family unit.      |
| 6    | 2.2        | [Positive] | [Medium]   | [Semantic]        | A good signal that two people are closely associated, even if not definitive. |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | A fallback heuristic when explicit `hasGender` tags are missing.           |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 & 2 (3.4, 3.3):** Negative, high-confidence filters are ranked highest. They are the most precise and efficient way to prune the candidate list. `Familial Relation Exclusion` (3.4) and `Same Gender` (3.3) represent near-certain disqualifications in this dataset.
- **Rank 3 (3.1):** `Symmetric Marriage Relation` is the most definitive positive evidence. It confirms that the graph's structure is internally consistent about the marriage, making it the most trustworthy positive signal.
- **Rank 4 (2.1):** `Explicit Marriage Keyword in Definition` is nearly as strong as structural symmetry, as it relies on an explicit textual assertion of the fact.
- **Rank 5 & 6 (3.2, 2.2):** These are medium-confidence patterns that provide strong correlational evidence. `Shared Children` (3.2) points to a family unit, and `Spouse Name Co-occurrence` (2.2) points to a significant life connection. They are strong hints but less definitive than the higher-ranked patterns.
- **Rank 7 (4.1):** The General Knowledge pattern `Inferred Gender Opposition` is ranked last as it is a heuristic-based fallback. It should only be used when higher-precision structural data (like `hasGender` tags) is unavailable.