# Relation Analysis: `location_of_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is located in, at, or on the Tail entity. This is the inverse of `location_of`, so `(Head, location_of_inv, Tail)` is equivalent to `(Tail, location_of, Head)`.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: `carries_out` implies `location_of`

**Signal:** [Positive] — An organization that carries out an activity is typically the location where that activity occurs.

**Confidence:** [High] — This is a very strong logical implication between two distinct activities (doing vs. hosting) that frequently co-occur.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `carries_out` edge pointing to the Head?

**Where to Check:** The outgoing edges of the Tail candidate entity.

**Accept if:** An edge `(Tail, carries_out, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`professional society`): `- carries_out -> \`molecular biology research technique\`` — Hard Negative contrast: The hard negative `health care related organization` does not have a `carries_out` edge to `molecular biology research technique`, though it does carry out other activities like `health care activity`.

**Rationale:** This structural path captures a common real-world relationship where the agent performing an action (`carries_out`) is also the physical location for that action. This is particularly true for organizations and research/health care activities.

### Pattern 3.2: `part_of` implies `location_of`

**Signal:** [Positive] — If the Head entity (e.g., a virus) is considered a part of the Tail entity (e.g., a cell), it is by definition located within it.

**Confidence:** [Medium] — The logic is sound, but the sample data shows that this pattern can also fire for hard negatives, suggesting it is a good but not perfectly discriminative signal on its own.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have a `part_of` edge pointing to the Head?

**Where to Check:** The outgoing edges of the Tail candidate entity.

**Accept if:** An edge `(Tail, part_of, Head)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`cell`): The `virus` entity dictionary shows `- part_of_inv -> \`cell\``, which is equivalent to `(cell, part_of, virus)`. — Hard Negative contrast: While some hard negatives like `tissue` also exhibit this pattern (`- part_of_inv -> \`tissue\``), its consistent presence across multiple correct answers (`cell`, `body part organ or organ component`, `cell component`) makes it a valuable positive signal, even if not perfectly clean.

**Rationale:** This pattern captures a fundamental mereological relationship. Being a "part of" something is a very strong form of being "located in" it, especially for biological agents and anatomical structures. Its confidence is medium because other factors can sometimes override this signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Valid Location Type

**Signal:** [Positive] — This enforces a basic ontological constraint that locations must be physically capable of containing the entity being located.

**Confidence:** [High] — This is a fundamental principle of how spatial relationships work. Processes, functions, and events happen *in* physical structures or organizations, not in other processes.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Head a process, function, or object, and is the Tail a physical structure, organization, or region, rather than another process or abstract concept?

**Where to Apply:** The semantic types of the Head and Tail entities, inferred from their names and descriptions.

**Accept if:** The Tail is a plausible physical or organizational container for the Head. For example, if the Head is a process (e.g., `biologic function`), the Tail should be a physical entity (e.g., `cell`, `tissue`).

**Concrete Example:**
- For `[Positive]`: Principle: "Processes occur within physical entities, not within other processes." — Correct answer type: For a Head like `pathologic function` (a process), a Tail like `tissue` (a physical structure) is a valid type of location. — Hard Negative contrast: For the same Head (`pathologic function`), a Tail like `mental or behavioral dysfunction` (another process/function) is not a valid location type. One function is not located *inside* another.

**Rationale:** This pattern provides a powerful, high-level filter to eliminate candidates that are categorically invalid. It prevents the model from making nonsensical inferences, such as locating a function inside another function. This is crucial when structural signals are ambiguous or absent.

### Pattern 4.2: Plausible Scale and Abstraction

**Signal:** [Positive] — For a location to be valid, it must be of an appropriate scale and level of concreteness relative to the object being located.

**Confidence:** [Medium] — This requires more nuanced domain knowledge about the specific entities and can be subjective, but it's key for discriminating between multiple plausible-seeming candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity of an appropriate physical scale and concreteness to serve as a location for the Head entity?

**Where to Apply:** The semantic meaning of the Head and Tail entities, considering their relative size and whether they represent concrete objects or abstract categories.

**Accept if:** The Tail is large enough to contain the Head and represents a concrete entity rather than a high-level abstract category.

**Concrete Example:**
- For `[Positive]`: Principle: "A location must be large enough to contain the object, and specific enough to be meaningful." — Correct answer type: For the Head `body part organ or organ component`, the Tail `body location or region` is a plausible container of appropriate scale. — Hard Negative contrast: For the same Head, the Tail `body space or junction` (e.g., a tight junction between cells) is too small. Similarly, for the Head `pathologic function`, the abstract Tail `anatomical structure` is a less suitable location than its more concrete child `fully formed anatomical structure`.

**Rationale:** This pattern refines the selection process beyond simple type-checking. Many entities might be of the correct *type* (e.g., "anatomical structure"), but only those at the correct level of scale and abstraction are valid answers. This helps distinguish between, for example, a region, an organ, and a cell, or between a concrete object and its abstract parent class.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When the Head is an activity and the Tail is an organization; checks for a `carries_out` path.             |
| 2    | 4.1        | [Positive] | [High]     | [Semantic]        | Always apply as a primary filter to ensure the Tail is a valid ontological type of location for the Head. |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When the Head is an agent/object (e.g., virus); checks for a `part_of` path.                              |
| 4    | 4.2        | [Positive] | [Medium]   | [Semantic]        | To discriminate between multiple candidates of a valid type by considering relative scale and abstraction. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic structural pattern with very high precision. When an organization `carries_out` an activity, it is almost always the location of that activity.
- **Pattern 4.1** is ranked second. It is a high-confidence general knowledge rule that acts as a powerful and necessary filter. It ensures ontological consistency (e.g., a process isn't located in another process) and should be checked early to prune the search space.
- **Pattern 3.2** is ranked third. It is another logical structural path (`part_of`), but sample data shows it can be less discriminative than the `carries_out` path, making it a medium-confidence signal.
- **Pattern 4.2** is ranked last. It provides crucial, fine-grained distinctions based on scale and abstraction but requires more nuanced domain knowledge and is more semantic than the other patterns. It is best used to refine a set of candidates that have already passed the higher-priority checks.