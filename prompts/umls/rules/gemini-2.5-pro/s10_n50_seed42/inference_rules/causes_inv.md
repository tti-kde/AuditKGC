# Relation Analysis: `causes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an effect (typically a disease, abnormality, or pathological function) that is caused by the Tail, which is the causal agent (e.g., a substance, organism, or object). This is the inverse of the `causes` relation, so `(Head, causes_inv, Tail)` is equivalent to `(Tail, causes, Head)`.

---

## 2. Textual Patterns

### Pattern 2.1: Causal Agent Keyword in Definition

**Signal:** [Positive] — The entity's own definition explicitly describes it as a causal agent, which directly supports its role as a cause.

**Confidence:** [Medium] — This pattern is strong when definitions are well-written and contain specific causal language, but not all definitions for causal agents will contain these explicit keywords.

**Verification Type:** [Semantic] — It requires interpreting phrases like "infectious agent" or "active against" as indicators of causality.

**Verification Query:** Does the Tail's definition contain keywords or phrases suggesting it is a causal agent, such as "infectious agent", "poison", "toxin", "active against", or "substance that causes"?

**Where to Look:** The Tail entity's description text.

**Accept if:** The definition contains keywords that identify the entity as an active agent capable of causing a biological effect.

**Concrete Example:**
- For `[Positive]`: Correct answer (`virus`): "A virus is a small **infectious agent** that replicates only inside the living cells of an organism." — Hard Negative contrast: The definition for `lipid` is "a lipid is a biomolecule that is soluble in nonpolar solvents," which describes a property, not a causal role.

**Rationale:** The definitions in this knowledge graph often encode the primary function or nature of an entity. Explicitly identifying an entity as an "agent," "poison," or "infectious" entity is strong evidence that it can be the `Tail` in a `(Tail, causes, Head)` relationship.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Causes Same Category of Effect

**Signal:** [Positive] — This shows the candidate has a documented history of causing the exact category of condition as the Head entity, making it a highly plausible cause.

**Confidence:** [High] — This is the most direct structural evidence possible, short of the held-out query edge itself. It confirms a specific causal capability relevant to the query.

**Verification Type:** [Deterministic] — This is a direct check of existing edges in the graph.

**Verification Query:** Does the Tail have an outgoing `causes` edge to the Head entity itself (as a category type)?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains an edge `causes -> \`Head\``.

**Concrete Example:**
- For `[Positive]`: Correct answer (`hormone` for query `(disease or syndrome, causes_inv, ?)`): `- causes -> \`disease or syndrome\`` — Hard Negative contrast: For the same query, `biologically active substance` is a hard negative. Its dictionary entry lacks a `causes -> \`disease or syndrome\`` edge, so the pattern does not fire.

**Rationale:** The Head entities in these queries (e.g., `disease or syndrome`, `neoplastic process`) are often broad categories. If a candidate is already known to cause that general category of outcome, it is an extremely strong candidate for being the specific cause in the query.

### Pattern 3.2: Candidate is a Sub-type of a Known Cause

**Signal:** [Positive] — Causal properties are often inherited down an `isa` hierarchy. If a general category of substance is known to cause the Head condition, a specific substance of that type is a plausible cause.

**Confidence:** [Medium] — This is a strong logical inference, but its reliability depends on the consistency of the `isa` hierarchy and the assumption that causal properties don't have exceptions at the subtype level.

**Verification Type:** [Deterministic] — This pattern follows a concrete path in the graph.

**Verification Query:** Is the Tail a sub-type (connected via `isa`) of a more general entity that is a known cause of the Head?

**Where to Check:** The Tail's neighbors for an outgoing `isa` edge, and the neighbors of that parent entity for a `causes` edge to the Head.

**Accept if:** There exists a parent entity `P` such that `(Tail, isa, P)` and `(P, causes, Head)` both exist in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`amino acid peptide or protein` for query `(acquired abnormality, causes_inv, ?)`): `amino acid peptide or protein` has an edge `- isa -> \`organic chemical\``. `organic chemical` is a correct answer in the same query, meaning `(organic chemical, causes, acquired abnormality)` is a valid fact. The pattern `Tail --isa--> P --causes--> Head` is fulfilled. — Hard Negative contrast: `receptor` (a hard negative in Sample 1) has `- isa -> \`chemical viewed functionally\``, but `chemical viewed functionally` is also a hard negative, not a known correct cause, so the chain of evidence breaks.

**Rationale:** This pattern formalizes reasoning by inheritance. If we know organic chemicals can cause a condition, and the candidate is an organic chemical, it becomes a strong candidate. This helps generalize from known causes to more specific, related entities.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Agent vs. Mechanism Component Distinction

**Signal:** [Positive] — This pattern favors entities that are initiating agents over those that are passive or responsive components in a biological process.

**Confidence:** [Medium] — This requires domain knowledge to apply correctly, but it is crucial for distinguishing between very similar candidates (e.g., a hormone vs. its receptor) that structural signals alone cannot separate.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, is the Tail an external or initiating agent (like a toxin, pathogen, or drug) rather than an endogenous component of a biological pathway that is acted upon (like a receptor or a standard metabolic enzyme)?

**Where to Apply:** Entity names and definitions, interpreted with biomedical domain knowledge.

**Accept if:** The Tail is typically understood as an exogenous or initiating trigger for a biological process, not an internal part of the response machinery.

**Concrete Example:**
- For `[Positive]`: Principle: "The `causes` relation often points from an external trigger to an internal effect." — Correct answer type: `hormone` (a signaling molecule that acts as a trigger), `hazardous or poisonous substance` (an external toxin). — Hard Negative contrast: `receptor` is a passive component that is acted upon by a hormone; it is part of the mechanism, not the initiating cause. `immunologic factor` is part of the body's *response* to a cause.

**Rationale:** Many hard negatives are entities that are structurally and textually similar to correct answers but differ in their functional role. `causes_inv` seeks the initiator of a causal chain. Endogenous components like receptors are part of the chain but not typically the starting point, unless they are themselves abnormal (which often makes them a type of `Head` entity, not a `Tail`).

### Pattern 4.2: Pathogen/Toxin vs. Host Organism Distinction

**Signal:** [Negative] — This pattern disqualifies candidates that are complex organisms typically used as subjects or hosts in which a disease occurs, rather than being the causal agent itself.

**Confidence:** [High] — This is a very reliable exclusion criterion based on a fundamental distinction in biology and medicine between a pathogenic agent and its host.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biological knowledge, is the Tail a complex multicellular organism (e.g., human, plant, animal) that typically serves as a host for a disease, rather than being a microscopic pathogen or inanimate substance that causes it?

**Where to Apply:** Entity names, interpreted with biological domain knowledge.

**Accept if:** The Tail is an organism like `human`, `plant`, `alga`, or `animal`, which is a subject of disease, not a cause in the sense of a pathogen or toxin.

**Concrete Example:**
- For `[Negative]`: Principle: "Complex organisms are hosts for disease, not the causal agent in the context of a pathogen or toxin." — Hard Negative type: `human`, `plant`, `alga` (from Sample 6, for `experimental model of disease`). These are the systems in which a disease is studied. — Correct answer contrast: `virus`, `bacterium`, `hazardous or poisonous substance` are the agents used to *induce* a disease in a host or model system.

**Rationale:** For a query like `(experimental model of disease, causes_inv, ?)`, the answer must be the agent that *induces* the disease, not the organism that *hosts* it. This pattern uses basic biological roles to disqualify candidates that are on the wrong side of the host-pathogen relationship.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. Strongest structural evidence.                                                      |
| 2    | 4.2        | [Negative] | [High]     | [Semantic]        | Apply as a high-precision filter to remove candidates that are host organisms.                            |
| 3    | 2.1        | [Positive] | [Medium]   | [Semantic]        | When definitions are available and contain explicit causal language.                                      |
| 4    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | As a fallback to 3.1, to find candidates that are subtypes of known causes.                               |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a final check to resolve ambiguity between functionally different but structurally similar candidates. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is the most direct and reliable piece of structural evidence. If a candidate is already known to cause the exact category of the Head, it is the most likely answer.
- **Pattern 4.2** is ranked second because it is a highly precise negative filter. Identifying a candidate as a host organism is a strong reason to disqualify it, often overriding weaker positive signals.
- **Pattern 2.1** is ranked third as it provides direct, explicit evidence from curated text, which is more reliable than abstract reasoning but less direct than a perfect structural match from Pattern 3.1.
- **Pattern 3.2** is ranked fourth as it relies on a logical inheritance path. It's a powerful way to generalize but is considered secondary to the direct evidence of Pattern 3.1.
- **Pattern 4.1** is ranked last because it requires the most abstract domain reasoning. It is essential for resolving the hardest cases where all other signals are ambiguous (e.g., distinguishing a hormone from its receptor) but should be used as a fallback when more concrete evidence is unavailable.