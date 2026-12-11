# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The Head and Tail are verbs that belong to the same semantic group, representing very similar actions or states, and are often near-synonyms.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Core Definition Verb

**Signal:** [Positive] — Sharing a fundamental action verb in the primary definition indicates a strong semantic overlap.

**Confidence:** [High] — This pattern was perfectly discriminative in the sample, identifying a shared conceptual root between the correct answer and the head, which was absent in all hard negatives.

**Verification Type:** [Semantic] — This requires identifying and comparing the core verbs in the definition phrases, which is an act of interpretation.

**Verification Query:** Do the definitions of the Head and the Tail entity share a key functional verb (e.g., "have", "possess") that describes their core meaning?

**Where to Look:** The first clause of the entity description, before the example sentences.

**Accept if:** The primary definition of the Head and the Tail contain the same core verb.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__take_VB_30`): "have with oneself..." — The Head entity `__carry_VB_21` has the definition "have or possess something abstract...". Both share the core verb "have". — Hard Negative contrast: The definition for `__bear_VB_4` is "move while holding up or supporting...", which does not share a core verb with the Head's definition.

**Rationale:** Verbs grouped together often share a fundamental underlying concept. When this concept is explicitly stated as the same core verb (like "have") in their respective definitions, it's a very strong signal of a valid `_verb_group` relationship.

### Pattern 2.2: Definition Cross-Reference

**Signal:** [Positive] — When one verb's definition uses another verb as an example or explanation, they are almost always semantically related.

**Confidence:** [Medium] — This is a strong indicator of semantic proximity, but the sample data shows it can occasionally fire on a hard negative (`__tug_VB_4`), suggesting the context of the reference matters.

**Verification Type:** [Semantic] — This pattern relies on finding the base form of the Head's name within the Tail's definition text, which requires lexical understanding.

**Verification Query:** Does the Tail's definition text or example sentences contain the base verb name of the Head entity?

**Where to Look:** The full definition and example sentences of the Tail entity.

**Accept if:** The Tail's definition contains the base verb of the Head entity's name (e.g., finding "carry" in the definition of a candidate for `__carry_VB_21`).

**Concrete Example:**
- For `[Positive]`: Correct answer (`__take_VB_30`): "[...] 'I always carry money' [...]" — Hard Negative contrast: The definition for `__bear_VB_4` ("move while holding up or supporting...") does not contain the word "carry".

**Rationale:** The inclusion of the Head's base verb in the Tail's definition explicitly links their meanings, suggesting they can be used in similar contexts or that one helps define the other. This is a common way lexicographers group related terms.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Derivationally Related Noun

**Signal:** [Positive] — Sharing a derived noun form indicates that both verbs can be nominalized in the same way, pointing to a shared underlying concept.

**Confidence:** [High] — This pattern was perfectly discriminative in the provided sample, uniquely identifying the correct answer and being absent for all hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for a common neighbor connected by a specific edge type, which is a binary condition.

**Verification Query:** Do the Head and the Tail entity share a common neighbor via the `_derivationally_related_form` relation?

**Where to Check:** The neighbor lists of the Head and Tail entities for common nodes connected by the `_derivationally_related_form` edge.

**Accept if:** There exists an entity `N` such that the graph contains both `(Head, _derivationally_related_form, N)` and `(Tail, _derivationally_related_form, N)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__take_VB_30`): `- _derivationally_related_form -> \`\_\_carry_NN_1\`` (The Head `__carry_VB_21` also has the edge `- _derivationally_related_form -> \`\_\_carry_NN_1\``) — Hard Negative contrast: The entity `__bear_VB_4` does not have an edge to `__carry_NN_1`; its `_derivationally_related_form` neighbors are `__pallbearer_NN_1` and `__toter_NN_1`.

**Rationale:** If two different verbs can be transformed into the same noun, it implies that the actions they represent can result in or be described by the same nominal concept. This structural link is a strong proxy for the semantic similarity required for a `_verb_group`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Fine-Grained Semantic Similarity

**Signal:** [Positive] — This is the fundamental principle of the relation; verbs are grouped by the similarity of their specific senses.

**Confidence:** [Low] — While this is the core truth of the relation, it is difficult to automate reliably and serves as a fallback when more concrete signals are absent. Its confidence is low due to its subjectivity and reliance on nuanced understanding.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general linguistic knowledge, are the specific verb senses described by the Head and Tail definitions semantically close enough to be interchangeable in some contexts?

**Where to Apply:** The entity definitions, considering their full meaning including abstractness, concreteness, and typical usage contexts.

**Accept if:** The specific sense of the Head verb (e.g., abstract possession) is semantically very close to the specific sense of the Tail verb.

**Concrete Example:**
- For `[Positive]`: Principle: "Verb groups cluster verbs with closely related, fine-grained senses." — Correct answer type: The sense of "carry" as abstract possession (`__carry_VB_21`: "I carry her image in my mind's eye") is semantically close to the sense of "take" as having something with oneself (`__take_VB_30`: "I always carry money"). Both relate to personal possession. — Hard Negative contrast: Other senses of "carry", such as bearing responsibility (`__carry_VB_5`), producing a crop (`__carry_VB_31`), or transmitting a message (`__carry_VB_17`), belong to different semantic domains and are not interchangeable with abstract possession.

**Rationale:** This pattern captures the essential linguistic basis for the `_verb_group` relation. It is necessary for cases where explicit textual or structural clues are missing. It acts as a final check based on world knowledge about language, ensuring that the inferred relationship is semantically plausible even if not explicitly supported by graph structure or definition keywords.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal                | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | --------------------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive]            | [High]     | [Deterministic]   | Always apply first. A positive hit is a very strong indicator of a match.  |
| 2    | 2.1        | [Positive]            | [High]     | [Semantic]        | Apply when Pattern 3.1 does not fire. Strong signal based on definition.   |
| 3    | 2.2        | [Positive]            | [Medium]   | [Semantic]        | Use as a confirmatory signal or when higher-ranked patterns are absent.    |
| 4    | 4.1        | [Positive]            | [Low]      | [Semantic]        | Fallback reasoning when all other concrete textual/structural signals fail. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, structural pattern that was perfectly precise in the sample data. Such structural evidence is typically less ambiguous than textual evidence.
- **Pattern 2.1** is ranked second. It is also highly precise and relies on the core meaning expressed in the definition, making it a very strong semantic signal, second only to the unambiguous structural link.
- **Pattern 2.2** is ranked third because, while it provides a good signal, it was shown to be less precise than the top two patterns by firing on a hard negative. It is useful but requires more caution.
- **Pattern 4.1** is ranked last as it represents the general, non-codified principle of the relation. It is essential for human-level understanding but is the least reliable for automated systems due to its subjectivity, making it a pattern of last resort.