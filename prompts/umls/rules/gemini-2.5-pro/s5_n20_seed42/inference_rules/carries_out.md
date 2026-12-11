# Relation Analysis: `carries_out`

## 1. Basic Properties

**Core Meaning:** The Head entity performs, is responsible for, or is the agent of the Tail entity, which is typically a function, activity, or procedure.

---

## 2. Textual Patterns

### Pattern 2.1: Semantic Match for Biological Entities

**Signal:** [Positive] — This pattern identifies a strong, specific semantic link between a biological entity and its corresponding function.

**Confidence:** [High] — The direct correspondence between a term like "gene" and "genetic" is a very precise and reliable indicator, though it applies to a specific subset of cases.

**Verification Type:** [Semantic] — This requires recognizing the morphological and semantic relationship between words (e.g., "gene" and "genetic"), not just a substring match.

**Verification Query:** Does the Tail entity name contain a keyword (e.g., "genetic", "molecular") that is a direct adjectival or conceptual derivative of the Head entity name (e.g., "gene")?

**Where to Look:** The full entity names of the Head and Tail.

**Accept if:** The Tail name contains a word that is a clear semantic or morphological derivative of a word in the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`genetic function`): "The name contains 'genetic', which is the adjectival form of 'gene' from the Head `gene or genome`." — Hard Negative contrast: The name `physiologic function` does not contain a keyword with a direct morphological or semantic link to 'gene'.

**Rationale:** This pattern captures the specific case where a biological component (Head) carries out a function (Tail) that is named in direct reference to it. This is common in biomedical ontologies and is a highly precise signal when present.

### Pattern 2.2: Tail is a Static or Collective Concept

**Signal:** [Negative] — This pattern identifies and excludes candidates that are categorically incapable of being "carried out".

**Confidence:** [High] — Entities representing static concepts like places or abstract groups are fundamentally incompatible with being the object of an action like `carries_out`.

**Verification Type:** [Semantic] — This requires understanding the semantic category of the Tail entity from its name, not just a keyword match.

**Verification Query:** Does the Tail entity name refer to a static concept like a geographical place, a population, or a passive event, rather than a performable action, process, or function?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail entity name clearly denotes a static or collective noun that is not an action (e.g., `geographic area`, `population group`, `event`).

**Concrete Example:**
- For `[Negative]`: Hard Negative (`geographic area`): "The entity `geographic area` represents a location, not an activity that can be performed." — Correct answer contrast: The entity `health care activity` represents a performable process.

**Rationale:** This pattern serves as a strong filter to eliminate categorically invalid candidates. An organization or a gene cannot "carry out" a geographical area or a population group. This reliably prunes the search space.

### Pattern 2.3: Tail is an Activity, Procedure, or Function

**Signal:** [Positive] — This pattern identifies candidates that belong to the general class of things that can be "carried out" based on naming conventions.

**Confidence:** [Medium] — While most correct Tails are activities or procedures, some hard negatives also fit this pattern (e.g., `research activity`), so it's a good but not perfectly discriminative signal.

**Verification Type:** [Deterministic] — This is a simple check for the presence of specific keywords in the entity name.

**Verification Query:** Does the Tail entity's name contain the suffix "activity", "procedure", "function", or "technique"?

**Where to Look:** The Tail entity name.

**Accept if:** The Tail name contains one of the following substrings: "activity", "procedure", "function", "technique".

**Concrete Example:**
- For `[Positive]`: Correct answer (`health care activity`): "The name `health care activity` contains the keyword 'activity'." — Hard Negative contrast: The name `geographic area` does not contain any of the target keywords.

**Rationale:** The `carries_out` relation connects an agent to an action. Entity names ending in "activity", "procedure", etc., explicitly label the entity as an action or process, making it a plausible candidate. This is a broad but useful heuristic.

---

## 3. Structural Patterns

### Pattern 3.1: Head is Location of Tail Activity

**Signal:** [Positive] — This pattern leverages the strong co-occurrence where the location of an activity is also the agent performing it.

**Confidence:** [High] — The existence of a `(Head, location_of, Tail)` edge is a very strong indicator of a close, active relationship, making `carries_out` highly probable. While not 100% accurate, its precision is very high.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge in the graph.

**Verification Query:** Does a `location_of` edge exist from the Head to the Tail candidate?

**Where to Check:** The Head entity's list of outgoing neighbors.

**Accept if:** The graph contains the edge `(Head, location_of, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): The Head `health care related organization` has the edge `- location_of -> \`laboratory procedure\`` in its neighbor list. — Hard Negative contrast: In Sample 2, the hard negative `molecular biology research technique` is not a `location_of` neighbor of `health care related organization`.

**Rationale:** For organizational heads, being the location of an activity is functionally close to performing it. An organization's premises are where its activities happen. This structural path is a powerful proxy for the `carries_out` relation.

### Pattern 3.2: Tail is an Activity-Type Node

**Signal:** [Positive] — This pattern uses graph structure to verify that the Tail candidate is of the correct semantic type (an activity that can be performed).

**Confidence:** [Medium] — This is an effective type check, confirming the Tail is an "activity". However, it doesn't distinguish between different activities, some of which may be incorrect for a specific Head.

**Verification Type:** [Deterministic] — This is a direct check for the existence of a specific edge type connected to the Tail.

**Verification Query:** Does the Tail candidate have at least one outgoing `carries_out_inv` edge in the graph?

**Where to Check:** The Tail entity's list of outgoing neighbors.

**Accept if:** The Tail's neighbor list contains any edge of the type `carries_out_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`laboratory procedure`): Its neighbor list contains `- carries_out_inv -> \`organization\``. — Hard Negative contrast: The neighbor list for `geographic area` contains no `carries_out_inv` edges.

**Rationale:** The presence of a `carries_out_inv` edge on a node structurally marks it as an "activity" or "procedure" that some other entity can perform. This is a more robust type check than relying on naming conventions alone and effectively filters out entities that are not actions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Type Pairing

**Signal:** [Positive] — This pattern enforces high-level semantic consistency for the relation.

**Confidence:** [Medium] — This is a fundamental rule for the relation's meaning, but it is very broad. It's good for eliminating absurd candidates but offers little discrimination between plausible ones.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Does the Head/Tail pair fall into one of two valid categories: (1) an organization-like entity carrying out a procedure/activity, or (2) a biological component carrying out a biological function?

**Where to Apply:** The general semantic types of the Head and Tail entities, as inferred from their names.

**Accept if:** The Head and Tail entities conform to a valid `Agent -> Action` pairing, such as `Organization -> Activity` or `Biological Component -> Biological Function`.

**Concrete Example:**
- For `[Positive]`: Principle: "The `carries_out` relation connects agents to actions they perform." — Correct answer type: The pair (`health care related organization`, `health care activity`) fits the `Organization -> Activity` template. The pair (`gene or genome`, `genetic function`) fits the `Biological Component -> Biological Function` template. — Hard Negative contrast: The pair (`organization`, `geographic area`) violates this principle, as a geographic area is not an action.

**Rationale:** This pattern captures the core semantics of the `carries_out` relation. It acts as a fallback and a basic sanity check, ensuring that any inferred triple is conceptually coherent, especially when more specific textual or structural signals are ambiguous or absent.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | High       | Semantic          | When the Head is a biological entity (e.g., `gene or genome`).             |
| 2    | 2.2        | [Negative] | High       | Semantic          | Always, to filter out candidates that are not actions (e.g., places, groups). |
| 3    | 3.1        | [Positive] | High       | Deterministic     | When the Head is an organization-type entity.                              |
| 4    | 3.2        | [Positive] | Medium     | Deterministic     | Always, to confirm the Tail is structurally an "activity" node.            |
| 5    | 2.3        | [Positive] | Medium     | Deterministic     | As a general signal when more precise patterns don't apply.                |
| 6    | 4.1        | [Positive] | Medium     | Semantic          | As a general fallback or for basic sanity checking.                        |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Rank 1 (Pattern 2.1):** Placed first due to its extremely high precision. For the biological subset of cases where it applies, the semantic name match is the most reliable signal.
- **Rank 2 (Pattern 2.2):** This negative filter is ranked high because it provides a highly reliable way to prune the search space by removing entire categories of invalid candidates.
- **Rank 3 (Pattern 3.1):** The `location_of` structural path is a very strong, direct piece of evidence linking a specific organizational Head to a specific activity Tail, making it more precise than general type checks.
- **Rank 4 (Pattern 3.2):** This structural type check is ranked above the textual keyword check (2.3) because graph structure is typically more reliable than naming conventions. It confirms the Tail is an "activity" type.
- **Rank 5 (Pattern 2.3):** The textual keyword pattern is a good, broad signal but is less precise than the structural patterns, as it can fire for both correct and incorrect "activity" candidates.
- **Rank 6 (Pattern 4.1):** The general knowledge pattern is ranked last as it is the most abstract and least discriminative. It's essential for defining the relation's scope but is best used as a fallback when other signals are weak.