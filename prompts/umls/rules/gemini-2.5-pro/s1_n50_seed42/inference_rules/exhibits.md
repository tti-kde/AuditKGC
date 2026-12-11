# Relation Analysis: `exhibits`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically an organism or a group, displays or possesses the Tail entity, which is a behavior, attribute, or trait.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Type of Behavior

**Signal:** [Positive] — The relation `exhibits` most commonly has a type of behavior as its object (Tail).

**Confidence:** [Medium] — This is a strong thematic indicator, but it is not specific enough to distinguish between correct answers and closely related hard negatives (e.g., `individual behavior`).

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity name contain the word "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The string "behavior" is present in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): "behavior" — Hard Negative contrast: The name `classification` does not contain the word "behavior".

**Rationale:** The query asks what a group `exhibits`. Behaviors are a primary category of things that can be exhibited. This pattern serves as a good initial filter to identify plausible candidate types, even if it's not perfectly precise.

### Pattern 2.2: Disqualify "Individual" Behavior for a Group

**Signal:** [Negative] — A group entity cannot, by definition, exhibit a behavior that is explicitly categorized as "individual".

**Confidence:** [High] — This is a strong logical contradiction. The attribute "individual" is mutually exclusive with the subject being a "group".

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity name.

**Verification Query:** Does the Tail entity name contain the word "individual"?

**Where to Look:** The Tail entity name.

**Accept if:** The string "individual" is present in the Tail's name.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`individual behavior`): "individual behavior" — Correct answer contrast: The names `behavior` and `social behavior` do not contain the word "individual".

**Rationale:** The Head entity is a `professional or occupational group`. A group's properties are collective. A behavior explicitly labeled "individual" is a property of a single member, not the group as a whole, making it an invalid tail for this head.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Exhibited by a Generic Group

**Signal:** [Positive] — If a candidate behavior is known to be exhibited by the generic `group` entity, it is a strong candidate for being exhibited by a more specific type of group (the Head).

**Confidence:** [High] — This structural pattern indicates that the Tail's semantic type is appropriate for the `exhibits` relation with group-like entities. It successfully distinguishes correct answers from the very similar hard negative `individual behavior`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does the Tail have an outgoing `exhibits_inv` edge to the entity `group`?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- exhibits_inv -> group` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`social behavior`): `- exhibits_inv -> group` — Hard Negative contrast: The entity `individual behavior` does not have an `exhibits_inv -> group` edge in its provided neighbor list.

**Rationale:** This pattern leverages existing graph structure as evidence. The presence of `(Tail, exhibits_inv, group)` implies that the Tail is a behavior that groups can have. This provides strong, concrete evidence that the Tail is a valid candidate for the Head, which is a specific type of group.

### Pattern 3.2: Disqualify Products and Tools

**Signal:** [Negative] — Entities that a group `produces` or `uses` are typically objects, tools, or concepts, not intrinsic behaviors that it `exhibits`.

**Confidence:** [High] — The `produces` and `uses` relations describe a different category of interaction than `exhibits`. Their presence is a strong indicator of a semantic mismatch.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific, observable edges in the graph.

**Verification Query:** Does an edge `(Head, produces, Tail)` or `(Head, uses, Tail)` exist?

**Where to Check:** The Head entity's neighbor list, or the "Existing relations with Head" field for the candidate Tail.

**Accept if:** The Head has an outgoing `produces` or `uses` edge to the Tail.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`classification`): The `professional or occupational group` entity has the edge `- produces -> classification` and `- uses -> classification` in its neighbor list. — Correct answer contrast: The `professional or occupational group` has no `produces` or `uses` edge to `behavior` or `social behavior`.

**Rationale:** This pattern identifies candidates that are functionally related to the Head but are not intrinsic traits. A group performs actions *using* a tool or *to create* a product; it does not `exhibit` the tool or product in the same way it exhibits a behavior. This provides a clear basis for disqualification.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Intrinsic Behavior vs. Performed Task

**Signal:** [Positive] — The `exhibits` relation implies an intrinsic or characteristic trait, whereas other relations like `performs` apply to discrete, functional tasks.

**Confidence:** [Medium] — This distinction is semantically valid but requires interpretation of the Tail's meaning, making it less deterministic than structural or simple textual patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, is the Tail an intrinsic quality or general behavior, rather than a discrete, functional task or activity?

**Where to Apply:** The Tail's name and definition, to distinguish between general traits and specific, goal-oriented actions.

**Accept if:** The Tail represents a general manner of acting or a characteristic trait (e.g., "social behavior"), not a specific, goal-oriented task (e.g., "educational activity").

**Concrete Example:**
- For `[Positive]`: Principle: "The `exhibits` relation applies to inherent traits or general patterns of action, while the `performs` relation applies to specific, functional tasks." — Correct answer type: "`social behavior` is a general pattern of interaction, an intrinsic characteristic of a group." — Hard Negative contrast: "`educational activity` is a specific, functional task that a group carries out. A group *performs* an educational activity, but it *exhibits* social behavior."

**Rationale:** This pattern captures the semantic nuance of the verb "to exhibit," distinguishing it from related verbs like "to perform." It is useful for resolving ambiguity when a Head might both `perform` and `exhibit` different kinds of things, providing a fallback when more deterministic signals are not decisive (e.g., for the hard negative `educational activity`).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates that are products or tools.    |
| 2    | 2.2        | [Negative] | [High]     | [Deterministic]   | Always apply to disqualify "individual" behaviors for group entities.      |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply to remaining candidates to find strong positive structural evidence. |
| 4    | 2.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a broad filter to identify plausible "behavior" candidates.         |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a tie-breaker or for cases where other signals are ambiguous.       |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (Pattern 3.2):** This is a high-precision negative filter. The `produces`/`uses` relations define a fundamentally different interaction than `exhibits`, making this a reliable disqualifier.
- **Rank 2 (Pattern 2.2):** This is another high-precision negative filter based on a clear logical contradiction between the Head (a group) and Tail (an individual behavior). It cleanly removes the most confusing hard negative.
- **Rank 3 (Pattern 3.1):** This is the most reliable positive pattern. It uses concrete graph structure (`exhibits_inv -> group`) to confirm that a candidate is the right *type* of thing to be exhibited by a group, and it successfully discriminates against the `individual behavior` hard negative.
- **Rank 4 (Pattern 2.1):** This textual pattern has good coverage for identifying relevant candidates but lacks the precision of the patterns above, as it doesn't distinguish between correct and incorrect types of behavior on its own. It's a good "soft" filter.
- **Rank 5 (Pattern 4.1):** The General Knowledge pattern is ranked last because it requires semantic interpretation. It is valuable for resolving subtle cases (like `educational activity`) that slip past the more deterministic rules, but its lower determinism makes it a fallback rather than a primary signal.