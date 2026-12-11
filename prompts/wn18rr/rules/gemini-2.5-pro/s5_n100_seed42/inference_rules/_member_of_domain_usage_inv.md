# Relation Analysis: `_member_of_domain_usage_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an instance or member of a specific domain of usage, where the Tail represents that domain (e.g., colloquialism, trade name, archaism).

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Domain Keyword in Definition

**Signal:** [Positive] — This is a strong positive signal because the Head's definition explicitly states the category it belongs to.

**Confidence:** [High] — This pattern relies on a direct, often parenthetical, statement in the entity's definition, which is highly reliable.

**Verification Type:** [Semantic] — While often a literal string match, this is semantic to allow for morphological variants (e.g., "colloquial" for "colloquialism") or synonyms.

**Verification Query:** Does the Head's definition contain a word or phrase that is semantically equivalent or morphologically related to the Tail's name?

**Where to Look:** The Head entity's definition text.

**Accept if:** The Head's definition contains a keyword (e.g., "trademark", "trade name") that directly corresponds to the Tail's name or concept.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__ipod_NN_1`): "(trademark) a pocket-sized device used to play music files" — The definition contains the word "trademark", which matches the Tail entity `__trademark_NN_2`.
- For `[Positive]`: Correct answer (`__enkaid_NN_1`): "antiarrhythmic drug (trade name Enkaid) used to treat life-threatening arrhythmias but increases the risk of sudden death in heart attack patients" — The definition contains the phrase "trade name", which matches the Tail entity `__trade_name_NN_1`.
- Hard Negative contrast: For the query on `__ipod_NN_1`, the hard negative `__acronym_NN_1` is not a match because its name "acronym" does not appear in the Head's definition.

**Rationale:** Entity definitions, especially in curated knowledge graphs, often include explicit classifications. This pattern leverages these direct annotations, making it a highly precise indicator.

### Pattern 2.2: Tail is a Usage Domain

**Signal:** [Positive] — This pattern acts as a type filter, favoring candidates that represent a category of usage, which is the core meaning of the relation.

**Confidence:** [Medium] — This is a good heuristic for filtering out irrelevant candidates (like other drugs or technologies), but it is not very discriminative when multiple candidates are valid usage domains.

**Verification Type:** [Semantic] — This requires interpreting the Tail's definition to see if it describes a category of usage.

**Verification Query:** Does the Tail's definition describe it as a category of language, expression, naming, or usage?

**Where to Look:** The Tail entity's definition.

**Accept if:** The Tail's definition contains keywords like "expression", "name", "word", "symbol", "language", "style", "formulation", or "saying".

**Concrete Example:**
- For `[Positive]`: Correct answer (`__colloquialism_NN_1`): "a colloquial expression; characteristic of spoken or written communication that seeks to imitate informal speech" — The definition contains "expression" and "communication", identifying it as a linguistic domain.
- Hard Negative contrast: In Sample 2, the hard negative `__alpha_blocker_NN_1` has the definition "any of various drugs that block alpha-adrenergic receptors...", which describes a pharmacological class, not a domain of usage.

**Rationale:** The relation `_member_of_domain_usage` inherently implies that the domain (the Tail in this inverse relation) must be a category related to usage. This pattern enforces that fundamental type constraint.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Hypernym of Head

**Signal:** [Negative] — This is a strong negative signal because the `_hypernym` relation represents a different kind of hierarchy ("is-a-type-of") that appears to be mutually exclusive with the "is-an-example-of-usage" relation.

**Confidence:** [High] — If a candidate is already the direct hypernym, it is very unlikely to also be the usage domain. This is a powerful disqualifier.

**Verification Type:** [Deterministic] — This is a direct check of an existing edge in the graph.

**Verification Query:** Does the Head have an outgoing `_hypernym` edge to the Tail?

**Where to Check:** The Head's neighbor list.

**Accept if:** The Head's neighbor list contains an edge `_hypernym -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__antiarrhythmic_medication_NN_1`): For the query with Head `__enkaid_NN_1`, the Head's dictionary entry shows the edge: `- _hypernym -> \`\_\_antiarrhythmic_medication_NN_1\``.
- Correct answer contrast: The correct answer for that query, `__trade_name_NN_1`, does not have a `_hypernym` relationship with `__enkaid_NN_1`.

**Rationale:** The `_hypernym` and `_member_of_domain_usage` relations capture different semantic axes. An entity is a *type* of medication (`_hypernym`) and its name is an *example* of a trade name (`_member_of_domain_usage`). The category and the usage domain are distinct concepts.

### Pattern 3.2: Co-hyponym Relationship

**Signal:** [Negative] — This is a negative signal because entities that are siblings in a type hierarchy are alternatives to each other, not in a member-to-domain relationship.

**Confidence:** [Medium] — This is a reliable indicator that the candidate is a peer of the Head, not its domain. It's particularly effective in domains like pharmacology where clear type hierarchies exist.

**Verification Type:** [Deterministic] — This pattern is based on finding a specific shared neighbor structure in the graph.

**Verification Query:** Do the Head and the Tail share a common hypernym?

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** There exists an entity `P` such that the Head has an edge `_hypernym -> P` and the Tail also has an edge `_hypernym -> P`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__metharbital_NN_1`): For the query with Head `__phensuximide_NN_1`, the Head has the edge `- _hypernym -> \`\_\_antiepileptic_drug_NN_1\``. The hard negative `__metharbital_NN_1` also has the edge `- _hypernym -> \`\_\_antiepileptic_drug_NN_1\``.
- Correct answer contrast: The correct answer, `__trade_name_NN_1`, does not share a hypernym with the Head `__phensuximide_NN_1`.

**Rationale:** Co-hyponyms are entities at the same level within a classification. For example, two different drugs in the same class are siblings. One is not the usage domain for the other; they are parallel examples.

### Pattern 3.3: Tail is a Domain Hub

**Signal:** [Positive] — This is a positive signal because a "domain of usage" should, by definition, have members.

**Confidence:** [Medium] — This is a strong indicator that the candidate can fulfill the role of a domain. However, it's not a guarantee of correctness, as other incorrect domains might also have members.

**Verification Type:** [Deterministic] — This is a check for the existence of specific outgoing edges from the candidate Tail.

**Verification Query:** Does the Tail have at least one outgoing `_member_of_domain_usage` edge to any entity?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one edge of type `_member_of_domain_usage`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__trade_name_NN_1`): Its dictionary entry shows many such edges, for example: `- _member_of_domain_usage -> \`\_\_cefoperazone_NN_1\``.
- Hard Negative contrast: In Sample 2, the hard negative `__dopa_NN_1` has no outgoing `_member_of_domain_usage` edges. Its only neighbor is `- _hypernym_inv -> \`\_\_levodopa_NN_1\``.

**Rationale:** This pattern identifies candidates that are structurally suited to be a domain in this relation. An entity that has never been observed as a domain for any member is less likely to be the correct domain than one that is a known hub for this relation type.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Lexical Usage Matching

**Signal:** [Positive] — This signal is positive because it confirms the semantic fit between the Head term and the Tail category based on real-world linguistic knowledge.

**Confidence:** [Low] — The confidence is low because it requires external, often nuanced, linguistic knowledge that is not explicitly encoded in the graph and is difficult to automate reliably.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic knowledge, does the Head entity's name represent a word or phrase whose usage characteristics match the specific category described by the Tail?

**Where to Apply:** The Head entity's name and the Tail's category definition. This is most useful when choosing between several plausible linguistic domains (e.g., archaism, colloquialism, slang).

**Accept if:** The Head's name is a known example of the specific type of usage defined by the Tail. For instance, if the Tail is `__archaism_NN_1`, the Head's name should be an archaic word.

**Concrete Example:**
- For `[Positive]`: Principle: "The real-world usage of a term should match the linguistic category." — Correct answer type: For the query `(__horary_JJ_1, ..., ?)`, the correct Tail is `__archaism_NN_1`. The word "horary" is an archaic term in English, fitting the category. — Hard Negative contrast: The word "horary" is not a `__synecdoche_NN_1` (a figure of speech), an `__abbreviation_NN_1`, or a `__euphemism_NN_1`. It is a complete, literal, but old-fashioned word.

**Rationale:** This pattern provides a way to discriminate between fine-grained linguistic categories when textual and structural signals are insufficient. It relies on reasoning about the world outside the graph to resolve ambiguity, capturing the true semantic intent of the relation.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are hypernyms of the Head.  |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when the Head's definition contains an explicit mention of the domain. |
| 3    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | Apply to disqualify candidates that are siblings (co-hyponyms) of the Head.  |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use to favor candidates that are known "domain hubs" for this relation.      |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use as a general filter to ensure the candidate is a "usage domain" type.    |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | Apply as a fallback to resolve ambiguity between similar linguistic domains. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative filter that identifies a clear semantic conflict (`hypernym` vs. `member_of_domain_usage`).
- **Pattern 2.1** is ranked second as it is the most reliable positive signal, based on explicit textual evidence in the entity's own definition.
- **Pattern 3.2** is ranked third. It is another strong negative structural pattern that identifies an incorrect relationship (sibling vs. domain), though it is slightly less general than the hypernym pattern.
- **Pattern 3.3** and **Pattern 2.2** are ranked next. They are good medium-confidence positive heuristics that check for structural and semantic type consistency, respectively. They establish that a candidate is plausible for the role.
- **Pattern 4.1** is ranked last because it relies on external, non-KG knowledge. It is essential for resolving fine-grained ambiguity but should only be used when more direct evidence from the graph is unavailable or inconclusive.