# Relation Analysis: `surrounds`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically a medium (like a fluid or substance) or a structure (like tissue), is located on the outside of the Tail entity, enclosing it.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Space by Name

**Signal:** [Negative] — A substance or structure typically fills a space, it does not surround it; the boundary of the space is what does the surrounding.

**Confidence:** [High] — The naming convention directly indicates a conceptual type that is incompatible with being the 'surrounded' entity in this physical relationship.

**Verification Type:** [Deterministic] — This is a simple keyword search in the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "space" or "junction"?

**Where to Look:** The Tail entity name.

**Accept if:** The entity name contains "space" or "junction".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): The name "body space or junction" contains the disqualifying keyword "space". — Correct answer contrast: The name "embryonic structure" does not contain these keywords.

**Rationale:** This pattern identifies candidates that are volumes or boundaries rather than discrete objects that can be surrounded. The relationship `(substance, surrounds, space)` is physically nonsensical, as a substance fills a space. This is a reliable negative signal.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Spatial Concept

**Signal:** [Negative] — This pattern formalizes the logic from Pattern 2.1, identifying entities that are ontologically classified as spaces, which cannot be surrounded by a substance in this context.

**Confidence:** [High] — An `isa` relationship to `spatial concept` is a definitive statement about the entity's nature, making it an unsuitable candidate for being surrounded.

**Verification Type:** [Deterministic] — This checks for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail have an `isa` edge to the entity `spatial concept`?

**Where to Check:** The `isa` edges of the Tail candidate.

**Accept if:** An edge `(Tail, isa, spatial concept)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`body space or junction`): `- isa -> \`spatial concept\`` — Correct answer contrast: The correct answer `embryonic structure` has no `isa -> \`spatial concept\`` edge; its neighbors are `- isa -> \`anatomical structure\``, `- isa -> \`entity\``, and `- isa -> \`physical object\``.

**Rationale:** Entities classified as `spatial concept` represent volumes or regions, not discrete physical objects. A substance (Head) fills a spatial concept (Tail), but it does not surround it. The structure that defines the space is what surrounds the substance. This makes `spatial concept` a disqualifying type for the Tail.

### Pattern 3.2: Tail is a Micro-scale Component

**Signal:** [Negative] — This pattern identifies a scale mismatch between the Head and Tail, which makes the physical relationship unlikely.

**Confidence:** [Medium] — While generally reliable, there could be abstract uses of `surrounds` where this might not hold. For physical surrounding, it is a strong negative indicator.

**Verification Type:** [Deterministic] — This checks for a specific `part_of` relationship.

**Verification Query:** Does the Tail have a `part_of` edge to the entity `cell`?

**Where to Check:** The `part_of` edges of the Tail candidate.

**Accept if:** An edge `(Tail, part_of, cell)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`gene or genome`): `- part_of -> \`cell\`` — Correct answer contrast: The correct answer `embryonic structure` has no `part_of -> \`cell\`` edge. Its `part_of` relations are to organism-level entities (e.g., `human`, `mammal`).

**Rationale:** The Head entity `body substance` is a macroscopic or mesoscopic concept. Entities that are `part_of` a `cell` (like `gene or genome` or `cell component`) are microscopic. It is physically incongruous for a macro-level "body substance" to directly surround a single microscopic component; the immediate surrounding environment would be cytoplasm or nucleoplasm, which are different concepts.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Compatible Physical Roles (Medium Surrounds Object)

**Signal:** [Positive] — This pattern captures the core physical intuition of a medium enveloping a discrete object.

**Confidence:** [Medium] — This relies on a semantic understanding of the entities' roles and scales, which is powerful but less certain than a hard structural rule. It correctly identifies the most plausible candidates after negative filters are applied.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, can the Head entity be characterized as a medium (e.g., a fluid, gel, or matrix) and the Tail entity as a discrete physical object that can exist within that medium at a compatible physical scale?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of general biology and anatomy.

**Accept if:** The Head is a medium-like substance and the Tail is a discrete object of a compatible scale.

**Concrete Example:**
- For `[Positive]`: Principle: "A medium (like a fluid) can surround a discrete object immersed within it." — Correct answer type: `body substance` (e.g., amniotic fluid) acts as a medium, and `embryonic structure` (e.g., an embryo) is a discrete object that is suspended within it at a compatible (macroscopic) scale. — Hard Negative contrast: `body space or junction` is not a discrete object but a volume. `gene or genome` is an object, but its microscopic scale is incompatible with the macroscopic scale of a "body substance".

**Rationale:** This pattern provides positive evidence for candidates that fit a common physical paradigm for the `surrounds` relation. After negative patterns (like 3.1 and 3.2) filter out impossible candidates (spaces, wrong-scale components), this semantic check helps identify the most physically plausible answers among the remaining options. It correctly identifies `(body substance, surrounds, embryonic structure)` as valid, while also explaining why candidates like `cell` and `fully formed anatomical structure`, while not impossible, might be less specific or contextually different.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply. A Tail classified as a `spatial concept` is a strong exclusion. |
| 2    | 3.2        | Negative | Medium     | Deterministic     | Always apply. A Tail that is `part_of` a `cell` indicates a scale mismatch. |
| 3    | 2.1        | Negative | High       | Deterministic     | Apply if structural `isa` information is unavailable. A good textual proxy. |
| 4    | 4.1        | Positive | Medium     | Semantic          | Apply to remaining candidates after negative filters for positive evidence. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic exclusion based on formal ontological classification (`isa -> spatial concept`). It is the most precise signal for identifying physically impossible candidates.
- **Pattern 3.2** is ranked second. It is also a deterministic, structural exclusion rule (`part_of -> cell`) that reliably detects scale mismatches, which is another source of physical impossibility for this relation.
- **Pattern 2.1** is ranked third because it is a textual proxy for the more robust structural pattern 3.1. It is highly precise when it fires but is subordinate to the ontological check.
- **Pattern 4.1** is ranked last because it is a `[Semantic]` positive pattern. It provides the core reasoning for why a candidate is plausible but is less precise than the negative exclusion rules. It is best used as a final check to score candidates that have not been eliminated by the high-precision negative filters.