# Relation Analysis: `exhibits`

## 1. Basic Properties

**Core Meaning:** The Head entity (an organism or group) displays or performs the Tail entity (a type of behavior).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Contains "behavior"

**Signal:** [Positive] — This is a strong positive signal because the relation `exhibits` is fundamentally about behaviors, and entities representing behaviors are consistently named as such.

**Confidence:** [High] — All correct answers across all samples contain the word "behavior" in their name, and none of the hard negatives do.

**Verification Type:** [Deterministic] — This is a simple, case-sensitive substring match on the entity name.

**Verification Query:** Does the Tail entity's name contain the substring "behavior"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains the substring "behavior".

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): "behavior" — Hard Negative contrast: The name `cell or molecular dysfunction` does not contain the substring "behavior".

**Rationale:** The naming convention for behavior-related entities is very consistent in this dataset. This pattern leverages that convention as a highly precise and reliable signal for identifying correct candidates.

### Pattern 2.2: Tail is a Disease, Dysfunction, or Abnormality

**Signal:** [Negative] — This is a strong negative signal because organisms or groups *have* or *suffer from* diseases and abnormalities; they do not `exhibit` them in the same sense as a behavior.

**Confidence:** [High] — A large number of hard negatives across all samples fall into this category (e.g., `neoplastic process`, `congenital abnormality`), while no correct answers do.

**Verification Type:** [Semantic] — Identifying a medical condition requires interpreting keywords within the entity name or its definition.

**Verification Query:** Does the Tail entity's name or definition indicate it is a disease, syndrome, dysfunction, or abnormality?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail entity name contains keywords such as "disease", "syndrome", "dysfunction", "abnormality", "neoplasm", or "process" (in a pathological context).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell or molecular dysfunction`): "cell or molecular dysfunction" — Correct answer contrast: The name `behavior` and its definition ("range of actions and mannerisms") do not indicate a disease or abnormality.

**Rationale:** This pattern captures a fundamental semantic type mismatch. The relation `exhibits` implies an action or characteristic, whereas diseases and abnormalities are pathological states. Using this as a negative filter effectively prunes a large space of common but incorrect candidates.

### Pattern 2.3: Tail is a Physical Object or Abstract Product

**Signal:** [Negative] — This is a negative signal because organisms `use` objects or `produce` products; they do not `exhibit` them in the context of this relation.

**Confidence:** [High] — This pattern successfully identifies another major class of hard negatives like `drug delivery device`, `regulation or law`, and `manufactured object`, which are clearly not behaviors.

**Verification Type:** [Semantic] — This requires interpreting the entity's name or definition to determine if it's a tangible object or an abstract creation.

**Verification Query:** Does the Tail entity's name or definition identify it as a manufactured object, device, intellectual product, or abstract rule/classification?

**Where to Look:** The Tail entity name and description.

**Accept if:** The Tail entity name contains keywords like "device", "object", "product", "law", "regulation", "classification", or its definition describes it as such.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`drug delivery device`): "drug delivery device" — Correct answer contrast: The name `social behavior` and its definition ("behavior among two or more organisms") do not describe a physical object or abstract product.

**Rationale:** This pattern captures another critical type mismatch. The `exhibits` relation is between an agent and an action, not an agent and a tool or concept. This provides a complementary filter to Pattern 2.2 for eliminating non-behavioral candidates.

---

## 3. Structural Patterns

### Pattern 3.1: Tail has `exhibits_inv` Edge

**Signal:** [Positive] — This is a positive signal because the presence of an `exhibits_inv` edge structurally confirms that the candidate entity is the type of thing that can be exhibited.

**Confidence:** [High] — All correct answers (`behavior`, `individual behavior`, `social behavior`) have `exhibits_inv` edges in their neighbor lists, while none of the provided hard negatives do.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail candidate have at least one outgoing `exhibits_inv` edge in its neighbor list?

**Where to Check:** The Tail candidate's neighbor list.

**Accept if:** The neighbor list for the Tail candidate contains at least one edge of the type `exhibits_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`behavior`): `- exhibits_inv -> \`amphibian\`` — Hard Negative contrast: The neighbor list for `cell or molecular dysfunction` contains no `exhibits_inv` edges.

**Rationale:** This is a powerful structural pattern. An `exhibits_inv` edge is a form of type assertion within the graph, explicitly marking the entity as a valid tail for the `exhibits` relation. Its presence is a very strong indicator of a correct answer.

### Pattern 3.2: Head `performs` Tail

**Signal:** [Positive] — This is a positive signal because the relation `performs` is a semantic near-synonym of `exhibits` in the context of behaviors.

**Confidence:** [Medium] — This pattern identifies several correct answers. It is ranked as Medium because in Sample 2, `(age group, performs, behavior)` exists, but `behavior` is listed as a hard negative, likely because the more specific `individual behavior` is the correct answer. This suggests the signal is strong but may not always point to the most precise answer.

**Verification Type:** [Deterministic] — This is a check for a specific edge between the Head and the Tail candidate.

**Verification Query:** Does an edge `(Head, performs, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains an outgoing `performs` edge to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior` for head `age group`): `- performs -> \`individual behavior\`` — Hard Negative contrast: For the query `(age group, exhibits, ?)`, the hard negative `drug delivery device` has no incoming `performs` edge from `age group`.

**Rationale:** The existence of a `(Head, performs, Tail)` edge indicates a pre-existing, highly relevant relationship. Given the semantic overlap between performing and exhibiting a behavior, this is a strong piece of evidence.

### Pattern 3.3: Head is `associated_with_inv` Tail

**Signal:** [Positive] — This is a positive signal as `associated_with` indicates a strong contextual link between the Head and Tail, making an `exhibits` relationship more plausible.

**Confidence:** [Medium] — This pattern correctly identifies several answers, similar to the `performs` pattern. It is a good indicator but `associated_with` is a more general relation than `performs`, making it slightly less precise.

**Verification Type:** [Deterministic] — This is a check for a specific edge between the Head and the Tail candidate.

**Verification Query:** Does an edge `(Head, associated_with_inv, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list.

**Accept if:** The Head's neighbor list contains an outgoing `associated_with_inv` edge to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`individual behavior` for head `age group`): `- associated_with_inv -> \`individual behavior\`` — Hard Negative contrast: For the query `(age group, exhibits, ?)`, the hard negative `drug delivery device` has no incoming `associated_with_inv` edge from `age group`.

**Rationale:** While not as direct as `performs`, the `associated_with` relation provides evidence of a known connection between the organism/group and the behavior, increasing the likelihood that one exhibits the other.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is an Action or Mannerism

**Signal:** [Positive] — This is a positive signal that captures the core semantic requirement of the `exhibits` relation from a domain knowledge perspective.

**Confidence:** [Medium] — This principle is fundamentally correct, but its application requires interpretation, making it less precise than deterministic textual or structural checks. It serves as a valuable fallback.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity an action, mannerism, or pattern of activity that an organism or group can perform or display?

**Where to Apply:** The Tail entity's name and definition, interpreted through the lens of general knowledge about biology and sociology.

**Accept if:** The Tail can be understood as a volitional, instinctual, or learned activity or pattern of conduct, rather than a passive state, object, or process.

**Concrete Example:**
- For `[Positive]`: Principle: "The `exhibits` relation connects an agent (like an organism or group) to an activity or pattern of conduct they perform." — Correct answer type: "Entities like `behavior` or `social behavior` are patterns of conduct." — Hard Negative contrast: "Entities like `neoplastic process` are pathological states that happen *to* an organism; they are not activities the organism performs."

**Rationale:** This pattern provides a semantic safety net. When an entity represents a behavior but lacks the specific keyword "behavior" in its name or an `exhibits_inv` edge (e.g., a hypothetical entity `nest_building`), this general principle allows for its correct identification. It generalizes beyond the specific examples in the data.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a highly precise signal for correct candidates.        |
| 2    | 3.1        | [Positive] | [High]     | [Deterministic]   | Apply as a primary check; strong structural evidence of the correct type.  |
| 3    | 2.2        | [Negative] | [High]     | [Semantic]        | Apply early to filter out a large class of common hard negatives.          |
| 4    | 2.3        | [Negative] | [High]     | [Semantic]        | Apply early to filter out another major class of hard negatives.           |
| 5    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Use to find strong evidence for candidates that pass initial filters.      |
| 6    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Use as supporting evidence for candidates that pass initial filters.       |
| 7    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a fallback when more precise textual/structural signals are absent. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first because a direct, deterministic keyword match in the name is the most precise and computationally cheapest signal available.
- **Pattern 3.1** is ranked second. It is also a high-confidence, deterministic signal that confirms the entity's type via graph structure, making it nearly as good as the name match.
- **Patterns 2.2 and 2.3** are ranked third and fourth. These high-confidence negative filters are extremely effective at pruning the search space by eliminating large, distinct categories of incorrect answers based on semantic type.
- **Pattern 3.2** is ranked fifth as it checks for a semantically very close relation (`performs`), making it a strong positive indicator, albeit slightly less certain than the top patterns.
- **Pattern 3.3** is ranked sixth. It is similar to 3.2 but uses a more general relation (`associated_with`), providing good supporting evidence but with less precision than `performs`.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it is the most flexible but least precise, serving as a catch-all for cases not covered by the more explicit signals above.