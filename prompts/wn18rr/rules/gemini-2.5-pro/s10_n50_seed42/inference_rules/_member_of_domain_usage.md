# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Head is a category describing a specific linguistic or cultural usage (e.g., "colloquialism", "trademark", "plural form"), and the Tail is a word or concept that is an example of that usage.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Exemplifies Tail

**Signal:** [Positive] — This pattern indicates that the Tail is a canonical example of the Head's category, as explicitly stated by the lexicographer.

**Confidence:** [High] — An explicit mention of the Tail as an example in the Head's definition is one of the strongest possible positive signals.

**Verification Type:** [Deterministic] — This is a direct string match check within the Head's definition, which is a binary condition.

**Verification Query:** Does the Head's definition contain the Tail's name as an example of the concept?

**Where to Look:** The full text of the Head entity's definition.

**Accept if:** The Tail entity's name appears as a quoted or referenced example within the Head's definition text.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__brunch_NN_1`): The definition for Head `__portmanteau_word_NN_1` is "a new word formed by joining two others and combining their meanings; ...`brunch' is a..." — Hard Negative contrast: The definition of `__portmanteau_word_NN_1` does not mention the hard negative `__motel_room_NN_1`.

**Rationale:** This pattern captures cases where the Tail is a textbook example of the Head's domain. The lexicographers who created the definitions have explicitly made this connection, making it a highly reliable and precise signal.

### Pattern 2.2: Tail Definition Contains Usage Marker

**Signal:** [Positive] — The Tail's own definition explicitly declares its usage category, which directly corresponds to the Head.

**Confidence:** [High] — This is a form of self-identification. The presence of a specific, conventional marker (like `(informal)`, `(trade name)`, `(usually plural)`) is strong evidence.

**Verification Type:** [Semantic] — While looking for specific keywords, the pattern is semantic because different keywords or phrases can map to the same Head concept (e.g., "informal" and "colloquial" both map to `__colloquialism_NN_1`).

**Verification Query:** Does the Tail's definition contain a parenthetical note or descriptive phrase that identifies a usage context matching the Head's name or concept?

**Where to Look:** The full text of the Tail entity's definition, with special attention to parenthetical phrases.

**Accept if:** The Tail's definition contains a keyword or phrase that describes its usage, and this usage matches the Head. Examples: `(usually plural)`, `(informal)`, `(trade name)`, `(archaic)`, `street names for`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__fosamax_NN_1`): The definition for Tail `__fosamax_NN_1` is "a tablet (trade name Fosamax) prescribed to prevent or treat osteoporosis..." This `(trade name ...)` marker directly corresponds to the Head `__trademark_NN_2`. — Hard Negative contrast: For the query `(__trademark_NN_2, ?, ?)`, the hard negative `__rolaids_NN_1` has the definition "an antacid", which lacks any trademark marker.

**Rationale:** This pattern leverages the structured nature of dictionary definitions. Lexicographers use conventional markers to denote usage, and these markers are a direct and reliable signal for the `_member_of_domain_usage` relation.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Hypernym Domain

**Signal:** [Negative] — This pattern suggests the Tail is a "sibling" term to the correct answer—related, but not a correct instance of the more specific Head category.

**Confidence:** [Medium] — This is a common pattern for hard negatives, which are often semantically close distractors. It reliably identifies candidates that are related but incorrect.

**Verification Type:** [Deterministic] — This pattern is based on a specific, observable path in the graph.

**Verification Query:** Does the Tail have a `_member_of_domain_usage_inv` edge to an entity that is a `_hypernym` of the Head?

**Where to Check:** The neighbors of the Tail and the neighbors of the Head.

**Accept if:** There exists an entity `Z` such that `(Head, _hypernym, Z)` and `(Tail, _member_of_domain_usage_inv, Z)` are both present in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__lens_NN_3`): For the query `(__synecdoche_NN_1, ?, ?)`, the Head `__synecdoche_NN_1` has a neighbor `- _hypernym -> \`\_\_trope_NN_1\``. The hard negative `__lens_NN_3` has a neighbor `- _member_of_domain_usage_inv -> \`\_\_trope_NN_1\``. — Correct answer contrast: The correct answers `__face_NN_5` and `__hearth_NN_2` do not have a `_member_of_domain_usage_inv` edge to `__trope_NN_1`.

**Rationale:** This pattern identifies candidates that belong to a broader category (the Head's hypernym) but are not necessarily members of the specific sub-category represented by the Head. This is a classic setup for a near-miss or hard negative.

### Pattern 3.2: Competing Domain Relation

**Signal:** [Negative] — The existence of a different, but related, domain link between the Tail and Head suggests that the queried relation is not the correct one.

**Confidence:** [Medium] — In the sample data, an existing `_member_of_domain_region` link appears to be mutually exclusive with a `_member_of_domain_usage` link, making this a useful negative filter.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge type between the Head and the Tail.

**Verification Query:** Does the Tail already have a `_member_of_domain_region` relationship with the Head?

**Where to Check:** The neighbors of the Tail entity.

**Accept if:** An edge of type `_member_of_domain_region` exists from the Tail to the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__tuck_NN_1`): For the query `(__united_kingdom_of_great_britain_and_northern_ireland_NN_1, _member_of_domain_usage, ?)`, the hard negative `__tuck_NN_1` has the neighbor `- _member_of_domain_region_inv -> \`\_\_united_kingdom_of_great_britain_and_northern_ireland_NN_1\``, which implies the edge `(__tuck_NN_1, _member_of_domain_region, __united_kingdom...)`. — Correct answer contrast: Correct answers like `__cookie_sheet_NN_1` or `__fries_NN_1` do not have a `_member_of_domain_region` link to the UK head entity.

**Rationale:** The ontology distinguishes between regionalisms (`_member_of_domain_region`) and other types of usage (`_member_of_domain_usage`). If a term is already classified as a regionalism with respect to the Head, it is less likely to also be classified under the more general usage relation for the same Head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Brand Name as Common Noun

**Signal:** [Positive] — This pattern uses general knowledge to identify trademarks that have become common terms, even when not explicitly marked in the definition.

**Confidence:** [Medium] — This relies on world knowledge, which is generally reliable for well-known brands. It's a good fallback when textual markers are missing.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head `__trademark_NN_2`, and is the Tail's name a brand that is commonly used in general language to refer to a generic product or action?

**Where to Apply:** This applies to queries where the Head is `__trademark_NN_2` or a similar concept. The reasoning involves comparing the Tail's name to known brand names and its definition to the generic product category.

**Accept if:** The Tail's name is a widely recognized brand name (e.g., Hoover, Velcro, Realtor, iPod), and its definition describes the generic product category associated with that brand.

**Concrete Example:**
- For `[Positive]`: Principle: "Many registered trademarks become so popular they are used as generic terms for a product type." — Correct answer type: For the query `(__trademark_NN_2, ?, ?)`, a correct answer like `__hoover_NN_4` is defined as "a kind of vacuum cleaner". General knowledge confirms that "Hoover" is a brand of vacuum cleaner and the term is often used generically. — Hard Negative contrast: A non-brand-name entity, like `__motel_room_NN_1`, would not satisfy this condition.

**Rationale:** This pattern addresses a common form of semantic drift known as "genericide." It's a crucial piece of world knowledge for understanding the `trademark` domain, especially for entities whose definitions were written without the explicit `(trademark)` marker.

### Pattern 4.2: Linguistic Classification

**Signal:** [Positive] — This pattern serves as a general fallback, applying the core meaning of the relation using abstract domain knowledge when other signals are absent.

**Confidence:** [Low] — This is the most abstract pattern and requires sophisticated reasoning, making it less certain than patterns based on explicit textual or structural evidence.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic or rhetorical principles, is the Tail entity a valid example of the category defined by the Head?

**Where to Apply:** This applies when the Head is a formal linguistic or rhetorical concept (e.g., synecdoche, portmanteau, colloquialism) and the Tail's definition describes a situation that fits the concept without using explicit markers.

**Accept if:** The relationship described in the Tail's definition can be classified as an instance of the concept defined by the Head, according to an expert in that domain (e.g., linguistics, rhetoric).

**Concrete Example:**
- For `[Positive]`: Principle: "Rhetorical figures are defined by the relationship between a word's literal and figurative meanings." — Correct answer type: For the query `(__synecdoche_NN_1, ?, ?)`, the Tail `__face_NN_5` is defined as "a part of a person that is used to refer to a person; 'he looked out at a roomful of faces'". A linguist would identify using a part ("face") to represent the whole ("person") as a classic example of synecdoche. — Hard Negative contrast: A term like `__colored_person_NN_1` is a social or historical term, not a rhetorical figure, and would not be classified as a synecdoche.

**Rationale:** This pattern captures the fundamental semantic reasoning required for this relation. It is essential for cases where simple keyword matching is insufficient and the structure provides no clues. It acts as a catch-all for complex cases that depend on understanding the definitions' underlying meaning.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | High       | Deterministic     | Always; highest precision signal.                                          |
| 2    | 2.2        | [Positive] | High       | Semantic          | Always; high precision with broad coverage.                                |
| 3    | 3.1        | [Negative] | Medium     | Deterministic     | To prune semantically close but incorrect candidates (sibling terms).      |
| 4    | 3.2        | [Negative] | Medium     | Deterministic     | To prune candidates already linked by a competing domain relation.         |
| 5    | 4.1        | [Positive] | Medium     | Semantic          | When Head is `__trademark_NN_2` and textual markers are absent in the Tail. |
| 6    | 4.2        | [Positive] | Low        | Semantic          | As a fallback when no other textual or structural signals are present.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (2.1):** Highest precision. An explicit example in the Head's definition is ground truth from the lexicographer.
- **Rank 2 (2.2):** Second highest precision. An explicit marker in the Tail's definition is also very strong evidence, with wider coverage than 2.1.
- **Rank 3 (3.1):** A strong negative filter. It effectively identifies and removes common "sibling" distractors that are often ranked highly by embedding models.
- **Rank 4 (3.2):** A more specific but still useful negative filter that leverages the ontology's distinction between different domain types.
- **Rank 5 (4.1):** The first general knowledge pattern is ranked here because it's a reliable principle for a common sub-problem (trademarks) where textual signals are often missing.
- **Rank 6 (4.2):** The most general and abstract pattern is ranked last. It is the final recourse, requiring deep semantic understanding, and thus has the lowest confidence. It is a fallback for cases where no other pattern applies.