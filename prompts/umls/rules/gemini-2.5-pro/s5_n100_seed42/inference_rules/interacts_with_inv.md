# Relation Analysis: `interacts_with_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity has a direct interaction with the Head entity, corresponding to the base relation `(Tail, interacts_with, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Organism-Organism Interaction

**Signal:** [Positive] — This is a positive signal because interactions in this dataset are strongly typed, and organism-organism interactions form a distinct, valid class.

**Confidence:** [High] — The samples consistently show that if the head is an organism, the correct tail is also an organism.

**Verification Type:** [Semantic] — This requires interpreting entity names and definitions to determine if they represent organisms, which is not a simple keyword match.

**Verification Query:** Can both the Head and the Tail entity be classified as organisms based on their names or definitions?

**Where to Look:** The entity name and the first sentence of its description. Look for keywords like "organism", "animal", "plant", "fungus", "bacteria", "virus", "species", "vertebrate", etc.

**Accept if:** Both the Head and the Tail entity are determined to be types of organisms.

**Concrete Example:**
- For `[Positive]`: Correct answer (`alga` for head `mammal`): "The name `mammal` and its definition ('vertebrate animals') identify it as an organism. The name `alga` identifies it as a type of organism." — Hard Negative contrast: "The hard negative `behavior` is defined as 'actions and mannerisms', not an organism, creating a type mismatch."

**Rationale:** The `interacts_with` relation is strongly typed. Biological interactions (predation, symbiosis, infection) occur between organisms. Candidates that are not organisms are highly unlikely to be correct when the head is an organism.

### Pattern 2.2: Chemical-Chemical Interaction

**Signal:** [Positive] — This is a positive signal because chemical interactions form another distinct and valid class for this relation.

**Confidence:** [High] — The samples consistently show that if the head is a chemical, the correct tail is also a chemical.

**Verification Type:** [Semantic] — This requires interpreting entity names and definitions to identify them as chemical substances.

**Verification Query:** Can both the Head and the Tail entity be classified as chemical substances based on their names or definitions?

**Where to Look:** The entity name and the first sentence of its description. Look for keywords like "chemical", "substance", "compound", "protein", "lipid", "element", "ion", etc.

**Accept if:** Both the Head and the Tail entity are determined to be chemical substances.

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid peptide or protein` for head `element ion or isotope`): "The name `element ion or isotope` and its definition ('variants of a particular chemical element') identify it as a chemical. The name `amino acid peptide or protein` also clearly denotes a chemical class." — Hard Negative contrast: "For a chemical head, a candidate like `social behavior` would be rejected due to a type mismatch."

**Rationale:** The `interacts_with` relation is strongly typed. Chemical interactions occur between chemical substances. Candidates that are not chemicals are highly unlikely to be correct when the head is a chemical.

### Pattern 2.3: Group-Group Interaction

**Signal:** [Positive] — This is a positive signal as it identifies the third major valid interaction type in the data: sociological or demographic interactions.

**Confidence:** [High] — The samples show that if the head is a social or demographic group, the correct tail is also a group of a similar nature.

**Verification Type:** [Semantic] — This requires interpreting entity names and definitions to identify them as social or demographic groups.

**Verification Query:** Can both the Head and the Tail entity be classified as social or demographic groups based on their names or definitions?

**Where to Look:** The entity name and description. Look for keywords like "group", "population", "family", "association", "organization".

**Accept if:** Both the Head and the Tail entity are determined to be social or demographic groups.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group` for head `age group`): "The names `age group` and `population group` both explicitly identify the entities as groups." — Hard Negative contrast: "The hard negative `injury or poisoning` is a medical condition, not a social group, and would be rejected."

**Rationale:** The `interacts_with` relation is strongly typed. In a social context, interactions occur between different groups of people. This pattern filters for candidates that fit this sociological interaction model.

---

## 3. Structural Patterns

### Pattern 3.1: Existing Forward Interaction

**Signal:** [Negative] — The existence of the forward edge `(Head, interacts_with, Tail)` implies the inverse `(Tail, interacts_with_inv, Head)`, which is the opposite of the query `(Head, interacts_with_inv, Tail)`.

**Confidence:** [High] — This is a deterministic check for a contradictory relationship. If the forward edge exists, the inverse of that edge is the correct relation, not the one being queried.

**Verification Type:** [Deterministic] — This is a direct lookup of a specific edge in the graph.

**Verification Query:** Does an outgoing `interacts_with` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head's neighbor list contains an entry of the form `interacts_with -> Tail`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`patient or disabled group` for head `age group`): The dictionary entry for `age group` contains the edge: "`interacts_with -> patient or disabled group`" — Correct answer contrast: For the correct answer `population group`, the `age group` dictionary entry has no such forward edge: "`interacts_with -> population group` is not present."

**Rationale:** This pattern identifies candidates that are correct for the `interacts_with` relation, not the `interacts_with_inv` relation. It's a powerful and precise rule for disqualifying candidates that are related in the opposite direction.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Structural vs. Functional Chemical Classes

**Signal:** [Positive] — This signal favors candidates that match the head's level of abstraction (structural vs. functional), which is a common ontological principle.

**Confidence:** [Medium] — This is a subtle distinction that requires domain knowledge about chemistry and ontology design, but it successfully explains the difficult cases in Sample 1.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** When the Head is a fundamental, structurally-defined chemical entity, is the Tail also a broad, structurally-defined chemical class rather than one defined by its biological function?

**Where to Apply:** This reasoning applies when both the Head and Tail are chemicals (i.e., Pattern 2.2 has fired) and the Head is a basic structural class like `element ion or isotope`.

**Accept if:** The Tail entity represents a major structural or compositional class of molecules (e.g., proteins, lipids, carbohydrates, organic chemicals) rather than a class defined primarily by its biological activity or effect (e.g., enzymes, vitamins, poisons, signaling molecules).

**Concrete Example:**
- For `[Positive]`: Principle: "Interactions are often modeled between entities at a similar level of ontological abstraction." — Correct answer type: "For a head like `element ion or isotope`, correct tails like `amino acid peptide or protein` and `carbohydrate` represent fundamental structural/compositional classes of molecules." — Hard Negative contrast: "Hard negatives like `enzyme`, `vitamin`, and `hazardous or poisonous substance` are classes defined by their specific biological function or effect, a different level of abstraction."

**Rationale:** This pattern provides a crucial tie-breaker when multiple candidates are of the correct high-level type (chemical). It leverages the domain-specific ontological principle that interactions are most cleanly defined between classes at a similar level of abstraction. It explains why broad structural classes are correct tails for a fundamental structural head, while functionally-defined classes are not.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative]            | [High]     | [Deterministic]   | Always; this is a strong, deterministic disqualifier.                      |
| 2    | 2.1, 2.2, 2.3 | [Positive]            | [High]     | [Semantic]        | Always; this enforces the fundamental type-homogeneity of the relation.    |
| 3    | 4.1        | [Positive]            | [Medium]   | [Semantic]        | As a tie-breaker when multiple chemical candidates pass patterns 2.2 and 3.1. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a deterministic, high-confidence negative rule. If a candidate has a forward `interacts_with` edge from the head, it is the answer to a different query, making it an unambiguous hard negative for this query.
- **Patterns 2.1, 2.2, and 2.3 are ranked second.** They enforce the core principle that interactions occur between entities of the same broad type (Organism, Chemical, Group). While extremely effective as a filter, they are ranked below 3.1 because they are `[Semantic]` and may include hard negatives that are of the correct type but are still incorrect for other reasons. A candidate failing this type-check is almost certainly wrong.
- **Pattern 4.1 is ranked last** because it is a specialized, `[Semantic]` rule for resolving ambiguity in a specific domain (chemicals). It should only be used as a tie-breaker after the more general and higher-confidence patterns have been applied.