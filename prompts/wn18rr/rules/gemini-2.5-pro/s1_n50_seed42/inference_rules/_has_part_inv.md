# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a geographical or conceptual part of the Tail entity. This is the inverse of a part-whole relationship, where the Tail is the whole (holonym) and the Head is the part (meronym).

---

## 2. Textual Patterns

### Pattern 2.1: Non-Geographical Entity Type

**Signal:** [Negative] — This is a strong signal for disqualification because a geographical feature like a river cannot be a part of a person or a group of people.

**Confidence:** [High] — The semantic distinction between a person and a geographical container is fundamental and unambiguous.

**Verification Type:** [Semantic] — It requires interpreting the definition to identify if the entity is a person or demonym.

**Verification Query:** Does the Tail's definition describe it as a person, native, or inhabitant?

**Where to Look:** The Tail entity's definition text.

**Accept if:** The definition contains phrases like "a native", "an inhabitant", or other clear indicators of a person type.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__belgian_NN_1`): "a native or inhabitant of Belgium" — Correct answer contrast: The definitions for correct answers like `__french_republic_NN_1` ("a republic in western Europe") describe geographical/political entities, not people.

**Rationale:** This pattern enforces a basic ontological constraint. The `_has_part` relation, in this geographical context, requires the whole (the Tail of `_has_part_inv`) to be a location or region that can physically contain the part (the Head). A person cannot contain a river.

---

## 3. Structural Patterns

### Pattern 3.1: Super-Container Identification

**Signal:** [Negative] — This signal indicates the candidate is at the wrong level of granularity, being a container of other valid containers rather than the direct container of the Head.

**Confidence:** [High] — The presence of `_has_part` edges to country-level entities is a strong structural indicator that the candidate is a super-container, like a continent, which is too general for this relation.

**Verification Type:** [Semantic] — This pattern requires interpreting the name of the entity at the end of the `_has_part` edge to determine if it's a country.

**Verification Query:** Does the candidate Tail have an outgoing `_has_part` edge to an entity whose name or definition identifies it as a country, nation, or republic?

**Where to Check:** The outgoing neighbors of the candidate Tail entity.

**Accept if:** The candidate Tail has an edge like `_has_part -> [entity_that_is_a_country]`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__europe_NN_1`): `- _has_part -> \`\_\_french_republic_NN_1\`` — Correct answer contrast: Correct answers like `__french_republic_NN_1` have `_has_part` edges to cities (`__paris_NN_1`), regions (`__normandy_NN_1`), and rivers (`__rhine_river_NN_1`), but not to other countries. This shows they are the correct level of container, not a super-container.

**Rationale:** In part-whole hierarchies, the most immediate container is typically the correct answer. A river is part of a country, and that country is part of a continent. The query seeks the country, not the continent. This pattern identifies candidates that are "one level too high" in the hierarchy by observing that their parts are other countries.

### Pattern 3.2: Incorrect Hypernym Type

**Signal:** [Negative] — This signal provides a structural clue that the candidate is of the wrong ontological type (a person) to be a container for a geographical feature.

**Confidence:** [High] — An entity's hypernym chain is a reliable indicator of its fundamental type. If the type is incompatible with the relation, the candidate can be confidently excluded.

**Verification Type:** [Semantic] — Requires interpreting the name of the hypernym entity to understand its meaning (e.g., that `__european_NN_1` refers to a person-type).

**Verification Query:** Does the candidate Tail have an outgoing `_hypernym` or `_instance_hypernym` edge to an entity that represents a type of person or demonym?

**Where to Check:** The outgoing `_hypernym` or `_instance_hypernym` edges of the candidate Tail.

**Accept if:** The candidate has a hypernym that is a person-type.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__belgian_NN_1`): `- _hypernym -> \`\_\_european_NN_1\`` — Correct answer contrast: A correct answer like `__kingdom_of_belgium_NN_1` has a compatible hypernym: `- _instance_hypernym -> \`\_\_european_nation_NN_1\``. A "nation" can contain a river, whereas a "European" (person) cannot.

**Rationale:** This pattern uses the graph's explicit type hierarchy (`_hypernym` links) to perform a type check. It's a structural complement to the textual definition check in Pattern 2.1 and is highly reliable for disqualifying candidates of a fundamentally incorrect type.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Plausibility

**Signal:** [Positive] — This signal supports a candidate by confirming it meets the basic logical requirements of the relation in the geographic domain.

**Confidence:** [Low] — This is a weak positive signal. While necessary, it is not sufficient for discrimination, as many hard negatives are also plausible geographical containers. Its main value is as a basic sanity check.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on the entity names and definitions, is the Head a geographical feature (e.g., river, mountain) and is the Tail a geographical region (e.g., country, continent, state)?

**Where to Apply:** The names and definitions of the Head and candidate Tail entities.

**Accept if:** The Head is a feature and the Tail is a region that could plausibly contain it.

**Concrete Example:**
- For `[Positive]`: Principle: "Geographical features are located within geographical regions." — Correct answer type: `__french_republic_NN_1` is a country, a type of region that can contain a river like `__meuse_river_NN_1`. — Hard Negative contrast: `__belgian_NN_1` is a person, not a geographical region, so it fails this check. Other hard negatives like `__germany_NN_1` (a country) would pass this check, demonstrating the pattern's low discriminative power.

**Rationale:** This pattern establishes the most basic precondition for the relation to hold. It's a broad filter that helps eliminate categorically incorrect candidates (like people or abstract concepts) when more specific textual or structural signals are unavailable.

### Pattern 4.2: Specificity Principle in Meronymy

**Signal:** [Negative] — This signal disfavors candidates that are valid but overly general containers, based on a common principle in part-whole reasoning.

**Confidence:** [Medium] — This principle is generally reliable in part-whole hierarchies but requires external knowledge of scale and containment that may not be explicit in the graph, making it less precise than a direct structural observation.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of geography, is the candidate Tail a large-scale region (like a continent) that is known to contain other smaller, more specific regions (like countries) that are also plausible candidates?

**Where to Apply:** The general domain knowledge about the entities involved, particularly their relative scale and containment relationships.

**Accept if:** The candidate is a super-container relative to other plausible candidates (e.g., a continent containing countries).

**Concrete Example:**
- For `[Negative]`: Principle: "In part-whole relations, the most direct or immediate container is preferred." — Hard Negative type: `__europe_NN_1` is a continent that contains countries. It is a container, but not the most immediate one for a river that flows through specific countries. — Correct answer contrast: `__french_republic_NN_1` is a country, which is the most common and direct administrative container for a river flowing through it.

**Rationale:** This pattern captures the common-sense preference for granularity in part-whole relations. When asked "what is a finger part of?", "a hand" is a better answer than "a person". Similarly, a river is "part of" a country more directly than it is "part of" a continent. This pattern provides a fallback for Pattern 3.1 when the specific graph structure is not present but the principle of scale still applies.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | -------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 2.1        | Negative | High       | Semantic          | Always apply first. If a candidate's definition identifies it as a person, it is almost certainly wrong.    |
| 2    | 3.2        | Negative | High       | Semantic          | Always apply. A structural check for person-type hypernyms; highly reliable for disqualification.         |
| 3    | 3.1        | Negative | High       | Semantic          | Apply to identify and disqualify overly general "super-containers" like continents.                       |
| 4    | 4.2        | Negative | Medium     | Semantic          | Apply as a general knowledge fallback for Pattern 3.1 if the specific graph structure is missing.        |
| 5    | 4.1        | Positive | Low        | Semantic          | Apply as a final, low-weight check. Confirms basic plausibility but does not strongly discriminate. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (2.1, 3.2, 3.1) are the most discriminative and should be used to filter the candidate list first. A candidate firing any of these is very likely incorrect. The general knowledge patterns serve as fallbacks: 4.2 is a less precise version of 3.1, and 4.1 is a basic sanity check that provides weak positive evidence for any remaining plausible candidates.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** Ranked first for its high precision and reliance on explicit definition text. A textual type mismatch is a definitive disqualifier.
- **Rank 2 (Pattern 3.2):** Ranked just below 2.1 as it is the structural equivalent. It is also highly precise but relies on the existence of a `_hypernym` edge, which may be sparser than definition text.
- **Rank 3 (Pattern 3.1):** Ranked third because it precisely identifies a specific type of hard negative (super-containers) using a reliable graph structure. It is extremely effective when it fires.
- **Rank 4 (Pattern 4.2):** This general knowledge pattern is ranked below its structural counterpart (3.1) because it relies on external knowledge and is therefore less precise and harder to automate, but it captures the same important logic.
- **Rank 5 (Pattern 4.1):** Ranked last because it has the lowest discriminative power. It describes a necessary but not sufficient condition, making it useful only as a weak signal or basic filter.