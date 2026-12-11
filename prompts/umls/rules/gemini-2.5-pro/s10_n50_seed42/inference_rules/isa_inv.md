# Relation Analysis: `isa_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a superclass or supertype of the Tail. This means the Tail is an instance or a subclass of the Head, representing the inverse of a standard `isa` (is-a) relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Definitional Hypernym in Tail Description

**Signal:** [Positive] — The Tail's own definition is a primary source for identifying its immediate hypernym (parent class).

**Confidence:** [High] — An explicit statement of class membership in a definition is a very reliable signal.

**Verification Type:** [Semantic] — This requires parsing the natural language of the definition to find the hypernym phrase.

**Verification Query:** Does the Tail's definition contain a phrase like "[Tail Name] is a/an [Hypernym]" or "[Tail Name] are [Hypernyms]"?

**Where to Look:** The first sentence of the Tail entity's description.

**Accept if:** The Tail's description explicitly defines it as a member of a class `X`, where `X` is either the Head entity or an entity that has a known `isa` relationship to the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`amphibian`): "Amphibians are ectothermic, tetrapod vertebrates of the class Amphibia." — Hard Negative contrast: For the query `(animal, isa_inv, ?)`, the hard negative `plant` has a definition "Plants are mainly multicellular, predominantly photosynthetic eukaryotes...", which does not establish a link to `animal`.

**Rationale:** The `isa` relation represents a fundamental ontological classification. The primary definition of an entity is the most likely place to find its immediate parent class explicitly stated. This pattern leverages the most direct form of textual evidence for a hyponymy relationship.

---

## 3. Structural Patterns

### Pattern 3.1: ISA Transitivity Path

**Signal:** [Positive] — This pattern identifies a "grandchild" relationship, which is a strong indicator of a hierarchical connection.

**Confidence:** [Medium] — While it confirms a hierarchical link, it doesn't guarantee a *direct* child relationship, as some KGs might omit shortcut links. It can also fire for closely related hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific 2-hop path in the graph.

**Verification Query:** Does a 2-hop path of `isa` relations exist from the Tail to the Head?

**Where to Check:** Outgoing `isa` edges from the Tail, and outgoing `isa` edges from the intermediate entity.

**Accept if:** There exists an intermediate entity `X` such that the edges `(Tail, isa, X)` and `(X, isa, Head)` both exist.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): For the query `(phenomenon or process, isa_inv, ?)`, a path exists: `disease or syndrome` - isa -> `natural phenomenon or process`, and `natural phenomenon or process` - isa -> `phenomenon or process` (Head). — Hard Negative contrast: For the query `(health care activity, isa_inv, ?)`, the hard negative `professional or occupational group` lacks a clear 2-hop `isa` path to the head.

**Rationale:** The `isa` relation is transitive. If the Tail is a type of `X` and `X` is a type of the Head, then the Tail is transitively a type of the Head. This is a fundamental structural property of type hierarchies and a strong signal for candidate generation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Avoid Intermediate Hypernyms

**Signal:** [Negative] — A candidate that is a superclass of other correct answers is likely an intermediate node in the hierarchy, not a direct instance/subclass at the same level as its own children.

**Confidence:** [High] — This is a strong heuristic for pruning candidates that are too general. In a clean hierarchy, an entity should not be a sibling to its own descendants.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the candidate Tail a known superclass/hypernym of other plausible candidates for the same Head?

**Where to Apply:** Compare the candidate Tail against other high-scoring candidates or known members of the Head's class.

**Accept if:** The candidate Tail is a broader category that encompasses other valid or likely answers.

**Concrete Example:**
- For `[Negative]`: Principle: "In a hierarchy Animal -> Vertebrate -> Mammal, when asking for types of Animals, 'Mammal' is a good answer, but 'Vertebrate' is a less-specific, intermediate category." — Hard Negative type: For the query `(animal, isa_inv, ?)`, `vertebrate` is a hard negative. Other correct answers are `mammal`, `bird`, `amphibian`. Since mammals, birds, and amphibians are all types of vertebrates, `vertebrate` is an intermediate hypernym and thus a poor candidate for a direct subclass of `animal` at the same level as `mammal`. — Correct answer contrast: `mammal` is not a superclass of `bird` or `amphibian`; they are sibling classes.

**Rationale:** This pattern enforces hierarchical consistency. Queries for `isa_inv` are typically seeking direct subclasses or instances. A candidate that is itself a parent to other valid answers is structurally "above" them and therefore not a sibling, making it a poor fit.

### Pattern 4.2: Semantic Type Mismatch

**Signal:** [Negative] — The candidate's name suggests a different kind of relationship to the head (e.g., a property, part, or function of) rather than a subtype relationship.

**Confidence:** [High] — Entity names often encode the fundamental category of the entity. A name indicating a non-type relationship is a strong negative signal for `isa`.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the candidate Tail's name contain terms like "attribute," "property," "function," "part," or "location of," which suggest a relationship other than `isa`?

**Where to Apply:** The name of the candidate Tail entity.

**Accept if:** The candidate's name indicates it is not a subtype of the Head's category, but rather related in some other way.

**Concrete Example:**
- For `[Negative]`: Principle: "An attribute of a thing is not the thing itself." — Hard Negative type: For the query `(organism, isa_inv, ?)`, a hard negative is `organism attribute`. An "attribute" is a property *of* an organism, not a *type* of organism. The name itself signals a likely `property_of` relation, which is mutually exclusive with `isa`. — Correct answer contrast: A correct answer like `mammal` is clearly a *type* of organism, showing semantic congruence.

**Rationale:** The `isa` relation has a precise meaning: class-subclass or class-instance. This pattern uses the semantics of the candidate's name to detect when another relationship (like `property_of` or `part_of`) is more appropriate, thus ruling out `isa`. This is a powerful filter when entity names follow a systematic convention.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ---- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| 1    | 4.1        | [Negative]            | [High]     | [Semantic]        | To prune candidates that are hypernyms of other candidates. |
| 2    | 4.2        | [Negative]            | [High]     | [Semantic]        | To prune candidates whose names indicate a non-`isa` relation. |
| 3    | 2.1        | [Positive]            | [High]     | [Semantic]        | When a Tail's definition explicitly states its parent class. |
| 4    | 3.1        | [Positive]            | [Medium]   | [Deterministic]   | To find evidence of a hierarchical link via transitivity. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **1. Pattern 4.1 (Avoid Intermediate Hypernyms):** Ranked first because it is a high-precision negative filter that corrects for a common source of error in hierarchical reasoning. Identifying a candidate as a parent of other valid answers is a strong reason for disqualification.
- **2. Pattern 4.2 (Semantic Type Mismatch):** Ranked second, this is another high-precision negative filter. It uses the explicit semantics of an entity's name to rule out fundamental category errors (e.g., confusing a property with a type). It is extremely reliable when it applies.
- **3. Pattern 2.1 (Definitional Hypernym):** This is the highest-ranked positive pattern. An explicit statement in an entity's own definition ("X is a Y") is ground-truth level evidence and is more reliable than inferring from graph structure alone.
- **4. Pattern 3.1 (ISA Transitivity Path):** Ranked last, this structural pattern is a good indicator of a relationship but is not as precise as the others. It can identify grandchildren as potential children and may fire for closely related hard negatives, making it a good candidate generator but requiring other patterns for final validation.