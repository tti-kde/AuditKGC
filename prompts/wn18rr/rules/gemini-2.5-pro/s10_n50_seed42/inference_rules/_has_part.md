# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head entity is a whole object, location, or concept, and the Tail entity is a constituent component or member of that whole.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Mentions Head

**Signal:** [Positive] — A Tail entity whose definition explicitly references the Head entity is very likely to be a part of it.

**Confidence:** [High] — This pattern relies on a direct textual statement of the relationship within the entity's definition, which is strong evidence.

**Verification Type:** [Semantic] — This requires matching the Head's name (e.g., "lathe") within the Tail's definition text, which may require lemmatization or alias resolution (e.g., "MS" for "Mississippi").

**Verification Query:** Does the Tail's definition text contain the name of the Head entity?

**Where to Look:** The full definition text of the Tail entity.

**Accept if:** The Tail's definition contains a noun or noun phrase that matches the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__chuck_NN_3` for query `__lathe_NN_1`): "a holding device consisting of adjustable jaws that center a workpiece in a **lathe** or center a tool in a drill" — Hard Negative contrast: The definition of `__wheel_spoke_NN_1` ("support consisting of a radial member of a wheel joining the hub to the rim") does not mention "lathe".

**Rationale:** An entity's definition often clarifies its relationships to other entities. If the definition of a potential part (Tail) explicitly names the whole (Head), it is a strong indicator of a direct meronymic relationship.

### Pattern 2.2: Head Definition Mentions Tail

**Signal:** [Positive] — A Head entity whose definition explicitly lists or describes the Tail entity is very likely to contain it as a part.

**Confidence:** [High] — Like Pattern 2.1, this is a direct textual statement of the relationship, making it highly reliable.

**Verification Type:** [Deterministic] — This pattern typically involves a direct string match of the Tail's name within the Head's definition.

**Verification Query:** Does the Head's definition text contain the name of the Tail entity?

**Where to Look:** The full definition text of the Head entity.

**Accept if:** The Head's definition contains a noun or noun phrase that is identical to the Tail's name (excluding the `_NN_X` suffix).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__calm_air_NN_1` for query `__wind_scale_NN_1`): "an international scale of wind force from 0 (**calm air**) to 12 (hurricane)" — Hard Negative contrast: The definition of `__wind_scale_NN_1` does not contain the string "gale" (for hard negative `__gale_NN_1`).

**Rationale:** When the definition of the whole (Head) enumerates its parts, any candidate Tail matching an enumerated part is almost certainly a correct answer. This is common for scales, collections, and composite objects.

### Pattern 2.3: Shared Name Stem

**Signal:** [Positive] — When the Head and Tail share the exact same base name and differ only by their sense number (`_NN_X`), it often indicates a whole-part relationship between different senses of a word (e.g., a plant and its fruit).

**Confidence:** [Medium] — This is a strong heuristic, especially for biological entities, but it's not universally applicable and could misfire on polysemous words with unrelated senses.

**Verification Type:** [Deterministic] — This is a simple string comparison of the entity names before the `_NN_` suffix.

**Verification Query:** Do the Head and Tail entities have the same name, excluding the `_NN_` and subsequent number?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The string preceding `_NN_` in the Head's name is identical to the string preceding `_NN_` in the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__pawpaw_NN_3` for query `__pawpaw_NN_2`): The base name "**pawpaw**" is identical for both. — Hard Negative contrast: The base name of `__soursop_NN_2` is "soursop", which does not match "pawpaw".

**Rationale:** In WordNet-based knowledge graphs, different senses of the same word are distinguished by numbers. A common pattern is for one sense to represent a whole (like a tree, `__pawpaw_NN_2`) and another sense to represent a part of that whole (like its fruit, `__pawpaw_NN_3`).

### Pattern 2.4: Tail is Substance or Content (Exclusion)

**Signal:** [Negative] — The `_has_part` relation is for structural components (meronymy), not the material or substance an object contains. If a Tail is defined as "matter," "substance," or "waste," it is likely content, not a part.

**Confidence:** [High] — This is a reliable way to distinguish structural parts from contents, which is a common source of ambiguity and a key aspect of the `_has_part` relation's semantics.

**Verification Type:** [Semantic] — This requires identifying keywords related to substance or content within the Tail's definition.

**Verification Query:** Does the Tail's definition describe it as non-structural matter, substance, or content?

**Where to Look:** The definition of the Tail entity.

**Accept if:** The definition contains keywords like "matter", "substance", "liquid", "gas", or "content".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__sewerage_NN_1` for query `__sewer_system_NN_1`): "waste **matter** carried away in sewers or drains" — Correct answer contrast: The definition of the correct answer `__sewerage_NN_2` is "a waste **pipe** that carries away sewage or surface water", describing a structural component, not matter.

**Rationale:** This pattern prevents incorrect inferences where a candidate is related to the head by being *contained within* it or *processed by* it, rather than being a structural component of it.

---

## 3. Structural Patterns

N/A

**Rationale:** The provided samples do not exhibit consistent, discriminative structural patterns that can be reliably used at inference time. The most salient structural relationship (a "part of a part" chain) is used to generate hard negatives, but the necessary edges to detect this chain are part of the held-out query set and thus unobservable. The primary signals for this relation are textual and knowledge-based.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Containment

**Signal:** [Positive] — For geographic entities, the `_has_part` relation typically corresponds to physical or administrative containment.

**Confidence:** [High] — This is a very reliable principle within the geographic domain. A feature is part of a region if it is located within it.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general geographic knowledge, is the Tail entity (e.g., a river, city, or smaller region) located within the Head entity (e.g., a state, country, or larger region)?

**Where to Apply:** Apply when Head and Tail entities are identifiable as geographic locations or features from their names or definitions.

**Accept if:** The Tail feature is known to be geographically inside the Head region.

**Concrete Example:**
- For `[Positive]`: Principle: "Rivers, cities, and mountains can be parts of larger administrative or geographical regions like states or countries." — Correct answer type: The `__tombigbee_river_NN_1` is known to flow through the state of Mississippi (`__ms_NN_2`). — Hard Negative contrast: The `__alabama_river_NN_1` is known to be in Alabama, not Mississippi. This knowledge allows for correct discrimination even if definitions were ambiguous.

**Rationale:** This pattern captures the fundamental real-world relationship of geographic meronymy. It is essential for cases where textual definitions are incomplete or when comparing multiple features within the same region, as it provides a ground truth check based on world knowledge.

### Pattern 4.2: Functional Component of a System

**Signal:** [Positive] — For artifacts and systems, a `_has_part` relationship exists if the Tail is a known functional component of the Head.

**Confidence:** [Medium] — This is a strong principle but requires domain knowledge about the function and assembly of objects, which can be subjective or vary by context.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of artifacts, is the Tail entity's type a standard component of the Head entity's type?

**Where to Apply:** Apply when Head and Tail are artifacts, machines, or conceptual systems (like an outfit of clothing), and direct textual evidence is missing.

**Accept if:** The Tail is a type of object that is commonly assembled into or constitutes the Head object.

**Concrete Example:**
- For `[Positive]`: Principle: "An article of clothing can be a component of a named style of dress." — Correct answer type: A `swallowtail` jacket (`__swallowtail_NN_1`) is a defining component of `morning dress` (`__morning_dress_NN_1`). — Hard Negative contrast: A `nightcap` (`__nightcap_NN_2`) is for sleeping and is functionally and temporally inconsistent with "morning dress". A `tuxedo` is a different, complete outfit for evening wear.

**Rationale:** This pattern provides a fallback when textual signals are absent. It relies on understanding the common-sense composition of objects. It correctly identifies that a `swallowtail` is part of `morning dress` while a `tuxedo` is a competing whole, not a part.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always; a Tail definition mentioning the Head is top-tier evidence.        |
| 2    | 2.2        | [Positive] | [High]     | [Deterministic]   | Always; a Head definition mentioning the Tail is top-tier evidence.        |
| 3    | 2.4        | [Negative] | [High]     | [Semantic]        | Always; crucial for excluding "content" candidates.                        |
| 4    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | When textual definitions are uninformative; strong heuristic for some domains. |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | When entities are geographic; provides a ground-truth check.               |
| 6    | 4.2        | [Positive] | [Medium]   | [Semantic]        | When entities are artifacts and textual signals are absent.                |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Rank 1 & 2 (2.1, 2.2):** These are ranked highest because they represent explicit, direct textual evidence of the relationship from the entity definitions themselves. They are the most reliable signals available.
-   **Rank 3 (2.4):** This negative pattern is ranked next because correctly identifying the `_has_part` relation requires distinguishing components from content. It is a high-precision filter that prevents a common type of error.
-   **Rank 4 (2.3):** The shared name stem is a strong but heuristic pattern. It's ranked below direct definitional evidence because it's an indirect signal based on naming conventions rather than explicit semantics.
-   **Rank 5 & 6 (4.1, 4.2):** The General Knowledge patterns are ranked last as they are fallbacks for when observable KG signals are insufficient. Pattern 4.1 (Geographic) is ranked higher because its domain is specific and the containment rule is very rigid. Pattern 4.2 (Functional Component) is the most general and requires the most abstract reasoning, making it the final check.