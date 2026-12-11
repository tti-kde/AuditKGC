# Relation Analysis: `livesIn_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a location, and the Tail is a person who lives in that location. This is the inverse of the `livesIn` relation, meaning it finds entities `X` for which the triple `(X, livesIn, Head)` is true.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Lives in Containing Region

**Signal:** [Negative] — This pattern identifies candidates who are already known to live in a broader region (like a state or country) that contains the Head location, making them less likely to be the correct answer for the more specific Head location.

**Confidence:** [High] — This is a very reliable signal for "near-miss" hard negatives. KGs often aim for the most specific fact, so an existing, broader fact for a candidate makes them a poor choice.

**Verification Type:** [Deterministic] — This pattern is based on a direct check of existing edges in the graph.

**Verification Query:** Does the Tail have an outgoing `livesIn` edge to an entity which is also a neighbor of the Head via an `isLocatedIn` edge?

**Where to Check:** The outgoing `livesIn` edges of the Tail candidate, and the outgoing `isLocatedIn` edges of the Head entity.

**Accept if:** The set of the Tail's `livesIn` neighbors has a non-empty intersection with the set of the Head's `isLocatedIn` neighbors.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Ed Jew`): `- livesIn -> \`California\`` — Correct answer contrast: The correct answer `Jackie Speier` has no outgoing `livesIn` edges in the provided data, so the condition cannot fire. The Head entity `Hillsborough, California` has the edge `- isLocatedIn -> \`California\``, creating the disqualifying overlap for `Ed Jew`.

**Rationale:** This pattern effectively filters out candidates for whom a geographical fact is already known, but at a less specific level than the query requires. For example, if a person is known to live in "California", they are a poor candidate for a new fact stating they live in "Hillsborough, California", as this would be redundant or conflicting with the goal of having the most specific location. This pattern fired for 4 out of 5 hard negatives.

### Pattern 3.2: Lives in a Different Specific Location

**Signal:** [Negative] — This pattern identifies candidates who are already known to live in a different, specific location, making it unlikely they also live at the Head location, based on the assumption of a single primary residence.

**Confidence:** [Medium] — This is a strong heuristic, as people usually have one primary residence. However, it's not strictly impossible for someone to have multiple homes, so it's rated as medium confidence rather than high.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a `livesIn` edge to a location that is not a known super-region of the Head.

**Verification Query:** Does the Tail have an outgoing `livesIn` edge to a location `L`, where `L` is not the Head, and the Head does not have an `isLocatedIn` edge to `L`?

**Where to Check:** The Tail's outgoing `livesIn` edges and the Head's outgoing `isLocatedIn` edges.

**Accept if:** The Tail has a `livesIn` neighbor that is not the Head itself and is not present in the Head's `isLocatedIn` neighbors.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Larry Ellison`): `- livesIn -> \`Woodside, California\`` — Correct answer contrast: The correct answer `Jackie Speier` has no `livesIn` edges, so this pattern does not fire. The Head `Hillsborough, California` does not have an `isLocatedIn` edge to `Woodside, California`, so the condition fires for `Larry Ellison`, marking him as a negative candidate.

**Rationale:** This pattern captures a mutual exclusivity principle. If the knowledge graph already asserts that a person lives in City A, they are a poor candidate for a new assertion that they live in City B. This complements Pattern 3.1 by handling candidates who have a specific, but different, residence listed, rather than a broad regional one.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Person/Location Type Constraint

**Signal:** [Positive] — This pattern validates that the candidate pair conforms to the fundamental semantic types required by the relation.

**Confidence:** [High] — The relation `livesIn_inv` definitionally connects a location to a person. Any candidate pair that violates this is incorrect.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge and entity descriptions/properties, is the Head a geographical location and is the Tail a person?

**Where to Apply:** The entity descriptions and characteristic graph edges (e.g., `isLocatedIn` for locations, `hasGender` or `wasBornIn` for people).

**Accept if:** The Head entity can be classified as a location and the Tail entity can be classified as a person.

**Concrete Example:**
- For `[Positive]`: Principle: "The `livesIn` relation connects a person to a location." — Correct answer type: The correct answer `Jackie Speier` is a "politician" and has a `hasGender` edge, indicating she is a person. The Head `Hillsborough, California` is a "residential community" and has `isLocatedIn` edges, indicating it is a location. — Hard Negative contrast: This pattern does not discriminate against the provided hard negatives as they are all also people. However, it would correctly reject a candidate like `Oracle Corporation` because a company cannot "live in" a city in this context.

**Rationale:** This pattern enforces the basic ontological constraints of the relation. While not discriminative among the highly plausible candidates provided in the sample, it is a crucial first-pass filter to eliminate fundamentally incorrect entity types and is a necessary condition for any valid answer.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | To filter candidates who already live in a broader region containing the Head. |
| 2    | 3.2        | [Negative] | [Medium]   | [Deterministic]   | To filter candidates who already live in a different, specific location.       |
| 3    | 4.1        | [Positive] | [High]     | [Semantic]        | As a fundamental check that the Head is a location and the Tail is a person. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because it is a high-precision negative filter that correctly identifies the most common and difficult type of "near-miss" hard negative in this context. Its logic is very sound for knowledge graph completion.
- **Pattern 3.2** is ranked second as it provides a complementary negative signal that handles a different class of hard negatives (those with conflicting specific locations). It is also highly precise, though based on a slightly weaker assumption (single residence) than Pattern 3.1.
- **Pattern 4.1** is ranked last. While it has high confidence and is definitionally true, it does not help discriminate between the plausible candidates in the sample, all of which satisfy this basic type constraint. It serves as a foundational sanity check rather than a competitive filter in this case.