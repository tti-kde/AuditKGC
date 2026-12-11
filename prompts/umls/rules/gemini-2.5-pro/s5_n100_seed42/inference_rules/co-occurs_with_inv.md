# Relation Analysis: `co-occurs_with_inv`

## 1. Basic Properties

**Core Meaning:** The Head entity is statistically observed to appear in conjunction with the Tail entity, where the relationship is non-causal and often symmetric. Given the `_inv` suffix, this means the Tail entity has a `co-occurs_with` relationship pointing to the Head entity.

---

## 2. Textual Patterns

N/A

**Rationale:** Entity names are high-level concepts (e.g., `disease or syndrome`, `cell function`). While they suggest broad semantic categories, there are no consistent, deterministic textual cues like prefixes, suffixes, or definition keywords that reliably distinguish correct candidates from hard negatives. The core signal is semantic and better captured by General Knowledge or structural patterns.

---

## 3. Structural Patterns

### Pattern 3.1: Disqualifying Direct `co-occurs_with` Edge

**Signal:** [Negative] — The presence of a `co-occurs_with` edge from Head to Tail suggests this pair belongs to the forward relation, which appears to be mutually exclusive with the inverse relation in this dataset's structure.

**Confidence:** [High] — This pattern correctly identifies hard negatives in multiple samples and does not fire on any correct answers, suggesting a systematic data splitting choice.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type.

**Verification Query:** Does a `(Head, co-occurs_with, Tail)` edge exist in the graph?

**Where to Check:** The Head entity's neighbor list for an outgoing `co-occurs_with` edge to the Tail.

**Accept if:** An edge `(Head, co-occurs_with, Tail)` is found.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`anatomical abnormality`): In Sample 2, the Head is `acquired abnormality`. The dictionary entry for `acquired abnormality` shows the edge: `- co-occurs_with -> \`anatomical abnormality\``. — Correct answer contrast: For the correct answer `congenital abnormality`, no `(acquired abnormality, co-occurs_with, congenital abnormality)` edge exists.

**Rationale:** The `co-occurs_with` and `co-occurs_with_inv` relations appear to be treated as distinct and mutually exclusive in the provided samples. If a direct `co-occurs_with` link exists, the candidate is consistently a hard negative for the `co-occurs_with_inv` query. This is the most precise disqualifying signal.

### Pattern 3.2: Hyponym Relationship

**Signal:** [Positive] — This pattern identifies cases where the Tail is a specific type or subtype of the Head, a common pattern for co-occurrence in ontological hierarchies.

**Confidence:** [High] — For the specific cases where it applies (e.g., `finding` and its subtypes), this pattern is perfectly discriminative.

**Verification Type:** [Deterministic] — This is a direct check for the existence of an `isa` edge.

**Verification Query:** Does a `(Tail, isa, Head)` edge exist in the graph?

**Where to Check:** The Tail entity's neighbor list for an outgoing `isa` edge pointing to the Head. (This may appear as an `isa_inv` edge in the Head's neighbor list).

**Accept if:** An edge `(Tail, isa, Head)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`sign or symptom`): In Sample 1, the Head is `finding`. The dictionary entry for `sign or symptom` shows `- isa -> \`finding\``. — Hard Negative contrast: The HN `mental process` does not have an `isa` relationship to `finding`.

**Rationale:** This pattern captures a clear hierarchical relationship. When a general concept (Head) is queried, its specific subtypes (Tails) are strong candidates for co-occurrence, as they represent instances of the general concept. This pattern is highly precise but has low coverage, applying mainly to abstract categorical entities like `finding`.

### Pattern 3.3: Dense Biological Connectivity

**Signal:** [Positive] — A rich set of pre-existing connections between the Head and Tail using various biological/medical relations suggests a strong contextual overlap, which `co-occurs_with` often summarizes.

**Confidence:** [Medium] — This pattern is a good indicator for distinguishing between candidates of the same semantic type, as correct answers tend to have more numerous and varied connections than hard negatives. However, it is a heuristic rather than a binary rule.

**Verification Type:** [Semantic] — It requires counting and interpreting the nature of multiple edges, not just checking for one specific link.

**Verification Query:** Are the Head and Tail connected by multiple distinct relation types from the set {`complicates`, `result_of`, `manifestation_of`, `process_of`, `affects`} and their inverses?

**Where to Check:** The "Existing relations with Head" list provided in the sample data for both correct answers and hard negatives.

**Accept if:** There are two or more distinct relation types (e.g., `result_of` and `complicates`) connecting the Head and Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`congenital abnormality`): In Sample 2, the Head `acquired abnormality` is connected to the Tail `congenital abnormality` via `[complicates, result_of, complicates_inv, result_of_inv]`. — Hard Negative contrast: The HN `physiologic function` is only connected to the Head via `[result_of_inv]`. The greater density and variety of connections for the correct answer is a positive signal.

**Rationale:** The `co-occurs_with` relation often acts as a general statement when more specific relationships (like `result_of`, `complicates`, etc.) are known to exist. A candidate that is already deeply integrated with the Head entity through multiple relevant biological pathways is more likely to be a valid co-occurring entity than one with a single, tenuous link.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Consistency

**Signal:** [Positive] — This pattern leverages the domain knowledge that co-occurrence is most meaningfully reported between concepts of a similar type (e.g., a disease with a disease, a function with a function).

**Confidence:** [Medium] — This is a strong heuristic for filtering out irrelevant candidates but is not sufficient to discriminate between multiple plausible candidates within the same semantic category.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Do the Head and Tail entities represent the same high-level semantic category (e.g., Pathology, Biological Function, Finding)?

**Where to Apply:** The entity names themselves. Categorize them into broad types like "Pathology" (abnormality, disease, syndrome, dysfunction), "Function" (function, process), or "Finding" (finding, result, sign).

**Accept if:** The Head and Tail fall into the same category.

**Concrete Example:**
- For `[Positive]`: Principle: "Pathologies co-occur with other pathologies." — Correct answer type: In Sample 2, the Head `acquired abnormality` (a Pathology) is correctly linked to `disease or syndrome` (also a Pathology). — Hard Negative contrast: The HN `physiologic function` (a Function) is from a different semantic category and is less likely to "co-occur" with a pathology in this manner.

**Rationale:** This pattern acts as a crucial first-pass filter. While structural signals are more precise, this general knowledge principle helps to constrain the search space to semantically plausible candidates. It is especially useful when structural signals are sparse or ambiguous, providing a baseline of semantic relevance.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first. If this fires, the candidate is very likely incorrect. |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply when Head is a high-level categorical concept (e.g., `finding`).     |
| 3    | 3.3        | [Positive] | [Medium]   | [Semantic]        | Apply to distinguish between candidates of the same semantic type.         |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a general filter or when more specific patterns yield no signal.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-confidence, deterministic negative signal that appears to be a systemic feature of the dataset. It immediately disqualifies a specific set of hard negatives.
- **Pattern 3.2** is ranked second because it is also a high-confidence, deterministic pattern. Although its coverage is low, its precision is extremely high for the cases it covers, making it a reliable positive signal when applicable.
- **Pattern 3.3** is ranked third. It is a semantic, positive pattern that generalizes across most samples involving pathologies and functions. It is less precise than the deterministic rules but more discriminative than the broad general knowledge pattern for distinguishing between similar candidates.
- **Pattern 4.1** is ranked last. As a general knowledge pattern, it provides a valuable semantic baseline but has the lowest precision. It is best used as a fallback or a coarse filter when the more specific structural patterns (3.1, 3.2, 3.3) are not decisive.