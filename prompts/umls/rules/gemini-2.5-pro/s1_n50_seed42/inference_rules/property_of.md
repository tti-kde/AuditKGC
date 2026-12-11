# Relation Analysis: `property_of`

## 1. Basic Properties

**Core Meaning:** The Head entity is an attribute, quality, or characteristic that belongs to or is possessed by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Shared Technical Prefix in Names

**Signal:** [Positive] — A shared technical prefix between the Head (a property) and the Tail (an object) strongly suggests they belong to the same specific domain, making the relationship plausible.

**Confidence:** [High] — In technical domains like biology or chemistry, shared multi-word prefixes like "amino acid" are rarely coincidental and usually indicate a direct functional or compositional relationship.

**Verification Type:** [Deterministic] — This pattern involves a direct string comparison of the initial words in the entity names.

**Verification Query:** "Does the Tail's name start with the same technical noun phrase as the Head's name?"

**Where to Look:** The beginning of the Head and Tail entity names.

**Accept if:** The first one or more words of the Head's name (constituting a technical term) are identical to the first words of the Tail's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid peptide or protein`): Its name begins with "**amino acid**", which exactly matches the beginning of the Head's name, `amino acid sequence`. — Hard Negative contrast: The name `professional or occupational group` does not share this prefix.

**Rationale:** This pattern identifies cases where the property (Head) and the object (Tail) are so closely related that they are named using the same core concept. For `(amino acid sequence, property_of, amino acid peptide or protein)`, the sequence is a defining property of the protein, which is reflected in their names.

### Pattern 2.2: Tail Concept in Head Definition

**Signal:** [Positive] — If the definition of the property (Head) explicitly mentions the type of object (Tail) it applies to, this is strong evidence for the relation.

**Confidence:** [Medium] — This signal is strong when present, but its absence is not conclusive, as definitions may be incomplete. The reliability depends on the quality and specificity of the definition text.

**Verification Type:** [Semantic] — It requires identifying a key concept in the Tail's name and finding a semantic match in the Head's definition text.

**Verification Query:** "Does the Head's definition contain a noun or noun phrase that is also a key component of the Tail's name?"

**Where to Look:** The Head's definition text and the Tail's name.

**Accept if:** A key noun from the Tail's name (e.g., "protein") is present in the Head's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid peptide or protein`): The definition for `amino acid sequence` states it is a "...sequence in mammals located on the C-terminal end of the amino acid structure of a **protein**." The word "protein" is a key part of the Tail's name. — Hard Negative contrast: The definition of `amino acid sequence` does not mention "group," "population," or other concepts from the hard negative names.

**Rationale:** This pattern leverages descriptive text that explains the context of a property. A property's definition will often name the class of objects it belongs to, providing a direct link to the correct Tail entity.

### Pattern 2.3: Tail is a Group Entity

**Signal:** [Negative] — This pattern identifies a clear categorical mismatch, where the Tail is a social or demographic group, which is incompatible with a molecular-level property like the Head.

**Confidence:** [High] — The naming convention "... group" is a reliable indicator of a specific entity type that is ontologically incompatible with having a molecular sequence as a property.

**Verification Type:** [Deterministic] — This is a simple check for a specific suffix in the Tail's name.

**Verification Query:** "Does the Tail's name end with the word 'group'?"

**Where to Look:** The end of the Tail entity's name.

**Accept if:** The Tail's name ends with the suffix " group".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`professional or occupational group`): The name ends with "**group**". — Correct answer contrast: The name `amino acid peptide or protein` does not end with "group".

**Rationale:** This pattern acts as a strong filter by identifying candidates that are of a fundamentally incorrect type. A molecular property like `amino acid sequence` cannot be a property of a `population group` or `professional or occupational group`. The consistent naming of these hard negatives makes this a highly precise disqualifier.

---

## 3. Structural Patterns

### Pattern 3.1: Incompatible Property Type via Inverse Relation

**Signal:** [Negative] — The candidate Tail already has a known property type that is ontologically incompatible with the Head, indicating the candidate belongs to the wrong category of object.

**Confidence:** [High] — The presence of a `property_of_inv` edge points to a known, established property. If this property's type (e.g., `group attribute`) is incompatible with the Head's type (e.g., `molecular sequence`), it's a strong negative signal.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** "Does the Tail have an outgoing `property_of_inv` edge to the entity `group attribute`?"

**Where to Check:** The Tail's list of outgoing edges in the entity dictionary.

**Accept if:** The Tail entity has the edge `property_of_inv -> group attribute`.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`population group`): `- property_of_inv -> \`group attribute\`` — Correct answer contrast: The entity dictionary for `amino acid peptide or protein` does not show an outgoing edge `property_of_inv -> \`group attribute\``.

**Rationale:** This structural pattern reveals the pre-existing classification of a candidate's properties. All the hard negatives are "groups" and their properties are defined as `group attribute`. Since the Head `amino acid sequence` is not a `group attribute`, any candidate with this edge is incorrect.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Ontological Type Compatibility

**Signal:** [Positive] — The relation `property_of` requires the Head to be an attribute that can logically be possessed by the Tail.

**Confidence:** [High] — This principle is fundamental to the meaning of the relation. An attribute can only belong to an entity of a compatible type.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general scientific knowledge, is the Head entity a type of attribute that can plausibly be a property of the Tail entity?"

**Where to Apply:** Entity names and definitions, interpreted through the lens of a domain ontology (e.g., biology, chemistry).

**Accept if:** The Tail is a type of entity that can possess the type of attribute represented by the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "A molecular sequence is an intrinsic property of a polymer-like molecule." — Correct answer type: An `amino acid peptide or protein` is a biological polymer, which is fundamentally defined by its `amino acid sequence`. — Hard Negative contrast: A `population group` is a collection of organisms, not a single molecular entity, and thus cannot have a single, defining `amino acid sequence` as an intrinsic property.

**Rationale:** This pattern captures the core semantic constraint of the `property_of` relation. It serves as a powerful fallback when textual or structural signals are ambiguous or missing. It correctly identifies that a molecular property must belong to a molecular entity, and not a social or demographic one.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Negative] | [High]     | [Deterministic]   | Always apply first as a high-precision filter to eliminate group entities. |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply as a second filter to disqualify entities with known incompatible properties. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply to remaining candidates; a strong positive signal for selection.     |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Use as a confirmation if the Head's definition is specific and mentions the Tail. |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | Use as a fallback or final check based on fundamental domain knowledge.    |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.3** is ranked first because it is a deterministic, name-based filter that is extremely precise and computationally cheap. It immediately disqualifies all hard negatives in the sample.
- **Pattern 3.1** is ranked second. It is also a deterministic, high-precision negative filter, but it requires a graph lookup, which is slightly more costly than a name check. It provides a strong structural reason for disqualification.
- **Pattern 2.1** is the highest-ranked positive pattern. It is deterministic and relies on a strong naming convention signal that is highly indicative of a correct answer.
- **Pattern 2.2** is ranked next. It is also a positive signal but is semantic and relies on the presence and quality of definition text, making it less universally reliable than the deterministic name pattern.
- **Pattern 4.1** is ranked last as it relies on general knowledge. While its logic is fundamental, its application is less automatable and more interpretive than patterns based on direct KG evidence, making it an ideal fallback or semantic sanity check.