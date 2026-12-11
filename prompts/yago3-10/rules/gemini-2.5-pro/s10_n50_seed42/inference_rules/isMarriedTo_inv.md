# Relation Analysis: `isMarriedTo`

## 1. Basic Properties

**Core Meaning:** The Head entity is in a marital relationship with the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Spouse Mention in Description

**Signal:** [Positive] — The entity's description explicitly names their spouse, which is the strongest form of textual evidence.

**Confidence:** [High] — An explicit statement of marriage (e.g., "his wife," "marriage to") is highly reliable and unlikely to be incorrect.

**Verification Type:** [Semantic] — This requires parsing the sentence to understand the relationship, not just matching keywords.

**Verification Query:** Does the Head's description mention the Tail as their "wife", "husband", or in the context of "marriage to"? Or, does the Tail's description mention the Head in the same way?

**Where to Look:** The full text of the `Description` field for both the Head and the Tail entities.

**Accept if:** The description of one entity contains a phrase like "wife [Tail Name]", "husband [Tail Name]", or "marriage to [Tail Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Albert Hackett`): "Albert Hackett is a prolific American playwright and screenwriter, best known for his collaborations with his wife, Frances Goodrich." — Hard Negative contrast: The description for `Albert Hackett` does not mention `Charles Shyer`, and vice-versa.

**Rationale:** Official biographies and descriptions often mention key personal relationships like marriage, making this a very precise and reliable signal when present.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric `isMarriedTo` Edge

**Signal:** [Positive] — The `isMarriedTo` relation is inherently symmetric; finding the inverse edge is definitive proof of the relationship within the graph.

**Confidence:** [High] — This is the most direct structural confirmation of the relationship's existence in the knowledge graph.

**Verification Type:** [Deterministic] — This pattern checks for the simple existence of a specific edge.

**Verification Query:** Does the Tail entity have an `isMarriedTo` edge pointing back to the Head entity?

**Where to Check:** The Tail entity's neighbor list for an outgoing `isMarriedTo` edge.

**Accept if:** The Tail's neighbors include `isMarriedTo -> {Head}`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Albert Hackett`): `- isMarriedTo -> Frances Goodrich` — Hard Negative contrast: The entity `Charles Shyer` does not have an edge `- isMarriedTo -> Frances Goodrich` in its neighbor list.

**Rationale:** This pattern leverages the fundamental symmetry of the marriage relation. If A is married to B, then B must be married to A. Its presence is a direct confirmation from the graph's perspective.

### Pattern 3.2: Familial Relation Exclusion

**Signal:** [Negative] — This pattern identifies and excludes candidates that are in a direct parent-child relationship with the head, which is mutually exclusive with marriage.

**Confidence:** [High] — A person cannot be married to their own parent or child. This is a universally applicable and highly precise exclusion rule.

**Verification Type:** [Deterministic] — It checks for the presence of specific `hasChild` or `hasChild_inv` edges.

**Verification Query:** Does the Head have a `hasChild` edge pointing to the Tail, or a `hasChild_inv` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbors include `hasChild -> {Tail}` or `hasChild_inv -> {Tail}`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Nicholas II of Russia`): `- hasChild -> Nicholas II of Russia` (from head `Maria Feodorovna (Dagmar of Denmark)`) — Correct answer contrast: The correct answer `Alexander III of Russia` does not have a `hasChild` or `hasChild_inv` relationship with the head `Maria Feodorovna (Dagmar of Denmark)`.

**Rationale:** This pattern enforces basic ontological constraints. By ruling out immediate family members (parents/children), it significantly prunes the candidate space and eliminates common sources of error.

### Pattern 3.3: Same Gender Exclusion

**Signal:** [Negative] — The provided dataset, covering historical figures and mainstream celebrities, predominantly models marriage as a relationship between entities of different genders.

**Confidence:** [High] — Within the context of this dataset, candidates of the same gender as the head are consistently incorrect answers.

**Verification Type:** [Deterministic] — This pattern checks for a direct match between the `hasGender` values of the Head and Tail.

**Verification Query:** Do the Head and Tail entities both have a `hasGender` edge pointing to the same gender value (e.g., both point to `male`)?

**Where to Check:** The `hasGender` edge for both the Head and the Tail entity.

**Accept if:** The value of the Head's `hasGender` neighbor is identical to the value of the Tail's `hasGender` neighbor.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Amrita Singh`): `- hasGender -> female` (Head `Kareena Kapoor Khan` also has `- hasGender -> female`) — Correct answer contrast: The correct answer `Saif Ali Khan` has `- hasGender -> male`, which is different from the head's gender.

**Rationale:** This pattern acts as a strong, simple filter. While not universally true for marriage in all contexts, it is a highly effective heuristic for this specific dataset, correctly eliminating many hard negatives.

### Pattern 3.4: Shared Children

**Signal:** [Positive] — Spouses often have children in common. Finding entities that are children of both the Head and the Tail is strong evidence of a marital relationship.

**Confidence:** [Medium] — While a good indicator, not all married couples have children, and not all children may be recorded in the graph. Its absence is not a negative signal, but its presence is a strong positive one.

**Verification Type:** [Semantic] — It requires identifying a "shared" neighbor across a specific relation type, which is a form of structural interpretation.

**Verification Query:** Do the Head and the Tail share one or more common neighbors via the `hasChild` relation?

**Where to Check:** The `hasChild` outgoing edges for both the Head and the Tail.

**Accept if:** There is at least one entity that appears as a neighbor for both `Head - hasChild ->` and `Tail - hasChild ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Robert II of France`): `- hasChild -> Adela of France, Countess of Flanders` (Head `Constance of Arles` also has `- hasChild -> Adela of France, Countess of Flanders`) — Hard Negative contrast: The hard negative `Baldwin V, Count of Flanders` has a child `Matilda of Flanders`, who is not listed as a child of `Constance of Arles`.

**Rationale:** This pattern identifies a common, real-world consequence of marriage. It is particularly effective for historical figures and dynasties where lineage is well-documented in the knowledge graph.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Similar Professional or Social Sphere

**Signal:** [Positive] — People tend to marry individuals from similar social or professional circles (e.g., royalty marries royalty, actors marry actors/directors).

**Confidence:** [Low] — This is a broad heuristic and has many exceptions, but it serves as a useful tie-breaker or fallback signal when more direct evidence is lacking.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their descriptions and common neighbors, can the Head and Tail be classified into the same general professional or social category (e.g., "entertainment industry," "European royalty," "Russian literature")?

**Where to Apply:** The entity descriptions and neighbor lists (e.g., `actedIn`, `created`, `hasWonPrize` for entertainers; titles like "King," "Countess" for royalty).

**Accept if:** The Head and Tail share a common, non-trivial professional or social context.

**Concrete Example:**
- For `[Positive]`: Principle: "Individuals in the entertainment industry often collaborate and form personal relationships." — Correct answer type: `Chris Martin` is a musician and `Gwyneth Paltrow` is an actress; both are high-profile figures in the global entertainment industry. — Hard Negative contrast: A hard negative might be a politician or scientist from a completely different country and era, making the social connection far less plausible. For `Chris Martin`, a hard negative like `Ivan Silayev` (Russian politician) would not fit this pattern.

**Rationale:** This pattern captures the principle of social homogamy. It is valuable in cases with sparse structural or textual links (like `Chris Martin` and `Gwyneth Paltrow` in the sample data), providing a logical reason to prefer one candidate over another based on plausible real-world social dynamics.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1 | 3.1 | [Positive] | [High] | [Deterministic] | Always apply first; definitive structural proof. |
| 2 | 2.1 | [Positive] | [High] | [Semantic] | Apply if 3.1 fails; definitive textual proof. |
| 3 | 3.2 | [Negative] | [High] | [Deterministic] | Apply as a high-precision filter to disqualify candidates. |
| 4 | 3.3 | [Negative] | [High] | [Deterministic] | Apply as a high-precision filter to disqualify candidates. |
| 5 | 3.4 | [Positive] | [Medium] | [Semantic] | Apply to find strong positive evidence when filters pass. |
| 6 | 4.1 | [Positive] | [Low] | [Semantic] | Use as a fallback or tie-breaker when other signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** The symmetric `isMarriedTo` edge is the most direct and unambiguous evidence within the KG. It is the highest precision signal.
- **Rank 2 (2.1):** An explicit textual mention of marriage is nearly as definitive as a structural edge and serves as the best alternative when the graph is incomplete.
- **Rank 3 & 4 (3.2, 3.3):** These are high-precision negative filters that enforce hard constraints (a person isn't married to their parent or someone of the same gender in this dataset). They are ranked high to quickly eliminate invalid candidates.
- **Rank 5 (3.4):** Shared children is a strong, positive structural signal. It's ranked below the filters because its absence isn't a negative signal (lower coverage), but its presence is very indicative.
- **Rank 6 (4.1):** The general knowledge heuristic is the most subjective and lowest precision pattern. It is ranked last to serve as a final check or tie-breaker only when all other, more concrete signals are unavailable.