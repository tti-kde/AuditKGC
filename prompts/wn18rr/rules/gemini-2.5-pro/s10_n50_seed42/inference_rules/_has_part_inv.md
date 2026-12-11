# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a component, member, or constituent part of the Tail entity. The relation signifies that the Tail is the "whole" and the Head is the "part".

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Part-Of Mention

**Signal:** [Positive] — The Head's definition explicitly states it is a part of the Tail, which is the strongest possible textual evidence.

**Confidence:** [High] — This pattern relies on a direct, unambiguous statement in the entity's description.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of the Tail's name in the Head's definition, which is a binary condition.

**Verification Query:** Does the Head's definition contain the exact name of the Tail entity, often following phrases like "part of", "in", or "on"?

**Where to Look:** The full definition text of the Head entity.

**Accept if:** The Head's definition contains a substring that is an exact match for the Tail's entity name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__niagara_falls_NN_1`): The definition of `__horseshoe_falls_NN_1` is "a part of **Niagara Falls** in Ontario". — Hard Negative contrast: The definition of `__horseshoe_falls_NN_1` does not contain the string "niagara river".

**Rationale:** Entity definitions are often written to place an entity in its context. For part-whole relations, this context is frequently the whole itself. A direct mention is a highly reliable and precise signal.

### Pattern 2.2: Explicit Composition Mention

**Signal:** [Positive] — The Tail's definition explicitly states that it is composed of or contains entities of the Head's type, establishing the whole-part relationship from the other direction.

**Confidence:** [High] — Like Pattern 2.1, this is a direct statement of the relationship, just from the perspective of the "whole".

**Verification Type:** [Semantic] — This requires matching the conceptual type of the Head (e.g., "period") with a word in the Tail's definition, which may not be an exact string match.

**Verification Query:** Does the Tail's definition contain a noun or noun phrase that describes the type of entity the Head is?

**Where to Look:** The full definition text of the Tail entity.

**Accept if:** The Tail's definition includes a word or phrase that is a synonym or type-name for the Head entity (e.g., if Head is `__period_NN_4`, the definition contains "periods").

**Concrete Example:**
- For `[Positive]`: Correct answer (`__geological_era_NN_1`): The definition of `__geological_era_NN_1` is "a major division of geological time; an era is usually divided into two or more **periods**". The head is `__period_NN_4`. — Hard Negative contrast: The definition for hard negative `__eon_NN_1` ("the longest division of geological time") does not mention "period".

**Rationale:** Definitions of composite entities ("wholes") often describe their constituent parts. This pattern captures this descriptive convention and is highly reliable when the Head's type is mentioned.

### Pattern 2.3: Type-Instance Mismatch

**Signal:** [Negative] — This pattern identifies cases where a general type (the Head) is incorrectly paired with a specific instance of a whole (the Tail), instead of the general category of the whole.

**Confidence:** [Medium] — This is a reliable heuristic for ontological errors, but it requires correctly identifying entities as "types" vs. "instances," which can be ambiguous.

**Verification Type:** [Semantic] — Determining if an entity is a general type or a specific instance requires interpretation of its name and definition.

**Verification Query:** Is the Head a general type, while the Tail candidate is a specific, named instance of a larger category, rather than the category itself?

**Where to Look:** Entity names and definitions for both Head and Tail.

**Accept if:** The Head represents a general class (e.g., "period"), and the Tail candidate is a proper-named instance (e.g., "Mesozoic Era"), not a general class (e.g., "Geological Era").

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__mesozoic_era_NN_1`): For the query on `__period_NN_4` (a general type), `__mesozoic_era_NN_1` is a specific, named era. — Correct answer contrast: The correct answer, `__geological_era_NN_1`, is the general category of "era," which correctly matches the general type of the head "period".

**Rationale:** Part-whole relations between general types (a period is part of an era) are distinct from relations between specific instances (the Jurassic period is part of the Mesozoic era). Mismatching a general part with a specific whole is a common modeling error that this pattern detects.

---

## 3. Structural Patterns

### Pattern 3.1: Indirect Whole via Textual Cue

**Signal:** [Negative] — This pattern identifies "grandparent" wholes, which are a common and difficult type of hard negative. It provides strong evidence against a candidate.

**Confidence:** [High] — It combines a structural link with a textual cue, making it very precise. If a candidate points to the entity explicitly mentioned in the Head's definition, it is almost certainly one step too far away.

**Verification Type:** [Deterministic] — The pattern checks for a specific edge type and a literal string match in a definition.

**Verification Query:** Does the Tail candidate have a `_has_part` edge to an entity `X`, where the name of `X` is explicitly mentioned in the Head's definition?

**Where to Check:** The Tail candidate's neighbor list for `_has_part` edges, and the Head's definition text.

**Accept if:** The Tail candidate has an edge `_has_part -> X`, and the string name of `X` appears in the Head's definition.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__cell_NN_2`): For query `(__chromatin_granule_NN_1, _has_part_inv, ?)`, the hard negative `__cell_NN_2` has the edge `- _has_part -> \`\_\_nucleus_NN_1\``. The Head's (`__chromatin_granule_NN_1`) definition is "the readily stainable substance of a cell **nucleus**...", which contains "nucleus". — Correct answer contrast: The correct answer `__nucleus_NN_1` has `_has_part` edges to `__chromosome_NN_1` and `__nucleolus_NN_1`, neither of which are mentioned in the head's definition.

**Rationale:** This pattern identifies a transitive path `Tail -> has_part -> X -> has_part -> Head`, where `X` is the true, direct whole mentioned in the Head's definition. The candidate `Tail` is therefore an indirect, "grandparent" whole and an incorrect answer for the direct part-of relation.

### Pattern 3.2: Part-Hypernym Bridge

**Signal:** [Positive] — This pattern suggests a valid relationship by bridging a "type of" relation with a "part of" relation.

**Confidence:** [Low] — While it identifies a plausible semantic connection, it can also fire for related but incorrect candidates (e.g., other entities that contain `X`), making it less precise than other patterns.

**Verification Type:** [Semantic] — It connects two different relations (`_hypernym` and `_has_part`) which requires interpreting the graph structure semantically.

**Verification Query:** Does the Head have a `_hypernym` edge to an entity `X` that the Tail candidate has a `_has_part` edge to?

**Where to Check:** The neighbor lists of the Head and the Tail candidate.

**Accept if:** There exists an entity `X` such that `(Head, _hypernym, X)` and `(Tail, _has_part, X)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__hydrosphere_NN_1`): For query `(__sea_NN_1, _has_part_inv, ?)`, the Head `__sea_NN_1` has `- _hypernym -> \`\_\_water_NN_2\`` and the Tail `__hydrosphere_NN_1` has `- _has_part -> \`\_\_water_NN_2\``. — Hard Negative contrast: The hard negative `__ocean_NN_1` also has `- _hypernym -> \`\_\_water_NN_2\``, but it does not have a `_has_part` edge to `__water_NN_2`, so the pattern does not fire.

**Rationale:** This pattern formalizes the reasoning: "A sea is a type of water body. The hydrosphere has water bodies as parts. Therefore, a sea is part of the hydrosphere." This is a valid, albeit indirect, line of reasoning that can provide a signal when direct textual evidence is missing.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Specific-to-General Conceptual Part

**Signal:** [Positive] — This pattern supports candidates that represent a general category of which the head is a specific instance or sub-range.

**Confidence:** [Medium] — This is a powerful pattern for conceptual meronymy (e.g., time, classification) where textual and structural signals are often sparse. Its confidence is medium because it relies on abstract world knowledge.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, does the Head entity represent a specific example, instance, or sub-range of the broader concept represented by the Tail candidate?

**Where to Apply:** Apply when analyzing conceptual entities like units of time, age ranges, or abstract classifications where a part-whole relationship is defined by inclusion in a category.

**Accept if:** The Head is a specific instantiation (e.g., "the nineties" as a time of life) of the general category defined by the Tail (e.g., "years" of age).

**Concrete Example:**
- For `[Positive]`: Principle: "A specific range of years in a person's life is a part of their total years." — Correct answer type: For the query on `__nineties_NN_3`, the candidate `__years_NN_1` represents the general concept of a lifespan, which contains all specific age ranges. — Hard Negative contrast: A candidate like `__middle_age_NN_1` is another specific age range, making it a sibling part, not the whole.

**Rationale:** This pattern is crucial for non-physical part-whole relationships. Many KGs model conceptual hierarchies using `_has_part`, and this pattern captures the underlying logic of that modeling choice, providing a signal when simple string matching or structural paths fail.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a direct textual mention is the strongest signal.      |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply to filter out "grandparent" wholes, a common hard negative type.     |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply when the Tail's definition is available; strong evidence.            |
| 4    | 2.3        | [Negative] | [Medium]   | [Semantic]        | Apply to check for ontological mismatches between types and instances.    |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback for conceptual relations with sparse textual/structural data. |
| 6    | 3.2        | [Positive] | [Low]      | [Semantic]        | Use as a weak confirmation if higher-ranked patterns are inconclusive.     |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because an explicit, deterministic mention of the part-whole relationship in the Head's definition is the most precise and reliable evidence possible.
- **Pattern 3.1** is ranked second because it is a high-precision negative pattern that effectively disqualifies a very common and tricky type of hard negative (indirect wholes). Its deterministic nature makes it highly reliable.
- **Pattern 2.2** is ranked third. It is also high-confidence evidence from definitions, but it is slightly less direct than 2.1 as it requires matching a "type" and is viewed from the Tail's perspective.
- **Pattern 2.3** is ranked fourth. This negative pattern addresses a more subtle semantic error (type-instance mismatch) and is very effective for pruning ontologically inconsistent candidates.
- **Pattern 4.1** is ranked fifth as it's the primary fallback for conceptual relationships where other signals are absent. It is essential for coverage but less precise than direct textual or structural evidence.
- **Pattern 3.2** is ranked last because it has the lowest precision. While its logic is sound, it can fire for both correct answers and related hard negatives, making it useful only as a weak supporting signal.