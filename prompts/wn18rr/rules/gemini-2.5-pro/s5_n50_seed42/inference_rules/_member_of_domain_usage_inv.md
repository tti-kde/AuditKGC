# Relation Analysis: `_member_of_domain_usage_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an example of a term or product that belongs to the domain of usage defined by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Domain Tag in Head's Definition

**Signal:** [Positive] — The Head's definition explicitly states its usage domain, providing direct evidence for the relationship.

**Confidence:** [High] — This is a direct, unambiguous annotation within the entity's description.

**Verification Type:** [Deterministic] — This pattern relies on matching a specific, literal string pattern.

**Verification Query:** Does the Head's definition contain a parenthetical phrase, such as `(trade name...)` or `(trademark)`, that corresponds to the Tail's name?

**Where to Look:** The Head entity's definition text.

**Accept if:** The Head's definition contains a parenthetical phrase (e.g., `(trade name...)`, `(trademark)`) where the phrase itself or the text within it clearly indicates the domain named by the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__trade_name_NN_1`): The definition for Head `__enkaid_NN_1` is "antiarrhythmic drug (trade name Enkaid) used to treat life-threatening arrhythmias...". The phrase "(trade name...)" directly matches the Tail. — Hard Negative contrast: For the same query, the hard negative `__antiarrhythmic_medication_NN_1` does not match the "trade name" tag.

**Rationale:** The entity's definition explicitly annotates it with its usage domain. This is the most direct textual evidence possible for this relation, as it mirrors the semantics of `_member_of_domain_usage`.

### Pattern 2.2: Candidate Tail is a Specific Instance, Not a Domain

**Signal:** [Negative] — This pattern disqualifies candidates that are the wrong type (i.e., other instances rather than domain categories).

**Confidence:** [Medium] — It requires semantic interpretation of the Tail's definition, but it's effective at filtering out type-incompatible candidates.

**Verification Type:** [Semantic] — Determining whether a definition describes a specific instance versus a general category requires understanding its meaning.

**Verification Query:** Does the Tail's definition describe a specific, concrete entity (like a particular drug or product) rather than a general category of usage, style, or expression?

**Where to Look:** The Tail entity's definition.

**Accept if:** The Tail's definition describes a concrete entity, often by specifying its own unique properties, composition, or function, rather than defining a class of terms or names.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__serpasil_NN_1`): In Sample 2, the candidate `__serpasil_NN_1` is defined as an "antihypertensive consisting of an alkaloid extracted from the plant Rauwolfia serpentina...". This describes a specific drug. — Correct answer contrast: The correct answer `__trade_name_NN_1` is defined as "a name given to a product or service", which is a general category, not a specific instance.

**Rationale:** The `_member_of_domain_usage_inv` relation requires the Tail to be a domain. Candidates that are themselves specific instances (like other drugs or products) are fundamentally the wrong type to be a domain and can be excluded.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Hypernym of the Head

**Signal:** [Negative] — This pattern identifies candidates that are related to the Head via a different, competing semantic relationship (`_hypernym`).

**Confidence:** [High] — The `_hypernym` ("is a type of") relation is semantically distinct and usually mutually exclusive with the `_member_of_domain_usage` ("is an example from domain") relation.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge type in the graph.

**Verification Query:** Does an edge `(Head, _hypernym, Candidate_Tail)` exist in the graph?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The Head has an outgoing `_hypernym` edge pointing to the Candidate Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__antiarrhythmic_medication_NN_1`): In Sample 2, the Entity Dictionary for Head `__enkaid_NN_1` shows the edge: `- _hypernym -> \`\_\_antiarrhythmic_medication_NN_1\``. — Correct answer contrast: For the same query, there is no `_hypernym` edge from `__enkaid_NN_1` to the correct answer `__trade_name_NN_1`.

**Rationale:** An entity is a *subtype* of its hypernym, but an *example* of its usage domain. For instance, an iPod is a *type of* stereophony, but it is an *example of a* trademark. A candidate that is a hypernym is therefore very unlikely to also be the correct usage domain.

### Pattern 3.2: Candidate Tail has Many `_member_of_domain_usage` Members

**Signal:** [Positive] — A candidate that is a true domain of usage is expected to have many members.

**Confidence:** [Medium] — This is a strong heuristic, but some valid domains might be sparsely populated in the KG, and some broad, incorrect domains (like `__vernacular_NN_1`) can also have many members.

**Verification Type:** [Deterministic] — This pattern is based on a numerical count of a specific edge type.

**Verification Query:** Does the Candidate Tail have a large number of outgoing `_member_of_domain_usage` edges?

**Where to Check:** The outgoing edges from the Candidate Tail entity, specifically counting the `_member_of_domain_usage` relation.

**Accept if:** The count of outgoing `_member_of_domain_usage` edges from the Candidate Tail is high (e.g., >10).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__trade_name_NN_1`): The entity dictionary for `__trade_name_NN_1` shows "Top relations: _member_of_domain_usage(229)", a very high count. — Hard Negative contrast: In Sample 1, the hard negative `__portmanteau_word_NN_1` has only 2 `_member_of_domain_usage` edges, while the correct answer `__colloquialism_NN_1` has 60.

**Rationale:** By definition, the Tail in a `(Head, _member_of_domain_usage_inv, Tail)` triple is a domain that contains members. A well-populated, significant domain will have many outgoing `_member_of_domain_usage` edges. A low count suggests the candidate is either not a domain or a very minor one.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Fit between Head's Usage and Tail's Domain Definition

**Signal:** [Positive] — This pattern captures the core meaning of the relation when explicit textual or structural signals are absent.

**Confidence:** [Medium] — This requires semantic interpretation and can be subjective, but it is essential for cases involving linguistic styles (e.g., colloquialisms, archaisms) that lack explicit tags.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic or domain knowledge, is the Head entity an example of the category described by the Tail's definition?

**Where to Apply:** The definitions of both the Head and the Tail, using external knowledge about language and common usage.

**Accept if:** The nature of the Head term (e.g., its level of formality, its age, its figurative meaning), often illustrated by an example in its definition, is a clear instance of the usage category defined by the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "A term's usage style (e.g., informal, archaic, figurative) should match the definition of the domain it belongs to." — Correct answer type: For `(__horary_JJ_1, ..., __archaism_NN_1)`, the word "horary" is rarely used in modern English, making it a prime example of an `archaism` ("the use of an archaic expression"). — Hard Negative contrast: For the same query, `__euphemism_NN_1` ("an inoffensive or indirect expression") does not fit, as "horary" is not a substitute for a harsh or offensive term; it is simply an old word.

**Rationale:** This pattern directly operationalizes the definition of the `_member_of_domain_usage` relation. It serves as a crucial fallback when deterministic patterns are not present, allowing the system to reason about the semantic properties of the Head and match them to the domain defined by the Tail.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to filter out candidates that are hypernyms.            |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when the Head's definition contains explicit tags like `(trademark)`. |
| 3    | 2.2        | [Negative] | [Medium]   | [Semantic]        | Apply to filter out candidates that are specific instances, not domains.    |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply when no explicit tags are present, requiring semantic reasoning.     |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a supporting signal or tie-breaker; a high out-degree is good evidence. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic exclusion rule. Removing structurally incorrect candidates (hypernyms) is a highly precise first step.
- **Pattern 2.1** is ranked second as it is the most reliable positive signal. An explicit textual tag in the definition is direct, unambiguous evidence.
- **Pattern 2.2** is ranked third. It's a powerful semantic filter that removes type-incompatible candidates, which is a crucial step before attempting more nuanced semantic matching.
- **Pattern 4.1** is ranked fourth as the primary fallback for cases without explicit tags. It has broad applicability but is less precise than the deterministic patterns because it relies on interpretation.
- **Pattern 3.2** is ranked last. While useful, the out-degree is a heuristic that can be misleading due to KG sparsity or overly broad categories. It serves best as a final confirmation rather than a primary decision-maker.