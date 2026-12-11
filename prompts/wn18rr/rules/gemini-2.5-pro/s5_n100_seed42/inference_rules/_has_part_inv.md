# Relation Analysis: `_has_part_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is a part, component, or member of the Tail entity, which represents the whole.

---

## 2. Textual Patterns

### Pattern 2.1: Head Definition Mentions Tail

**Signal:** [Positive] — The definition of a part often includes the whole to which it belongs for context.

**Confidence:** [High] — This is a direct statement of relationship, though it requires matching the Tail's name or a synonym.

**Verification Type:** [Semantic] — The match may not be literal (e.g., "US Navy" in text vs. entity `__usn_NN_1`).

**Verification Query:** Does the Head's definition contain a name, abbreviation, or descriptive noun phrase that refers to the Tail candidate?

**Where to Look:** The Head's full definition text.

**Accept if:** A noun phrase in the Head's definition matches the Tail's name or a key concept from the Tail's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__usn_NN_1`): The Head `__nawcwpns_NN_1`'s definition is "the principal agency of the United States **Navy** for research and development...". This explicitly mentions "Navy", which corresponds to the Tail `__usn_NN_1` ("the **navy** of the United States of America"). — Hard Negative contrast: The definition of `__nawcwpns_NN_1` does not mention "Air Force" (`__usaf_NN_1`) or "Department of Defense" (`__united_states_department_of_defense_NN_1`).

**Rationale:** This pattern captures explicit part-whole relationships described in the definition of the part (Head). It is a highly reliable indicator.

### Pattern 2.2: Tail Definition Mentions Head

**Signal:** [Positive] — The definition of a whole sometimes enumerates its constituent parts.

**Confidence:** [High] — This is a direct declaration of composition from the perspective of the whole.

**Verification Type:** [Semantic] — The match may be on a conceptual level (e.g., "string theories" for `__string_theory_NN_1`).

**Verification Query:** Does the Tail's definition contain a name, abbreviation, or descriptive noun phrase that refers to the Head entity?

**Where to Look:** The Tail's full definition text.

**Accept if:** A noun phrase in the Tail's definition matches the Head's name or a key concept from the Head's definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__m-theory_NN_1`): The Tail's definition is "(particle physics) a theory that involves an eleven-dimensional universe ... to which all the **string theories** belong". This explicitly contains the Head entity concept `__string_theory_NN_1`. — Hard Negative contrast: The definition of the hard negative `__particle_physics_NN_1` ("the branch of physics that studies subatomic particles...") does not mention "M-theory".

**Rationale:** When the definition of the whole (Tail) explicitly lists the part (Head), it provides very strong, direct evidence for the `_has_part_inv` relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Shared Hypernym

**Signal:** [Positive] — A part and its whole often share the same high-level type or category.

**Confidence:** [Medium] — This pattern indicates semantic proximity and compatibility, but it can sometimes fire for closely related non-answers (e.g., sibling parts).

**Verification Type:** [Deterministic] — This is a direct check for a shared neighbor via a specific edge type.

**Verification Query:** Do the Head and the Tail candidate have at least one common neighbor via an outgoing `_hypernym` edge?

**Where to Check:** The `_hypernym` edges for both the Head and the Tail candidate.

**Accept if:** There exists an entity `X` such that both `(Head, _hypernym, X)` and `(Tail, _hypernym, X)` are present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__m-theory_NN_1`): The Head `__string_theory_NN_1` has `- _hypernym -> \`\_\_theoretical_account_NN_1\``. The Tail `__m-theory_NN_1` also has `- _hypernym -> \`\_\_theoretical_account_NN_1\``. — Hard Negative contrast: The hard negative `__particle_physics_NN_1` has `- _hypernym -> \`\_\_physics_NN_1\``, which is not a hypernym of the Head.

**Rationale:** This pattern suggests that the Head and Tail belong to the same ontological class, which is common for part-whole pairs, especially in organizational or technical domains (e.g., a specific agency and the department it's in are both 'offices' or 'organizations').

### Pattern 3.2: Disqualifying Hypernym Relation

**Signal:** [Negative] — If the Tail is a direct hypernym of the Head, their relationship is class-subclass, not part-whole.

**Confidence:** [High] — The `_hypernym` and `_has_part` relations are fundamentally different and typically mutually exclusive.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, conflicting edge.

**Verification Query:** Is there an existing `_hypernym` edge from the Head to the Tail candidate?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The edge `(Head, _hypernym, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__theoretical_account_NN_1` in Sample 4): The dictionary for the Head `__string_theory_NN_1` contains the edge `- _hypernym -> \`\_\_theoretical_account_NN_1\``. — Correct answer contrast: For the correct answer `__m-theory_NN_1`, no such `_hypernym` edge exists from the Head.

**Rationale:** This pattern identifies cases where the candidate is a category (the "is-a" relation) rather than a whole (the "part-of" relation). Finding this edge is strong evidence to disqualify the candidate for `_has_part_inv`.

### Pattern 3.3: Disqualifying Domain Topic Relation

**Signal:** [Negative] — If the Tail is a domain topic for the Head, this describes a "topic-of" relationship, not a part-whole composition.

**Confidence:** [High] — This is another distinct, typed relation that is generally mutually exclusive with `_has_part_inv`.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, conflicting edge.

**Verification Query:** Is there an existing `_synset_domain_topic_of` edge from the Head to the Tail candidate?

**Where to Check:** The outgoing edges from the Head entity.

**Accept if:** The edge `(Head, _synset_domain_topic_of, Tail)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__particle_physics_NN_1` in Sample 4): The dictionary for the Head `__string_theory_NN_1` contains the edge `- _synset_domain_topic_of -> \`\_\_particle_physics_NN_1\``. — Correct answer contrast: For the correct answer `__m-theory_NN_1`, no such edge exists from the Head.

**Rationale:** The `_synset_domain_topic_of` relation indicates that the Head is a concept studied within the domain of the Tail. This is a distinct semantic relationship from being a component part, making it a reliable negative signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain Congruence

**Signal:** [Positive] — A part and its whole must exist within the same general domain (e.g., both are organizations, both are geographical places, both are abstract theories).

**Confidence:** [Medium] — This is a strong heuristic for establishing plausibility and filtering out unrelated concepts, but it may not distinguish between multiple plausible candidates within the same domain.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on their names and definitions, do the Head and the Tail candidate belong to the same logical domain (e.g., geography, military, physics)?

**Where to Apply:** Entity names and definitions, to infer the domain of each entity.

**Accept if:** The inferred domain of the Head is compatible with the inferred domain of the Tail.

**Concrete Example:**
- For `[Positive]`: Principle: "Organizational units are parts of larger organizations within the same political and historical context." — Correct answer type: In Sample 1, the Head `__gestapo_NN_1` ("police in Nazi Germany") and the correct Tail `__ss_NN_2` ("police force in Nazi Germany") are both organizational entities within the specific domain of "Nazi Germany organizations". — Hard Negative contrast: The hard negative `__nazism_NN_1` is an "ideology", not an organization. An organization can be a part of another organization, but not a part of an ideology, representing a domain mismatch.

**Rationale:** This pattern serves as a crucial sanity check when textual and structural signals are absent. It ensures ontological compatibility, preventing nonsensical pairings like an organization being part of an ideology or a geographical location being part of a physical theory.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Always apply first to disqualify candidates in a conflicting `_hypernym` relation. |
| 2    | 3.3        | [Negative] | [High]     | [Deterministic]   | Apply early to disqualify candidates in a `_synset_domain_topic_of` relation. |
| 3    | 2.2        | [Positive] | [High]     | [Semantic]        | Apply when the Tail's definition explicitly names the Head.                |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when the Head's definition explicitly names the Tail.                |
| 5    | 3.1        | [Positive] | [Medium]   | [Deterministic]   | Use as a strong positive signal when Head and Tail share a hypernym.       |
| 6    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback to check for domain compatibility when other signals are absent. |

**Application order:** Apply patterns top-down. The high-confidence negative patterns (3.2, 3.3) should be used first to prune the candidate list. Then, apply the high-confidence positive textual patterns (2.2, 2.1). If no definitive answer is found, the structural (3.1) and general knowledge (4.1) patterns can provide further evidence.

**Priority rationale:**

- **Rank 1 & 2 (3.2, 3.3):** Negative, deterministic structural patterns are ranked highest because they are highly precise at disqualifying incorrect candidates based on mutually exclusive relationships.
- **Rank 3 & 4 (2.2, 2.1):** Positive textual patterns that find a direct mention of one entity in the other's definition are ranked next. They are extremely strong positive evidence, almost confirming the relationship.
- **Rank 5 (3.1):** The shared hypernym pattern is a reliable structural heuristic but is less precise than a direct textual mention, as it can sometimes match sibling entities. It is ranked below the textual patterns.
- **Rank 6 (4.1):** The General Knowledge pattern is ranked last. It is essential for cases lacking other signals (like Sample 1) but is the most interpretive and least precise, serving as a broad filter for plausibility rather than a sharp discriminator.