# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Tail entity is a term whose usage belongs to the domain specified by the Head entity; effectively, the Tail is an instance or example of the concept defined by the Head.

---

## 2. Textual Patterns

### Pattern 2.1: Explicit Definition Match

**Signal:** [Positive] — A direct mention of the Head concept in the Tail's definition is the strongest possible confirmation.

**Confidence:** [High] — This is explicit, definitional evidence linking the Tail to the Head's category.

**Verification Type:** [Deterministic] — This pattern checks for the literal presence of a string in the definition text.

**Verification Query:** Does the Tail's definition contain the name of the Head entity (e.g., "acronym")?

**Where to Look:** The definition text of the Tail entity.

**Accept if:** The Tail's definition contains the base form of the Head entity's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__nimby_NN_1`): "someone who objects to siting something in their own neighborhood but does not object to it being sited elsewhere; an **acronym** for not in my backyard" — Hard Negative contrast: The definition for `__negatron_NN_1` ("an elementary particle with negative charge") does not contain the word "acronym".

**Rationale:** This pattern identifies candidates that are explicitly defined as being members of the Head's category. This is the most direct and reliable form of evidence for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Pre-existing Domain Membership

**Signal:** [Negative] — The presence of an inverse edge indicates the candidate is already a member of a *different* usage domain, making it a less likely fit for the queried domain.

**Confidence:** [Medium] — While a term could belong to multiple domains, in a competitive ranking this signal effectively identifies candidates that belong to other, often contrasting, categories (e.g., `vernacular`, `ethnic_slur`).

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge type in the candidate's neighborhood.

**Verification Query:** Does the Tail have an outgoing `_member_of_domain_usage_inv` edge to any other entity?

**Where to Check:** The neighbor list of the Tail entity.

**Accept if:** The Tail's neighbor list contains one or more edges of the type `_member_of_domain_usage_inv`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__yid_NN_1`): `- _member_of_domain_usage_inv -> \`\_\_ethnic_slur_NN_1\`` — Correct answer contrast: The correct answer `__nimby_NN_1` has no `_member_of_domain_usage_inv` edges in its neighbor list.

**Rationale:** This pattern disfavors candidates that are already strongly associated with a different usage domain. For the query `acronym`, candidates that are already marked as `ethnic_slur` or `vernacular` are unlikely to also be correct, making this a useful negative filter.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Acronym Identification

**Signal:** [Positive] — This pattern provides evidence for candidates that are known acronyms, even if their KG definition is incomplete.

**Confidence:** [Medium] — This relies on external world knowledge which may not be universally known, but is often required when KG data is sparse. It is less certain than an explicit definition.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general or domain-specific knowledge, is the Tail entity's name a known acronym?

**Where to Apply:** The Tail entity's name. This requires applying general knowledge about language and specific knowledge about domains like physics to determine if a word is an acronym.

**Accept if:** The Tail's name is a widely recognized acronym for a longer phrase, even if its definition does not explicitly state this.

**Concrete Example:**
- For `[Positive]`: Principle: "Some terms are acronyms by convention, and this fact is part of general or domain-specific knowledge, even if not recorded in their dictionary definition." — Correct answer type: `__wimp_NN_2`. "WIMP" is a well-known acronym in physics for "Weakly Interacting Massive Particle". — Hard Negative contrast: `__negatron_NN_1`. "Negatron" is a standard scientific term, but it is not an acronym for a longer phrase.

**Rationale:** This pattern compensates for incomplete definitions in the knowledge graph. For the `_member_of_domain_usage` relation with a head like `acronym`, the defining characteristic is often in the word's origin, which may not be captured in a brief definition. This pattern allows the system to use world knowledge to identify correct instances like `wimp` that would otherwise be missed.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a positive hit is a very strong signal for acceptance. |
| 2    | 3.1        | [Negative] | [Medium]   | [Deterministic]   | Apply as a filter to disqualify candidates already in a different domain.  |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when textual and structural signals are absent or weak. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it is the most precise and reliable signal. An explicit mention in the definition is direct, unambiguous evidence.
- **Pattern 3.1 is ranked second** as it provides a strong, deterministic negative signal. It effectively filters out candidates that belong to other, often mutually exclusive, usage domains.
- **Pattern 4.1 is ranked last** because it relies on semantic interpretation and external knowledge, making it less precise than the deterministic patterns. It is crucial for coverage (e.g., finding `wimp`) but should only be used when the higher-precision patterns do not provide a conclusive signal.