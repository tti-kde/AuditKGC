# Relation Analysis: `carries_out`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically an organization, performs, is responsible for, or facilitates the Tail entity, which is a type of activity, procedure, or technique.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Activity, Procedure, or Technique by Name

**Signal:** [Positive] — This pattern identifies candidates that are semantically typed as actions or processes, which are appropriate objects for the `carries_out` relation.

**Confidence:** [High] — The naming convention is highly consistent across all correct answers and effectively filters out entities of the wrong semantic type.

**Verification Type:** [Deterministic] — This is a simple check for a literal suffix in the entity's name.

**Verification Query:** Does the Tail entity's name end with the substring "activity", "procedure", or "technique"?

**Where to Look:** The name of the Tail entity.

**Accept if:** The Tail entity name ends with "activity", "procedure", or "technique".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): "health care activity" — Hard Negative contrast: The name of `geographic area` does not end in one of the required suffixes.

**Rationale:** Organizations carry out actions. Entity names ending in suffixes like "activity", "procedure", or "technique" explicitly label them as actions. This pattern serves as a powerful and reliable type filter based on naming conventions. It correctly includes all correct answers and excludes obviously incorrect candidates like `geographic area` and `event`.

---

## 3. Structural Patterns

### Pattern 3.1: Head is the Location of the Tail Activity

**Signal:** [Positive] — An activity being located at an organization is a strong proxy for the organization carrying out that activity.

**Confidence:** [High] — This structural relationship is a very strong indicator of a close functional connection, though it is not present for all correct answers.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, observable edge in the graph.

**Verification Query:** Does a `(Head, location_of, Tail)` edge exist in the graph?

**Where to Check:** The outgoing edges from the Head entity in the Entity Dictionary.

**Accept if:** The Head entity has an outgoing `location_of` edge to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`educational activity`): The `professional society` entity has the edge `- location_of -> \`\_\_educational activity\``. — Hard Negative contrast: The `laboratory procedure` entity is a Hard Negative and does not have an incoming `location_of` edge from `professional society`.

**Rationale:** If a `professional society` is defined as the `location_of` an activity, it implies a direct hosting or organizational role, which is semantically very close to `carries_out`. This pattern identifies 5 of the 6 correct answers, showing high precision.

### Pattern 3.2: Tail is Carried Out by the Head's General Type

**Signal:** [Positive] — This pattern confirms that the Tail activity is of a type known to be performed by the Head's class of entity (e.g., organizations).

**Confidence:** [High] — This pattern generalizes the relationship by checking against the Head's hypernym, providing a robust type-compatibility check.

**Verification Type:** [Semantic] — It requires a two-hop check involving an `isa` relationship, which is a semantic inference.

**Verification Query:** Does the Tail have a `carries_out_inv` edge to an entity `X`, where the Head also has an `isa` edge to `X`?

**Where to Check:** The `carries_out_inv` neighbors of the Tail and the `isa` neighbors of the Head.

**Accept if:** There exists an entity `X` such that `(Tail, carries_out_inv, X)` and `(Head, isa, X)` are both present in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): `health care activity` has `- carries_out_inv -> \`\_\_organization\`` and the Head `professional society` has `- isa -> \`\_\_organization\``. — Hard Negative contrast: `geographic area` has no outgoing `carries_out_inv` edges, so the condition cannot be met.

**Rationale:** This pattern verifies that the Tail activity is appropriate for the Head's ontological type. A `professional society` is an `organization`, and all correct answers are activities that can be carried out by an `organization`. This effectively filters out candidates that are not activities or are not associated with organizations.

### Pattern 3.3: Overly General Candidate

**Signal:** [Negative] — This pattern identifies and excludes candidates that are too general or abstract to be a specific answer.

**Confidence:** [High] — When a more specific hyponym is a correct answer, the hypernym is often an incorrect, overly broad choice.

**Verification Type:** [Semantic] — This pattern requires reasoning about the `isa` hierarchy relative to other potential answers.

**Verification Query:** Does the Tail have an `isa_inv` edge to another entity that is a correct or plausible candidate for this same query?

**Where to Check:** The `isa_inv` neighbors of the Tail candidate.

**Accept if:** The Tail is a hypernym of another entity that is a known correct answer or a plausible candidate (e.g., one that passes Pattern 2.1).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`event`): `- isa_inv -> \`\_\_educational activity\``, where `educational activity` is a correct answer. This shows `event` is too general. — Correct answer contrast: `educational activity` is not a hypernym of any other correct answer, so this negative pattern does not fire on it.

**Rationale:** The relation `carries_out` appears to favor a certain level of specificity. Broad categories like `event` or `research activity` (which is a hypernym of the correct `molecular biology research technique`) are marked as Hard Negatives, suggesting that the relation requires a more granular description of the activity when available.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Organizational vs. Individual Activity

**Signal:** [Positive] — This pattern favors activities that are performed by an organization as a collective entity.

**Confidence:** [Medium] — This distinction requires domain knowledge and is subjective, but it is crucial for resolving ambiguity between very similar candidates.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail an activity that is typically performed by an organization as a collective, rather than primarily by its individual members?

**Where to Apply:** Apply this reasoning to Tail candidates that are activities or procedures, especially when trying to distinguish between closely related options like different types of procedures.

**Accept if:** The Tail describes a strategic, regulatory, educational, or large-scale programmatic function appropriate for an organization, rather than a discrete task performed by an individual professional.

**Concrete Example:**
- For `[Positive]`: Principle: "Organizations 'carry out' activities that reflect their collective mission, while their members perform individual professional tasks." — Correct answer type: `educational activity` (e.g., organizing a conference) is a collective function of a professional society. — Hard Negative contrast: `diagnostic procedure` is a task performed by an individual member (a doctor) on a specific patient, not an activity of the society as a whole.

**Rationale:** This pattern captures the semantic nuance of `carries_out` for organizational heads. A `professional society` as a corporate body can set standards, run educational programs, or organize large-scale preventive campaigns. It does not, however, perform a `diagnostic procedure` on a patient; its members do. This explains why `educational activity` and `therapeutic or preventive procedure` (e.g., a society-organized blood drive) are correct, while `diagnostic procedure` is not.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal      | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ----------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.3        | [Negative]  | [High]     | [Semantic]        | Apply first to filter out overly general candidates that are hypernyms of other plausible answers.        |
| 2    | 3.1        | [Positive]  | [High]     | [Deterministic]   | Apply to find candidates with a direct `location_of` link from the Head, a very strong positive signal.   |
| 3    | 3.2        | [Positive]  | [High]     | [Semantic]        | Use as a strong type-compatibility check to ensure the Tail is appropriate for the Head's class.        |
| 4    | 2.1        | [Positive]  | [High]     | [Deterministic]   | Use as a broad filter to ensure the Tail is named as an activity, procedure, or technique.              |
| 5    | 4.1        | [Positive]  | [Medium]   | [Semantic]        | Apply as a final tie-breaker for fine-grained distinctions between otherwise plausible activity candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.3** is ranked first because it is a high-precision negative filter. Eliminating candidates that are provably too general is an efficient first step.
- **Pattern 3.1** is ranked second because the existence of a `location_of` edge is a direct, explicit, and highly reliable piece of structural evidence connecting the specific Head and Tail entities.
- **Pattern 3.2** is ranked third. It is a powerful structural check on semantic compatibility, more robust than surface-level name matching, ensuring the fundamental types are aligned.
- **Pattern 2.1** is ranked fourth. While highly effective in this case, it relies on a naming convention which is generally less robust than structural graph properties. It serves as an excellent broad filter.
- **Pattern 4.1** is ranked last because it relies on subjective, external domain knowledge. It is essential for resolving the most subtle ambiguities that other patterns cannot distinguish (e.g., `diagnostic procedure` vs. `therapeutic procedure`), but it should only be used after all observable textual and structural signals have been considered.