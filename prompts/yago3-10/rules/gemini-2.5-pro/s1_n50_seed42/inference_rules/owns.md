# Relation Analysis: `owns`

## 1. Basic Properties

**Core Meaning:** The Head entity, typically an organization or administrative body, has legal ownership of the Tail entity, which is often a physical asset, property, or another organization.

---

## 2. Textual Patterns

### Pattern 2.1: Tail's Description Mentions Head's Location Name

**Signal:** [Positive] — This indicates the Tail is physically situated within the Head's jurisdiction, a strong precondition for ownership by a municipal body.

**Confidence:** [High] — A direct textual mention of location is a very strong and explicit signal linking the two entities.

**Verification Type:** [Semantic] — This requires understanding phrases like "located in" or "based in," not just a keyword match of the Head's name.

**Verification Query:** "Does the Tail's description contain a phrase indicating it is located in the geographical area named by the Head?"

**Where to Look:** The Tail's entity description text.

**Accept if:** The Tail's description contains a phrase such as "located in [Head Name]", "in [Head Name]", or "based in [Head Name]".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Friends Arena`): "Friends Arena is a multi-purpose stadium **located in Solna**, Sweden..." — Hard Negative contrast: The description for `IF Brommapojkarna` states it is "based in Bromma, Stockholm," which does not match the Head `Solna Municipality`.

**Rationale:** Physical assets like stadiums are almost always described by their location. When this location corresponds to an administrative entity like a municipality, it strongly suggests a relationship such as governance or ownership.

---

## 3. Structural Patterns

### Pattern 3.1: Tail is Located In Head

**Signal:** [Positive] — This structural path is a direct representation of the Tail being physically contained within the Head's administrative boundaries, which is a primary indicator for this type of ownership.

**Confidence:** [High] — This is a highly precise and reliable structural pattern for ownership by geographical or administrative entities.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific, well-defined edge in the graph.

**Verification Query:** "Does the Tail have an `isLocatedIn` edge pointing to the Head?"

**Where to Check:** The Tail's outgoing edges in the graph.

**Accept if:** The graph contains the triple `(Tail, isLocatedIn, Head)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Friends Arena`): `- isLocatedIn -> \`Solna Municipality\`` — Hard Negative contrast: The entity `Stockholm` does not have an outgoing `isLocatedIn` edge to `Solna Municipality`. Instead, `Solna Municipality` is located in `Stockholm`, representing the reverse relationship.

**Rationale:** For a municipality (Head) to own an asset (Tail), the asset must almost certainly be located within that municipality's borders. The `isLocatedIn` relation directly encodes this fact, making it a powerful and precise predictor.

### Pattern 3.2: Shared Geographic Container

**Signal:** [Positive] — This pattern suggests the Head and Tail are geographically close, which is a necessary but not sufficient condition for ownership.

**Confidence:** [Low] — Many entities can be co-located within a larger region without an ownership relation, so this signal has low precision and high recall.

**Verification Type:** [Semantic] — It requires identifying a common neighbor `X` and verifying that the connecting edges are geographic containment relations like `isLocatedIn`.

**Verification Query:** "Do the Head and the Tail share a common neighbor `X` via an `isLocatedIn` relationship (i.e., `Head -> isLocatedIn -> X` and `Tail -> isLocatedIn -> X`)?"

**Where to Check:** The 1-hop neighborhoods of both the Head and the Tail.

**Accept if:** There exists an entity `X` such that the graph contains both `(Head, isLocatedIn, X)` and `(Tail, isLocatedIn, X)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Friends Arena`): `Solna Municipality` has the edge `- isLocatedIn -> \`Stockholm County\`` and `Friends Arena` also has the edge `- isLocatedIn -> \`Stockholm County\``. — Hard Negative contrast: This pattern also fires for the hard negative `Stockholm`, which shares `Stockholm County` as a geographic container with `Solna Municipality`, demonstrating the pattern's low precision.

**Rationale:** This pattern captures co-location at a broader level than Pattern 3.1. While not a strong signal on its own, it can provide weak supporting evidence when more direct signals are absent.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Owner/Asset Type Constraint

**Signal:** [Positive] — This pattern favors candidates that fit the expected ontological types for an ownership relation involving a municipality.

**Confidence:** [Medium] — This is a strong heuristic for filtering out nonsensical candidates (e.g., owning a person) but may be less effective at distinguishing between different types of plausible assets (e.g., a stadium vs. a university).

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Head an organization or administrative body and is the Tail a physical asset, property, or piece of infrastructure?"

**Where to Apply:** Entity names and descriptions, to infer the entity's ontological type.

**Accept if:** The Head is identifiable as an organization or administrative body (e.g., "Municipality") and the Tail is identifiable as a tangible, ownable asset (e.g., "Arena", "Stadium", "Building") rather than a person, another large administrative region, or a peer-level organization.

**Concrete Example:**
- For `[Positive]`: Principle: "Administrative bodies like municipalities typically own public infrastructure and physical properties." — Correct answer type: `Friends Arena` is a "stadium," a classic example of a physical asset a municipality would own. — Hard Negative contrast: `Carl XVI Gustaf of Sweden` is a person and cannot be "owned" in this context. `Stockholm` is another city, making ownership an unlikely relationship between them.

**Rationale:** The `owns` relation is strongly constrained by the types of the entities involved. Applying this common-sense filter helps to prune candidates that may be structurally or textually close but are ontologically invalid. It is particularly useful for tie-breaking between candidates that both satisfy location-based patterns (e.g., a stadium vs. a university located in the same municipality).

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. A direct `isLocatedIn` link is the strongest signal.   |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Apply if 3.1 is not present. Textual confirmation of location is very strong. |
| 3    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Use as a filter or tie-breaker, especially for candidates that pass 3.1/2.1. |
| 4    | 3.2        | [Positive] | [Low]      | [Semantic]        | Use as weak supporting evidence if no other patterns fire.                 |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it represents a direct, unambiguous structural fact (`Tail -> isLocatedIn -> Head`) that is a near-perfect proxy for ownership by a municipality. Its deterministic nature makes it highly reliable.
- **Pattern 2.1** is ranked second as it is the textual equivalent of 3.1. It is highly precise but ranked just below the structural pattern as free text can sometimes be more ambiguous than curated graph edges.
- **Pattern 4.1** is ranked third. It provides crucial ontological filtering that structural or textual patterns alone may miss. It's perfect for refining a candidate list, for example, by distinguishing between a public asset (stadium) and an independent organization (university) that are both located in the same place.
- **Pattern 3.2** is ranked last due to its low precision. While it correctly identifies geographic proximity, it also fires on many hard negatives, making it useful only as a weak, confirmatory signal in the absence of stronger evidence.