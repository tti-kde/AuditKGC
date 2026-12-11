# Relation Analysis: `hasChild_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a parent of the Head entity. This relation is the inverse of `hasChild`. However, the data samples show that `hasChild` is polysemous, representing both biological/royal parentage and political succession. Consequently, `hasChild_inv` inconsistently means either "is parent of" (for royalty) or "is succeeded by" (for politicians).

---

## 2. Textual Patterns

N/A — While entity descriptions contain keywords like "politician" or "king" that distinguish the two meanings of the relation (parentage vs. succession), these contexts are more reliably and modularly captured by structural patterns that use proxy relations like `isPoliticianOf`. Relying on structural proxies avoids ambiguity and makes the patterns more self-contained.

---

## 3. Structural Patterns

### Pattern 3.1: Political Successor Anomaly

**Signal:** [Positive] — This pattern identifies a specific, anomalous usage in the dataset where `hasChild_inv` is used to find a political successor, a fact represented by a forward `hasChild` edge.

**Confidence:** [High] — This pattern is very specific and accurately identifies the correct answer in all observed political succession cases.

**Verification Type:** [Deterministic] — This pattern checks for the existence of two specific edges.

**Verification Query:** Does an edge `(Head, hasChild, Tail)` exist, AND does the Head have an outgoing `isPoliticianOf` edge to any entity?

**Where to Check:** The 1-hop neighbors of the Head and the direct edge between Head and Tail.

**Accept if:** An edge `(Head, hasChild, Tail)` exists, and an edge `(Head, isPoliticianOf, ?)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Chuan Leekpai` for query on `Chavalit Yongchaiyudh`): The sample notes show an existing relation `(Chavalit Yongchaiyudh, hasChild, Chuan Leekpai)`. The entity dictionary for `Chavalit Yongchaiyudh` shows: `- isPoliticianOf -> Thailand`. Both conditions are met. — Hard Negative contrast: For `Samak Sundaravej`, the edge `(Chavalit Yongchaiyudh, hasChild, Samak Sundaravej)` does not exist, so the pattern does not fire.

**Rationale:** This pattern isolates a data-specific anomaly. For entities marked as politicians, the `hasChild` relation means "is succeeded by". The query for `hasChild_inv` is incorrectly answered with the successor, which is linked by a forward `hasChild` edge. The `isPoliticianOf` check correctly scopes this rule to only those entities.

### Pattern 3.2: Shared Child (Co-parent)

**Signal:** [Negative] — If the Head and Tail are both parents of the same entity, they are likely spouses or partners, not parent and child.

**Confidence:** [High] — This is a strong exclusion criterion based on common family structures. A person's co-parent is almost never their own parent.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path structure.

**Verification Query:** Do the Head and the Tail share a common neighbor via an outgoing `hasChild` edge from both?

**Where to Check:** The outgoing `hasChild` edges from both the Head and the Tail.

**Accept if:** There exists an entity `X` such that both `(Head, hasChild, X)` and `(Tail, hasChild, X)` are present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ahmose I` for query on `Ahmose-Nefertari`): The entity dictionary shows `Ahmose-Nefertari`: `- hasChild -> Amenhotep I` and `Ahmose I`: `- hasChild -> Amenhotep I`. They share a child, so the pattern fires, providing a correct negative signal. — Correct answer contrast: For the correct answer `Seqenenre Tao`, it does not share a child with `Ahmose-Nefertari` in this way (`Seqenenre Tao`'s child is `Ahmose I`), so the pattern does not fire.

**Rationale:** This pattern effectively identifies and disqualifies candidates that are spouses or partners of the Head, which are common hard negatives in family-relation queries.

### Pattern 3.3: Direct Child Relation

**Signal:** [Negative] — If the Tail is a known child of the Head, it cannot be the Head's parent.

**Confidence:** [Medium] — This logic is very strong for parent-child relationships but is inverted for the anomalous political succession cases. Its medium confidence reflects that it is not universally applicable without considering context, which is handled by ranking it below Pattern 3.1.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a single, specific edge.

**Verification Query:** Does an edge `(Head, hasChild, Tail)` exist in the graph?

**Where to Check:** The direct edge between the Head and the Tail.

**Accept if:** The edge `(Head, hasChild, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Constance, Queen of Sicily` for query on `Roger II of Sicily`): The sample data notes `Existing relations with Head: [hasChild]`, meaning `(Roger II of Sicily, hasChild, Constance, Queen of Sicily)` exists. The pattern fires, correctly providing a negative signal. — Correct answer contrast: For the correct answer `Roger I of Sicily`, the edge `(Roger II of Sicily, hasChild, Roger I of Sicily)` does not exist, so the pattern does not fire.

**Rationale:** This pattern enforces the asymmetry of the parent-child relationship. It is a highly effective filter for the primary meaning of the relation. Its potential conflict with the political succession anomaly is resolved by placing it at a lower priority than the more specific Pattern 3.1.

### Pattern 3.4: Parent-in-Law

**Signal:** [Positive] — This pattern identifies a parent of the Head's spouse, which the dataset appears to consider a valid `hasChild_inv` relationship.

**Confidence:** [Medium] — This pattern correctly identifies a true positive in the sample data, but parent-in-law relationships may not always be considered equivalent to direct parentage. It is a specific 2-hop path that is less general than other patterns.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path.

**Verification Query:** Does a two-hop path exist from the Head to the Tail of the form `Head --isMarriedTo--> Entity_X --hasChild_inv--> Tail`?

**Where to Check:** The 1-hop neighbors of the Head and the 1-hop neighbors of the Head's spouse(s).

**Accept if:** There exists an entity `X` such that `(Head, isMarriedTo, X)` and `(X, hasChild_inv, Tail)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Seqenenre Tao` for query on `Ahmose-Nefertari`): The entity dictionary shows `Ahmose-Nefertari`: `- isMarriedTo -> Ahmose I`. The dictionary for `Ahmose I` shows: `- hasChild_inv -> Seqenenre Tao`. The path exists, and the pattern fires. — Hard Negative contrast: For `Amenhotep I`, the path `Ahmose-Nefertari --isMarriedTo--> Ahmose I --hasChild_inv--> Amenhotep I` does not exist (the final edge is `hasChild`, not `hasChild_inv`).

**Rationale:** This pattern captures a "parent-in-law" relationship. In some contexts, particularly concerning dynasties and royal families, these relationships are structurally important and may be conflated with direct parentage.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Generational Asymmetry

**Signal:** [Positive] — This pattern leverages the fundamental principle that a parent must belong to a preceding generation than their child.

**Confidence:** [Low] — While the principle is always true, verifying it without explicit dates or clear generational markers in the entity data can be difficult and requires external knowledge. It serves as a useful fallback when structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general historical or biographical knowledge, is the Tail entity from a generation that precedes the Head entity's generation?

**Where to Apply:** Entity names, descriptions, and general domain knowledge, looking for regnal numbers (e.g., "Roger I" vs "Roger II"), dates of rule/life, or known familial roles.

**Accept if:** The Tail is known to be a plausible direct ancestor (parent, grandparent) of the Head, and thus belongs to an earlier historical generation.

**Concrete Example:**
- For `[Positive]`: Principle: "A parent must be from an earlier generation than their child." — Correct answer type: For `(Galla Placidia, hasChild_inv, Theodosius I)`, historical knowledge confirms Theodosius I (father, ruled 379-395 AD) preceded Galla Placidia (daughter, d. 450 AD). — Hard Negative contrast: For the hard negative `Valentinian III`, he was the son of Galla Placidia and thus from a later generation, which violates the principle.

**Rationale:** This pattern provides a crucial semantic check that is independent of the local graph structure. It is particularly valuable for cases like Sample 5, where no structural path connects the head and the correct answer in the provided data, but the generational relationship is unambiguous from a domain knowledge perspective.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | First check for the specific political succession anomaly. Its specificity makes it highly reliable.      |
| 2    | 3.2        | [Negative] | [High]     | [Deterministic]   | Next, check for co-parents (spouses), which are a strong signal to disqualify a candidate.                |
| 3    | 3.3        | [Negative] | [Medium]   | [Deterministic]   | Apply as a general rule to disqualify children. It is ranked below 3.1 to resolve their conflict.       |
| 4    | 3.4        | [Positive] | [Medium]   | [Deterministic]   | Check for the parent-in-law case, which is a valid but less common positive pattern.                      |
| 5    | 4.1        | [Positive] | [Low]      | [Semantic]        | Use as a fallback when structural signals are sparse or absent to verify basic generational plausibility. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it handles a very specific and inconsistent usage of the relation in the data with high precision. Identifying and resolving this anomaly is critical.
- **Pattern 3.2 is ranked second** because it is a high-precision negative pattern. Disqualifying spouses/co-parents is a very reliable heuristic that removes common hard negatives.
- **Pattern 3.3 is ranked third** because it is a powerful negative pattern for the primary "parent" meaning. It is placed below 3.1 so that 3.1's more specific positive signal for politicians takes precedence in cases of conflict, correctly resolving the ambiguity.
- **Pattern 3.4 is ranked fourth** as it's a positive but more niche pattern (parent-in-law). It adds coverage for specific family structures after the more general rules have been applied.
- **Pattern 4.1 is ranked last** because it relies on general knowledge, which is less precise and harder to automate than direct structural checks. It serves as a final semantic sanity check, especially when the graph is sparse.