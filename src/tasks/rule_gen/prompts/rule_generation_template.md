# Task: Analyze Relation `{relation}` for Knowledge Graph Completion
{relation_direction_note}

## Objective

Analyze the `{relation}` relationship to understand which signals are most effective for identifying correct candidates for the query: **(head_entity, `{relation}`, tail_entity)**

---

{dictionary}

{sample_analysis}

---

**Important Notes:**

- **{num_samples} sample cases** are provided above. Your goal is to create guidelines that cover **ALL samples**, not just the majority. Some patterns may appear in 80-90% of cases, but relying only on those patterns will fail on the remaining 10-20%. Look for complementary signals that can handle cases where the dominant pattern is absent.
- **Note on entity representation**: Some datasets use symbolic naming conventions. Look for patterns in entity names if they provide useful signals; otherwise, prioritize the information in entity definitions.
- **Incomplete Dataset**: Some of the provided "Hard Negatives" might actually be valid facts that are simply missing from the underlying dataset. Do not over-engineer your logic to forcefully exclude every single hard negative. Instead, focus on extracting robust, universally applicable patterns.
- **Hard Negative composition**: Hard negatives come from two sources: (1) the baseline embedding model's top-ranked incorrect predictions ("model-hard" cases), and (2) entities reachable by exactly one hop from a correct answer through the *same relation type* ("graph-structural" cases — e.g. one step further along the same relation chain, which is too distant or too specific). Both are labeled identically as "Hard Negative". The graph-structural negatives are deliberately included to surface fine-grained discrimination patterns: a signal that distinguishes a correct answer from a structurally-adjacent-but-wrong entity tends to be the most precise and generalizable rule. Prioritize finding such patterns.

---

Apply the analysis methodology from your instructions to create a structured inference schema for this relation.
