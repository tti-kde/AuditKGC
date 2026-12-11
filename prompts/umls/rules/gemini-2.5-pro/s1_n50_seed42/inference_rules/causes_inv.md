# Relation Analysis: `causes_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an effect or condition that is caused by the Tail entity. For the query `(Head, causes_inv, ?Tail)`, this is equivalent to finding a `Tail` such that `(Tail, causes, Head)` is true.

---

## 2. Textual Patterns

N/A

**Rationale:** Both correct answers and hard negatives are types of substances, chemicals, or devices. Their names and definitions describe their general class but do not contain specific keywords or phrasing that reliably distinguishes causes of the Head (`congenital abnormality`) from non-causes in the given sample. The critical distinguishing information is found in the graph structure and domain knowledge.

---

## 3. Structural Patterns

### Pattern 3.1: General Class Hub

**Signal:** [Positive] — This pattern identifies entities that serve as high-level categories in the knowledge graph, to which general causal statements are often attached.

**Confidence:** [High] — This is a very strong signal because hard negatives are often specific subtypes of these general hubs and lack the direct general causal link.

**Verification Type:** [Deterministic] — This pattern checks for a structural property (high number of `isa_inv` edges) that is directly observable and countable.

**Verification Query:** Does the Tail have the `isa_inv` relation as one of its top two relations by edge count?

**Where to Check:** The Tail's "Graph Property" summary and its neighbor list.

**Accept if:** The `isa_inv` relation is listed as the #1 or #2 "Top relation" for the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`chemical`): "Top relations: isa_inv(21), interacts_with_inv(18), affects(9), causes(7), measures_inv(4)" — Hard Negative contrast: For `organic chemical`, the top relations are `interacts_with(15)` and `affects(12)`; `isa_inv` is not a top relation, indicating it's a leaf or intermediate node, not a major hub.

**Rationale:** In many knowledge graphs, general statements from source texts (e.g., "chemicals can cause...") are linked to the most general appropriate entity (`chemical`). More specific subclasses (`organic chemical`) are only linked if there is specific evidence for them. This pattern identifies these general "hub" entities, which are strong candidates for general causal queries.

### Pattern 3.2: Disruptive or Complicating Agent

**Signal:** [Positive] — An entity that is known to disrupt biological functions or complicate diseases is a plausible cause for other abnormalities.

**Confidence:** [High] — This pattern effectively distinguishes between functionally similar entities (e.g., `vitamin` vs. `steroid` in the samples) by identifying a capacity for negative biological interaction that is explicitly encoded in the graph.

**Verification Type:** [Deterministic] — The pattern relies on checking for the existence of specific edge types (`disrupts` or `complicates`).

**Verification Query:** Does the Tail have at least one outgoing `disrupts` or `complicates` edge to any other entity?

**Where to Check:** The Tail's neighbor list.

**Accept if:** The Tail's neighbor list contains at least one entry starting with `- disrupts ->` or `- complicates ->`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`vitamin`): `- disrupts -> \`cell function\`` — Hard Negative contrast: The neighbor list for `steroid` does not contain any outgoing `disrupts` or `complicates` edges.

**Rationale:** The relations `disrupts` and `complicates` are semantically close to `causes`. Their presence indicates that the Tail entity is known to have a negative impact on biological systems, making it a more plausible cause for a given pathology compared to entities that lack such documented negative interactions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Direct Causal Agent

**Signal:** [Positive] — This pattern favors candidates that are direct causal agents, which aligns with the core meaning of the `causes` relation.

**Confidence:** [Medium] — This reasoning requires domain knowledge and interpretation, but it successfully explains why certain structurally plausible candidates are incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general biomedical knowledge, does the Tail represent a direct causal agent, rather than an instrument of causation or a functional class whose absence is the true cause?

**Where to Apply:** The entity name and definition, interpreted with biomedical domain knowledge.

**Accept if:** The Tail represents a substance, object, or phenomenon that can, by its presence or action, directly bring about a biological effect.

**Concrete Example:**
- For `[Positive]`: Principle: "The `causes` relation typically connects a direct agent to an effect." — Correct answer type: "A `pharmacologic substance` is a classic example of a direct agent that can be introduced into a biological system to cause an effect." — Hard Negative contrast: "`enzyme` represents a class of molecules whose *absence* or *malfunction* (e.g., due to a genetic defect) is typically the cause of a disorder, not the presence of the enzyme itself. Similarly, a `drug delivery device` is an instrument for the true agent (the drug), not the direct cause."

**Rationale:** This pattern provides a semantic check that is crucial when structural signals are ambiguous or conflicting. For example, `enzyme` has `complicates` edges (firing Pattern 3.2) but is a hard negative. This GK pattern correctly identifies it as an indirect cause, resolving the conflict and providing a more nuanced understanding of causality than structure alone can offer.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | To identify general class hubs like `chemical` or `substance`. Highest precision.                         |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | To identify specific bioactive agents known to have negative effects, like `vitamin` or `antibiotic`.       |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a semantic filter to disqualify indirect causes like `enzyme` or `drug delivery device`.               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1 (General Class Hub)** is ranked first because it identifies a very specific and high-precision structural signature. When it fires, it's a strong indicator of a correct answer, and it effectively separates general classes from their more specific (and in this case, incorrect) subclasses.
- **Pattern 3.2 (Disruptive or Complicating Agent)** is ranked second. It is also a high-confidence structural pattern that captures a different set of correct answers—those defined by their functional impact. It has slightly broader applicability than 3.1 but is still highly precise.
- **Pattern 4.1 (Direct Causal Agent)** is ranked last. As a General Knowledge pattern, it serves as a crucial fallback and semantic check when structural signals are absent or misleading (e.g., for the `enzyme` hard negative). Its lower confidence and semantic nature make it a supporting pattern rather than a primary one.