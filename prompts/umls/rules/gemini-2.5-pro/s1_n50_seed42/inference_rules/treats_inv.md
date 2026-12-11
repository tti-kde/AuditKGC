# Relation Analysis: `treats_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a disease, condition, or pathological model that is treated by the Tail, which is a substance, device, or procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Biological Process/Function

**Signal:** [Negative] — This is a negative signal because a biological process or function is an intrinsic part of a system, not an external intervention that can "treat" a condition.

**Confidence:** [High] — The distinction between an external intervention (a treatment) and an internal process (a function) is fundamental and a reliable basis for exclusion.

**Verification Type:** [Semantic] — This requires interpreting the entity's name and definition to understand its role as either a process or an intervention.

**Verification Query:** Does the Tail's name or definition describe it as an intrinsic biological process or function?

**Where to Look:** The entity name (especially suffixes like "-tion" or "function") and the description text.

**Accept if:** The Tail's name ends in "function" or its definition describes a natural biological mechanism rather than an external substance, device, or procedure.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`molecular function`): "In chemistry, a molecular orbital (MO) is a mathematical function describing the wave-like behavior of an electron in a molecule." — Correct answer contrast: The name and definition for `pharmacologic substance` ("...study of drug or medication action...") clearly frame it as an external agent, not an intrinsic biological function.

**Rationale:** The `treats_inv` relation implies the Tail is an agent that acts upon the Head. Intrinsic biological functions are part of the system being acted upon, not the agent of treatment. This pattern correctly identifies and excludes candidates of the wrong semantic type, which often appear as hard negatives due to shared neighbors with the head entity.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate has `treats` edge

**Signal:** [Positive] — The `treats_inv` relation is the inverse of `treats`. Therefore, a valid Tail for `(Head, treats_inv, ?)` must be an entity that is the subject of a `treats` relation, i.e., `(Tail, treats, some_condition)`.

**Confidence:** [High] — This is a direct structural requirement based on the definition of the inverse relation. An entity that never treats anything cannot be a valid tail for `treats_inv`.

**Verification Type:** [Deterministic] — The presence or absence of a `treats` edge in the candidate's neighbor list is a binary, observable fact.

**Verification Query:** Does the Tail have at least one outgoing `treats` edge to any entity?

**Where to Check:** The candidate Tail's neighbor list in the Entity Dictionary.

**Accept if:** The candidate's neighbor list contains at least one edge of the type `treats`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): `- treats -> pathologic function` — Hard Negative contrast: The entity `clinical drug` has no outgoing `treats` edges in its neighbor list, making it an invalid candidate for the "treater" role.

**Rationale:** This pattern enforces the fundamental structural property of the `treats_inv` relation. It is a highly effective filter that eliminates candidates that are not of the correct "treater" type, as shown by its ability to discard hard negatives like `clinical drug`, `molecular function`, and `cell function`.

### Pattern 3.2: Candidate Treats a Hypernym of the Head

**Signal:** [Positive] — This pattern identifies a common logical inference path: if a substance treats a general class of conditions, it is a plausible treatment for a specific member of that class.

**Confidence:** [Medium] — This is a strong positive signal, but it may fire for some closely related hard negatives, as seen with `medical device`. It helps narrow the field to plausible candidates but may not be sufficient for final selection on its own.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path in the graph, which is an observable structural feature.

**Verification Query:** Does the Tail have an outgoing `treats` edge to an entity `Y`, for which the Head has an outgoing `isa` edge to that same entity `Y`?

**Where to Check:** The neighbor lists of both the Head and the candidate Tail.

**Accept if:** A path of the form `Tail --treats--> Y <--isa-- Head` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`pharmacologic substance`): has the edge `- treats -> pathologic function`. The Head entity (`experimental model of disease`) has the edge `- isa -> pathologic function`. This completes the path. — Hard Negative contrast: The entity `clinical drug` has no outgoing `treats` edges, so no such path can be formed.

**Rationale:** This pattern formalizes a key reasoning step in biomedical hierarchies. By connecting the specific `Head` to a general category that the `Tail` is known to treat, it provides strong evidence for the relationship. It correctly identifies all positive examples in the sample.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Overly General Candidate

**Signal:** [Negative] — This pattern helps to prune candidates that are semantically plausible but too broad, especially when a more specific and contextually relevant candidate exists.

**Confidence:** [Medium] — This is a heuristic that relies on the principle of preferring specificity, which is common in knowledge representation but not universally guaranteed. Its application requires some domain context.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail a broad category for which a more specific, relevant sub-category is also a plausible candidate for treating the Head?

**Where to Apply:** Compare pairs of candidates where one is a known hypernym of the other (e.g., `medical device` and `drug delivery device`).

**Accept if:** The candidate is a broad parent class (e.g., `medical device`) and a more specific child class that is more relevant to the Head is also a candidate (e.g., `drug delivery device` is more relevant to an `experimental model of disease`, which is often used to test drugs).

**Concrete Example:**
- For `[Negative]`: Principle: "In knowledge graphs, prefer the most specific, contextually relevant entity." — Hard Negative type: `medical device` is a vast category including items from scalpels to MRI machines, many of which are irrelevant to treating an `experimental model of disease`. — Correct answer contrast: `drug delivery device` is a specific subclass of `medical device` whose function is directly related to administering therapeutic agents, a primary use case for disease models.

**Rationale:** This pattern addresses the common challenge of hypernyms appearing as hard negatives. The system needs to learn that while `drug delivery device` *is a* `medical device`, the more specific term is the correct answer in this context. This pattern uses domain reasoning to justify penalizing the overly general term.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A necessary condition for a candidate to be a treater. |
| 2    | 2.1        | [Negative] | [High]     | [Semantic]        | Apply to filter out candidates with the wrong semantic type (processes).   |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | Apply to confirm a specific logical link between the candidate and the Head. |
| 4    | 4.1        | [Negative] | [Medium]   | [Semantic]        | Apply as a tie-breaker between plausible candidates, penalizing generality. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a deterministic, high-confidence check for a necessary structural condition. If a candidate fails this, it is almost certainly incorrect.
- **Pattern 2.1** is ranked second. It is a high-confidence negative filter that captures the core semantic type requirement from a textual perspective, effectively removing candidates that are biological processes rather than interventions.
- **Pattern 3.2** is ranked third. It provides strong positive evidence by finding a specific inference path, but it is ranked below the primary filters because, in this case, it also fires for some hard negatives, making it less of a final discriminator.
- **Pattern 4.1** is ranked last. It is a heuristic for fine-grained distinction (e.g., `medical device` vs. `drug delivery device`). It requires more nuanced domain reasoning and is best used as a tie-breaker when more fundamental patterns have identified multiple plausible candidates.