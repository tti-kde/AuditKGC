# Relation Analysis: `owns_inv`

## 1. Basic Properties

**Core Meaning:** The Tail is an entity that owns the Head entity.

---

## 2. Textual Patterns

### Pattern 2.1: Owner Keywords in Definition

**Signal:** [Positive] — The presence of ownership-related keywords in the Tail's definition is strong evidence that it is an owning entity.

**Confidence:** [High] — A definition explicitly stating that an entity owns other entities of the Head's type is a direct and reliable signal.

**Verification Type:** [Semantic] — This pattern requires interpreting the meaning of words like "owning" and "company" in the context of the definition, not just literal string matching.

**Verification Query:** Does the Tail's definition contain keywords indicating it is an owning entity, such as "owning", "operating", "company", or "group"?

**Where to Look:** The Tail's entity definition text.

**Accept if:** The definition text includes words or phrases that describe the entity's function as an owner or a corporate body.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anschutz Entertainment Group`): "Anschutz Entertainment Group is a global live entertainment and sports company, known for **owning** and operating a variety of venues, **sports teams**, and music festivals around the world." — Hard Negative contrast: The definition for `SK Brann` ("SK Brann is a professional football club...") describes it as a club, not an owner of other clubs.

**Rationale:** This pattern directly captures the semantics of the `owns` relation. An entity whose primary description involves "owning" things is a prime candidate for being an owner.

### Pattern 2.2: Corporate Suffix in Name

**Signal:** [Positive] — The presence of a common corporate suffix in the Tail's name suggests it is a business entity capable of ownership.

**Confidence:** [Medium] — While many owning entities have such suffixes, not all do, and it's possible for a name to be misleading. However, it serves as a good heuristic.

**Verification Type:** [Deterministic] — This is a simple check for the presence of a specific substring at the end of the entity's name.

**Verification Query:** Does the Tail's name end with a common corporate suffix (e.g., "Group", "Company", "Inc.", "LLC")?

**Where to Look:** The Tail's entity name.

**Accept if:** The name string ends with a known corporate identifier.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anschutz Entertainment Group`): "Anschutz Entertainment **Group**" — Hard Negative contrast: The name `Hammarby IF` does not contain a corporate suffix; it identifies the entity as a sports club (Idrottsförening).

**Rationale:** Naming conventions often encode entity types. In business and sports, holding companies and parent corporations frequently use suffixes like "Group" or "Company" to denote their corporate structure, distinguishing them from the operational entities (like teams) they might own.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate Has `owns` Edges

**Signal:** [Positive] — If a candidate entity already has outgoing `owns` relationships in the graph, it demonstrates its capability and role as an owner.

**Confidence:** [High] — This is direct structural evidence that the candidate entity is an "owner". An entity that owns other things is a very strong candidate for owning the Head entity as well.

**Verification Type:** [Deterministic] — This pattern involves a straightforward check of the candidate's outgoing edges for a specific relation type.

**Verification Query:** Does the Tail have at least one outgoing `owns` edge to any other entity?

**Where to Check:** The Tail's neighbor list in the entity dictionary.

**Accept if:** The neighbor list for the Tail entity contains one or more `owns ->` entries.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Anschutz Entertainment Group`): `- owns -> \`\_\_Eisbären Berlin\``, `- owns -> \`\_\_Houston Dynamo\``, `- owns -> \`\_\_Staples Center\`` — Hard Negative contrast: The neighbor list for `Hammarby IF` shows relations like `isAffiliatedTo_inv` and `playsFor_inv`, but no outgoing `owns` edges.

**Rationale:** This pattern leverages the existing graph structure to identify entities that have been established as owners. It's a highly reliable indicator because it's based on verified facts of the same type.

### Pattern 3.2: Shared Player Negative Signal

**Signal:** [Negative] — Sharing players indicates that the Head and Tail are peer entities (two different teams a player has been on), not in a hierarchical owner/owned relationship.

**Confidence:** [High] — In the context of sports teams, this is a very strong indicator of a peer relationship. Owners are not teams and do not share players in the same way.

**Verification Type:** [Deterministic] — This is a check for common neighbors between the Head and Tail under specific, observable edge types.

**Verification Query:** Do the Head and the Tail share one or more neighbors via an `isAffiliatedTo_inv` or `playsFor_inv` relation?

**Where to Check:** The neighbor lists of both the Head and the Tail.

**Accept if:** There is at least one entity that appears as a neighbor to both the Head and the Tail with an incoming `isAffiliatedTo_inv` or `playsFor_inv` edge.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Hammarby IF`): Shares `Erkan Zengin`, `Lars Eriksson (footballer)`, `Petter Andersson`, etc. with the Head. For instance, `Hammarby Fotboll` has `- isAffiliatedTo_inv -> \`\_\_Erkan Zengin\`` and `Hammarby IF` also has `- isAffiliatedTo_inv -> \`\_\_Erkan Zengin\``. — Correct answer contrast: `Anschutz Entertainment Group` has no neighbors in common with `Hammarby Fotboll`.

**Rationale:** This pattern effectively disambiguates between the target `owns_inv` relation and other semantically different but structurally close relationships. Hard negatives are often structurally similar peers, and this pattern exploits that fact to disqualify them.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Plausible Ownership Model

**Signal:** [Positive] — This pattern favors candidates that fit a real-world model of ownership, where a corporate entity owns an operational asset.

**Confidence:** [Medium] — This requires reasoning about entity types based on their names and descriptions, but it's a reliable way to filter out implausible candidates, especially when textual or structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail a private corporate entity and is the Head a type of asset (like a sports club) that can be privately owned?

**Where to Apply:** Apply this reasoning to the entity names and descriptions, considering real-world governance structures for different types of organizations.

**Accept if:** The Tail is identifiable as a private business/corporation/investment group, and the Head is an ownable asset. This would exclude entities like national teams, which are typically governed by public federations.

**Concrete Example:**
- For `[Positive]`: Principle: "Private corporations can own sports clubs, but national teams are governed by public federations and are not 'owned' in the same commercial sense." — Correct answer type: `Anschutz Entertainment Group` is a global corporation, a type of entity that commonly owns sports franchises like `Hammarby Fotboll`. — Hard Negative contrast: `Sweden national football team` represents a country and is managed by the Swedish Football Association, a governing body. It cannot be "owned" by a private company, making it an invalid candidate.

**Rationale:** This pattern encodes fundamental domain knowledge about how ownership works in the real world. It helps to prune candidates that are structurally or textually similar but semantically implausible, such as confusing a national team with a privately-owned club team.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always check first; direct structural evidence of being an owner.          |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | When definitions are available; strong semantic evidence of being an owner.  |
| 3    | 3.2        | [Negative] | [High]     | [Deterministic]   | As a strong filter to disqualify peer entities like other teams.           |
| 4    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | As a useful heuristic when definitions are sparse or names are structured. |
| 5    | 4.1        | [Positive] | [Medium]   | [Semantic]        | As a fallback or sanity check, especially for ruling out implausible types. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because existing `owns` edges are the most direct and unambiguous structural evidence that a candidate is an owner.
- **Pattern 2.1** is ranked second. An explicit mention of "owning" in a definition is nearly as strong as structural evidence and captures the relation's core meaning.
- **Pattern 3.2** is a high-precision negative filter. It is ranked third because its primary role is to disqualify incorrect candidates that look similar, which is crucial after initial positive candidates are identified.
- **Pattern 2.2** is a useful but less reliable heuristic based on naming conventions, making it a good secondary signal but not a primary one.
- **Pattern 4.1** is ranked last as it relies on general knowledge, making it less automated than KG-based signals. It's the perfect fallback for when other signals are missing or to provide a final semantic sanity check.