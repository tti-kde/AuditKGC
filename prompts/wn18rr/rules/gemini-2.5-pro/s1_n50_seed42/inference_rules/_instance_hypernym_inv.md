# Relation Analysis: `_instance_hypernym_inv`

## 1. Basic Properties

**Core Meaning:** The Head is a class or category, and the Tail is a specific person or object that is an instance of that class.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Matches Head Category

**Signal:** [Positive] — This pattern directly verifies the "instance of" relationship by checking if the Tail's definition explicitly states it belongs to the category defined by the Head.

**Confidence:** [High] — When an entity's definition explicitly states its primary role or type, it is a very reliable indicator. This signal is present in the vast majority of correct answers.

**Verification Type:** [Semantic] — This requires interpreting the Head's definition to extract a core concept (e.g., "sculptor") and then searching for that concept or a direct synonym/hyponym in the Tail's definition.

**Verification Query:** Does the Tail's definition contain a noun or noun phrase that identifies it as a member of the category described in the Head's definition?

**Where to Look:** The definition text of both the Head and the Tail entities.

**Accept if:** The Tail's definition contains a role noun (e.g., "sculptor") that is a specific instance or synonym of the category described by the Head's definition (e.g., "an artist who creates sculptures").

**Concrete Example:**
- For `[Positive]`: Correct answer (`__michelangelo_buonarroti_NN_1`): "Florentine **sculptor** and painter and architect; one of the outstanding figures of the Renaissance (1475-1564)" — The word "sculptor" directly matches the concept of `__statue_maker_NN_1` ("an artist who creates sculptures").
- Hard Negative contrast: The definition for the hard negative `__pei_NN_1` is "United States architect (born in China in 1917)", which contains "architect", a profession distinct from "sculptor".

**Rationale:** The `_instance_hypernym_inv` relation connects a type (Head) to an instance (Tail). The most direct evidence for this is when the instance's own description explicitly declares it to be of that type. This pattern is highly effective for encyclopedic knowledge graphs where entities have descriptive definitions.

---

## 3. Structural Patterns

N/A

**Rationale:** The provided sample data shows no reliable discriminative structural patterns. Both correct answers and hard negatives share `_instance_hypernym` edges to the same entities (e.g., `__designer_NN_2`, `__painter_NN_1`, `__old_master_NN_1`), making these paths non-discriminative. Furthermore, there are no common neighbors between the Head and any candidates, indicating a lack of simple 2-hop paths. The graph appears too sparse in the local vicinity of the query entities to yield a reliable structural signal.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Domain Knowledge Verification of Profession

**Signal:** [Positive] — This pattern supports a candidate if external domain knowledge confirms the individual belongs to the specified category, which is useful when the KG definition is incomplete or ambiguous.

**Confidence:** [Medium] — This pattern is a valuable fallback but has medium confidence because it relies on external knowledge that may not be universally agreed upon or easily accessible. It is less certain than a direct textual statement within the KG.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** According to general knowledge in the relevant domain (e.g., art history), is the person represented by the Tail entity known for the profession or role described by the Head entity?

**Where to Apply:** Apply to Tail entities representing people, particularly when their KG definition is vague (e.g., "artist") or does not explicitly mention the specific profession required by the Head.

**Accept if:** The person is widely recognized within their domain (e.g., art history) as having the role specified by the Head, even if their KG definition does not state it explicitly.

**Concrete Example:**
- For `[Positive]`:
    - Principle: "An instance of a 'statue maker' must be a person known for creating sculptures."
    - Correct answer type: The definition for `__picasso_NN_1` only says "artist". However, general art history knowledge confirms that Pablo Picasso was a prolific and influential sculptor in addition to being a painter.
    - Hard Negative contrast: The definition for `__goya_y_lucientes_NN_1` says "painter". General art history knowledge confirms he is known as a painter and printmaker, but not as a sculptor. This allows discrimination even when both are broadly "artists".

**Rationale:** This pattern is crucial for handling cases where the KG's textual data is an incomplete representation of reality. For relations involving real-world entities and their professions, the ground truth lies in the domain itself. This pattern provides a mechanism to resolve ambiguities (e.g., "artist" vs. "sculptor") that the KG text alone cannot.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply first; this is the primary, high-precision signal.            |
| 2    | 4.1        | [Positive] | [Medium]   | [Semantic]        | Apply as a fallback when Pattern 2.1 fails or the definition is ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1 is ranked first** because it relies on explicit, observable evidence within the knowledge graph's own data. A direct match between the Tail's definition and the Head's category is the most precise and reliable signal available.
- **Pattern 4.1 is ranked second** because it serves as a necessary fallback to improve coverage. It addresses cases where the KG's textual descriptions are incomplete or ambiguous (e.g., `__picasso_NN_1` being described only as an "artist"). It is ranked lower than 2.1 because it relies on external knowledge, making it inherently less direct and potentially more complex to implement than parsing existing text.