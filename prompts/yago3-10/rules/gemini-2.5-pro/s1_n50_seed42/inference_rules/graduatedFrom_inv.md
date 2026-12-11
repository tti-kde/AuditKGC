# Relation Analysis: `graduatedFrom_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an educational institution, and the Tail is a person who has graduated from that institution.

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Existing Competing Relation

**Signal:** [Negative] — The existence of a different, specific relationship (like being an athlete or affiliate) can explain the association between the person and the institution, making the `graduatedFrom` relation less likely.

**Confidence:** [High] — This is a strong negative constraint. In KGs, entities are often linked by their most prominent relationship, and the presence of one specific link (e.g., `playsFor`) often precludes another general one.

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of specific edge types in the graph, which is a binary condition.

**Verification Query:** Does the Head have an outgoing `isAffiliatedTo_inv` or `playsFor_inv` edge to the Tail?

**Where to Check:** The Head entity's neighbor list in the graph.

**Accept if:** The Head's neighbor list contains an edge `isAffiliatedTo_inv -> Tail` or `playsFor_inv -> Tail`.

**Concrete Example:**
- Hard Negative (`Ken Naganuma`): The Head entity `Kwansei Gakuin University` has direct disqualifying links to this candidate:
  - `isAffiliatedTo_inv -> Ken Naganuma`
  - `playsFor_inv -> Ken Naganuma`
- Correct answer contrast: The neighbor list for `Kwansei Gakuin University` does not contain any `isAffiliatedTo_inv` or `playsFor_inv` edges pointing to the correct answers `Yuriko Koike` or `Dries van Agt`.

**Rationale:** If a person is known to be associated with a university as an athlete or general affiliate, it is less likely they are also being described as an alumnus in the same context, especially if no explicit `graduatedFrom` edge exists. This pattern effectively disqualifies candidates with a more specific, known relationship.

### Pattern 3.2: Candidate is an Alumnus of Some Institution

**Signal:** [Positive] — This pattern acts as a type-check, confirming that the candidate is the kind of entity (a person who attends university) that can participate in this relation.

**Confidence:** [Medium] — While not sufficient for a definitive answer, the absence of this signal is a strong indicator that the candidate is incorrect. It effectively filters out entities that are people but not alumni.

**Verification Type:** [Deterministic] — This pattern checks for the existence of at least one `graduatedFrom` edge on the candidate, which is a direct structural check.

**Verification Query:** Does the Tail have at least one outgoing `graduatedFrom` edge to any entity?

**Where to Check:** The Tail entity's neighbor list in the graph.

**Accept if:** The Tail's neighbor list contains at least one `graduatedFrom -> [Some University]` edge.

**Concrete Example:**
- Correct answer (`Yuriko Koike`): `- graduatedFrom -> American University in Cairo`
- Hard Negative contrast: The entity dictionary for `Shinzō Abe` shows no outgoing `graduatedFrom` edges, making him a less plausible candidate for graduating from any university in this dataset.

**Rationale:** A person who is a candidate to have graduated from a specific university (`Head`) is very likely to have `graduatedFrom` relations to other universities if they have multiple degrees, or at least be the "type" of entity that has such relations. Candidates lacking any `graduatedFrom` edges are less plausible.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Geographic Plausibility

**Signal:** [Positive] — This pattern supports the candidate based on a weak heuristic that alumni are frequently from the same country as the institution.

**Confidence:** [Low] — This is a weak statistical correlation, not a firm rule. Universities have many international alumni, and the sample data includes a correct non-local graduate (`Dries van Agt`). It should only be used as a tie-breaker.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail entity's nationality or primary country of activity the same as the Head entity's location?

**Where to Apply:** The entity names and definitions, to infer nationality or country of operation for the person (Tail) and the location of the institution (Head).

**Accept if:** The Tail is a person known to be from the same country where the Head institution is located.

**Concrete Example:**
- Principle: "An institution's alumni body is predominantly composed of individuals from the country where it is located."
- Correct answer type: `Yuriko Koike` is a Japanese politician, and the Head, `Kwansei Gakuin University`, is in Japan. This aligns with the principle of geographic proximity.
- Hard Negative contrast: This principle does not help distinguish from hard negatives like `Shinzō Abe`, who is also Japanese. Its main utility is to slightly increase the plausibility of local candidates over non-local ones when no other information is available, but it cannot be used to exclude non-local candidates, as `Dries van Agt` (Dutch) demonstrates.

**Rationale:** This pattern captures a real-world tendency that can serve as a weak signal when more precise structural or textual evidence is unavailable. It's a common-sense prior that can help rank candidates but is easily overridden by stronger evidence due to the global nature of higher education.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | Negative | High       | Deterministic     | Always apply first to prune candidates with specific, competing relationships. |
| 2    | 3.2        | Positive | Medium     | Deterministic     | Apply to filter for plausible "alumnus-type" candidates.                   |
| 3    | 4.1        | Positive | Low        | Semantic          | Apply as a weak tie-breaker when structural signals are absent or ambiguous. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it is a high-precision negative signal. If a candidate has a different explicit relationship with the university (like `playsFor`), it's a strong indicator they are not just an alumnus. This allows for confident pruning of incorrect candidates.
- **Pattern 3.2 is ranked second** as it provides a robust positive filter. It ensures the candidate is of the correct "type" (a person who has graduated from a university), which is a necessary, though not sufficient, condition. It is more general than 3.1 but less precise for making a final decision.
- **Pattern 4.1 is ranked last** because it is a low-confidence heuristic. Geographic proximity is a weak signal that is often violated (as seen with the `Dries van Agt` example) and does not discriminate well between the plausible local candidates. It should only be used to gently influence scoring when stronger evidence is lacking.