# Relation Analysis: `hasCurrency_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a currency (or currency standard), and the Tail is a geopolitical entity that uses this currency. The query `(Head, hasCurrency_inv, ?Tail)` seeks to find which entities `Tail` have the property `(Tail, hasCurrency, Head)`.

---

## 2. Textual Patterns

N/A

**Rationale:** Both the correct answers (e.g., `France`, `Wallonia`) and the hard negatives (e.g., `Belgium`, `County of Namur`) are geopolitical entities. Their names and descriptions use similar language (e.g., "country", "region", "province"), providing no reliable textual signal to distinguish between them for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing Specific Currency

**Signal:** [Negative] — This pattern suggests the candidate's currency is already explicitly defined as something else, making it less likely to also be associated with the generic currency standard in the query.

**Confidence:** [Medium] — The pattern is highly precise when it fires, as it points to a conflicting fact in the graph. However, its coverage is low, as it only applies to candidates that happen to have this specific edge present in the graph data.

**Verification Type:** [Deterministic] — This pattern checks for the literal existence of a specific edge type, which is a binary condition.

**Verification Query:** Does the Tail have an outgoing `hasCurrency` edge to any entity?

**Where to Check:** The Tail entity's list of outgoing edges.

**Accept if:** The Tail entity has one or more `hasCurrency` edges.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Belgium`): "- hasCurrency -> `Euro sign`" — Correct answer contrast: The provided dictionary entries for correct answers like `France` and `Wallonia` do not show any pre-existing `hasCurrency` edges.

**Rationale:** The knowledge graph appears to link a geopolitical entity either to a specific currency instance (like `Euro sign`) or to a general standard (like `ISO 4217`). If an entity like `Belgium` is already explicitly linked to `Euro sign`, it is treated as a negative candidate for a redundant link to `ISO 4217`. This suggests a modeling convention to avoid duplicate or multi-level currency assertions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geopolitical Entity Type

**Signal:** [Positive] — This pattern supports candidates that are semantically capable of having a currency.

**Confidence:** [Low] — This is a necessary but not sufficient condition. It correctly identifies the semantic type of valid answers but does not discriminate between the correct answers and hard negatives in the sample, as all are geopolitical entities. Its main value is filtering out completely incorrect types of entities (e.g., people, events).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a geopolitical entity, such as a country, region, province, or major city?

**Where to Apply:** The entity's name and description.

**Accept if:** The entity can be identified as a geopolitical area that would logically have or use a currency as part of its economy.

**Concrete Example:**
- For `[Positive]`: Principle: "Only geopolitical entities can have an official currency." — Correct answer type: "Entities like `France` (a country) or `Wallonia` (a region) are geopolitical areas that participate in an economy with a currency." — Hard Negative contrast: "This principle also applies to hard negatives like `Belgium` (a country), so it is not a distinguishing feature among these specific candidates. However, it would correctly exclude a candidate like 'Eiffel Tower' or 'Marie Curie'."

**Rationale:** This pattern establishes the fundamental domain and range constraints for the `hasCurrency` relation. Any entity that uses a currency must be a place with some form of economy. While this rule is too broad to resolve the specific sample case, it is a foundational check that must be satisfied and is useful for pruning the search space of candidates that are not places.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | Medium     | Deterministic     | When a candidate has an existing `hasCurrency` edge to a different entity. |
| 2    | 4.1        | Positive | Low        | Semantic          | As a baseline check to ensure the candidate is a geopolitical entity.      |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is the most precise signal available. Although it has low coverage, when it fires (i.e., a candidate already has a specific currency), it provides strong, concrete evidence against the candidate based on the observed modeling conventions of the graph.
- **Pattern 4.1 is ranked second** because it is a low-confidence, high-recall pattern. It serves as a basic sanity check to ensure the candidate is of the correct semantic type (a geopolitical entity). It is not discriminative for the given samples but is a fundamental prerequisite for any valid answer, making it a useful fallback or initial filter.