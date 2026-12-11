# Relation Analysis: `exhibits_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an organism or group that exhibits the Head entity, which is a type of behavior.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Organism or Group

**Signal:** [Positive] — The relation requires the Tail to be a biological entity or group capable of action.

**Confidence:** [Low] — This is a basic type constraint. It correctly identifies the class of valid Tails but does not discriminate well against plausible hard negatives which are also organisms or groups.

**Verification Type:** [Semantic] — Requires interpreting the definition to see if it describes an organism or a group of organisms.

**Verification Query:** Does the Tail's definition describe it as an organism, animal, species, or a group of such entities?

**Where to Look:** The Tail's definition text.

**Accept if:** The definition contains keywords like "organism", "animal", "species", "group", "vertebrate", "human", "members", "population", or describes a collection of living beings.

**Concrete Example:**
- For `[Positive]`: Correct answer (`human`): "Humans (Homo sapiens) are the only extant members of the subtribe Hominina." — Hard Negative contrast: This pattern also fires for many hard negatives like `mammal` ("vertebrate animals"), making it non-discriminative on its own, hence the low confidence. However, it would filter out completely incorrect entity types if they were present.

**Rationale:** The `exhibits` relation connects a behavior (Head) to an actor (Tail). The actor must be an entity capable of behavior, which are typically organisms or groups. This pattern establishes this fundamental type compatibility.

---

## 3. Structural Patterns

### Pattern 3.1: Shared `associated_with` Relation

**Signal:** [Positive] — The `associated_with` relation often co-occurs with `exhibits_inv` for behaviors and groups, indicating a strong thematic link.

**Confidence:** [Medium] — In the samples for the general `behavior` query, many correct group-type Tails have this link, while a key hard negative lacks it. However, its utility is lower for more specific behavior queries where it doesn't discriminate as well.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does an edge `(Head, associated_with, Tail)` exist in the graph?

**Where to Check:** The Head's neighbor list for an outgoing `associated_with` edge to the Tail.

**Accept if:** The Head's neighbors include `associated_with -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`family group` for query `(behavior, exhibits_inv, ?)`): The sample data for `family group` shows "Existing relations with Head: [associated_with, performs_inv]". This implies `(behavior, associated_with, family group)` exists. — Hard Negative contrast: For the same query, the hard negative `age group` only has `[performs_inv]`, lacking the `associated_with` link, making this a discriminative feature in this context.

**Rationale:** A behavior being `associated_with` a group is strong evidence that the group might also `exhibit` that behavior. This pattern captures a common co-occurrence that points towards the correct answer, though its precision varies depending on the specific behavior queried.

### Pattern 3.2: Hierarchical Behavior Exhibition

**Signal:** [Positive] — If a Tail exhibits a specific type of behavior, it is likely to also be classified as exhibiting the general category of that behavior.

**Confidence:** [High] — This captures the hierarchical nature of the `behavior` ontology and is a very reliable inference path when the Head is a general category like `behavior`.

**Verification Type:** [Semantic] — It requires traversing a 2-hop path involving an `isa` link.

**Verification Query:** Does the Tail have an `exhibits` edge to any entity that has an `isa` edge to the Head?

**Where to Check:** The Tail's neighbors and the neighbors of the Head's sub-categories.

**Accept if:** There exists an entity `SpecificBehavior` such that the Tail has an edge `exhibits -> SpecificBehavior` and `SpecificBehavior` has an edge `isa -> Head`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile` for query `(behavior, exhibits_inv, ?)`): The entity `individual behavior` has an edge `isa -> behavior` (visible in `individual behavior`'s dictionary). The entity `reptile` has an edge `exhibits -> individual behavior` (visible in `reptile`'s dictionary). This 2-hop path `reptile -> exhibits -> individual behavior -> isa -> behavior` strongly suggests `reptile` exhibits `behavior`. — Hard Negative contrast: For the query `(individual behavior, exhibits_inv, ?)`, `group` is a hard negative. `group` has `exhibits -> social behavior`. `social behavior` has `isa -> behavior`, but not `isa -> individual behavior`. Therefore, this path doesn't fire to support the incorrect inference.

**Rationale:** This pattern formalizes the common-sense inference that if an animal exhibits "social behavior", it also exhibits "behavior". It leverages the ontology's `isa` hierarchy to generalize from specific observations.

### Pattern 3.3: Exhibits Sibling Behavior

**Signal:** [Negative] — The dataset often treats `individual behavior` and `social behavior` as contrastive, so exhibiting one makes a candidate a poor choice for the other.

**Confidence:** [High] — This pattern correctly identifies the majority of hard negatives in Samples 2 and 3, making it a very precise filter.

**Verification Type:** [Deterministic] — A direct check for a specific edge to a sibling category.

**Verification Query:** If the Head is `social behavior`, does the Tail have an `exhibits` edge to `individual behavior`? OR if the Head is `individual behavior`, does the Tail have an `exhibits` edge to `social behavior`?

**Where to Check:** The Tail's neighbor list for an outgoing `exhibits` edge.

**Accept if:** The Head is `social behavior` and the Tail's neighbors include `exhibits -> individual behavior`, OR the Head is `individual behavior` and the Tail's neighbors include `exhibits -> social behavior`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`animal` for query `(social behavior, exhibits_inv, ?)`): The entity `animal` has an edge `exhibits -> individual behavior`. Since the query is for `social behavior`, this makes it a strong negative candidate. — Correct answer contrast: For the same query, a correct answer like `group` has `exhibits -> social behavior`. It does not have an edge to `individual behavior` in its dictionary, so the negative pattern does not fire.

**Rationale:** The samples strongly suggest that entities are often annotated as exhibiting either `individual` or `social` behavior. This pattern captures the observed negative correlation, which is highly effective at pruning candidates that are known to exhibit a contrasting type of behavior.

### Pattern 3.4: Shared `performs_inv` Relation

**Signal:** [Positive] — For social behaviors, being the subject of a `performs` action is strongly correlated with exhibiting that behavior.

**Confidence:** [Medium] — This signal appears consistently for correct group-type answers in the `social behavior` query and is absent from a key hard negative. However, its lower discriminative power in other queries makes it a context-specific signal.

**Verification Type:** [Deterministic] — This is a direct check for a specific edge in the graph.

**Verification Query:** Does an edge `(Head, performs_inv, Tail)` exist in the graph?

**Where to Check:** The Head's neighbor list for an outgoing `performs_inv` edge to the Tail.

**Accept if:** The Head's neighbors include `performs_inv -> Tail`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`group` for query `(social behavior, exhibits_inv, ?)`): The sample data for `group` shows "Existing relations with Head: [associated_with, performs_inv]". This implies `(social behavior, performs_inv, group)` exists. — Hard Negative contrast: For the same query, the hard negative `age group` has an `associated_with` link but lacks the `performs_inv` link, making this a discriminative feature.

**Rationale:** A group that `performs` a social behavior is, by definition, exhibiting it. This pattern captures this strong semantic overlap between the `performs` and `exhibits` relations in the context of social group actions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Microorganism

**Signal:** [Negative] — Microscopic life forms are generally not considered to 'exhibit' complex behaviors in the same way as animals or human groups in this ontology.

**Confidence:** [Medium] — This is a good heuristic for excluding entities like viruses or archaea, but the line can be blurry. It's a useful filter for clear-cut cases where structural signals may be absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail entity a microorganism like a virus, bacterium, or archaeon?

**Where to Apply:** The Tail's name and definition.

**Accept if:** The Tail is identified as a microorganism, which typically does not exhibit the kind of complex, organism-level or social behaviors represented by the Head entities.

**Concrete Example:**
- For `[Negative]`: Principle: "Complex behaviors like 'social behavior' or 'individual behavior' are emergent properties of multicellular organisms or groups, not single-celled organisms or non-cellular agents." — Hard Negative type: `virus` and `archaeon` are hard negatives in the samples. Their definitions ("small infectious agent", "one of the three domains of life... membrane lipids") place them in a biological category that does not exhibit behavior in the sense implied by the queries. — Correct answer contrast: Correct answers like `human`, `bird`, or `family group` are complex, multicellular organisms or groups of them, which are the canonical subjects for exhibiting behavior.

**Rationale:** This pattern uses domain knowledge about biology to filter out candidates that are of an inappropriate type or scale to be subjects of the `exhibits` relation as it's used in this knowledge graph. This provides a signal where structural information might be sparse or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.3        | Negative | High       | Deterministic     | When Head is `individual behavior` or `social behavior`.                   |
| 2    | 3.2        | Positive | High       | Semantic          | When Head is a general category like `behavior` with known sub-categories. |
| 3    | 3.4        | Positive | Medium     | Deterministic     | For group-type candidates, especially when Head is `social behavior`.      |
| 4    | 3.1        | Positive | Medium     | Deterministic     | For group-type candidates, especially when Head is general `behavior`.     |
| 5    | 4.1        | Negative | Medium     | Semantic          | When candidate is a potential microorganism (e.g., `virus`, `archaeon`).   |
| 6    | 2.1        | Positive | Low        | Semantic          | As a general type-check for all candidates.                                |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.3** is ranked first because it is a high-precision negative filter. Disqualifying candidates based on strong negative evidence is a very efficient way to narrow the search space.
- **Pattern 3.2** is ranked second. It is a high-precision positive pattern based on logical ontological reasoning (`isa` hierarchy), making its inferences very reliable when applicable.
- **Pattern 3.4** and **3.1** are ranked next. They leverage co-occurring relations (`performs`, `associated_with`) that are semantically close to `exhibits`. `performs_inv` (3.4) is ranked slightly higher as it appears more discriminative in the samples than `associated_with` (3.1).
- **Pattern 4.1** is a general knowledge heuristic. It is useful for pruning entire categories of entities but is ranked lower than structural patterns because it relies on reasoning outside the graph data.
- **Pattern 2.1** is ranked last as it's a broad, low-confidence type check. It ensures the candidate is of the right general type (organism/group) but offers little power to discriminate between plausible candidates and correct answers.