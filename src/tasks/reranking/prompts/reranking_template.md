# Task: Select and Rank Best Candidates for Relation `{relation}`
{relation_direction_note}


## Objective

Use the provided inference rules and entity context to identify and rank the most likely candidate tails for the target query: **(head_entity, `{relation}`, ?)**

---

## Inference Rules

{inference_rule}

---

{dictionary}

{sample_analysis}

---

**Important Notes:**

- **Note on entity representation**: Some datasets use symbolic naming conventions. Prioritize the information in entity definitions when entity names are ambiguous.
- **Target Candidates Only**: You must ONLY rank the entities explicitly listed under `[[ Candidates ]]`. Evaluate and order the most logically plausible candidates from this list based on the provided inference rules.
- **Exclude Known Answers**: Do NOT include any entities from the `[[ Known Correct Answers ]]` section in your final ranked output. Your objective is to predict *new, unknown* tails, so already known targets are provided for context only and must be strictly excluded from your ranking.

---

Apply the evaluation methodology from your instructions to systematically rank these candidates.
