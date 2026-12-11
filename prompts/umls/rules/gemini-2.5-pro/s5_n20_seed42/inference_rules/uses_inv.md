# Relation Analysis: `uses_inv`

## 1. Basic Properties

**Core Meaning:** The relationship `(Head, uses_inv, Tail)` means that the Tail entity uses, employs, or applies the Head entity. The Tail is typically an activity, procedure, or group, while the Head is a tool, substance, or concept.

---

## 2. Textual Patterns

### Pattern 2.1: Research/Lab Keyword Exclusion

**Signal:** [Negative] — The presence of specific keywords indicates a research or laboratory context, which appears to be outside the scope of the `uses` relation in this knowledge graph, making the candidate less likely.

**Confidence:** [High] — This pattern is highly reliable as candidates with these keywords are consistently hard negatives across multiple sample cases.

**Verification Type:** [Deterministic] — The check is for the literal presence of specific keywords in the entity name.

**Verification Query:** Does the Tail's name contain the substring "research", "laboratory", or "molecular biology"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`laboratory procedure`): "laboratory procedure" — Correct answer contrast: The correct answer `diagnostic procedure` for the same query (`pharmacologic substance`, `uses_inv`, ?) does not contain any of the disqualifying keywords.

**Rationale:** The `uses` relation in this biomedical context appears to be scoped to clinical or direct application settings. Activities or techniques explicitly labeled as "research", "laboratory", or "molecular biology" fall into a different domain (basic science) and are consistently incorrect, even if they semantically "use" the Head entity in a broader sense.

### Pattern 2.2: Head-Tail Semantic Alignment

**Signal:** [Positive] — A match in the stated purpose between the Head (tool) and Tail (user/activity) indicates a valid functional relationship.

**Confidence:** [Medium] — This pattern requires semantic interpretation, but when a clear alignment of purpose is found (e.g., a therapeutic tool used by a therapeutic procedure), it is a strong signal.

**Verification Type:** [Semantic] — This requires interpreting the purpose described in definitions, not just matching keywords.

**Verification Query:** Does the Head's definition describe a specific purpose (e.g., "therapeutic", "diagnostic"), and does the Tail's name or definition describe a compatible activity?

**Where to Look:** The Head's definition and the Tail's name and definition.

**Accept if:** A keyword or phrase describing the Head's function in its definition is semantically aligned with the function described by the Tail's name or definition.

**Concrete Example:**
- For `[Positive]`: Correct answer (`therapeutic or preventive procedure`): The Head `drug delivery device` has a definition including "...achieve its desired **therapeutic** effect." The Tail's name is "**therapeutic** or preventive procedure", showing a clear alignment of purpose. — Hard Negative contrast: For the same query, the hard negative `diagnostic procedure` is less aligned, as the Head's purpose is explicitly "therapeutic", not "diagnostic".

**Rationale:** An entity that performs an action (`Tail`) is likely to `use` a tool (`Head`) that is designed for that specific action. This pattern captures the functional compatibility between the user and the used object.

---

## 3. Structural Patterns

### Pattern 3.1: `produces_inv` Path

**Signal:** [Positive] — The existence of this path suggests a strong, complementary relationship where the entity that creates or defines the Head is also a primary user.

**Confidence:** [High] — This structural path is present for a large majority of correct answers in the sample cases where the Tail is a group, and absent for the hard negatives.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the edge `(Head, produces_inv, Tail)` exist in the knowledge graph?

**Where to Check:** The neighbor list of the Head entity for an outgoing `produces_inv` edge pointing to the Tail candidate.

**Accept if:** The edge `(Head, produces_inv, Tail)` is found.

**Concrete Example:**
- For `[Positive]`: Correct answer (`patient or disabled group`): For the query `(classification, uses_inv, ?)`, the entity dictionary for `classification` shows the edge: `- produces_inv -> \`\_\_patient or disabled group\`` — Hard Negative contrast: The hard negative `diagnostic procedure` is not a neighbor of `classification` via the `produces_inv` relation.

**Rationale:** This pattern represents the logical chain `(Tail, produces, Head)`. It appears frequently when the Tail is a group and the Head is a concept or object. The group that "produces" (e.g., defines, is the subject of) the Head is very likely to also be a "user" of it.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Clinical Application Scope

**Signal:** [Positive] — This pattern favors candidates that represent a direct, real-world application of the Head entity, which aligns with the apparent scope of the `uses` relation.

**Confidence:** [Medium] — This relies on domain knowledge to distinguish between clinical and non-clinical contexts, but it provides a robust way to handle cases where simple keyword matching is insufficient.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, does the Tail represent a clinical or in-vivo application (e.g., a procedure on a patient, a diet) rather than a purely laboratory or basic research activity?

**Where to Apply:** The names and definitions of the Head and Tail entities, interpreted through the lens of biomedical domain knowledge.

**Accept if:** The interaction described by `(Tail, uses, Head)` corresponds to a clinical, diagnostic, or therapeutic application on a whole organism, not an in-vitro or purely analytical one.

**Concrete Example:**
- For `[Positive]`: Principle: "The `uses` relation prioritizes clinical or in-vivo applications." — Correct answer type: A `therapeutic or preventive procedure` using `food` (as in a prescribed diet for a patient) is a direct clinical application. — Hard Negative contrast: A `laboratory procedure` might use `food` as a component in a culture medium, which is an in-vitro laboratory context, not the type of clinical "use" this relation seems to capture.

**Rationale:** This pattern generalizes the observation from Pattern 2.1. It provides a guiding principle for why certain candidates are preferred, explaining that the `uses` relation in this KG is not generic but is scoped to a specific type of application (clinical/in-vivo). This helps resolve ambiguity when both a clinical procedure and a lab procedure could plausibly "use" the Head.

### Pattern 4.2: Abstract Concept User

**Signal:** [Positive] — This pattern identifies the appropriate type of "user" for non-physical Head entities.

**Confidence:** [Medium] — This is a reliable principle for a specific class of Head entities (abstract concepts) and helps explain why procedures are not valid users in this context.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is an abstract concept or methodology (like a classification system), is the Tail an agent (like a person or group) that would apply it or be the subject of its application?

**Where to Apply:** The entity types of the Head and Tail.

**Accept if:** The Head is an abstract concept, and the Tail is a group of people (e.g., a professional group, a patient group).

**Concrete Example:**
- For `[Positive]`: Principle: "Abstract concepts are 'used' by agents who apply them or are categorized by them." — Correct answer type: A `professional or occupational group` (like physicians) `uses` a `classification` system (like the ICD). A `patient group` is categorized by a `classification` system in a study. — Hard Negative contrast: A `diagnostic procedure` does not "use" `classification` directly; rather, it is an activity whose *outcome* is a classification. The agent performing the using is the professional or group, not the procedure itself.

**Rationale:** This pattern addresses a specific ontological distinction. Physical objects are used in procedures, while abstract concepts are used by agents (groups, professions). This explains why, for a Head like `classification`, all correct Tails are groups, and all procedures are hard negatives.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | High       | Deterministic     | Always check first for this high-precision structural path.                |
| 2    | 2.1        | [Negative] | High       | Deterministic     | Apply as a strong filter to remove common, easily identifiable negatives.  |
| 3    | 2.2        | [Positive] | Medium     | Semantic          | Use to find functional alignment between Head and Tail, especially for procedures. |
| 4    | 4.2        | [Positive] | Medium     | Semantic          | Apply when the Head is an abstract concept to select for agent-like Tails. |
| 5    | 4.1        | [Positive] | Medium     | Semantic          | Use as a general principle to resolve ambiguity between clinical and lab contexts. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (`produces_inv` Path)** is ranked first because it is a deterministic, structural signal with high precision and high coverage in the sample data. When it fires, it is very strong evidence.
- **Pattern 2.1 (Research/Lab Keyword Exclusion)** is ranked second. As a deterministic negative filter, it is highly precise and efficiently removes a large class of incorrect candidates early in the process.
- **Pattern 2.2 (Head-Tail Semantic Alignment)** is ranked third. It is the primary positive signal for cases not covered by the structural path (e.g., procedure-uses-device). It is ranked below the deterministic patterns because it requires semantic interpretation.
- **Pattern 4.2 (Abstract Concept User)** is ranked fourth because it is a specialized rule that is highly effective for a specific, identifiable class of queries (when the Head is abstract). It is placed below the more general patterns.
- **Pattern 4.1 (Clinical Application Scope)** is ranked last. It provides the underlying domain-specific rationale for many of the other patterns and serves as the ultimate fallback or tie-breaker when more direct signals are conflicting or absent.