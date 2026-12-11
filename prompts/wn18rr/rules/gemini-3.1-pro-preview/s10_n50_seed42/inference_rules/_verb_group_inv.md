# Relation Analysis: `_verb_group`

## 1. Basic Properties

**Core Meaning:** The Head verb and the Tail verb belong to the same semantic verb group, meaning they represent closely related senses, synonyms, or nuanced variations of the same fundamental action or state.

---

## 2. Textual Patterns

### Pattern 2.1: Base Word Match

**Signal:** [Positive] — Verbs in the same verb group are frequently just different specific senses of the exact same word.

**Confidence:** [High] — When the base word matches exactly, it is highly probable that the two synsets are grouped together to link their related senses.

**Verification Type:** [Deterministic] — Can be verified by exact string matching of the entity names before the part-of-speech tag.

**Verification Query:** Does the Head entity name and the Tail entity name share the exact same base word (the string preceding `_VB_`)?

**Where to Look:** Entity names

**Accept if:** The substring before the `_VB_` tag in the Head entity name is identical to the substring before the `_VB_` tag in the Tail entity name.

**Concrete Example:**
- Correct answer (`__suppurate_VB_1`): "__suppurate" — Hard Negative contrast: "__cauterize does not match the Head's base word __suppurate"

**Rationale:** WordNet uses `_verb_group` to cluster different fine-grained senses of the same verb. A shared base word is a direct textual indicator of this clustering.

### Pattern 2.2: Shared Keyword in Definition

**Signal:** [Positive] — Verbs in the same group describe the same core action, which is often reflected by using the same defining vocabulary.

**Confidence:** [Medium] — Definitions of related verbs naturally overlap, though some hard negatives may also share common words by coincidence.

**Verification Type:** [Semantic] — Requires identifying prominent, non-stopword verbs or nouns that carry the core meaning.

**Verification Query:** Does the Tail's definition contain a prominent verb or noun that is also present in the Head's definition or entity name?

**Where to Look:** Entity definitions and names

**Accept if:** A key descriptive word from the Head's name or definition appears explicitly in the Tail's definition.

**Concrete Example:**
- Correct answer (`__take_VB_40`): "proceed along in a vehicle; "We drive the turnpike to work"" — Hard Negative contrast: "The definition of `__wander_VB_3` ("go via an indirect route or at no set pace; "After dinner, we wandered into town"") does not contain the keyword 'drive' from the Head `__drive_VB_1`."

**Rationale:** Because verb groups link semantically overlapping concepts, lexicographers frequently use the same core terminology (or even one verb to define the other) when writing their definitions.

---

## 3. Structural Patterns

### Pattern 3.1: Symmetric Relation Check

**Signal:** [Positive] — The `_verb_group` relation is inherently symmetric in the knowledge graph; if A is grouped with B, B is grouped with A.

**Confidence:** [High] — If this edge is present in the graph, it is a definitive confirmation of the relationship.

**Verification Type:** [Deterministic] — Requires an exact match of a specific edge in the dictionary.

**Verification Query:** Does the Candidate have a `_verb_group` edge pointing to the Head entity?

**Where to Check:** Candidate's neighbor list in the Entity Dictionary

**Accept if:** The Candidate's dictionary entry contains a `- _verb_group -> \`Head\`` edge.

**Concrete Example:**
- Correct answer (`__extend_VB_3`): `- _verb_group -> \`__cover_VB_9\`` — Hard Negative contrast: `__spread_over_VB_1` lacks this edge (quote its dictionary entry: `- _verb_group -> \`__cover_VB_1\``).

**Rationale:** Verb groups are undirected clusters represented as symmetric directed edges in the graph. The presence of the reverse edge is the strongest possible structural proof of the relation.

### Pattern 3.2: Shared Derivationally Related Forms

**Signal:** [Positive] — Verbs that mean the same thing typically share the exact same noun or adjective derivations.

**Confidence:** [High] — Sharing a specific derivationally related form is a highly precise indicator of deep semantic equivalence.

**Verification Type:** [Deterministic] — Requires an exact match of a target entity in both neighbor lists.

**Verification Query:** Does the Candidate share at least one `_derivationally_related_form` neighbor with the Head?

**Where to Check:** Neighbor lists of both Head and Candidate

**Accept if:** There is an exact match between a `_derivationally_related_form` target of the Head and a `_derivationally_related_form` target of the Candidate.

**Concrete Example:**
- Correct answer (`__tote_up_VB_1`): `- _derivationally_related_form -> \`__adder_NN_2\`` — Hard Negative contrast: `__aggregate_VB_1` lacks this shared neighbor (quote its dictionary entry: `- _derivationally_related_form -> \`__totality_NN_3\``).

**Rationale:** Because verbs in a verb group are semantically identical or very close, they naturally map to the same morphological derivatives (e.g., "add" and "tote up" both relating to "adder").

---

## 4. General Knowledge Patterns

### Pattern 4.1: Semantic Synonymy or Troponymy

**Signal:** [Positive] — Verbs in a verb group represent semantically overlapping concepts that can often be substituted for one another.

**Confidence:** [High] — True synonymy or near-synonymy is the fundamental linguistic basis for this relation.

**Verification Type:** [Semantic] — Requires linguistic reasoning about the fundamental actions described by the verbs.

**Verification Query:** Are the Head and Tail verbs considered synonyms, near-synonyms, or different specific senses of the same core action in general linguistics?

**Where to Apply:** Entity definitions and general linguistic knowledge

**Accept if:** The verbs describe the same fundamental action, state, or process, often differing only in nuance, context, or specific application.

**Concrete Example:**
- Principle: "Verbs in a verb group represent semantically overlapping concepts that can often be substituted for one another in specific contexts." — Correct answer type: "`__use_VB_5` and `__utilize_VB_1` both describe the fundamental action of employing something for a purpose." — Hard Negative contrast: "`__re-create_VB_1` describes making something anew, which is a distinct action from simply using it."

**Rationale:** The `_verb_group` relation is designed to cluster verb synsets that are semantically related, capturing synonymy that spans across different fine-grained synsets when structural graph signals are missing.

### Pattern 4.2: Domain-Specific Action Equivalence

**Signal:** [Positive] — In specialized domains, multiple verbs might describe the exact same procedure or operation.

**Confidence:** [Medium] — Domain equivalence is a strong signal, though care must be taken not to conflate distinct operations within the same domain.

**Verification Type:** [Semantic] — Requires domain knowledge to determine if two actions are functionally equivalent.

**Verification Query:** Do the Head and Tail verbs describe equivalent actions within a specific domain (e.g., mathematics, driving, medicine)?

**Where to Apply:** Entity definitions and domain context

**Accept if:** Both verbs refer to the same domain-specific operation or activity.

**Concrete Example:**
- Principle: "Verb groups often link domain-specific terminology with general terminology for the exact same action." — Correct answer type: "`__add_together_VB_2` and `__tote_up_VB_1` both describe the mathematical operation of summation." — Hard Negative contrast: "`__average_out_VB_2` describes a different mathematical operation (averaging rather than summing)."

**Rationale:** WordNet groups verbs together to show their equivalence, which is particularly useful for linking formal domain operations with colloquial or alternative terms for the same process.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply |
| ---- | ---------- | ---------- | ---------- | ----------------- | ------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first. If the symmetric edge exists, the relation is guaranteed. |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | Apply when 3.1 is absent. A shared base word is a highly reliable indicator of grouped senses. |
| 3    | 3.2        | [Positive] | [High]     | [Deterministic]   | Apply when 2.1 is absent. Shared morphological derivatives strongly imply semantic equivalence. |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | Apply when deterministic signals are absent. Shared defining vocabulary indicates semantic overlap. |
| 5    | 4.1        | [Positive] | [High]     | [Semantic]        | Fallback when KG signals are sparse. Use linguistic knowledge to identify synonymy. |
| 6    | 4.2        | [Positive] | [Medium]   | [Semantic]        | Fallback for domain-specific verbs where equivalence requires specialized knowledge. |

**Priority rationale:**
- **Pattern 3.1** is ranked first because the `_verb_group` relation is structurally symmetric; the presence of the reverse edge is definitive proof.
- **Pattern 2.1** is ranked second because WordNet frequently uses this relation to group different senses of the exact same word, making base word matching highly precise.
- **Pattern 3.2** is ranked third as shared derivationally related forms provide a rigorous structural anchor for semantic equivalence.
- **Pattern 2.2** is ranked fourth because while shared keywords indicate semantic overlap, they are more prone to coincidental matches than exact structural or morphological links.
- **Patterns 4.1 and 4.2** are ranked last as they rely on external linguistic and domain reasoning, serving as necessary fallbacks when the graph is incomplete and textual signals are ambiguous.