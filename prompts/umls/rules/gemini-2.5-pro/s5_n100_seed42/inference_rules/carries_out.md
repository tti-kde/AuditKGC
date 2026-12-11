# Relation Analysis: `carries_out`

## 1. Basic Properties

**Core Meaning:** The Head entity performs, executes, or is the agent responsible for the Tail entity, which is typically a function, process, or activity.

---

## 2. Textual Patterns

### Pattern 2.1: Biological Domain Match

**Signal:** [Positive] — This pattern identifies a strong semantic link between a biological Head and a function Tail that operates at the same biological level.

**Confidence:** [High] — When the Head is a molecular-level entity like a gene, the functions it directly carries out are also at the molecular or genetic level, making this a very precise signal.

**Verification Type:** [Semantic] — This requires interpreting the biological scale implied by keywords, not just matching strings.

**Verification Query:** If the Head entity's name suggests a specific biological domain (e.g., 'gene', 'genome'), does the Tail entity's name contain a keyword from the same domain (e.g., 'genetic', 'molecular')?

**Where to Look:** The entity names of the Head and Tail.

**Accept if:** The Head name contains 'gene' or 'genome' and the Tail name contains 'genetic' or 'molecular'.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): The keyword "genetic" in the Tail name matches the domain of the Head `gene or genome`. — Hard Negative contrast: `organ or tissue function` contains "organ" and "tissue", which represent a higher, macroscopic level of biology and do not match the molecular scale of a gene.

**Rationale:** This pattern captures the principle of ontological consistency. A biological entity directly `carries_out` functions at its own level of organization. A gene's direct product is a genetic or molecular function, whereas its effects on cells or organs are more indirect results, better described by other relations like `affects`.

### Pattern 2.2: Tail is Not an Action or Process

**Signal:** [Negative] — This pattern disqualifies candidates that are not actions, processes, functions, or activities, which is the required type for the Tail of `carries_out`.

**Confidence:** [High] — The `carries_out` relation semantically requires an action as its object. Entities that are concepts, places, or groups are fundamentally incompatible.

**Verification Type:** [Deterministic] — This is a check for the absence of specific keywords that denote an action or process.

**Verification Query:** Does the Tail entity's name lack any common suffix or keyword indicating it is an activity, procedure, function, technique, or behavior?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail's name does not contain keywords such as "function", "activity", "procedure", "technique", or "behavior".

**Concrete Example:**
- For `[Negative]`: Hard Negative (`geographic area`): The name "geographic area" does not contain any action-related keywords. — Correct answer contrast: `laboratory procedure` contains the keyword "procedure", indicating it is a valid type of action.

**Rationale:** This pattern serves as a fundamental type check on the Tail entity. An organization or a gene cannot "carry out" a geographic area or a population group. This reliably prunes candidates that are ontologically incorrect for this relation.

---

## 3. Structural Patterns

### Pattern 3.1: Inverse Edge Exists

**Signal:** [Positive] — The existence of a `carries_out_inv` edge from the Tail to the Head is the most direct structural confirmation of the relation.

**Confidence:** [High] — This is explicit, curated evidence in the graph that directly represents the inverse of the queried relationship.

**Verification Type:** [Deterministic] — This is a simple check for the existence of a specific edge type between two nodes.

**Verification Query:** Does the Tail have a `carries_out_inv` edge pointing to the Head?

**Where to Check:** The Tail entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge `carries_out_inv -> Head` exists for the Tail entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`governmental or regulatory activity`): `- carries_out_inv -> organization` — Hard Negative contrast: For the query `(organization, carries_out, ?)`, the hard negative `research activity` has `- carries_out_inv -> self help or relief organization` but does not have an inverse edge to `organization`.

**Rationale:** This pattern leverages the explicit inverse relation stored in the knowledge graph. When present, it is the strongest possible signal, as it directly confirms the triple from the Tail's perspective.

### Pattern 3.2: Activity is Located at the Organization

**Signal:** [Positive] — This pattern identifies a very common co-occurrence where an organization that `carries_out` an activity is also the `location_of` that activity.

**Confidence:** [High] — This structural motif appears in the vast majority of correct examples involving organizational heads, indicating a strong correlation between being the location for an activity and being the agent that performs it.

**Verification Type:** [Deterministic] — This is a check for the existence of a `location_of` edge.

**Verification Query:** Does the Head have a `location_of` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge `location_of -> Tail` exists for the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): The head `health care related organization` has the edge `- location_of -> laboratory procedure`. — Hard Negative contrast: For the query `(organization, carries_out, ?)`, the hard negative `individual behavior` is not found in the `location_of` neighbors of `organization`.

**Rationale:** For organizations, the concepts of "where an activity happens" and "who performs the activity" are often conflated or co-dependent. An organization provides the space and resources for the activities it carries out. While not perfectly precise (as seen with `research activity`), its high recall makes it an extremely valuable signal.

### Pattern 3.3: Biological Entity Affects Function

**Signal:** [Positive] — For biological entities, the `affects` relation often co-occurs with `carries_out`, serving as a strong indicator of a functional relationship.

**Confidence:** [Medium] — This pattern is effective at identifying a set of plausible functions for a biological Head, but it is not very precise, as it often includes functions that are indirect consequences rather than directly executed actions.

**Verification Type:** [Deterministic] — This is a check for the existence of an `affects` edge.

**Verification Query:** Does the Head have an `affects` edge pointing to the Tail?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** An edge `affects -> Tail` exists for the Head entity.

**Concrete Example:**
- For `[Positive]`: Correct answer (`molecular function`): The head `gene or genome` has the edge `- affects -> molecular function`. — Hard Negative contrast: The hard negative `biologic function` does not have an `affects` edge from the head `gene or genome`.

**Rationale:** This pattern is the biological equivalent of Pattern 3.2. In biology, a gene or protein that `carries_out` a function will also be said to `affect` it. This path helps narrow down the search space from all possible entities to a smaller set of functionally related ones, which can then be refined by other patterns.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatch of Agentivity (Collective vs. Individual)

**Signal:** [Negative] — This pattern disqualifies candidates where the agent (Head) and action (Tail) are mismatched in terms of their nature (collective vs. individual).

**Confidence:** [High] — This is a strong ontological constraint. A collective entity like an organization cannot, by definition, perform an action that is inherently individual.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head is a collective entity (e.g., 'organization', 'society'), is the Tail an action or behavior defined as being performed by an individual?

**Where to Apply:** Apply when the Head is an organization and the Tail is a type of behavior or action. Check the Tail's name or definition for keywords like "individual".

**Accept if:** The Head is an organization type and the Tail is explicitly an 'individual behavior'.

**Concrete Example:**
- For `[Negative]`: Principle: "Collective entities like organizations perform collective activities, not actions defined as individual." — Hard Negative type: `individual behavior` is an action performed by a single person, not an organization as a whole. — Correct answer contrast: `educational activity` or `diagnostic procedure` are complex, coordinated activities that are naturally performed by organizations.

**Rationale:** This pattern uses common-sense reasoning about agentivity. It provides a clear, logical basis for excluding candidates that are structurally or textually plausible but semantically nonsensical. It's particularly useful for distinguishing between different types of "activities" or "behaviors".

### Pattern 4.2: Principle of Matched Biological Scale

**Signal:** [Positive] — This pattern refines the biological case by favoring functions that operate at the same level of organization as the biological agent.

**Confidence:** [Medium] — This principle is sound in biology but requires domain knowledge to apply correctly, making it less deterministic than structural patterns.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on biological principles, is the Tail function at the same level of organization (e.g., molecular, cellular, tissue, organismal) as the Head entity?

**Where to Apply:** Apply when the Head is a biological entity (e.g., `gene or genome`) and the Tail is a biological function.

**Accept if:** The biological scale of the Head (e.g., molecular) matches the scale of the Tail's function (e.g., molecular function).

**Concrete Example:**
- For `[Positive]`: Principle: "Genes and genomes are molecular-level entities that directly execute molecular-level functions." — Correct answer type: `molecular function` and `genetic function` are functions that operate at the same molecular scale as a gene. — Hard Negative contrast: `organ or tissue function` and `organism function` are processes at a much higher, macroscopic scale, representing downstream effects rather than direct execution.

**Rationale:** This pattern provides a crucial semantic filter for the biological context of `carries_out`. While a gene `affects` many levels of function (Pattern 3.3), it only directly `carries_out` functions at its own scale. This pattern helps distinguish direct execution from indirect influence.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. The most precise positive signal.                      |
| 2    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply when Head is an organization. High-recall, high-precision signal.    |
| 3    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply early to prune semantically invalid candidates (e.g., individual behavior). |
| 4    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply when Head is a biological entity. Highly precise for this specific case. |
| 5    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | Apply when Head is a biological entity. Good for generating candidates.      |
| 6    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Use to refine candidates from Pattern 3.3, selecting for matched scale.    |
| 7    | 2.2        | [Negative] | [High]     | [Deterministic]   | Apply as a final check to filter out any remaining non-action candidates.  |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

-   **Pattern 3.1** is ranked first because the `carries_out_inv` edge is explicit, direct confirmation from the graph, making it the most reliable signal.
-   **Pattern 3.2** is ranked second due to its extremely high coverage and strong performance for the common case of organizational heads. It's a powerful workhorse pattern.
-   **Pattern 4.1** is a high-precision negative filter. Placing it third allows it to quickly eliminate a class of nonsensical candidates that might otherwise be proposed.
-   **Pattern 2.1** is ranked fourth. It is highly precise for the specific biological context, acting as the primary discriminator in that domain.
-   **Pattern 3.3** is the biological equivalent of 3.2 but is ranked lower because the samples show it to be less precise. It's a good candidate generator that requires further refinement.
-   **Pattern 4.2** provides the necessary semantic refinement for candidates generated by 3.3, making it a crucial fallback for the biological case.
-   **Pattern 2.2** is ranked last. It is a broad, fundamental filter that removes obviously wrong entity types but offers little help in distinguishing between plausible candidates, making it a useful but low-priority cleanup step.