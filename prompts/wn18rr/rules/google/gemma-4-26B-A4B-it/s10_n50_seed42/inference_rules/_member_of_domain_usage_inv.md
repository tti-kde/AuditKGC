# Relation Analysis: `_member_of_domain_usage_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an instance or example that falls within the linguistic, social, or functional usage domain defined by the Tail.

---

## 2. Textual Patterns

### Pattern 2.1: Definition-to-Concept Correspondence

**Signal:** [Positive] — The Head's definition contains keywords that describe its functional or linguistic nature, which correspond to the Tail's identity.

**Confidence:** [Medium] — While many correct answers follow this (e.g., "superlative" $\rightarrow$ `__superlative_NN_1`), some relations are inferred through broader domain knowledge without literal string matches.

**Verification Type:** [Semantic] — Requires interpreting whether the descriptive phrases in the Head's definition match the semantic category of the Tail.

**Verification Query:** Does the Head's definition contain a noun phrase or descriptor that identifies the Tail as its governing category or mode of usage?

**Where to Look:** Examine the "Description" field of the Head and the name of the Tail.

**Accept if:** The Head's description explicitly names the functional category represented by the Tail (e.g., a term described as "slang" matching a "vernacular" tail).

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__best_JJ_1`): "superlative of 'good'" — Hard Negative contrast: `__ridicule_NN_1` does not describe the essence of being a superlative.
- For `[Positive]`: Correct answer (`__gangsta_NN_1`): "(Black English)" — Hard Negative contrast: `__american_language_NN_1` is too broad and does not capture the specific usage type mentioned.

**Rationale:** This pattern captures the direct semantic link between a specific lexical instance and its documented usage category.

---

## 3. Structural Patterns

### Pattern 3.1: Usage Category Hubness

**Signal:** [Positive] — The Tail acts as a "hub" or container for many instances within the `_member_of_domain_usage` relation.

**Confidence:** [Medium] — Most correct tails are high-degree nodes in this relation, although specific, low-frequency categories (like `__superlative_NN_1`) may exist.

**Verification Type:** [Deterministic] — The degree of an entity's incoming `_member_of_domain_usage` edges can be explicitly counted.

**Verification Query:** Does the Candidate have a high number of incoming `_member_of_domain_usage` edges relative to the Head?

**Where to Check:** Examine the "Graph Property" (Unique neighbors/Top relations) and "Neighbors" list in the Entity Dictionary for the Candidate.

**Accept if:** The Candidate has a significantly higher degree of `_member_of_domain_usage` edges than the Head, indicating it is a categorical domain.

**Concrete Example:** 
- For `[Positive]`: Correct answer (`__trade_name_NN_1`): "Unique neighbors: 229 | Top relations: _member_of_domain_usage(229)" — Hard Negative contrast: `__insulin_NN_1` in Sample 4 has only 2 neighbors and is not a usage hub.
- For `[Positive]`: Correct answer (`__plural_form_NN_1`): "Unique neighbors: 114 | Top relations: _member_of_domain_usage(114)" — Hard Negative contrast: `__synecdoche_NN_1` has only 3 neighbors.

**Rationale:** Categories of usage (like "slang," "trade names," or "plurals") naturally aggregate a large number of individual linguistic or commercial examples.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Functional vs. Taxonomic Classification

**Signal:** [Positive] — The Tail represents a functional or linguistic mode of expression (how a word is used) rather than an ontological or biological classification (what the object is).

**Confidence:** [High] — This distinction is fundamental to the semantics of "domain usage."

**Verification Type:** [Semantic] — Requires distinguishing between a functional role (e.g., "slang") and a taxonomic identity (e.g., "ethnic slur").

**Verification Query:** Does the Tail define the manner or context of the Head's usage rather than the Head's inherent physical or logical type?

**Where to Apply:** Consider the semantic nature of the Tail's concept. Evaluate if the Tail answers "How/in what context is this used?" versus "What is this?".

**Accept if:** The Tail identifies a linguistic or social register (e.g., `vernacular`, `colloquialism`, `trade_name`) rather than a semantic hypernym (e.g., `ethnic_slur`, `drug`, `language`).

**Concrete Example:** 
- For `[Positive]`: Principle: "Domain usage relations focus on the functional register of a term." — Correct answer type: `__vernacular_NN_1` describes the context of usage for `__wog_NN_1`. — Hard Negative contrast: `__ethnic_slur_NN_1` describes the semantic content of the word, making it a taxonomic classification rather than a usage domain.

**Rationale:** This pattern discriminates between "structural" siblings (words that are similar in meaning) and "relational" targets (words that explain the usage of the head).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 4.1 | [Positive] | [High] | [Semantic] | Use first to filter out taxonomic siblings/hyponyms. |
| 2 | 2.1 | [Positive] | [Medium] | [Semantic] | Use when the Head's definition contains clear category descriptors. |
| 3 | 3.1 | [Positive] | [Medium] | [Deterministic] | Use to confirm broad categories by checking graph connectivity. |

**Application order:** Apply patterns top-down. 

**Priority rationale:**

- **Pattern 4.1** is ranked first because it provides the most robust theoretical boundary between a correct functional category and a common "graph-structural" hard negative (the taxonomic sibling).
- **Pattern 2.1** is second because it offers a concrete, text-based anchor when the relationship is explicitly stated in the metadata.
- **Pattern 3.1** is third because, while highly effective for major categories, it can fail on rare or niche usage domains (low-degree hubs) and is less precise than semantic reasoning.