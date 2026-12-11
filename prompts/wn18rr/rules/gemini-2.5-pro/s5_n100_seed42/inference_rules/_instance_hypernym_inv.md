# Relation Analysis: `_instance_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a specific, named instance of the general class or category represented by the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Definitional Instance Match

**Signal:** [Positive] — This is the most direct textual evidence that the Tail is an instance of the Head's class.

**Confidence:** [High] — The definition of an entity instance frequently and explicitly states the class to which it belongs.

**Verification Type:** [Semantic] — This requires matching the Head's name as a concept, potentially including close synonyms, not just a literal string match.

**Verification Query:** Does the Tail's definition contain a noun phrase that identifies it as an instance of the class represented by the Head entity?

**Where to Look:** The Tail entity's definition text.

**Accept if:** The Tail's definition contains a phrase like "a [Head name]", "an [Head name]", or otherwise describes the Tail as being a member of the Head's class.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__jebel_musa_NN_1`): "a **promontory** in northern Morocco opposite the Rock of Gibraltar; one of the Pillars of Hercules" — Hard Negative contrast: The definition for `__ardennes_NN_1` is "a wooded plateau...", which does not identify it as a promontory.

**Rationale:** This pattern captures the standard linguistic practice of defining a specific instance by referring to its general class. It is a highly reliable signal for the `_instance_hypernym` relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing Hypernym Link

**Signal:** [Negative] — The presence of a `_hypernym` link suggests a class-subclass relationship, which is typically mutually exclusive with an instance-class relationship for the same entity pair.

**Confidence:** [High] — The knowledge graph ontology distinguishes between `_hypernym` (class-subclass) and `_instance_hypernym` (instance-class). If one is present, the other is very unlikely to be correct for the same pair.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge type.

**Verification Query:** Does a `_hypernym` edge exist from the Tail to the Head?

**Where to Check:** The Tail entity's outgoing edges.

**Accept if:** An edge `(Tail, _hypernym, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__sinn_fein_NN_1`): `- _hypernym -> \`\_\_political_movement_NN_1\`` — Correct answer contrast: The correct answer `__fatah_NN_1` does not have a `_hypernym` edge to `__political_movement_NN_1`.

**Rationale:** This pattern leverages the graph's ontological structure. `_hypernym` connects two classes, while `_instance_hypernym` connects an instance to a class. An entity cannot be both a subclass and an instance of the same other entity.

### Pattern 3.2: Transitive Hypernym Path

**Signal:** [Positive] — This pattern formalizes the transitive property of 'is-a' relationships: an instance of a subclass is also an instance of the superclass.

**Confidence:** [Medium] — While logically sound, this pattern can sometimes have lower precision than a direct definitional match if the dataset's ground truth is sparse, as it may identify multiple valid candidates when only one is listed.

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path in the graph.

**Verification Query:** Does the Tail have an `_instance_hypernym` edge to an intermediate entity, which in turn has a `_hypernym` edge to the Head?

**Where to Check:** The outgoing edges of the Tail and the intermediate entity.

**Accept if:** A path `(Tail, _instance_hypernym, Intermediate)` AND `(Intermediate, _hypernym, Head)` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__fatah_NN_1`): `- _instance_hypernym -> \`\_\_terrorist_organization_NN_1\``. The entity `__political_movement_NN_1` has an incoming hypernym link from `__terrorist_organization_NN_1` (`- _hypernym_inv -> \`\_\_terrorist_organization_NN_1\``), confirming the path. — Hard Negative contrast: For the query `(__creek_NN_1, _instance_hypernym_inv, ?)`, the hard negative `__chisholm_trail_NN_1` has no outgoing `_instance_hypernym` edge, so no such path can be formed.

**Rationale:** This pattern allows for inference across the class hierarchy. It is useful when a direct `_instance_hypernym` link to the Head class is not present, but can be inferred through an intermediate subclass.

### Pattern 3.3: Derivationally Related Form

**Signal:** [Negative] — A derivational relationship (e.g., between an action and an actor, or an instrument and a player) is semantically different from an instance-of relationship.

**Confidence:** [High] — This is a strong exclusion rule. A `trumpeter` is a person who plays a `trumpet`; they are not an *instance* of a trumpet.

**Verification Type:** [Deterministic] — This checks for a specific edge type connecting the Head and Tail.

**Verification Query:** Does a `_derivationally_related_form` edge exist between the Head and the Tail?

**Where to Check:** The neighbors of both the Head and the Tail.

**Accept if:** An edge `(Head, _derivationally_related_form, Tail)` or `(Tail, _derivationally_related_form, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__trumpet_NN_1`): `- _derivationally_related_form -> \`\_\_trumpeter_NN_1\`` — Correct answer contrast: The correct answer `__satchmo_NN_1` has no `_derivationally_related_form` edge connecting it to `__trumpeter_NN_1`.

**Rationale:** This pattern prevents confusion between entities that are linguistically related but belong to fundamentally different semantic categories (e.g., object vs. person).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plurality Mismatch

**Signal:** [Negative] — This pattern enforces the ontological principle that an `_instance_hypernym` relation connects a single individual to a class, not a collection.

**Confidence:** [Medium] — This is a reliable principle, but its application depends on correctly interpreting plurality from entity names or definitions, which can sometimes be ambiguous.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Tail's name or definition indicate that it represents a collection or a plural set of items, while the Head represents a singular class concept?

**Where to Apply:** The Tail's name and definition. Look for plural nouns, explicit counts ("two", "three"), or collective terms ("group of", "pair of").

**Accept if:** The Tail is described as a plural or collective entity, while the Head is a singular class.

**Concrete Example:**
- For `[Negative]`: Principle: "An instance is a single individual, not a collection." — Hard Negative type: `__pillars_of_hercules_NN_1` is described as "the **two promontories**", which is a collection. It cannot be a single instance of the class `__promontory_NN_1`. — Correct answer contrast: Genuine answers like `__jebel_musa_NN_1` are described as "a promontory" (singular).

**Rationale:** This pattern prevents incorrectly identifying a set of things as an instance of a class for a single thing. It captures a fine-grained semantic distinction that purely structural or keyword-based methods might miss.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first to prune candidates with an explicit `_hypernym` link.  |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Always apply to prune derivationally related but semantically distinct terms. |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | The primary method for identifying correct candidates via textual definition. |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply to filter out candidates that are collections, not single instances. |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use as a fallback or confirmation when direct textual evidence is weaker.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-precision, deterministic, negative filter based on the graph's core ontology. If a `_hypernym` link exists, the candidate is almost certainly wrong for `_instance_hypernym_inv`.
- **Pattern 3.3** is ranked second for the same reason: it's a deterministic, high-precision exclusion rule based on a clear semantic distinction encoded in the graph structure.
- **Pattern 2.1** is ranked third as it is the most powerful and common positive signal. An explicit mention in the definition is very strong evidence. It is ranked below the deterministic negative patterns because they can correct for cases where a definition might be ambiguous or misleading.
- **Pattern 4.1** is ranked fourth. It is a useful semantic filter but is less frequently applicable than the top patterns and relies on interpreting natural language, making it slightly less precise than the deterministic structural rules.
- **Pattern 3.2** is ranked last. While it represents a valid logical inference, sample data shows it can identify multiple plausible candidates (correct answers and hard negatives), indicating lower precision than a direct definitional match. It is best used for generating candidates or as a secondary confirmation.