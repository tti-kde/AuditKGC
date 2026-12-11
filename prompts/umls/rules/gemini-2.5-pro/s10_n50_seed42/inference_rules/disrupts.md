# Relation Analysis: `disrupts`

## 1. Basic Properties

**Core Meaning:** A substance, event, or process (Head) interferes with, alters, or damages a normal biological structure or function (Tail).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Pathological State

**Signal:** [Negative] — The `disrupts` relation implies an action on a normal process or structure. A pathological state is the *result* of disruption, not the entity being disrupted.

**Confidence:** [High] — This pattern reliably identifies candidates that represent outcomes rather than targets of disruption, which are common hard negatives.

**Verification Type:** [Semantic] — It requires interpreting keywords within the entity name as indicators of pathology.

**Verification Query:** Does the Tail entity's name contain keywords indicating a pathological state, such as "dysfunction", "disease", "syndrome", "pathologic", "neoplastic process", "injury", or "poisoning"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`pathologic function`): "pathologic function" — Correct answer contrast: The name of the correct answer `molecular function` does not contain a keyword indicating pathology; it describes a normal process.

**Rationale:** The `disrupts` relation describes an agent acting on a target. Entities named with terms like "disease" or "dysfunction" are outcomes or states, not the initial targets. An agent `causes` a disease; it `disrupts` the function that leads to the disease.

### Pattern 2.2: Tail is a Biological Function

**Signal:** [Positive] — A primary target for disruption is a normal biological function or process.

**Confidence:** [Medium] — This is a strong positive signal that identifies a large class of correct answers, but it's not sufficient on its own as some functions can be hard negatives in specific contexts.

**Verification Type:** [Semantic] — It requires identifying terms that denote a biological process.

**Verification Query:** Does the Tail entity's name end with the word "function" (but not "dysfunction") or is it "mental process"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name matches the specified pattern.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): "genetic function" — Hard Negative contrast: The hard negative `cell or molecular dysfunction` is explicitly excluded by the "but not 'dysfunction'" clause, and other hard negatives like `tissue` do not match this pattern.

**Rationale:** The `disrupts` relation frequently targets abstract biological processes. Entity names ending in "function" or named "mental process" consistently represent this class of valid targets, as long as they are not explicitly pathological (per Pattern 2.1).

### Pattern 2.3: Tail is an Anatomical Structure

**Signal:** [Positive] — A primary target for disruption can be a physical biological structure at any level of organization.

**Confidence:** [Medium] — This pattern correctly identifies the other major class of valid answers (physical structures). It's a reliable positive signal, complementary to Pattern 2.2.

**Verification Type:** [Semantic] — It requires identifying keywords related to anatomy in the entity name.

**Verification Query:** Does the Tail entity's name contain keywords indicating it is an anatomical structure, such as "cell", "tissue", "gene", "genome", "organ", "structure", or "component"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name contains one of the specified keywords.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component`): "body part organ or organ component" — Hard Negative contrast: The hard negative `biologic function` (from Sample 1) does not contain any of these anatomical keywords.

**Rationale:** Besides abstract functions, `disrupts` can also apply to physical entities. This pattern captures targets from the molecular level (gene) to the organ level, which are frequently correct answers.

---

## 3. Structural Patterns

### Pattern 3.1: Type-Level Inverse Edge Exists

**Signal:** [Positive] — This indicates that the knowledge graph already contains a pre-computed or curated fact that the general type of the Head entity disrupts the Tail.

**Confidence:** [High] — This is a direct structural confirmation of the relationship at a type level, making it a very precise predictor.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does the Tail entity have an incoming `disrupts_inv` edge from the Head entity or a known hypernym of the Head (e.g., `biologically active substance`, `pharmacologic substance`, `injury or poisoning`)?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- disrupts_inv -> [Head or Head's hypernym]` exists for the Tail.

**Concrete Example:**
- For `[Positive]`: Correct answer (`body part organ or organ component`): `- disrupts_inv -> hormone` — Hard Negative contrast: For the query `(enzyme, disrupts, ?)`, the hard negative `cell or molecular dysfunction` has no `disrupts_inv` edges in its dictionary entry.

**Rationale:** The graph schema uses `disrupts_inv` edges to connect targets back to the types of agents that disrupt them. The presence of this edge is a strong, explicit confirmation of the relationship.

### Pattern 3.2: Head Causes Tail

**Signal:** [Negative] — If the Head `causes` the Tail, the Tail is a pathological outcome, not a normal process being disrupted. This is semantically incompatible with `disrupts`.

**Confidence:** [High] — The `causes` relation strongly implies the Tail is a resulting condition, which aligns with the profile of a hard negative for the `disrupts` relation.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge.

**Verification Query:** Does an edge of the form `(Head, causes, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- causes -> [Tail]` exists for the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): The head `antibiotic` has the edge `- causes -> neoplastic process`. — Correct answer contrast: For the same query, the correct answer `genetic function` does not have a `causes` edge from `antibiotic`.

**Rationale:** The `causes` relation connects an agent to a resulting state, which is almost always a disease or dysfunction. The `disrupts` relation connects an agent to the normal process/structure that was altered to produce that state. Therefore, if `(Head, causes, Tail)` exists, `(Head, disrupts, Tail)` is highly unlikely.

### Pattern 3.3: Head Treats or Prevents Tail

**Signal:** [Negative] — The relations `treats` and `prevents` are used when the target (Tail) is a disease or undesirable condition. This makes the Tail an unsuitable candidate for `disrupts`.

**Confidence:** [High] — Similar to `causes`, these relations frame the Tail as a pathological state, which is the profile of a hard negative.

**Verification Type:** [Deterministic] — This is a direct check for the existence of specific edges.

**Verification Query:** Does an edge of the form `(Head, treats, Tail)` or `(Head, prevents, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge of the form `- treats -> [Tail]` or `- prevents -> [Tail]` exists for the Head.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`neoplastic process`): The head `antibiotic` has the edges `- treats -> neoplastic process` and `- prevents -> neoplastic process`. — Correct answer contrast: For the same query, the correct answer `molecular function` does not have a `treats` or `prevents` edge from `antibiotic`.

**Rationale:** A substance treats or prevents a problem (disease, dysfunction). It disrupts a normal system. The presence of a `treats` or `prevents` edge is strong evidence that the Tail is a "problem" entity and thus not a valid target for `disrupts`.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Target is a Normal Biological Entity

**Signal:** [Positive] — This pattern captures the core semantics of the `disrupts` relation: an agent acts upon a normally functioning system or a standard anatomical part.

**Confidence:** [Low] — This is a fallback principle for when textual and structural signals are ambiguous. It requires external domain knowledge and is less precise than KG-specific signals.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail entity a normal biological process or anatomical structure, as opposed to a disease, disorder, or pathological state?

**Where to Apply:** The name and definition of the Tail entity, interpreted with general biomedical domain knowledge.

**Accept if:** The Tail can be classified as a standard component or function within a healthy organism's biology.

**Concrete Example:**
- For `[Positive]`: Principle: "Disruption happens to normal systems, leading to abnormal states." — Correct answer type: `physiologic function` is, by definition, a study of normal functions in a living system. — Hard Negative contrast: `pathologic function` is, by definition, the study of abnormal or disease-related functions. An agent `causes` a pathologic function; it `disrupts` a physiologic one.

**Rationale:** This pattern formalizes the fundamental reasoning that distinguishes correct answers from hard negatives. Correct tails are the "things that can be broken," while hard negative tails are often the "state of being broken." This provides a valuable semantic check when more explicit signals are absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Positive | High       | Deterministic     | Always apply first; a positive hit is a very strong confirmation.          |
| 2    | 3.2        | Negative | High       | Deterministic     | Always apply to disqualify candidates that are caused by the head.         |
| 3    | 3.3        | Negative | High       | Deterministic     | Always apply to disqualify candidates that are treated/prevented by the head. |
| 4    | 2.1        | Negative | High       | Semantic          | Apply to disqualify candidates whose names indicate pathology.             |
| 5    | 2.2        | Positive | Medium     | Semantic          | Apply to identify candidates that are biological functions.                |
| 6    | 2.3        | Positive | Medium     | Semantic          | Apply to identify candidates that are anatomical structures.               |
| 7    | 4.1        | Positive | Low        | Semantic          | Use as a fallback or for confirmation when other signals are weak/absent.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Rank 1 (3.1):** This is the most precise positive signal. An explicit type-level edge in the graph is the strongest possible evidence.
- **Ranks 2-4 (3.2, 3.3, 2.1):** These are highly precise negative patterns that filter out a common class of hard negatives (pathological states). The structural patterns (3.2, 3.3) are ranked slightly higher than the textual one (2.1) as they rely on explicit relational facts rather than name parsing, making them more robust.
- **Ranks 5-6 (2.2, 2.3):** These two positive textual patterns are complementary and cover the two main categories of correct answers (functions and structures). They are ranked below the negative filters because identifying a candidate's general type is less precise than definitively disqualifying it.
- **Rank 7 (4.1):** The general knowledge pattern is ranked last as it is the most abstract and least directly verifiable from the provided data. It captures the underlying logic but should only be relied upon when more concrete signals are unavailable.