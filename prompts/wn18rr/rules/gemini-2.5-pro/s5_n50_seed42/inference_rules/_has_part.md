# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head entity is a whole object, and the Tail entity is a component or constituent part of that whole.

---

## 2. Textual Patterns

### Pattern 2.1: Whole Definition Enumerates Part

**Signal:** [Positive] — The definition of the whole entity explicitly lists its component parts, providing direct evidence for the relationship.

**Confidence:** [High] — A direct mention of the part's name in the whole's definition is one of the strongest possible textual signals.

**Verification Type:** [Deterministic] — This pattern relies on a direct string match (or its plural/morphological variant) in the definition text.

**Verification Query:** Does the Head entity's definition text contain a noun or noun phrase that exactly matches or is a plural form of the Tail entity's name?

**Where to Look:** The `Description` field of the Head entity.

**Accept if:** The Head's description contains the name of the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__i_chronicles_NN_1`): The Head `__paralipomenon_NN_1` has the description "(Old Testament) an obsolete name for the Old Testament books of **I Chronicles and II Chronicles** which were regarded as supplementary to Kings". — Hard Negative contrast: The names of hard negatives like `__ecclesiastes_NN_1` do not appear in the Head's definition.

**Rationale:** This pattern captures cases where the definition of a whole explicitly enumerates its parts. This is common for collections, composite objects, or alternative names for a set of items. When this pattern fires, it is highly reliable.

### Pattern 2.2: Part Definition Mentions Whole's Type

**Signal:** [Positive] — The Tail's definition explicitly states that it is a part of a class of objects to which the Head belongs.

**Confidence:** [High] — This pattern establishes the correct context for the part, linking it directly to the type of the whole.

**Verification Type:** [Semantic] — This requires checking for a hypernym relationship, which is a semantic link, not just a string match.

**Verification Query:** Does the Tail entity's definition contain the name of an entity that is a known hypernym of the Head entity?

**Where to Look:** The `Description` of the Tail entity, and the `_hypernym` neighbors of the Head entity.

**Accept if:** The Tail's description mentions a term `X`, and the Head has a `_hypernym` edge to an entity with the name `X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__suspension_system_NN_1`): The Tail's description is "a mechanical system of springs or shock absorbers connecting the wheels and axles to the chassis of a **wheeled vehicle**". The Head `__railway_car_NN_1` has a neighbor `_hypernym -> \`\_\_wheeled_vehicle_NN_1\``. — Hard Negative contrast: The hard negative `__chassis_NN_3` is described as part of a "motor vehicle", which is not a listed hypernym of `__railway_car_NN_1`.

**Rationale:** This pattern is very effective for physical objects. Definitions of components often specify the type of larger object they belong to. If the head entity is of that type (or a subtype), the relationship is strongly supported.

### Pattern 2.3: Part Definition Mentions Whole

**Signal:** [Positive] — The Tail's definition explicitly mentions the Head entity by name, indicating a direct relationship.

**Confidence:** [Medium] — While a strong signal, this can sometimes point to hard negatives if the part is specific to a subtype or a related but distinct context (e.g., "part of a chair" vs. "part of a rocking chair").

**Verification Type:** [Deterministic] — This pattern checks for a literal string match of the Head's name in the Tail's definition.

**Verification Query:** Does the Tail entity's definition text contain the name of the Head entity?

**Where to Look:** The `Description` field of the Tail entity.

**Accept if:** The Tail's description contains the name of the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__backrest_NN_1`): The Head `__chair_NN_1` has the description "...with a support for the back...". The Tail `__backrest_NN_1` has the description "a support that you can lean against while sitting...". While not a direct name match, the semantic overlap is very high ("support for the back" vs "support"). A more direct example is seen in the hard negative `__stave_NN_3` for query `__chair_NN_1`, whose description is "a crosspiece between the legs of a **chair**". — Hard Negative contrast: The hard negative `__tholepin_NN_1`'s description ("a holder attached to the gunwale of a boat...") does not mention "chair".

**Rationale:** This pattern is the inverse of 2.1. It's highly indicative but ranked with medium confidence because, as seen with `__stave_NN_3`, it can identify parts that are valid but missing from the ground truth or parts of specific subtypes, making it slightly less precise than 2.1 or 2.2.

---

## 3. Structural Patterns

### Pattern 3.1: Part of a Related Whole

**Signal:** [Positive] — The candidate Tail is a known part of another entity that is taxonomically related (e.g., a sibling) to the Head.

**Confidence:** [High] — This "structural analogy" is a strong indicator. If a component fits on a similar type of object, it's very likely to be a valid part for the Head as well.

**Verification Type:** [Semantic] — This pattern requires traversing the graph and interpreting taxonomic relationships (co-hyponyms).

**Verification Query:** Does the Tail have a `_has_part_inv` edge to an entity `X`, where `X` and the Head share a common hypernym?

**Where to Check:** The `_has_part_inv` neighbors of the Tail, and the `_hypernym` neighbors of both the Head and entity `X`.

**Accept if:** There exists a path `Tail -_has_part_inv-> X` and a path `Head -> _hypernym -> Z <- _hypernym <- X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__backrest_NN_1` for head `__chair_NN_1`): The Tail `__backrest_NN_1` has an edge `- _has_part_inv -> \`\_\_car_seat_NN_1\``. The entity `__car_seat_NN_1` has a hypernym `__seat_NN_4`, and the Head `__chair_NN_1` has a hypernym `__seat_NN_3`. Both `__seat_NN_3` and `__seat_NN_4` are themselves hyponyms of `__support_NN_10`, making them siblings in a broader sense. — Hard Negative contrast: The hard negative `__baluster_NN_1` is a part of `__handrail_NN_1`, which has no clear taxonomic relationship to `__chair_NN_1` in the provided data.

**Rationale:** This pattern captures the idea that objects of similar types often share similar parts. It's a powerful inference rule when direct textual evidence is missing.

### Pattern 3.2: Part of a Subtype

**Signal:** [Positive] — The candidate Tail is a known part of a more specific version (a hyponym) of the Head entity.

**Confidence:** [Medium] — This is a strong indicator, but it can be noisy. A part might be specific to the subtype and not applicable to the more general Head concept. However, it's often a valid upward inheritance.

**Verification Type:** [Deterministic] — This pattern checks for a specific two-hop path in the graph.

**Verification Query:** Does the Tail have a `_has_part_inv` edge to an entity `X`, which in turn has a `_hypernym` edge to the Head?

**Where to Check:** The `_has_part_inv` neighbors of the Tail and the `_hypernym_inv` neighbors of the Head.

**Accept if:** There exists an entity `X` such that `Tail -_has_part_inv-> X` and `Head -_hypernym_inv-> X` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: This pattern fires on hard negative `__stave_NN_3` for head `__chair_NN_1`. The Tail `__stave_NN_3` has an edge `- _has_part_inv -> \`\_\_rocking_chair_NN_1\``. The Head `__chair_NN_1` has an edge `- _hypernym_inv -> \`\_\_rocking_chair_NN_1\``. This indicates `__stave_NN_3` is a part of a subtype of `__chair_NN_1`. — Correct answer contrast: The correct answer `__leg_NN_3` is a part of `__table_NN_2` and `__grand_piano_NN_1`, neither of which is a subtype of `__chair_NN_1`. This pattern doesn't fire for the correct answer in this case, but it identifies a very plausible candidate.

**Rationale:** If something is a part of a specific type of chair (like a rocking chair), it's a very strong candidate for being considered a part of a chair in general. While this can lead to "overly specific" candidates being flagged as hard negatives, the structural signal itself is valid and points to a strong relationship.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain Compatibility

**Signal:** [Positive] — The domain or context implied by the Tail's definition is consistent with the Head's domain.

**Confidence:** [Low] — This is a fallback pattern for disambiguation when other signals are weak or conflicting. It requires semantic interpretation of the definitions.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their definitions, do the Head and Tail entities operate in the same domain (e.g., both are furniture, both are anatomical parts, both are vehicle components)?

**Where to Apply:** The `Description` fields of the Head and Tail entities.

**Accept if:** The context provided in the Tail's definition is compatible with the Head. For example, if the Head is a "railway car", a part for a "wheeled vehicle" is compatible, but a part for a "boat" is not.

**Concrete Example:**
- For `[Positive]`: Principle: "Parts and wholes must exist in the same conceptual domain." — Correct answer type: For query (`__railway_car_NN_1`, `_has_part`, ?), the correct answer `__suspension_system_NN_1` is defined for a "wheeled vehicle", a domain that includes railway cars. — Hard Negative contrast: The hard negative `__chassis_NN_3` is defined for a "motor vehicle", a related but distinct domain. The hard negative `__axletree_NN_1` is for a "carriage or wagon". This domain mismatch is a negative signal.

**Rationale:** This pattern acts as a sanity check. Meronymy requires that the part and whole are ontologically compatible. This is useful for filtering out candidates that are functionally similar but belong to a different type of system, a common source of hard negatives in embedding-based models.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a direct name match in the definition is top-tier evidence. |
| 2    | 2.2        | [Positive] | [High]     | [Semantic]        | When the part's definition specifies the type of whole it belongs to.      |
| 3    | 3.1        | [Positive] | [High]     | [Semantic]        | When a candidate is a known part of a taxonomically similar entity.         |
| 4    | 2.3        | [Positive] | [Medium]   | [Deterministic]   | When the part's definition explicitly mentions the whole by name.          |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | When a candidate is a known part of a subtype of the head.                 |
| 6    | 4.1        | [Positive] | [Low]      | [Semantic]        | As a fallback or tie-breaker to ensure domain consistency.                 |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because a direct enumeration of parts in a whole's definition is the most explicit and reliable form of textual evidence.
- **Pattern 2.2 is ranked second** as it also provides explicit contextual evidence from the definition, linking the part to the whole's scientifically or conventionally defined class.
- **Pattern 3.1 is the highest-ranked structural pattern** because reasoning by analogy to sibling entities is a very strong form of inference that is less prone to specificity issues than hyponym-based reasoning.
- **Pattern 2.3 is ranked below the top patterns** because while a direct mention is good, it can sometimes be less precise, pointing to parts of related concepts or subtypes, as seen in the samples.
- **Pattern 3.2 is ranked below 3.1** because inheriting parts from a subtype up to a supertype is a slightly weaker inference than sharing parts among siblings. It generates excellent candidates that are sometimes "too specific" to be considered correct for the general head term.
- **Pattern 4.1 is ranked last** as it is the most general and subjective pattern. It is best used to filter out obviously incorrect candidates or to provide weak confirmatory evidence when other signals are absent.