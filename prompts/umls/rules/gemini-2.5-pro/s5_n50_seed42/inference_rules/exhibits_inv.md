# Relation Analysis: `exhibits_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a behavior, and the Tail is an entity (an organism or a group) that demonstrates or carries out that behavior. This is the inverse of the `exhibits` relation, so `(Head, exhibits_inv, Tail)` is equivalent to `(Tail, exhibits, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Tail Type is Animal or Group

**Signal:** [Positive] — The entities that exhibit behaviors in this knowledge graph are consistently typed as either animals (or subtypes) or groups (or subtypes).

**Confidence:** [High] — This is a strong typing constraint that effectively filters out irrelevant candidates like microorganisms or abstract concepts that are not groups.

**Verification Type:** [Deterministic] — This pattern checks for the presence of specific `isa` edges, which is a direct structural lookup.

**Verification Query:** Does the Tail have an `isa` edge to the entity `animal` or `group`, or is it a superclass of them?

**Where to Check:** The Tail's neighbor list for `isa` or `isa_inv` edges.

**Accept if:** The Tail's neighbors include `isa -> animal`, `isa -> group`, `isa_inv -> animal`, or `isa_inv -> group`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile`): `- isa -> \`\_\_animal\`` — Hard Negative contrast: The hard negative `virus` lacks any `isa` edge to `animal` or `group`, making it an invalid type to be an actor for this relation.

**Rationale:** This pattern enforces a fundamental ontological constraint: in this domain, only animals and groups are considered actors that "exhibit" behavior. It's a highly effective and precise filter.

### Pattern 3.2: Subtype Exhibition Path

**Signal:** [Positive] — If a candidate exhibits a specific type of behavior (e.g., `individual behavior`), it can be inferred to exhibit the general behavior (e.g., `behavior`).

**Confidence:** [High] — This is a logically sound inference based on the `isa` (subtype) hierarchy. It correctly identifies many answers where a direct `exhibits` link to the general behavior is absent.

**Verification Type:** [Deterministic] — This pattern relies on a specific 2-hop path in the graph: `Tail --exhibits--> X --isa--> Head`.

**Verification Query:** Does the Tail have an `exhibits` edge to another entity `X`, where `X` has an `isa` edge to the Head?

**Where to Check:** The Tail's `exhibits` edges and the subsequent entity's `isa` edges.

**Accept if:** A path of the form `(Tail, exhibits, X)` and `(X, isa, Head)` exists for some entity `X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`reptile` for Head `behavior`): `reptile` has the edge `- exhibits -> \`\_\_individual behavior\``, and `individual behavior` has the edge `- isa -> \`\_\_behavior\``. — Hard Negative contrast: The hard negative `virus` has no `exhibits` edges, so no such path can be formed.

**Rationale:** This pattern leverages the class hierarchy of behaviors. It correctly generalizes from specific observations (e.g., exhibiting individual behavior) to broader categories, which is essential for coverage when specific data points are sparse.

### Pattern 3.3: Performs Behavior Path

**Signal:** [Positive] — The `performs` relation is a strong indicator of a capability that is closely related to `exhibits`. If a group or organism "performs" a behavior, it is very likely to "exhibit" it.

**Confidence:** [Medium] — This signal has high coverage but is less precise than a direct `exhibits` link. The `performs` relation can sometimes be too general, leading to false positives if the entity performs the behavior but is not a canonical example of "exhibiting" it in the KG.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a single, specific edge.

**Verification Query:** Does the Tail have a `performs` edge pointing to the Head?

**Where to Check:** The Tail's neighbor list for a `performs` edge.

**Accept if:** The edge `(Tail, performs, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`population group` for Head `individual behavior`): `- performs -> \`\_\_individual behavior\`` — Hard Negative contrast: The hard negative `amphibian` (for the same query) does not have a `performs -> individual behavior` edge, so the pattern does not fire.

**Rationale:** The `performs` relation acts as a strong, albeit slightly broader, proxy for `exhibits`. It is particularly useful for identifying correct group-based entities, where `performs` is a frequently used relation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Actor Capability

**Signal:** [Positive] — This pattern provides a semantic fallback to filter candidates based on their fundamental nature.

**Confidence:** [Medium] — This principle is generally reliable for distinguishing broad categories of entities but can be subjective at the boundaries. It is most useful when structural information is absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological and sociological knowledge, is the Tail an entity with agency, such as an animal or an organized group of humans, capable of complex action?

**Where to Apply:** The Tail's name and definition.

**Accept if:** The Tail is understood to be a complex organism or a collective/social group. This excludes simple life forms (like viruses, archaea) and inanimate objects or abstract concepts.

**Concrete Example:**
- For `[Positive]`: Principle: "Exhibiting behavior" implies a level of complexity and agency found in animals and human groups. — Correct answer type: Entities like `reptile` (an animal) and `family group` (a social unit) fit this principle. — Hard Negative contrast: An entity like `virus` lacks the biological complexity and agency to be described as "exhibiting behavior" in the same sense as an animal, making it an unsuitable candidate.

**Rationale:** This pattern captures the essential semantic requirement for an entity to be an "exhibitor" of behavior. It serves as a crucial sanity check, especially for new entities or those with sparse structural connections, preventing nonsensical inferences.

### Pattern 4.2: Individual vs. Social Actor

**Signal:** [Positive] — This pattern matches the type of behavior (individual vs. social) with the nature of the actor (a single entity vs. a collective).

**Confidence:** [High] — The distinction between individual and social behavior is a core concept in biology and sociology, making this a very reliable reasoning principle for this domain.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is a type of `individual behavior`, is the Tail typically considered an individual actor? If the Head is a type of `social behavior`, is the Tail a collective entity (like a group or species)?

**Where to Apply:** The names and definitions of the Head and Tail entities.

**Accept if:** There is a match between the scale of the behavior (individual/social) and the scale of the actor (individual/collective).

**Concrete Example:**
- For `[Positive]`: Principle: Social behaviors are exhibited by collectives, while individual behaviors can be exhibited by single organisms. — Correct answer type: For the Head `social behavior`, a Tail like `population group` is a good fit. For the Head `individual behavior`, a Tail like `reptile` is a good fit. — Hard Negative contrast: For the query `(individual behavior, exhibits_inv, ?)`, the entity `group` is a hard negative. This is because `group` as a concept is inherently collective and thus a more appropriate actor for `social behavior`, which is reflected in its structural links (`exhibits -> social behavior`).

**Rationale:** This pattern provides the semantic explanation for why certain structurally similar candidates are correct for one type of behavior but not another. It is key for discriminating between answers for `individual behavior` and `social behavior`, a distinction that structural patterns alone might blur.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Positive] | [High]     | [Deterministic]   | Always apply first; this specific 2-hop path is the strongest evidence.     |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a primary filter; checks fundamental type constraints of the Tail. |
| 3    | 4.2        | [Positive] | [High]     | [Semantic]        | Use to resolve ambiguity between individual and social behavior candidates.  |
| 4    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as a strong secondary signal when a direct `exhibits` path is not found. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a general fallback/sanity check, especially for new or sparse entities. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.2 is ranked first** because the `exhibits -> isa` path is the most precise logical inference, directly using the KG's explicit semantics and structure.
- **Pattern 3.1 is ranked second** as it enforces a fundamental and highly reliable type constraint. A candidate failing this check is almost certainly incorrect.
- **Pattern 4.2 is ranked third** because it provides crucial semantic reasoning to distinguish between closely related behaviors (`individual` vs. `social`), which explains many of the hard negatives that structural patterns alone might not resolve.
- **Pattern 3.3 is ranked fourth** because the `performs` relation is a broader heuristic. While useful, it is less precise than an `exhibits`-based path and is best used as a strong secondary piece of evidence.
- **Pattern 4.1 is ranked last** as it is the most general principle. It provides a valuable semantic backstop but is less specific than the other patterns and should be used when more direct evidence is unavailable.