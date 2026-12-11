# Relation Analysis: `affects_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a substance, process, or condition that has a causal or influential impact on the Head entity, which is typically a biological function, process, organism, or condition. This is the inverse of the `affects` relation, meaning `(Tail, affects, Head)` is the underlying relationship.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Chemical or Substance

**Signal:** [Positive] — This is a positive signal because chemical substances are primary agents of change in biomedical contexts, frequently studied for their effects on biological systems.

**Confidence:** [High] — A large number of correct answers across samples are chemical substances, drugs, or other molecular entities.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition to determine if it belongs to the class of chemical substances.

**Verification Query:** Does the Tail's name or definition identify it as a chemical, substance, drug, protein, lipid, vitamin, hormone, or similar molecular entity?

**Where to Look:** The Tail's name and definition.

**Accept if:** The Tail's description contains keywords such as "substance", "chemical", "compound", "drug", "protein", "acid", "lipid", "steroid", "vitamin", "hormone", or "enzyme".

**Concrete Example:**
- For `[Positive]`: Correct answer (`steroid`): "A steroid is a biologically active organic compound with four rings arranged in a specific molecular configuration." — Hard Negative contrast: The hard negative `pathologic function` is defined as a "phenomenon," not a substance.

**Rationale:** In the biomedical domain, the `affects` relation is very often used to describe how a specific substance (e.g., a drug, nutrient, or toxin) influences a biological function, organism, or disease state. Identifying the Tail as a substance is therefore a strong indicator.

### Pattern 2.2: Tail is a Procedure or Activity

**Signal:** [Positive] — This is a positive signal because medical and laboratory procedures are actions intentionally performed to influence or measure a biological state.

**Confidence:** [Medium] — This pattern correctly identifies a specific class of valid Tail entities (e.g., `diagnostic procedure`, `therapeutic or preventive procedure`), though it is less frequent than the substance pattern.

**Verification Type:** [Semantic] — This requires interpreting the entity's definition to understand if it represents a procedure or activity.

**Verification Query:** Does the Tail's name or definition identify it as a procedure, activity, or intervention?

**Where to Look:** The Tail's name and definition.

**Accept if:** The Tail's name or definition contains keywords like "procedure", "activity", "treatment", "diagnostic", "therapy", or "diagnosis".

**Concrete Example:**
- For `[Positive]`: Correct answer (`diagnostic procedure`): "Medical diagnosis (abbreviated Dx or DS) is the process of determining which disease or condition explains a person's symptoms and signs." — Hard Negative contrast: The hard negative `eicosanoid` is defined as "signaling molecules," which is a substance (covered by 2.1), not a procedure.

**Rationale:** Actions such as medical treatments, diagnostic tests, or even broader activities like "health care activity" are defined by their effects on patients, diseases, or biological functions. Identifying the Tail as such an action is good evidence for an `affects` relationship.

### Pattern 2.3: Tail is a Function or Process

**Signal:** [Positive] — This is a positive signal because biological systems are complex networks where functions and processes are causally interconnected.

**Confidence:** [Medium] — This pattern correctly identifies that one biological process can affect another (e.g., `neoplastic process` affecting `mental process`). However, it can sometimes fire on hard negatives if not combined with other signals, as many entities in this domain are functions or processes.

**Verification Type:** [Deterministic] — This pattern relies on a direct keyword match in the entity name, which is a non-interpretive check.

**Verification Query:** Does the Tail's name contain the word "function" or "process"?

**Where to Look:** The Tail's entity name.

**Accept if:** The literal string "function" or "process" appears in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`neoplastic process`): The name contains "process". — Hard Negative contrast: The hard negative `amino acid peptide or protein` (for query `(mental process, affects_inv, ?)` ) does not have "function" or "process" in its name.

**Rationale:** In biology, it is common for one process (e.g., a `neoplastic process`) or function (e.g., `molecular function`) to influence another. The entity's name itself often serves as a reliable type indicator for this class of interaction.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has Specific Causal Edge to Head

**Signal:** [Positive] — This is a positive signal because relations like `causes` and `disrupts` are more specific, stronger types of the general `affects` relation.

**Confidence:** [High] — The presence of a more specific causal link is very strong evidence for the general case.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have an outgoing `causes` or `disrupts` edge pointing to the Head?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** An edge `(Tail, causes, Head)` or `(Tail, disrupts, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`enzyme`): In the context of query `(mental process, affects_inv, ?)`, the `enzyme` entity has the edge `- disrupts -> \`mental process\``. — Hard Negative contrast: For the same query, the hard negative `amino acid peptide or protein` has no `causes` or `disrupts` edge to `mental process`.

**Rationale:** If the graph explicitly states that the Tail `causes` or `disrupts` the Head, it logically follows that the Tail `affects` the Head. This pattern leverages the KG's existing fine-grained semantics to infer the more general relation.

### Pattern 3.2: Tail has Therapeutic Edge to Head

**Signal:** [Positive] — This is a positive signal because treating or preventing a condition is a clear and intentional form of affecting it.

**Confidence:** [High] — Like the causal pattern (3.1), this leverages a specific relation to infer a more general one, making it highly precise.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have an outgoing `treats` or `prevents` edge pointing to the Head?

**Where to Check:** The Tail's list of outgoing neighbors.

**Accept if:** An edge `(Tail, treats, Head)` or `(Tail, prevents, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): In the context of query `(experimental model of disease, affects_inv, ?)`, the `pharmacologic substance` entity has the edge `- treats -> \`experimental model of disease\``. — Hard Negative contrast: For the same query, the hard negative `hormone` has no `treats` or `prevents` edge to `experimental model of disease`.

**Rationale:** A substance or procedure that `treats` or `prevents` a disease model (the Head) is by definition affecting it. This pattern captures therapeutic intent as a strong signal for the `affects` relation.

### Pattern 3.3: Head is a Subclass of Tail

**Signal:** [Negative] — This is a negative signal because a class is not "affected by" its superclass; the relationship is one of classification, not causation or influence.

**Confidence:** [High] — This is a strong ontological constraint that reliably identifies incorrect candidates that are related taxonomically rather than causally.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Head have an outgoing `isa` edge pointing to the Tail?

**Where to Check:** The Head's list of outgoing neighbors.

**Accept if:** An edge `(Head, isa, Tail)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): For the query `(experimental model of disease, affects_inv, ?)`, the Head `experimental model of disease` has the edge `- isa -> \`pathologic function\``. — Correct answer contrast: For the correct answer `mental or behavioral dysfunction`, the Head `experimental model of disease` does not have an `isa` edge pointing to it.

**Rationale:** The `isa` relation denotes class membership (e.g., a poodle `isa` dog). It is ontologically distinct from a causal `affects` relation. An entity is an instance of its superclass; it is not affected by it. This pattern is highly effective at pruning candidates that are in a taxonomic, rather than causal, relationship with the head.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatched Ontological Scale

**Signal:** [Negative] — This is a negative signal because direct causal relationships are less plausible between entities at vastly different levels of organization without intermediate steps.

**Confidence:** [Low] — This is a useful heuristic for pruning absurd connections, but it relies on an interpretation of "scale" and can have exceptions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail a high-level abstract concept or societal activity while the Head is a specific, low-level biological entity (or vice-versa), with no obvious mechanism linking them?

**Where to Apply:** Compare the conceptual levels of the Head and Tail based on their names and definitions. For example, compare a societal concept with a molecular one.

**Accept if:** The Tail and Head are at mismatched scales (e.g., an organization vs. a molecule, a global process vs. a single cell) where a direct `affects` relationship is implausible.

**Concrete Example:**
- For `[Negative]`: Principle: "A high-level societal or organizational activity does not directly affect a single-celled organism in the same way a chemical does." — Hard Negative type: For a query like `(archaeon, affects_inv, health care activity)`, the Tail `health care activity` is a complex, high-level human activity, while the Head `archaeon` is a microscopic organism. The causal link is too indirect for a direct `affects` relation. — Correct answer contrast: A correct answer like `biologic function` is at a comparable biological level to `archaeon`, making a direct interaction plausible.

**Rationale:** This pattern serves as a sanity check to filter out candidates that might be semantically related in text but for which a direct causal link is ontologically implausible due to a mismatch in scale or domain.

### Pattern 4.2: Plausible Causal Agent Type

**Signal:** [Positive] — This is a positive signal because it confirms the basic semantic roles of the relation (agent affecting a patient) are satisfied.

**Confidence:** [Low] — This is a very general pattern, acting as a fallback when more specific signals are absent. Its low confidence reflects its broadness and potential for ambiguity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** From a general biomedical perspective, is the Tail a plausible type of cause, influence, or modifier for the Head's type?

**Where to Apply:** Consider the general semantic types of the Head and Tail. Plausible interactions include: substance-process, procedure-condition, process-process, abnormality-function.

**Accept if:** The relationship `(Tail type) -> affects -> (Head type)` aligns with a known category of biological or medical interaction.

**Concrete Example:**
- For `[Positive]`: Principle: "A chemical substance is a plausible agent to affect a biological process." — Correct answer type: For the query `(mental process, affects_inv, steroid)`, the Tail `steroid` is a chemical substance and the Head `mental process` is a biological process. This fits a common interaction pattern. — Hard Negative contrast: A hypothetical query `(steroid, affects_inv, mental process)` would be implausible, as a biological process does not typically "affect" a chemical substance in this manner; the roles are reversed.

**Rationale:** This pattern provides a basic check on semantic plausibility. When specific textual or structural evidence is missing, falling back to whether the fundamental types of the entities are compatible in a causal relationship can provide a weak but useful signal.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative] | [High]     | [Deterministic]   | To definitively prune candidates that are superclasses of the Head.        |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | To confirm a candidate with explicit, strong causal evidence (`causes`).   |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | To confirm a candidate with explicit, therapeutic evidence (`treats`).     |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | To identify strong candidates that are chemical substances or drugs.         |
| 5    | 2.2        | [Positive] | [Medium]   | [Semantic]        | To identify candidates that are medical or lab procedures.                 |
| 6    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | To identify candidates that are functions or processes.                    |
| 7    | 4.1        | [Negative] | [Low]      | [Semantic]        | As a fallback to prune candidates with a clear mismatch in scale/domain.   |
| 8    | 4.2        | [Positive] | [Low]      | [Semantic]        | As a general fallback to check for basic semantic plausibility.            |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.3):** This negative structural pattern is ranked first because it is based on a fundamental ontological principle (`isa` vs. `affects`) and is extremely precise at disqualifying a common type of incorrect candidate.
- **Ranks 2-3 (3.1, 3.2):** These positive structural patterns are next as they find explicit, highly relevant relations (`causes`, `treats`) that are subtypes of `affects`, providing near-certain evidence.
- **Ranks 4-6 (2.1, 2.2, 2.3):** These textual patterns are ranked next. They identify broad, common categories of valid Tail entities (substances, procedures, processes) and are the primary workhorses for identifying candidates when direct structural links are absent. They are ordered by confidence, with substances being the most common and reliable signal.
- **Ranks 7-8 (4.1, 4.2):** The General Knowledge patterns are ranked last as they are the least precise and serve as fallbacks. The negative pattern (4.1) is placed before the positive one (4.2) as it offers a more concrete, albeit low-confidence, reason to disqualify a candidate, which is often more valuable than a weak positive signal.