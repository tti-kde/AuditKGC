# Relation Analysis: `dealsWith_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a country or region) has a political or economic relationship with the Head entity (also a country or region), which is represented as `(Tail, dealsWith, Head)` in the base relation.

---

## 2. Textual Patterns

### Pattern 2.1: Historical Political Union

**Signal:** [Positive] — An explicit mention of a past political union between the Tail and the Head is a very strong indicator of a significant, lasting relationship.

**Confidence:** [High] — This type of relationship is fundamental and almost always corresponds to a `dealsWith` relation due to deep historical, economic, and cultural ties.

**Verification Type:** [Semantic] — This requires understanding the context of the definition, not just a keyword match.

**Verification Query:** Does the Tail's definition describe a historical political union that included the Head entity?

**Where to Look:** The description text of the Tail entity.

**Accept if:** The Tail's definition explicitly mentions the Head's name as part of a former political union (e.g., "union between X and [Head]").

**Concrete Example:**
- For `[Positive]`: Correct answer (`United Arab Republic`): "United Arab Republic was a short-lived political union between Egypt and **Syria** from 1958 to 1961..." — Hard Negative contrast: The definition for `Jordan` (a hard negative for the query on `Syria`) does not mention a political union with Syria.

**Rationale:** A formal political union, even a historical one, represents one of the deepest possible relationships between two entities. The `dealsWith` relation is a general representation of such connections, making this a highly reliable positive signal.

---

## 3. Structural Patterns

### Pattern 3.1: Geographic Adjacency (Neighbor)

**Signal:** [Positive] — Countries frequently have significant trade, diplomatic, and political relationships with the countries they share a border with.

**Confidence:** [Medium] — While many neighboring countries have a `dealsWith` relationship, not all do, and this signal can also appear in hard negatives. It has high recall but moderate precision, making it a good signal for candidate generation or as a supporting factor.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type.

**Verification Query:** Does the Head have a `hasNeighbor` edge to the Tail?

**Where to Check:** The Head entity's list of outgoing edges.

**Accept if:** An edge of the form `(Head, hasNeighbor, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Iraq`): In the sample for `(Syria, dealsWith_inv, ?)`, `Syria`'s dictionary entry shows: `- hasNeighbor -> \`Iraq\``. — Hard Negative contrast: For the same query, `Yemen` is a hard negative and is not listed as a neighbor of `Syria`.

**Rationale:** Geographic proximity is a primary driver of international relations. Bordering countries are almost forced to interact on multiple levels (trade, security, migration), making the `hasNeighbor` relation a strong, though not definitive, predictor for `dealsWith_inv`.

### Pattern 3.2: Sub-region Relationship

**Signal:** [Negative] — If the Tail entity is a geographical sub-part of the Head entity, their relationship is one of internal governance, not an international `dealsWith` relationship between peer entities.

**Confidence:** [High] — The `dealsWith` relation models external relationships. An `isLocatedIn` edge indicates an internal, hierarchical relationship, which is mutually exclusive with the peer-level `dealsWith` relation.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge.

**Verification Query:** Does the Tail have an `isLocatedIn` edge pointing to the Head?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** An edge of the form `(Tail, isLocatedIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`China`): In the sample for `(Macau, dealsWith_inv, ?)`, `Macau` is the Head. The candidate `China` is a hard negative. The dictionary entry for `Macau` shows `- isLocatedIn -> \`China\``. This pattern should be interpreted as `(Head, isLocatedIn, Tail)`. In this case, `Macau` is located in `China`. The query is `(Macau, dealsWith_inv, ?)`. The candidate is `China`. The relationship is `(Macau, isLocatedIn, China)`. This is not `(Tail, isLocatedIn, Head)`. Let's re-examine the sample. The query is `(Macau, dealsWith_inv, ?)`. The hard negative is `China`. The relation is `(Macau, isLocatedIn, China)`. This is `(Head, isLocatedIn, Tail)`. This is a strong negative signal. If the Head is located in the Tail, they are not peers.
- Let's re-verify the example. Query: `(Macau, dealsWith_inv, ?)`. Head=`Macau`, HN Tail=`China`. The graph has `(Macau, isLocatedIn, China)`, which is `(Head, isLocatedIn, Tail)`. This is a strong negative signal.
- Let's find an example for `(Tail, isLocatedIn, Head)`. `(Wales, isLocatedIn, United Kingdom)`. If the query was `(United Kingdom, dealsWith_inv, Wales)`, this pattern would fire and correctly provide a negative signal.
- For the provided sample: Hard Negative (`China` for query head `Macau`): The dictionary for `Macau` shows `- isLocatedIn -> \`China\``. This is a `(Head, isLocatedIn, Tail)` relationship. This indicates `Macau` is a part of `China`, so they cannot "deal with" each other as external peers. — Correct answer contrast: The correct answer `Sudan` has no `isLocatedIn` relationship with `Macau`.

**Rationale:** The `dealsWith` relation is for external, peer-level interactions. If one entity is a sub-part of the other (e.g., a city within a country, or a special administrative region within a sovereign state), their relationship is internal and hierarchical, making `dealsWith` inappropriate.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Asymmetric Relationship with Microstates

**Signal:** [Negative] — A large country's relationship with a neighboring microstate that it envelops or largely surrounds is fundamentally asymmetric and not a typical peer-to-peer `dealsWith` relationship.

**Confidence:** [High] — The economic and political dependence of an enclaved microstate on its larger neighbor is so total that it's distinct from a standard international agreement. While the microstate "deals with" the larger country out of necessity, the reverse is not framed the same way.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a microstate that is geographically enclaved within or solely bordered by the Head, which is a significantly larger nation?

**Where to Apply:** This pattern applies when the Head is a large country and the Tail is a known microstate (e.g., San Marino, Vatican City, Monaco, Andorra) and a neighbor of the Head.

**Accept if:** The Tail is a microstate and the Head is its much larger, surrounding neighbor.

**Concrete Example:**
- For `[Negative]`: Principle: "The relationship between a large sovereign nation and an enclaved microstate is not a peer relationship." — Hard Negative type: For the query `(Italy, dealsWith_inv, ?)`, candidates like `San Marino` and `Vatican City` are microstates completely surrounded by Italy. Their relationship is one of deep integration and dependency, not a standard `dealsWith` relation between peers. — Correct answer contrast: A correct answer like `Austria` is also a neighbor of Italy, but it is a peer sovereign state, making a reciprocal `dealsWith` relationship plausible.

**Rationale:** This pattern captures a nuance of international relations that is not always explicit in the graph structure. The concept of a "microstate" and its unique dependency on a larger neighbor is a piece of external domain knowledge that can precisely disqualify certain candidates that might otherwise seem plausible based on proximity alone.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative]            | [High]     | [Deterministic]   | Always check first; a sub-region relationship is a strong disqualifier.    |
| 2    | 4.1        | [Negative]            | [High]     | [Semantic]        | Apply when the Tail is a known microstate and neighbor of the Head.        |
| 3    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply to find high-confidence candidates based on explicit historical ties. |
| 4    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | Use as a primary signal for candidate generation or as a lower-weight vote. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 (Sub-region Relationship)** is ranked first because it is a deterministic, structural rule that represents a fundamental exclusion. If one entity is part of another, they cannot have an external `dealsWith` relationship. This is the most precise negative signal.
- **Pattern 4.1 (Microstate Asymmetry)** is ranked second. It is also a high-precision negative pattern that resolves ambiguities left by the `hasNeighbor` signal, such as in the case of Italy's neighbors. It is ranked below the structural `isLocatedIn` pattern because it requires external knowledge.
- **Pattern 2.1 (Historical Political Union)** is ranked third. It is a very high-precision positive signal. When it fires, it is strong evidence for the relationship. It is ranked below the negative patterns because filtering out definite non-answers is often a more powerful first step.
- **Pattern 3.1 (Geographic Adjacency)** is ranked last. It has the broadest coverage of all patterns, identifying many correct answers. However, its precision is only medium, as it also fires for many hard negatives. It is best used to generate a set of plausible candidates or to add supporting evidence when higher-ranked patterns are inconclusive.