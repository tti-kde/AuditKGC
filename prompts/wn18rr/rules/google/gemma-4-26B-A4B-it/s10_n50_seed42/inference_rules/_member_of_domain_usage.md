# Relation Analysis: `_member_of_domain_usage`

## 1. Basic Properties

**Core Meaning:** The Head entity represents a linguistic, conceptual, or functional category (e.g., a descriptor like 'slang', 'trademark', or 'portmanteau'), and the Tail entity is a specific instance or domain that exemplifies that category.

---

## 2. Textual Patterns

### Pattern 2.1: Linguistic Mechanism Manifestation

**Signal:** [Positive] — The Tail's name or definition explicitly demonstrates the linguistic mechanism described by the Head.

**Confidence:** [High] — If the Head describes a formal linguistic process (like forming portmanteaus or intensifiers), the Tail must logically embody that process.

**Verification Type:** [Semantic] — Requires interpreting the meaning of the Tail's name or definition to see if it aligns with the Head's category.

**Verification Query:** Does the Tail entity's name or definition exemplify the specific linguistic feature or process defined by the Head?

**Where to Look:** Examine the Head's definition and the Tail's name and definition.

**Accept if:** The Head specifies a process (e.g., "joining two words") and the Tail is an instance of that process (e.g., "brunch").

**Concrete Example:**
- For `[Positive]`: Correct answer (`__brunch_NN_1`): "[combination breakfast and lunch]" (implied portmanteau) — Hard Negative contrast: `__motel_room_NN_1` does not represent the portmanteau mechanism itself, but a location.
- For `[Positive]`: Correct answer (`__madly_RB_3`): "[used as intensives]" — Hard Negative contrast: `__immoderate_JJ_1` is a qualitative adjective, not a linguistic intensive.

**Rationale:** This pattern captures the core semantic requirement that the Tail must be an instance of the Head's descriptive category.

### Pattern 2.2: Identity-as-Descriptor Match

**Signal:** [Positive] — The Tail's name functions as the specific instantiation of the Head's category (e.g., the name itself is the trademark).

**Confidence:** [Medium] — This is highly effective for "naming" relations but may not apply to all conceptual categories.

**Verification Type:** [Semantic] — Requires determining if the entity name is used as the specific token for the category.

**Verification Query:** Is the Tail's name itself a primary example of the category defined by the Head?

**Where to Look:** Examine the Tail's name.

**Accept if:** For a Head like `trademark`, the Tail's name is a recognizable brand name rather than a generic scientific or descriptive term.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__st._joseph_NN_2`): "[trade names Bayer, Empirin, and St. Joseph]" — Hard Negative contrast: `__ipratropium_bromide_NN_1` is a generic chemical name, even though it has an associated trade name.

**Rationale:** This distinguishes between an entity that *has* a property and an entity that *is* the specific manifestation of that property.

---

## 3. Structural Patterns

### Pattern 3.1: Sibling/Peer Disqualification

**Signal:** [Negative] — The Candidate is a "sibling" to the Head (sharing a hypernym) rather than a member of the Head's usage.

**Confidence:** [High] — This is a primary method for filtering out "graph-structural" hard negatives that are topologically close but semantically incorrect.

**Verification Type:** [Deterministic] — Based on whether the candidate and head share a specific hypernym in the graph.

**Verification Query:** Do the Head and the Candidate share a common hypernym, while the Head is a known subtype of that hypernym?

**Where to Check:** Examine the `_hypernym` edges for both the Head and the Candidate.

**Accept if:** Both Head and Candidate are linked to the same parent (e.g., `trope`), implying they are parallel concepts rather than one being a usage of the other.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`__lens_NN_3`): `- _member_of_domain_usage_inv -> \`__trope_NN_1\`` — Correct answer contrast: `__face_NN_5` is a synecdoche (usage), not a peer trope in the same way a lens is.

**Rationale:** In highly structured KGs, many errors occur because the model selects a "neighbor" or "peer" concept from the same higher-level taxonomy.

### Pattern 3.2: Domain-Specific Relational Signature

**Signal:** [Positive] — The Tail possesses specific relational edges (like `trade_name` or `vernacular`) that characterize the usage domain of the Head.

**Confidence:** [Medium] — Useful as supporting evidence; rarely sufficient on its own due to potential overlaps.

**Verification Type:** [Deterministic] — Checking for the existence of specific edge types.

**Verification Query:** Does the Candidate have a neighbor connected via a relation typical of the Head's domain (e.g., `_member_of_domain_usage_inv -> __trade_name_NN_1`)?

**Where to Check:** Examine the neighbors of the Candidate and their relation labels.

**Accept if:** The Head is `trademark` and the Tail has a neighbor linked via `_member_of_domain_usage_inv` to `__trade_name_NN_1`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`__st._joseph_NN_2`): `- _member_of_domain_usage_inv -> \`__trade_name_NN_1\`` — Hard Negative contrast: While some negatives may have this, it acts as a necessary signal for correctness in naming relations.

**Rationale:** Many usage domains have distinct ontological signatures (e.g., slang $\leftrightarrow$ vernacular; trademarks $\leftrightarrow$ trade names).

---

## 4. General Knowledge Patterns

### Pattern 4.1: Morphosyntactic/Grammatical Constraints

**Signal:** [Positive] — The Tail belongs to the grammatical category (Part of Speech) typically required by the Head's descriptor.

**Confidence:** [Medium] — Highly reliable for linguistic relations, provided the domain knowledge is applied correctly.

**Verification Type:** [Semantic] — Requires applying linguistic principles to determine the part of speech.

**Verification Query:** Does the Tail belong to the part of speech (e.g., adverb, noun) that is the standard carrier for the Head's category?

**Where to Apply:** Consider the linguistic nature of the Head (e.g., "intensive") and the grammatical category of the Tail (e.g., "adverb").

**Accept if:** The Head describes a category of words (e.g., intensifiers) and the Tail is a member of the expected part of speech (e.g., an adverb).

**Concrete Example:**
- For `[Positive]`: Principle: "Intensifiers in English are predominantly adverbs." — Correct answer type: `__madly_RB_3` (an adverb) — Hard Negative contrast: `__immoderate_JJ_1` (an adjective) does not fit the grammatical profile of an intensive.

**Rationale:** Linguistic relations are often strictly bound by syntax; a descriptor like "intensive" or "plural form" imposes implicit grammatical requirements on the Tail.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 3.1 | [Negative] | [High] | [Deterministic] | To immediately disqualify candidates that are semantic peers/siblings of the Head. |
| 2 | 2.1 | [Positive] | [High] | [Semantic] | To validate if the Tail's definition actually embodies the Head's mechanism. |
| 3 | 2.2 | [Positive] | [Medium] | [Semantic] | To identify cases where the entity name itself is the primary example of the category. |
| 4 | 3.2 | [Positive] | [Medium] | [Deterministic] | To find supporting structural evidence in the graph (e.g., trade name connections). |
| 5 | 4.1 | [Positive] | [Medium] | [Semantic] | As a fallback to ensure the candidate meets basic grammatical expectations. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1** is ranked first because "sibling" errors are a dominant source of hard negatives in knowledge graphs; excluding them provides the highest precision increase.
- **Pattern 2.1** is second as it directly addresses the core semantic validity of the relation.
- **Pattern 2.2** follows, providing a specialized check for identity-based relations like trademarks.
- **Pattern 3.2** is fourth; while helpful, relational signatures can sometimes overlap with non-target relations, requiring textual verification.
- **Pattern 4.1** is last, serving as a useful grammatical filter when textual and structural signals are sparse.