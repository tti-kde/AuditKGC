# Relation Analysis: `precedes_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a process, function, or state that occurs temporally or causally before the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Biological Process/Function Name

**Signal:** [Positive] — This is a strong positive signal because the `precedes` relation connects biological or pathological events, which are consistently named as functions, processes, or dysfunctions.

**Confidence:** [Medium] — This pattern is a strong heuristic that correctly identifies the type of most valid candidates, but it is not perfect, as some hard negatives (e.g., `pathologic function`) also fit the pattern.

**Verification Type:** [Deterministic] — The check is a direct string match against a fixed set of suffixes.

**Verification Query:** Does the Tail's entity name end with "function", "process", or "dysfunction"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name ends with one of the specified suffixes.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): "organism function" — Hard Negative contrast: The name `quantitative concept` does not end in "function", "process", or "dysfunction".

**Rationale:** The `precedes` relation in this domain almost exclusively links entities that represent dynamic biological phenomena. Entity names ending in these suffixes are a reliable, if imperfect, proxy for this semantic type, effectively filtering out entities representing static concepts, objects, or occupations.

### Pattern 2.2: Abstract or Procedural Entity Type

**Signal:** [Negative] — This is a strong negative signal because entities representing abstract concepts, occupations, or procedures are not biological events and thus cannot participate in a temporal `precedes` sequence.

**Confidence:** [High] — The presence of these keywords is a very reliable indicator that the candidate is of the wrong semantic type for this relation.

**Verification Type:** [Deterministic] — The check is a direct keyword search within the entity name.

**Verification Query:** Does the Tail's entity name contain any of the keywords: "concept", "procedure", "occupation", "discipline", "result", or "model"?

**Where to Look:** The Tail entity's name.

**Accept if:** The name contains one or more of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`quantitative concept`): "quantitative concept" — Correct answer contrast: The name `cell function` does not contain any of the disqualifying keywords.

**Rationale:** This pattern identifies and excludes candidates from entirely different semantic categories. The `precedes` relation is defined over processes and functions, making abstract concepts or human activities categorically invalid as participants.

---

## 3. Structural Patterns

### Pattern 3.1: Reflexive Exclusion

**Signal:** [Negative] — This is a strong negative signal because an event or process cannot precede itself.

**Confidence:** [High] — This is a fundamental logical constraint for any temporal precedence relation. If a candidate is the same as the head, it is definitively not a valid answer.

**Verification Type:** [Deterministic] — This is a simple identity check.

**Verification Query:** Is the Tail entity identical to the Head entity?

**Where to Check:** The identity of the Head and Tail entities.

**Accept if:** The Tail entity is the same as the Head entity.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`genetic function`): In Sample 2, for the query `(genetic function, precedes_inv, ?)`, the candidate `genetic function` is a hard negative. — Correct answer contrast: The correct answer `organism function` is not identical to the head `genetic function`.

**Rationale:** The `precedes` relation is irreflexive by definition. This pattern enforces that logical constraint, providing a simple and perfectly precise rule for excluding invalid candidates.

### Pattern 3.2: Shared Downstream `precedes` Targets

**Signal:** [Positive] — This is a positive signal because if two processes (Head and Tail) both precede the same set of other processes, they are likely functionally related and operate at a similar level in a causal chain, making them plausible candidates to precede each other.

**Confidence:** [High] — The samples show that entities linked by `precedes_inv` are part of a tightly-knit cluster of co-occurring events, and sharing downstream targets is a strong indicator of this membership.

**Verification Type:** [Semantic] — This pattern relies on assessing the similarity between two sets of neighbors, which is a measure of semantic relatedness rather than a binary check.

**Verification Query:** Do the Head and the Tail share a high proportion of their outgoing `precedes` neighbors?

**Where to Check:** The outgoing `precedes` edges for both the Head and the Tail candidate.

**Accept if:** The set of entities `X` where `(Tail, precedes, X)` exists has a high Jaccard similarity with the set of entities `Y` where `(Head, precedes, Y)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query head `organ or tissue function`, the correct answer `organism function` has `precedes` neighbors `- precedes -> \`cell function\``, `- precedes -> \`genetic function\``, etc. The head `organ or tissue function` has a nearly identical set of `precedes` neighbors, including `- precedes -> \`cell function\`` and `- precedes -> \`genetic function\``. — Hard Negative contrast: The hard negative `quantitative concept` has no outgoing `precedes` neighbors, resulting in zero overlap.

**Rationale:** This pattern identifies candidates that are "peers" of the Head within a temporal/causal network. If two events can both lead to the same outcomes, they are closely related, and one could plausibly precede the other.

### Pattern 3.3: Shared `process_of` Target

**Signal:** [Positive] — This is a positive signal because it indicates that both the Head and the Tail are constituent processes of the same larger phenomenon (e.g., a disease), making them highly related and plausible temporal neighbors.

**Confidence:** [Medium] — This pattern is a good indicator of semantic similarity and co-participation in a larger biological context. It is frequently observed in correct answers but is less direct than sharing `precedes` neighbors.

**Verification Type:** [Semantic] — The pattern identifies a shared structural context which implies a semantic relationship.

**Verification Query:** Do the Head and the Tail both have an outgoing `process_of` edge to at least one common entity?

**Where to Check:** The neighbor lists of the Head and the Tail for `process_of` relations.

**Accept if:** There exists an entity `M` such that both `(Head, process_of, M)` and `(Tail, process_of, M)` exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`organism function`): For the query head `organ or tissue function`, the correct answer `organism function` has the neighbor `- process_of -> \`disease or syndrome\``. The head `organ or tissue function` also has the neighbor `- process_of -> \`disease or syndrome\``. — Hard Negative contrast: The hard negative `quantitative concept` has no `process_of` neighbors in its dictionary entry.

**Rationale:** If two functions are both processes of the same larger pathological or physiological state, they are operating in the same context. This contextual similarity makes it more likely that a direct temporal relationship like `precedes` exists between them.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Biological Organization Hierarchy

**Signal:** [Positive] — This is a positive signal because the dataset appears to model causality flowing from higher, more general levels of organization to lower, more specific ones.

**Confidence:** [Medium] — This principle helps distinguish between otherwise similar candidates when textual and structural signals are ambiguous. Its application requires interpreting entity names, which can be inexact.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail entity represent a higher or more general level of biological organization (organism > tissue > cell > molecular) than the Head entity?

**Where to Apply:** The entity names, comparing their implied level in the biological hierarchy.

**Accept if:** The Tail is at a higher level in the hierarchy than the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "Processes at a higher level of biological organization (e.g., organism) are modeled as preceding processes at lower levels (e.g., tissue)." — Correct answer type: For a query with Head=`organ or tissue function`, a correct answer like `organism function` fits the principle because 'organism' is a higher level of organization than 'tissue'. — Hard Negative contrast: A candidate like `molecular function` would be disfavored by this principle for the same query, as 'molecular' is a lower level than 'tissue'. This matches the observation that `molecular function` is a hard negative in Sample 1.

**Rationale:** This pattern captures an implicit modeling choice in the knowledge graph where `precedes` indicates a progression from a macro-level state to a micro-level one. This domain-specific heuristic provides a useful tie-breaker when multiple candidates are plausible biological functions.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply; provides a definitive logical exclusion.                     |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply; provides a strong exclusion based on semantic type.          |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Apply to remaining candidates; a very strong indicator of a correct answer. |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | A good general filter to identify candidates of the correct type.          |
| 5    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Use to find candidates that share a broader biological context with the head. |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback or tie-breaker based on domain-specific hierarchy.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Reflexive Exclusion)** is ranked first because it is a logically absolute, perfect-precision negative filter.
- **Pattern 2.2 (Abstract/Procedural Entity)** is ranked second as it is another high-precision negative filter that removes entire categories of semantically invalid candidates.
- **Pattern 3.2 (Shared `precedes` Targets)** is the highest-ranked positive pattern. It is extremely precise because it identifies candidates that are structural "peers" to the head with respect to the query relation itself.
- **Pattern 2.1 (Biological Process/Function Name)** is a broader, lower-precision positive filter than the structural patterns, but it is deterministic and effective at initial candidate pruning.
- **Pattern 3.3 (Shared `process_of` Target)** is ranked next. It's a good structural signal for semantic relatedness but is less direct than sharing `precedes` neighbors.
- **Pattern 4.1 (Biological Hierarchy)** is ranked last. As a general knowledge pattern, it serves as a valuable fallback or tie-breaker when more direct textual or structural evidence is ambiguous or absent.