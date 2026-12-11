# Relation Analysis: `precedes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a process, function, or state that occurs before the Head entity in a temporal, causal, or logical sequence.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Type Match

**Signal:** [Positive] — This relation connects biological or medical phenomena, and candidates outside this domain are highly unlikely to be correct.

**Confidence:** [High] — The samples consistently show that both Head and Tail are functions, processes, dysfunctions, or diseases. Mismatched types like 'concept' or 'occupation' are always hard negatives.

**Verification Type:** [Semantic] — This requires interpreting the entity names to determine if they belong to the class of biological/medical phenomena.

**Verification Query:** Do the names of both the Head and the Tail entity suggest they are biological functions, processes, pathologies, or medical procedures?

**Where to Look:** The full entity names. Look for keywords like "function", "process", "dysfunction", "disease", "syndrome", "neoplastic", "pathologic".

**Accept if:** Both the Head and Tail entity names describe concepts within the domain of biology, medicine, or pathology.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): For the query `(neoplastic process, precedes_inv, ?)`, the Head "neoplastic process" and the Tail "cell or molecular dysfunction" are both clearly pathological biological phenomena. — Hard Negative contrast: For the query `(molecular function, precedes_inv, ?)`, the hard negative `occupation or discipline` is a professional category, not a biological phenomenon, creating a type mismatch.

**Rationale:** The `precedes` relation, in this knowledge graph, models sequences of events within a specific biomedical domain. Entities from outside this domain, such as abstract concepts or social roles, do not participate in these sequences. This pattern acts as a strong domain filter.

---

## 3. Structural Patterns

### Pattern 3.1: Disallow Self-Loop

**Signal:** [Negative] — A process or function cannot precede itself.

**Confidence:** [High] — This is a logically certain rule. The `precedes` relation is irreflexive.

**Verification Type:** [Deterministic] — This is a simple string comparison of the Head and Tail entity names.

**Verification Query:** Is the Tail entity identical to the Head entity?

**Where to Check:** The entity names of the Head and the Tail.

**Accept if:** The Tail entity name is identical to the Head entity name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): In Sample Case 2, for the query `(genetic function, precedes_inv, ?)`, the candidate `genetic function` is a self-loop and thus invalid. — Correct answer contrast: For the same query, the correct answer `organism function` is not identical to the head `genetic function`.

**Rationale:** The concept of precedence requires two distinct entities. An entity cannot be temporally or causally prior to itself. This pattern reliably filters out invalid reflexive candidates that models might propose due to high embedding similarity.

### Pattern 3.2: Symmetric `precedes` Link

**Signal:** [Positive] — The presence of a `precedes` edge from the Head to the Tail is a strong indicator that the inverse relationship also holds.

**Confidence:** [High] — In the provided samples, if a `(Head, precedes, Tail)` edge exists, the Tail is almost always a correct answer for `(Head, precedes_inv, ?)`. This suggests the `precedes` relation is often treated as symmetric between closely related functions.

**Verification Type:** [Deterministic] — This involves checking for the existence of a specific edge in the graph.

**Verification Query:** Does a `precedes` edge exist from the Head to the Tail candidate?

**Where to Check:** The outgoing neighbors of the Head entity for a `precedes` relation pointing to the Tail.

**Accept if:** The triple `(Head, precedes, Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): For the query `(organ or tissue function, precedes_inv, ?)`, the dictionary for `organ or tissue function` shows the edge: `- precedes -> genetic function`. — Hard Negative contrast: For the same query, the hard negative `quantitative concept` is not a target of any `precedes` edge from `organ or tissue function`.

**Rationale:** While `precedes` is logically directed, in this dataset, it appears to connect pairs of closely related, co-occurring biological functions. The presence of an edge in one direction (`Head -> Tail`) strongly implies a close relationship that often justifies the inverse edge (`Tail -> Head`) as well, making it a highly predictive symmetric pattern.

### Pattern 3.3: Shared Precedence Target via Hypernymy

**Signal:** [Positive] — This pattern captures a common causal inference: if a low-level process (Tail) precedes a general outcome (Z), and the Head is a specific type of that outcome (Z), then the low-level process (Tail) likely precedes the Head.

**Confidence:** [Medium] — This pattern requires a 2-hop path and a hierarchical relationship, making it more complex than a direct link. However, it correctly identifies valid answers (like in Sample 5) that the simpler `Symmetric precedes Link` pattern misses.

**Verification Type:** [Semantic] — It requires finding an intermediate entity `Z` and verifying a hierarchical link (`isa`, `process_of`, etc.) which can be semantic.

**Verification Query:** Does the Tail have a `precedes` edge to an entity `Z` that is a known hypernym or broader category for the Head?

**Where to Check:** Check the `precedes` neighbors of the Tail. For each neighbor `Z`, check if a hierarchical link (like `isa`, `process_of`) exists from the Head to `Z`.

**Accept if:** An entity `Z` exists such that `(Tail, precedes, Z)` and `(Head, isa, Z)` (or a similar hierarchical relation) are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell or molecular dysfunction`): For query `(neoplastic process, precedes_inv, ?)`, the `cell or molecular dysfunction` dictionary shows `- precedes -> pathologic function`. Separately, sample data for the hard negative `pathologic function` shows an existing relation `(neoplastic process, isa, pathologic function)`. This completes the path: `cell or molecular dysfunction --precedes--> pathologic function <--isa_inv-- neoplastic process`. — Hard Negative contrast: The hard negative `injury or poisoning` has no outgoing `precedes` edges in its dictionary, so it cannot form the first part of this path.

**Rationale:** This pattern formalizes the domain knowledge that a fundamental process precedes its more specific manifestations. When a direct link is missing, this 2-hop reasoning path provides a strong alternative signal by leveraging the broader categorical relationships in the graph.

---

## 4. General Knowledge Patterns

N/A

**Rationale:** The structural patterns, particularly `Symmetric precedes Link` and `Shared Precedence Target via Hypernymy`, effectively capture the underlying domain logic of temporal and hierarchical precedence in a graph-observable way. A separate general knowledge pattern would be redundant with these more concrete structural rules.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to eliminate invalid self-loops.                        |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Primary method for finding correct answers; covers the majority of cases.  |
| 3    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Apply when Pattern 3.2 fails; finds correct answers via 2-hop reasoning.   |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | As a general filter to ensure candidates are in the correct semantic domain. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 (Disallow Self-Loop)** is ranked first because it is a deterministic, high-confidence negative rule that should be used to immediately prune any invalid candidates.
- **Pattern 3.2 (Symmetric `precedes` Link)** is ranked second because it is a simple, deterministic check for a single edge that has very high precision and covers most of the positive samples. It is the most powerful and efficient positive pattern.
- **Pattern 3.3 (Shared Precedence Target via Hypernymy)** is ranked third as it serves as a crucial fallback for cases where the direct symmetric link is absent. It is more complex and slightly less certain than a direct link, but it provides essential recall for more complex inference paths.
- **Pattern 2.1 (Semantic Type Match)** is ranked last. While it has high confidence for filtering out-of-domain entities, the structural patterns are more specific and discriminative among in-domain candidates. It serves as a good baseline or a final check.