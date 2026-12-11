# Relation Analysis: `uses_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity is an actor that makes use of the Head entity. This is the inverse of the `uses` relation, so `(Head, uses_inv, Tail)` is equivalent to `(Tail, uses, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Group Entity

**Signal:** [Positive] — The relation `(Tail, uses, Head)` requires the Tail to be an actor. For an abstract object like `classification`, the actors are typically groups of people, not processes or activities.

**Confidence:** [High] — All correct answers are types of groups, while most hard negatives are procedures or activities. This pattern effectively distinguishes between these categories.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to understand if it represents a collection of individuals.

**Verification Query:** Based on its name and definition, does the Tail entity represent a group of people or organisms?

**Where to Look:** The Tail entity's name and definition.

**Accept if:** The Tail's name contains terms like "group" or "population", or its definition describes it as a collection of individuals.

**Concrete Example:**
- For `[Positive]`: Correct answer (`age group`): "The Family – also called the Santiniketan Park Association and the Great White Brotherhood – is an Australian New Age group formed in the mid-1960s under the leadership of yoga teacher Anne..." — Hard Negative contrast: The definition for `diagnostic procedure` describes it as "the process of determining which disease or condition explains a person's symptoms and signs," which is an action, not a group.

**Rationale:** This pattern correctly identifies the required semantic type for the actor (Tail) in this relation. Actors that `use` a `classification` are entities capable of action and intent, such as human groups, which fits all correct answers. In contrast, procedures or activities are actions themselves and thus are not appropriate actors.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurrence of `produces` Relation

**Signal:** [Positive] — An entity that is known to `produce` the Head entity is a very strong candidate for also `using` it.

**Confidence:** [High] — This pattern holds for all correct answers in the sample data and filters out most hard negatives. The correlation between producing and using a tool or concept is very strong.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the knowledge graph.

**Verification Query:** Does an edge `(Tail, produces, Head)` exist in the graph?

**Where to Check:** The neighbor list of the Head entity for a `produces_inv` edge pointing to the Tail candidate.

**Accept if:** The Head's neighbor list contains the entry `produces_inv -> ` followed by the Tail's entity name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): `- produces_inv -> \`patient or disabled group\`` — Hard Negative contrast: The entity `diagnostic procedure` has no listed relationship with the head `classification` in the sample data, and its entry is absent from the `classification` entity's neighbor list.

**Rationale:** The path `Tail --produces--> Head` is a strong indicator for the `Tail --uses--> Head` relation. Groups that create (`produce`) a `classification` system are prime candidates for also applying (`using`) that system for analysis, organization, or research. This structural shortcut is highly precise.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Disfavor General 'group' Entity

**Signal:** [Negative] — The general `group` entity is often too broad to be the correct actor when more specific subgroups are also plausible candidates.

**Confidence:** [Medium] — This is a powerful heuristic for resolving ambiguity between a general class and its specific subclasses, a common issue in KG completion. Its application depends on the context of other candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity the general, abstract concept of a 'group' rather than a specific type of group (like a family group or age group)?

**Where to Apply:** The Tail entity's name and its conceptual role as a general category versus a specific instance or subclass.

**Accept if:** The Tail entity is the generic concept `group`, especially when other, more specific group entities are also candidates.

**Concrete Example:**
- For `[Negative]`: Principle: "Relations in knowledge graphs are typically asserted on the most specific entity possible." — Hard Negative type: The entity `group` is a general category. While it's true that "groups" use classifications, it's more precise and informative to state that `family group`s or `professional group`s use them. The model correctly identifies `group` as a plausible but less-good answer. — Correct answer contrast: Entities like `family group` or `age group` are specific subclasses of `group` and represent more precise actors, making them better candidates for the assertion.

**Rationale:** This pattern captures an ontological modeling principle that favors specificity. When both a class (`group`) and its members/subclasses (`family group`) are candidates for being an actor, the more specific entity is usually the correct one. This pattern helps prune overly general candidates that embedding models might favor due to their central position in the graph.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 4.1        | [Negative] | [Medium]   | [Semantic]        | When a candidate is a generic class and specific subclasses are also present. |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | When checking for strong, direct evidence of a related activity (`produces`). |
| 3    | 2.1        | [Positive] | [High]     | [Semantic]        | To verify the candidate is of the correct semantic type (an actor/group).  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 4.1** is ranked first because it is a highly precise negative filter that addresses a specific, observed ambiguity between a general concept (`group`) and its more specific, correct hyponyms. Applying this sharp, disqualifying rule first efficiently removes a known type of false positive.
- **Pattern 3.1** is ranked second. It is a deterministic, high-confidence positive signal based on a co-occurring `produces` relation. This is the strongest piece of positive evidence for a candidate that passes the initial negative filter.
- **Pattern 2.1** is ranked third. It provides a broader semantic check on the candidate's type (i.e., is it an actor/group?). It is useful for filtering out entire categories of incorrect candidates (like procedures) and serves as a robust fallback or confirmation if the more precise structural signal from Pattern 3.1 is missing.