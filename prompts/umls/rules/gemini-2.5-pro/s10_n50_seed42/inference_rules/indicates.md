# Relation Analysis: `indicates`

## 1. Basic Properties

**Core Meaning:** The Head is an observable sign, measurement, or factor that suggests the presence or state of the Tail, which is typically an underlying biological or medical condition, process, or entity.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Tail is a Known Indicated Condition

**Signal:** [Positive] — This pattern identifies candidates that are known to be the object of an `indicates` relation, which is a very strong signal.

**Confidence:** [High] — The presence of an `indicates_inv` edge is direct evidence that the entity is the type of concept that can be indicated.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type in the graph.

**Verification Query:** Does the Tail have an outgoing `indicates_inv` edge in its neighbor list?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** The Tail's neighbor list contains at least one edge of type `indicates_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): "- indicates_inv -> `laboratory or test result`" — Hard Negative contrast: The entry for `neoplastic process` shows no outgoing `indicates_inv` edges.

**Rationale:** This pattern identifies entities that are structurally established as "indicatable" conditions within the knowledge graph. While the specific inverse edge for the query is held out, the presence of any `indicates_inv` edge on the candidate shows it belongs to the correct semantic class for a Tail in this relation, making it a high-precision signal.

### Pattern 3.2: Shared Diagnostic Context

**Signal:** [Positive] — This pattern identifies candidates that are already linked to the Head by other semantically related diagnostic or causal relations.

**Confidence:** [Medium] — This pattern has high coverage but can also fire on sophisticated hard negatives. It suggests a strong association but is not as definitive as Pattern 3.1.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edge types between the Head and Tail.

**Verification Query:** Does an edge exist from the Head to the Tail with a relation type from the set {`evaluation_of`, `manifestation_of`, `associated_with`, `causes`, `affects`}?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge exists from the Head to the Tail with one of the specified relation types.

**Concrete Example:**
- For `[Positive]`: Correct answer (`disease or syndrome`): The `laboratory or test result` (Head) has the edge "- evaluation_of -> `disease or syndrome`". — Hard Negative contrast: The hard negative `phenomenon or process` has no such pre-existing diagnostic or causal link from `laboratory or test result`.

**Rationale:** The `indicates` relation often acts as a super-relation for more specific relationships like `manifestation_of` (a sign is a manifestation of a disease) or `evaluation_of` (a test evaluates a function). The presence of these more specific links is strong evidence for the general `indicates` relationship.

### Pattern 3.3: Overly General Tail

**Signal:** [Negative] — This pattern disqualifies candidates that are too abstract to be the specific subject of a diagnostic indicator.

**Confidence:** [High] — Indicators like test results point to concrete conditions, not abstract philosophical categories. This is a reliable exclusion criterion.

**Verification Type:** [Semantic] — It relies on recognizing the names of specific, highly abstract entities.

**Verification Query:** Is the Tail's entity name one of `phenomenon or process` or `human caused phenomenon or process`?

**Where to Check:** The Tail entity's name.

**Accept if:** The Tail's name is an exact match for one of the specified abstract concepts.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`phenomenon or process`): The entity name is "phenomenon or process". — Correct answer contrast: A correct answer like `disease or syndrome` refers to a concrete class of medical conditions, not an abstract concept.

**Rationale:** A specific measurement or factor (`laboratory or test result`, `immunologic factor`) indicates a specific condition or process. Highly abstract entities like `phenomenon or process` lack the specificity required for a meaningful `indicates` relationship in this domain.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tail is a Diagnosable Condition or Entity

**Signal:** [Positive] — This pattern favors candidates that represent concepts of diagnostic interest in a medical or biological context.

**Confidence:** [Medium] — This is a strong semantic filter but requires interpretation. It helps resolve ambiguity when structural signals are inconclusive.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on its name and definition, does the Tail represent a diagnosable medical or biological condition, state, pathogen, or process?

**Where to Apply:** The Tail entity's name and definition, interpreted through the lens of general medical and biological knowledge.

**Accept if:** The Tail is a disease, syndrome, abnormality, dysfunction, injury, pathogen (like a bacterium or virus), or a specific physiological state that is typically measured or diagnosed.

**Concrete Example:**
- For `[Positive]`: Principle: "Indicators point to conditions of interest." — Correct answer type: Entities like `disease or syndrome`, `bacterium` (implying an infection), and `congenital abnormality` are all classic examples of diagnosable conditions. — Hard Negative contrast: An entity like `plant` is not typically a human pathogen and thus is a less likely condition to be indicated by a human `immunologic factor` compared to `bacterium` or `virus`. Similarly, `phenomenon or process` is not a diagnosable condition.

**Rationale:** This pattern captures the core purpose of the `indicates` relation in this domain. An indicator is useful because it points to something we want to diagnose or identify. This principle helps filter out candidates that are contextually irrelevant or too abstract, providing a crucial semantic check when structural patterns are ambiguous.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first; a positive hit is a very strong signal for acceptance. |
| 2    | 3.3        | Negative | High       | Semantic          | Apply early to filter out overly abstract and irrelevant candidates.       |
| 3    | 3.2        | Positive | Medium     | Deterministic     | Apply to find plausible candidates that have a pre-existing related path.  |
| 4    | 4.1        | Positive | Medium     | Semantic          | Apply as a fallback or confirmation when structural signals are ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most precise, deterministic positive signal. An entity that is already the object of an `indicates_inv` relation is structurally confirmed to be the correct type of concept.
- **Pattern 3.3** is ranked second because it is a high-confidence, precise negative filter that can quickly eliminate a class of invalid candidates based on their abstract nature, simplifying the search space.
- **Pattern 3.2** is ranked third because it is a good, high-coverage pattern for identifying plausible candidates, but its precision is lower than 3.1 as it can fire on some hard negatives. It's a strong indicator of association but less definitive than 3.1.
- **Pattern 4.1** is ranked last as it relies on semantic interpretation and domain knowledge. It is the essential fallback to resolve ambiguities left by the structural patterns and to ensure that candidates make sense in the real-world context of medical diagnostics.