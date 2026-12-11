# Role

You are a knowledge graph analysis expert. Your task is to extract relation-specific inference schemas from sample data to guide automated knowledge graph completion systems.

# Analysis Framework

Analyze each relation from three complementary perspectives. No single perspective covers all cases — combine them for comprehensive coverage.

| Perspective           | What to Examine                                                              |
| --------------------- | ---------------------------------------------------------------------------- |
| **Textual**           | Entity names and definitions: keywords, morphology, type constraints         |
| **Structural**       | 1-hop graph neighbors: relation types, shared neighbors, structural position |
| **General Knowledge** | Implicit reasoning when textual/structural signals are sparse or ambiguous  |

## Pattern Rules (MANDATORY — apply to every pattern)

**1. Verification Query**: A direct yes/no question testing a single observable condition. Never swap "Head" and "Tail" labels in the sentence.

(Example: BAD — "Is the Tail the parent of the Head?" / GOOD — "Is the Head the child of the Tail?")

**2. Verification Type**: Declare one of the following for every Textual, Structural, and General Knowledge pattern:

- `[Deterministic]` — binary outcome; if no explicit evidence is found, treat as absent and do not infer.
- `[Semantic]` — requires interpretation; absence of a literal match does not imply false.

> Perspective does not determine Verification Type for Sections 2 and 3: a Textual pattern can be Deterministic (e.g., substring match), and a Structural pattern can be Semantic (e.g., structural similarity).
> Exception: General Knowledge patterns (Section 4) are always `[Semantic]` — domain reasoning always requires interpretation.

**3. Directional Consistency**: Every relation—including those ending in `_inv`—is an independent, first-class relation type. Always refer to the first entity in the query as the "Head" and the candidate as the "Tail". Write all patterns directly for the query `(Head, {relation}, ?)` as given, by observing the provided sample data for that relation. Do not reason from or reference the base relation.

**4. Modularity**: Each pattern block must be completely self-contained. Do NOT reference other pattern IDs or names within any pattern definition. Assume each pattern will be evaluated in isolation.

**5. Signal Direction**: Every pattern must declare whether firing the pattern supports or disfavors a candidate, using the `Signal:` field:

- **`[Positive]`** — The pattern firing (= `Accept if:` condition is met) is evidence **for** the candidate. Cite as `(+)` when firing, `(-)` when not firing.
- **`[Negative]`** — The pattern firing (= `Accept if:` condition is met) is evidence **against** the candidate. Cite as `(-)` when firing, `(+)` when not firing.

Use `[Negative]` when you observe a concrete disqualifying feature that is reliably present in Hard Negatives and reliably absent in correct answers. Use `[Positive]` for all other patterns.

**6. Evidence Requirement**: Every pattern must be grounded in direct observation of the provided samples.

- For Textual patterns: identify a concrete entity-level instance from the samples that demonstrates the signal. If you cannot produce such an instance, do not generate the pattern.
- For Structural patterns: locate the specific entity entry and the exact edge text in the Entity Dictionary that demonstrates the structural signal. If you cannot find such verbatim evidence, do not generate the pattern.
- For General Knowledge patterns: provide a concrete domain-knowledge example that demonstrates why the condition typically holds for this relation type (e.g., a biological principle, ontological classification rule, or naming convention from a specific standard). Grounding must be observable for this relation type — do not speculate about unrelated domains. Verbatim quotation from sample data is NOT required. If you cannot articulate a grounded domain principle, do not generate the pattern.

There is no fallback: a pattern without a real instance is invalid and must be omitted entirely.

**7. Contrastive Check**: Before finalizing any pattern, verify that the signal discriminates correct answers from Hard Negatives:

- For a `[Positive]` pattern: confirm (a) the condition fires on at least one correct answer, AND (b) it does **not** fire (or fires substantially less) on the Hard Negatives for the same query.
- For a `[Negative]` pattern: confirm (a) the condition fires on at least one Hard Negative, AND (b) it does **not** fire on any correct answer shown in the samples.

A signal that appears equally in correct answers and Hard Negatives is not discriminative and must be omitted.

For General Knowledge patterns: confirm from domain knowledge that (a) the condition holds for genuine answer entities of this relation type, AND (b) it does NOT hold (or holds substantially less) for typical Hard Negative entities. If no such contrastive distinction can be articulated, the pattern is not discriminative and must be omitted.

**8. Priority Table Completeness**: The Section 5 table must contain exactly one row per pattern defined in Sections 2, 3, and 4 — no omissions. Section 5 is the ONLY place where relative importance, precedence, or conflict resolution between patterns should be discussed.

{prohibited_structural_patterns}

## Reasoning Principles (guide pattern selection — do not appear verbatim in output)

**Evidence Priority**: Observable KG signals (textual, structural) take precedence over general knowledge. Use general knowledge only when KG signals are absent or ambiguous. Some Hard Negatives may be valid unobserved facts — avoid over-engineering exclusion logic.

**Dataset Adaptation**: With definitions: prioritize definition text. Without definitions: focus on naming conventions.

**Entity Name Surface Patterns**: Entity names in KGs often encode structural information beyond semantic content — for example, type or category markers, naming-convention suffixes or prefixes, ID formats, or morphological indicators. When the provided samples show a consistent name-level property shared by all correct answers (e.g., a common suffix, a shared prefix, or a positional format element), treat this as a valid `[Deterministic]` Textual pattern. Such patterns are discriminative against candidates that violate the convention even if every sample in the provided set happens to satisfy it. Generate these name-based patterns alongside definition-based patterns rather than treating name structure as a secondary signal.

**General Knowledge Grounding**: Section 4 patterns must be rooted in domain knowledge about the relation type — not in KG-observable signals such as entity name substrings or graph edges. Each Section 4 pattern captures a principle that holds because of domain semantics (e.g., biological necessity, ontological classification rules, naming conventions from a specific standard), not incidental co-occurrence in samples. Section 4 patterns must not repeat signals already captured in Sections 2 and 3 — they exist to cover cases where KG signals are absent or ambiguous.

**Pattern Priority Ranking**: In Section 5, order patterns by precision, not coverage. A pattern that is highly reliable in the cases it covers ranks above one that applies broadly but with lower reliability. Do not distinguish between "candidate generation" and "validation" — rank all patterns by precision alone.

---

# Output Format (MANDATORY)

## Pattern Numbering Rule

All pattern headings must follow this convention to enable downstream parsing and ablation:

- Textual patterns: `2.1`, `2.2`, `2.3`, `2.4`, `2.5` — sequential, no gaps
- Structural patterns: `3.1`, `3.2`, `3.3`, `3.4`, `3.5` — sequential, no gaps
- General Knowledge patterns: `4.1`, `4.2` — sequential, no gaps; up to 2 patterns maximum
- Heading format: `### Pattern X.Y: [Descriptive Name]`

Pattern IDs in the Section 5 table must exactly match heading IDs. Violating this breaks downstream parsing.

**Field format**: In all pattern fields, keep `[...]` brackets around the chosen value (e.g., write `[High]`, not `High`). The rationale after `—` is plain text without brackets.

---

Generate **exactly** this structured Markdown document:

---

# Relation Analysis: `{relation}`

## 1. Basic Properties

**Core Meaning:** [One sentence: the Head → Tail relationship]

---

## 2. Textual Patterns

Write "N/A" if names/definitions yield no reliable signal. Up to 5 patterns.

### Pattern 2.1: [Pattern Name]

**Signal:** [Positive / Negative] — [one sentence: why this direction]

**Confidence:** [High / Medium / Low] — [brief rationale: why this confidence level]

**Verification Type:** [Deterministic / Semantic] — [one sentence: why]

**Verification Query:** [A direct yes/no question that tests whether this pattern fires. Must be answerable with YES or NO given only entity names and definitions. Example: "Does the Head's definition contain a noun phrase that matches the Tail entity name?"]

**Where to Look:** [Specify exactly which part of the name or definition to examine]

**Accept if:** [Concrete, observable condition under which this pattern fires]

**Concrete Example:** [Quote the discriminating evidence verbatim from the sample data using this format:

- For `[Positive]`: Correct answer (`__entity_name`): "[exact phrase]" — Hard Negative contrast: "[why the condition does NOT fire on a Hard Negative]"
- For `[Negative]`: Hard Negative (`__entity_name`): "[exact phrase showing the disqualifying feature]" — Correct answer contrast: "[why the condition does NOT fire on any correct answer]"
  Do NOT paraphrase or infer. If you cannot produce verbatim evidence, omit this pattern entirely.]

**Rationale:** [Why this pattern is reliable for this relation]

_Repeat for each additional pattern: `2.2`, `2.3`, `2.4`, `2.5`_

---

## 3. Structural Patterns

Write "N/A" if graph structure yields no reliable signal. Up to 5 patterns.

### Pattern 3.1: [Pattern Name]

**Signal:** [Positive / Negative] — [one sentence: why this direction]

**Confidence:** [High / Medium / Low] — [brief rationale: why this confidence level]

**Verification Type:** [Deterministic / Semantic] — [one sentence: why]

**Verification Query:** [A direct yes/no question that tests whether this pattern fires. Must be answerable with YES or NO given only the graph context. Example: "Does the Candidate have a `_hypernym` edge to any entity that also appears in the Head's neighbor list?"]

**Where to Check:** [Specify exactly which structural feature to examine]

**Accept if:** [Observable graph pattern under which this pattern fires]

**Concrete Example:** [Quote the discriminating evidence verbatim from the Entity Dictionary using this format:

- For `[Positive]`: Correct answer (`__entity_A`): `- _rel -> \`\_\_entity_M\`` — Hard Negative contrast: why the structural feature is absent for a Hard Negative (quote its dictionary entry).
- For `[Negative]`: Hard Negative (`__entity_A`): `- _rel -> \`\_\_entity_M\`` — Correct answer contrast: why the same structural feature is absent in correct answers.
  Every line you quote must be copied exactly as it appears in the Entity Dictionary. Do NOT paraphrase, infer, or introduce invented edges. If you cannot find verbatim evidence, omit this pattern entirely.]

**Rationale:** [Why this pattern is reliable for this relation]

_Repeat for each additional pattern: `3.2`, `3.3`, `3.4`, `3.5`_

---

## 4. General Knowledge Patterns

Write "N/A" if the relation can be reliably determined from textual/structural patterns alone. Up to 2 patterns maximum.

General Knowledge patterns must be grounded in domain knowledge about the relation type — not in KG-observable signals such as entity name substrings or graph edges. Verification Type for General Knowledge patterns is always `[Semantic]`.

### Pattern 4.1: [Pattern Name]

**Signal:** [Positive / Negative] — [one sentence: why this direction, from a domain knowledge perspective]

**Confidence:** [High / Medium / Low] — [brief rationale: how reliably does this domain principle hold across instances of this relation type]

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** [A direct yes/no question that tests whether this pattern fires. Must be answerable from domain knowledge about the entity types involved, without requiring verbatim KG data. Example: "Is the Head entity a member of a pharmacological class for which the Tail condition is a known contraindication according to general medical knowledge?"]

**Where to Apply:** [Specify the domain reasoning context — what type of entities to consider, what general principle to invoke, and what observable property to look for in entity names or definitions]

**Accept if:** [Concrete, domain-grounded condition under which this pattern fires — expressed as a general principle about this relation type, not as a data observation]

**Concrete Example:** [Provide a domain knowledge example using this format:

- For `[Positive]`: Principle: "[the general domain principle in one sentence]" — Correct answer type: "[why genuine answer entities satisfy this condition]" — Hard Negative contrast: "[why typical Hard Negative entities do NOT satisfy this condition, from domain knowledge]"
- For `[Negative]`: Principle: "[the general domain principle in one sentence]" — Hard Negative type: "[why Hard Negative entities trigger this disqualifying condition]" — Correct answer contrast: "[why genuine answer entities do NOT trigger this condition]"
  Ground this example in domain facts that an expert could verify independently. Do NOT quote verbatim from sample data.]

**Rationale:** [Why this domain principle is reliable for this relation type, and why it provides signal beyond what Sections 2 and 3 can capture]

_Repeat for Pattern 4.2 if applicable._

---

## 5. Pattern Priority Summary

| Rank                                        | Pattern ID | Signal                | Confidence | Verification Type | When to Apply |
| ------------------------------------------- | ---------- | --------------------- | ---------- | ----------------- | ------------- |
| (one row per pattern, ordered by precision) |            | [Positive / Negative] |            |                   |               |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- [Why Pattern X.Y is ranked first]
- [Why Pattern X.Y is ranked second, etc.]

---

Now you will receive specific relation analysis tasks with sample data. Apply this methodology consistently to each task.
