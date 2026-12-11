# Relation Analysis: `uses`

## 1. Basic Properties

**Core Meaning:** The Head entity (an agent, group, or process) utilizes the Tail entity (a tool, substance, concept, or device) to perform an action or achieve a goal.

---

## 2. Textual Patterns

### Pattern 2.1: Tail is an Action or Attribute

**Signal:** [Negative] — The `uses` relation connects an actor/process to a tool/resource; actions or attributes are typically things that are `performed` by or are `properties` of the actor, not things that are `used` by it.

**Confidence:** [High] — This is a strong ontological distinction. Candidates representing actions or attributes are consistently incorrect across all samples.

**Verification Type:** [Deterministic] — This pattern checks for a fixed set of keywords in the entity name.

**Verification Query:** Does the Tail's name contain any of the following keywords: "behavior", "attribute", "procedure", "activity", "technique"?

**Where to Look:** The Tail entity name.

**Accept if:** The query returns YES.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`behavior`): "behavior" — Correct answer contrast: The name of the correct answer `clinical drug` does not contain any of the disqualifying keywords.

**Rationale:** This pattern effectively filters out candidates that represent processes or properties, which are fundamentally different from the tools, substances, or concepts expected for the `uses` relation. For example, a `group` `performs` a `behavior`, it does not `use` it.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Edge to Head or Hypernym

**Signal:** [Positive] — This is a strong indicator of the relationship, accounting for taxonomic inheritance where a relation is defined at a more general level.

**Confidence:** [High] — The existence of an explicit `uses_inv` edge, either directly to the Head or to its parent class, is very strong evidence.

**Verification Type:** [Deterministic] — This pattern checks for the existence of specific edges in the graph.

**Verification Query:** Does the Tail have a `uses_inv` edge pointing to an entity `X`, where `X` is either the Head entity itself or a hypernym of the Head (i.e., an edge `(Head, isa, X)` exists)?

**Where to Check:** The Tail's outgoing `uses_inv` edges and the Head's outgoing `isa` edges.

**Accept if:** An entity `X` is found that satisfies both conditions.

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug` for query `(age group, uses, ?)`): The dictionary for `clinical drug` shows `- uses_inv -> \`\_\_group\``, and the dictionary for the Head `age group` shows `- isa -> \`\_\_group\``. — Hard Negative contrast: For the query `(diagnostic procedure, uses, ?)`, the hard negative `drug delivery device` has `uses_inv` edges to `group`s and `therapeutic or preventive procedure`, none of which are the Head (`diagnostic procedure`) or a hypernym of it.

**Rationale:** Relations in knowledge graphs are often asserted at the class level (e.g., `group` uses `clinical drug`) and are expected to be inherited by subclasses (e.g., `age group` uses `clinical drug`). This pattern formalizes that inheritance logic, making it a powerful and precise signal.

### Pattern 3.2: Group Head Produces the Tail

**Signal:** [Positive] — For entities representing groups of people, producing a tool, device, or standard is strongly correlated with also using it.

**Confidence:** [High] — When the Head is a "group" type and this structural path exists, it is a very reliable indicator. Its absence is not a negative signal, however.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a single, specific edge.

**Verification Query:** Does an edge `(Head, produces, Tail)` exist in the graph?

**Where to Check:** The Head's outgoing `produces` edges.

**Accept if:** The edge exists AND the Head's name contains the word "group".

**Concrete Example:**
- For `[Positive]`: Correct answer (`clinical drug` for query `(family group, uses, ?)`): `- produces -> \`\_\_clinical drug\`` — Hard Negative contrast: For the same query, the hard negative `pharmacologic substance` does not have a `produces` edge from the head `family group`.

**Rationale:** This pattern captures a common real-world sequence where social or professional groups that create standards, products, or classifications (`produces`) are also the primary users of those creations. This `Head --produces--> Tail` path is a strong proxy for `Head --uses--> Tail` for this specific type of Head entity.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Tool-Purpose Alignment

**Signal:** [Positive] — This pattern captures the semantic core of the `uses` relation: the tool must be functionally appropriate for the user.

**Confidence:** [Medium] — This requires domain knowledge to assess the alignment between the Head's function and the Tail's purpose, which can be subjective but is powerful when structural signals are absent.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a tool, substance, or concept that would plausibly be used to carry out the activity or fulfill the function of the Head?

**Where to Apply:** The entity names and descriptions, interpreted with domain knowledge about the functions of the entities.

**Accept if:** The function of the Tail is instrumental to the function of the Head.

**Concrete Example:**
- For `[Positive]`: Principle: "An activity or agent uses tools and resources that are functionally appropriate for its purpose." — Correct answer type: For a Head like `diagnostic procedure`, a Tail like `medical device` (e.g., an MRI scanner) is functionally appropriate because scanners are tools for diagnosis. — Hard Negative contrast: For the same Head, a Tail like `drug delivery device` (e.g., an insulin pump) is not functionally appropriate, as its purpose is treatment/therapy, not diagnosis.

**Rationale:** This pattern provides a crucial semantic check on candidate plausibility. It helps distinguish between entities that are merely related to the Head versus those that serve as an instrument for the Head, which is essential for cases where structural information is sparse or ambiguous.

### Pattern 4.2: Instrument vs. Object Distinction

**Signal:** [Negative] — This pattern helps disambiguate `uses` from other relations like `analyzes` or `measures` by identifying when the Tail is the object being acted upon, not the instrument.

**Confidence:** [Medium] — The distinction can be subtle but is a key part of understanding the `uses` relation. It requires domain-specific reasoning.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail more likely to be the object upon which the Head acts, rather than the instrument the Head uses?

**Where to Apply:** The entity names and descriptions, interpreted with domain knowledge.

**Accept if:** The Tail is the target, subject, or substance being analyzed, measured, or affected by the Head's process.

**Concrete Example:**
- For `[Negative]`: Principle: "The `uses` relation implies instrumentality; if the Tail is the object being analyzed or measured, the relation is likely not `uses`." — Hard Negative type: For a Head like `diagnostic procedure`, a Tail like `hazardous or poisonous substance` is the object of detection. The procedure acts *on* the substance. — Correct answer contrast: A `medical device` is an instrument used *by* the `diagnostic procedure` to perform its function.

**Rationale:** This pattern prevents incorrect inferences where an activity is linked to the subject of its analysis. A `diagnostic procedure` might `measure` a `hazardous substance`, but it doesn't `use` it as a tool in the same way it `uses` a `research device`. This distinction is critical for precision.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                                                             |
| ---- | ---------- | ---------- | ---------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. The most direct and reliable structural evidence for the relation.                    |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply when the Head is a "group". A highly precise structural path for this specific Head type.           |
| 3    | 2.1        | [Negative] | [High]     | [Deterministic]   | Apply to all candidates to filter out ontologically incorrect types (actions, attributes).                |
| 4    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a primary signal when structural patterns (3.1, 3.2) do not fire.                                |
| 5    | 4.2        | [Negative] | [Medium]   | [Semantic]        | Apply as a semantic filter to distinguish `uses` (instrument) from other relations like `analyzes` (object). |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because the explicit `uses_inv` edge (including via hypernyms) is the most direct and unambiguous structural evidence available in the graph.
- **Pattern 3.2** is ranked second because the `produces` path is also a high-precision structural signal, though it is limited to a specific type of Head entity ("group").
- **Pattern 2.1** is ranked third. As a high-confidence, deterministic negative pattern, it is extremely effective at pruning a class of incorrect candidates without requiring complex reasoning.
- **Pattern 4.1** is ranked fourth as it provides a necessary semantic check on plausibility. It is the primary fallback when direct structural evidence is missing, requiring domain knowledge to assess functional alignment.
- **Pattern 4.2** is ranked last. It is a complementary semantic filter to 4.1, providing a more nuanced negative signal to distinguish the `uses` relation from others where the Tail is the object of an action, not the instrument.