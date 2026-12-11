# Relation Analysis: `degree_of`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a specific condition or dysfunction which is considered a particular instance or type of the more abstract pathological category represented by the Tail entity.

---

## 2. Textual Patterns

### Pattern 2.1: Peer-level Dysfunction

**Signal:** [Negative] — This signal indicates that the Head and Tail are likely at the same level of abstraction rather than the Tail being a broader category of the Head.

**Confidence:** [Medium] — This is a strong heuristic based on naming conventions in this ontology, but it might not hold universally if "dysfunction" is used at different hierarchical levels elsewhere.

**Verification Type:** [Deterministic] — This is a simple keyword match in the entity names.

**Verification Query:** Does the Head's name contain the word "dysfunction" and does the Tail's name also contain the word "dysfunction"?

**Where to Look:** The entity names of the Head and the Tail.

**Accept if:** The Head entity name contains "dysfunction" AND the Tail entity name contains "dysfunction".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`cell or molecular dysfunction`): The Head is `mental or behavioral dysfunction` and the Tail is `cell or molecular dysfunction`. Both contain "dysfunction". — Correct answer contrast: Correct answers like `pathologic function` or `neoplastic process` do not contain the word "dysfunction".

**Rationale:** The `degree_of` relation implies a relationship between a specific instance and a more general category. If both the Head and Tail are described as a "dysfunction", they are more likely to be peer concepts at a similar level of abstraction, making a `degree_of` relationship inappropriate.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is Not a `degree_of` Hub

**Signal:** [Negative] — This pattern identifies candidates that are not central, abstract categories within the ontology's structure for this relation type.

**Confidence:** [High] — The targets of the `degree_of` relation are consistently major abstract categories that themselves serve as sources for other `degree_of` relations. The absence of this property is a strong disqualifying feature.

**Verification Type:** [Deterministic] — This is a direct check of the existence of a specific edge type in the candidate's neighbor list.

**Verification Query:** Does the Tail entity have zero outgoing `degree_of` edges in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list does not contain any `degree_of -> ...` entries.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`injury or poisoning`): The neighbor list for `injury or poisoning` contains relations like `complicates`, `disrupts`, and `result_of`, but no outgoing `degree_of` edges. — Correct answer contrast: The correct answer `pathologic function` has multiple outgoing `degree_of` edges, such as `- degree_of -> \`disease or syndrome\`` and `- degree_of -> \`neoplastic process\``.

**Rationale:** Entities that serve as valid tails for the `degree_of` relation are abstract concepts that are themselves used to categorize other entities. This is reflected in the graph structure by them having outgoing `degree_of` edges. A candidate lacking this property is likely a more concrete or terminal concept, making it an unsuitable tail.

### Pattern 3.2: `isa` Relationship to a Non-Functional Category

**Signal:** [Negative] — This pattern prevents the `degree_of` relation from being used for a primary classification (`isa`) when the parent category is not an abstract function or process.

**Confidence:** [High] — This pattern precisely resolves the most difficult ambiguity in the sample data, distinguishing between two `isa` parents of the Head, one of which is a correct answer and one a hard negative.

**Verification Type:** [Deterministic] — This pattern is based on a verifiable graph edge and a keyword check on the entity name.

**Verification Query:** Does an `isa` edge exist from the Head to the Tail, AND does the Tail's name NOT contain the substring "function" or "process"?

**Where to Check:** The Head's neighbor list for an `isa` edge to the Tail, and the Tail's entity name.

**Accept if:** The Head's neighbor list contains `isa -> [Tail]` AND the Tail's name does not contain "function" and does not contain "process".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`disease or syndrome`): The Head `mental or behavioral dysfunction` has an edge `- isa -> \`disease or syndrome\``. The name "disease or syndrome" does not contain "function" or "process", so the pattern fires. — Correct answer contrast: The correct answer `pathologic function` also has an `isa` link from the Head (`- isa -> \`pathologic function\``), but its name contains "function", so the pattern does not fire.

**Rationale:** In this ontology, the `degree_of` relation is used to connect a condition to an abstract functional or process-based category. The `isa` relation is used for primary classification. This pattern identifies cases where a candidate is a primary parent (`isa` link exists) but is a classificatory category (like `disease or syndrome`) rather than a functional one, making the `degree_of` relation inappropriate.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.2        | [Negative] | [High]     | [Deterministic]   | Apply first to check for `isa` parents that are not abstract functional categories. Solves the hardest cases. |
| 2    | 3.1        | [Negative] | [High]     | [Deterministic]   | Apply to filter out candidates that are not abstract hubs in the `degree_of` network.                     |
| 3    | 2.1        | [Negative] | [Medium]   | [Deterministic]   | Apply as a heuristic to filter out candidates that appear to be at the same abstraction level as the Head.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.2 is ranked first** because it is the most precise. It resolves the most subtle and challenging ambiguity in the provided samples (distinguishing `disease or syndrome` from `pathologic function`), which share a very similar structural relationship to the head entity. Its high precision makes it the most valuable rule.
- **Pattern 3.1 is ranked second** because it is a high-confidence structural filter with broad applicability. It correctly identifies and excludes several hard negatives that are clearly not the right type of abstract category, making it a powerful and reliable rule for pruning the candidate space.
- **Pattern 2.1 is ranked third** as it provides a useful heuristic for cases not covered by the structural patterns. It relies on naming conventions, which is less robust than graph structure, but effectively handles the case of peer-level concepts (`dysfunction` to `dysfunction`), justifying its inclusion as a final check.