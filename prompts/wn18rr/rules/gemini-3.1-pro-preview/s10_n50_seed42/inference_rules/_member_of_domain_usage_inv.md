# Relation Analysis: `_member_of_domain_usage_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a specific word, phrase, or term that belongs to the linguistic category, register, dialect, or usage domain specified by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Usage Label Match

**Signal:** [Positive] — Head definitions frequently include explicit parenthetical markers that directly name the usage domain.

**Confidence:** [High] — When a dictionary definition explicitly labels a term with a category like "trade name" or "plural", it is a nearly guaranteed match for that domain.

**Verification Type:** [Deterministic] — Relies on a direct substring match of the core category name.

**Verification Query:** Does the Head's definition contain the core descriptive word(s) of the Candidate Tail's name (ignoring POS tags like `_NN_1` and generic words like "form")?

**Where to Look:** Head's definition (especially parenthetical notes) and Candidate Tail's entity name.

**Accept if:** The defining keyword of the Candidate Tail (e.g., "trade name", "plural", "superlative") appears verbatim in the Head's definition.

**Concrete Example:**
- Correct answer (`__trade_name_NN_1`): "(trade name Hytrin)" — Hard Negative contrast: "The Head definition does not contain the phrase 'alpha blocker' (Hard Negative `__alpha_blocker_NN_1`)."

**Rationale:** Lexicographic datasets systematically use standardized parenthetical labels to denote lexical categories, making direct string matching highly reliable when present.

### Pattern 2.2: Semantic Alignment of Usage Domain

**Signal:** [Positive] — Usage labels in the Head's definition often use synonymous terms that semantically define the Tail's category.

**Confidence:** [High] — Strong semantic alignment between a usage label and a domain definition is a definitive indicator of membership.

**Verification Type:** [Semantic] — Requires interpreting the meaning of the usage label relative to the domain's definition.

**Verification Query:** Does the Head's definition contain a usage label (e.g., "slang", "offensive", "Black English") that semantically matches the definition of the Candidate Tail?

**Where to Look:** Head's definition and Candidate Tail's definition.

**Accept if:** The Head's definition includes a specific linguistic or regional marker that is synonymous with or defines the Candidate Tail's category.

**Concrete Example:**
- Correct answer (`__ebonics_NN_1`): "(Black English)" — Hard Negative contrast: "The label '(Black English)' does not semantically align with the definition of 'English prior to about 1100' (Hard Negative `__old_english_NN_1`)."

**Rationale:** When exact string matches fail, definitions still reliably provide semantic clues (like "slang" for vernacular or "offensive" for disparagement) that map directly to the correct metalinguistic category.

### Pattern 2.3: Implicit Usage Constraint in Definition

**Signal:** [Positive] — Definitions sometimes describe the context or appropriateness of a word's use, implying its register.

**Confidence:** [Medium] — Implicit descriptions require more interpretation and are less definitive than explicit labels.

**Verification Type:** [Semantic] — Requires inferring the linguistic register from a descriptive usage note.

**Verification Query:** Does the Head's definition describe a restriction or context of use that implies the linguistic register of the Candidate Tail?

**Where to Look:** Head's definition.

**Accept if:** The Head's definition explicitly discusses the appropriateness, context, or correctness of its usage, which aligns with the Candidate Tail's register (e.g., informal/colloquial).

**Concrete Example:**
- Correct answer (`__colloquialism_NN_1`): "in careful usage the noun enormity is not used to express the idea of great size" — Hard Negative contrast: "This usage note describes an informal register, which does not imply a figure of speech like 'substituting a more inclusive term' (Hard Negative `__synecdoche_NN_1`)."

**Rationale:** Usage notes detailing how a word is "carefully" or "incorrectly" used often point to colloquialisms or vernaculars, providing a signal when explicit labels are absent.

---

## 3. Structural Patterns

### Pattern 3.1: Domain Hub Indicator

**Signal:** [Positive] — Linguistic domains act as structural hubs connecting many member words.

**Confidence:** [Medium] — While most valid domains have these edges, some valid but sparse domains might lack them, and some incorrect domains might also possess them.

**Verification Type:** [Deterministic] — Checks for the presence of a specific edge type.

**Verification Query:** Does the Candidate Tail have one or more `_member_of_domain_usage` edges pointing to other entities in the graph?

**Where to Check:** Candidate Tail's neighbor list in the Entity Dictionary.

**Accept if:** The Candidate Tail has at least one `_member_of_domain_usage` edge.

**Concrete Example:**
- Correct answer (`__trade_name_NN_1`): `- _member_of_domain_usage -> \`__ramipril_NN_1\`` — Hard Negative contrast: The dictionary entry for `__alpha_blocker_NN_1` contains no `_member_of_domain_usage` edges.

**Rationale:** Entities that serve as domains of usage typically act as hubs, connecting to multiple member words via the base `_member_of_domain_usage` relation.

### Pattern 3.2: Ontological Class Indicator

**Signal:** [Negative] — Entities that primarily serve as semantic parent classes are not linguistic usage domains.

**Confidence:** [High] — A clear structural distinction exists between ontological classes (what a thing is) and metalinguistic domains (how a word is used).

**Verification Type:** [Deterministic] — Checks for the presence of hierarchical edges combined with the absence of domain edges.

**Verification Query:** Does the Candidate Tail have `_hypernym_inv` edges but NO `_member_of_domain_usage` edges in its dictionary entry?

**Where to Check:** Candidate Tail's neighbor list.

**Accept if:** The Candidate Tail contains `_hypernym_inv` edges (indicating it is a semantic parent class) and lacks `_member_of_domain_usage` edges.

**Concrete Example:**
- Hard Negative (`__angiotensin-converting_enzyme_inhibitor_NN_1`): `- _hypernym_inv -> \`__ramipril_NN_1\`` — Correct answer contrast: Correct answers like `__trade_name_NN_1` do not lack `_member_of_domain_usage` edges when they act as hubs for these same entities.

**Rationale:** Hard negatives are frequently hypernyms of the Head entity. If a candidate structurally behaves purely as a hypernym (having inverse hypernym edges but no domain usage edges), it is an ontological class, not a usage domain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Metalinguistic Category vs. Semantic Hypernym

**Signal:** [Positive] — The relation strictly requires a metalinguistic category.

**Confidence:** [High] — This is a fundamental ontological rule of the relation type.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Candidate Tail a metalinguistic category, register, dialect, or naming convention that describes *how* or *where* a word is used, rather than a semantic class that describes *what* the Head entity is?

**Where to Apply:** Candidate Tail's definition and conceptual category.

**Accept if:** The Candidate Tail represents a linguistic classification (e.g., trade name, plural form, slang, colloquialism, dialect) rather than a substantive ontological category (e.g., a type of drug, a type of person, a biological substance).

**Concrete Example:**
- Principle: "The relation identifies the linguistic domain or lexical category of a term, not its physical or conceptual classification." — Correct answer type: "trade name" is a naming convention that describes the lexical status of the word "glucotrol". — Hard Negative contrast: "alpha blocker" is a pharmacological class describing the substance itself, not its linguistic usage domain.

**Rationale:** This principle reliably filters out the most common type of Hard Negative (semantic hypernyms) by enforcing the metalinguistic nature of the relation.

### Pattern 4.2: Lexical Register Identification

**Signal:** [Positive] — Some words have well-known usage registers that are omitted from brief dictionary glosses.

**Confidence:** [Medium] — Relies on external lexicographic knowledge when explicit dataset signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head entity widely recognized in lexicography as belonging to the specific linguistic register or category defined by the Candidate Tail, even if not explicitly stated in its definition?

**Where to Apply:** Head entity's common usage and Candidate Tail's definition.

**Accept if:** General linguistic knowledge confirms that the Head word is an instance of the Candidate Tail's category (e.g., a known colloquialism, trademark, or slang term).

**Concrete Example:**
- Principle: "Certain words have well-known informal, colloquial, or slang usages that are documented in comprehensive dictionaries even if omitted from a brief gloss." — Correct answer type: "optic" used as a noun for "eye" is recognized in lexicography as a colloquial or informal term. — Hard Negative contrast: "optic" is not an acronym, portmanteau, or archaism, so it does not fit those specific metalinguistic categories.

**Rationale:** When textual and structural signals are absent, domain knowledge about a word's lexical register is necessary to distinguish the correct linguistic category from other valid metalinguistic categories.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.2 | [Negative] | [High] | [Deterministic] | Apply first to immediately eliminate ontological classes (hypernyms). |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | Apply to find exact, explicit usage labels in the Head's definition. |
| 3 | 2.2 | [Positive] | [High] | [Semantic] | Apply when explicit labels use synonymous terms rather than exact matches. |
| 4 | 4.1 | [Positive] | [High] | [Semantic] | Apply to filter remaining candidates by enforcing the metalinguistic category rule. |
| 5 | 2.3 | [Positive] | [Medium] | [Semantic] | Apply when definitions contain implicit usage notes rather than explicit labels. |
| 6 | 3.1 | [Positive] | [Medium] | [Deterministic] | Apply as a supporting signal to confirm a candidate acts as a domain hub. |
| 7 | 4.2 | [Positive] | [Medium] | [Semantic] | Apply as a fallback when KG-observable signals are absent but lexical knowledge provides the answer. |

**Priority rationale:**
- **Pattern 3.2** is ranked first because it provides a highly reliable, deterministic structural filter to eliminate the most common Hard Negatives (semantic hypernyms).
- **Patterns 2.1 and 2.2** follow as they capture the most direct and explicit evidence of domain membership provided by the dataset's lexicographic conventions.
- **Pattern 4.1** is a crucial conceptual filter that enforces the core semantics of the relation, catching any ontological classes that bypassed Pattern 3.2.
- **Pattern 2.3** provides valuable but slightly less definitive textual clues requiring inference.
- **Pattern 3.1** is ranked lower because while most correct answers are hubs, some valid domains are sparse, and some incorrect domains are also hubs.
- **Pattern 4.2** serves as the final fallback, relying entirely on external domain knowledge when all observable graph and text signals are exhausted.