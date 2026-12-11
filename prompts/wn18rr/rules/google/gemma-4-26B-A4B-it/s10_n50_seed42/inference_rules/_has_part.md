# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head is a whole, container, system, or set, and the Tail is a constituent component, individual member, or specific value belonging to it.

---

## 2. Textual Patterns

### Pattern 2.1: Definition-Based Linkage

**Signal:** [Positive] — If the Head's definition explicitly references the Tail's name or its specific identity/category, it is a strong indicator of a part-whole relationship.

**Confidence:** [High] — When a definition explicitly names its constituents (as in the case of books in a set or islands in a group), it is a nearly deterministic signal for `_has_part`.

**Verification Type:** [Semantic] — Requires interpreting whether the description of the Head logically encompasses the identity of the Tail.

**Verification Query:** Does the Head's definition contain a noun phrase that refers to the Tail or the specific class of entities to which the Tail belongs?

**Where to Look:** Examine the `Description` field of the Head entity.

**Accept if:** The Head's description uses language such as "consisting of," "includes," "comprised of," or explicitly names the entities that constitute the Head.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__i_chronicles_NN_1`): "the first of two Old Testament books... [in] `__paralipomenon_NN_1`" (contextually) — Hard Negative contrast: `__ecclesiastes_NN_1`: The definition of `__paralipomenon_NN_1` does not mention `ecclesiastes`.
- For `[Positive]`: Correct answer (`__rodhos_NN_1`): "...the largest of the `__dodecanese_NN_1`..." — Hard Negative contrast: `__khios_NN_1`: The definition of `__dodecanese_NN_1` does not explicitly name `khios`.

**Rationale:** In many structured datasets, the "whole" is defined by listing its "parts." This is particularly common in geographical groups, literary collections, and complex mechanical systems.

---

## 3. Structural Patterns

### Pattern 3.1: Directness Constraint (Avoid N-hop Components)

**Signal:** [Negative] — A candidate that is a part of an existing part of the Head (an indirect or "grand-part") is often incorrect for a direct `_has_part` query.

**Confidence:** [Medium] — While technically parts of the whole, KGs often distinguish between primary components and secondary sub-components.

**Verification Type:** [Deterministic] — Can be verified by checking if the candidate is reachable via a path of length 2 through the `_has_part` relation.

**Verification Query:** Is the Candidate a part of an entity that is already identified as a part of the Head?

**Where to Check:** Check the `Neighbors` of the Head and then the `Neighbors` of those neighbors for the candidate.

**Accept if:** The Candidate is found in the neighbor list of a neighbor of the Head via the `_has_part_inv` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__jaw_NN_3`): `- _has_part_inv -> __chuck_NN_3` where `__chuck_NN_3` is a neighbor of `__lathe_NN_1` via `- _has_part -> __chuck_NN_3`. — Correct answer contrast: `__handwheel_NN_2` is a direct neighbor of `__lathe_NN_1`.

**Rationale:** This pattern prevents the system from traversing too deep into a hierarchy and selecting a sub-component when a primary component is required.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Meronymic Type Compatibility

**Signal:** [Positive] — The Tail's ontological type must be compatible with the "part" role defined by the Head's type.

**Confidence:** [High] — The nature of the "part" changes predictably based on the "whole": scales contain values, bones contain processes, machines contain components, and sets contain members.

**Verification Type:** [Semantic] — Requires reasoning about whether the candidate's entity type logically functions as a constituent of the head's entity type.

**Verification Query:** Is the candidate an entity type that can logically serve as a component, member, or value of the head's entity type?

**Where to Apply:** Consider the semantic category of the Head (e.g., Scale, Anatomy, Collection) and compare it to the category of the Tail.

**Accept if:** The relationship follows a recognized meronymic pattern:
- Scale $\rightarrow$ Discrete Level/Value
- Anatomical Structure $\rightarrow$ Biological Process/Feature
- Collection $\rightarrow$ Individual Member
- Machine $\rightarrow$ Functional Component

**Concrete Example:**
- For `[Positive]`: Principle: "A measurement scale consists of discrete levels or states." — Correct answer type: `__fresh_breeze_NN_1` is a valid level on the `__wind_scale_NN_1`. — Hard Negative contrast: `__storminess_NN_1` is a qualitative state/property, not a discrete unit on the scale.

**Rationale:** This pattern captures the functional essence of the `_has_part` relation across diverse domains where textual or structural signals may be missing.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2.1 | [Positive] | [High] | [Semantic] | Use first; if the Head's definition explicitly lists the Tail, it is the most reliable signal. |
| 2 | 3.1 | [Negative] | [Medium] | [Deterministic] | Use to disqualify candidates that are "parts of parts" (indirect components). |
| 3 | 4.1 | [Positive] | [High] | [Semantic] | Use as a fallback to ensure the candidate's type is logically a constituent of the head. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**
- **2.1** is ranked first because explicit definition linkage is a highly precise, direct piece of evidence.
- **3.1** is ranked second because it serves as a powerful filter to remove structurally adjacent but conceptually incorrect "grand-parts."
- **4.1** is ranked third because while highly reliable, it is a broad semantic principle used to validate the feasibility of a candidate when direct text or structure is insufficient.