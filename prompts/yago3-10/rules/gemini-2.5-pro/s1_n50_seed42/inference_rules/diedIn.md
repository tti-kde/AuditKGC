# Relation Analysis: `diedIn`

## 1. Basic Properties

**Core Meaning:** The Head (a person) passed away in the Tail (a geographical location, typically a city).

---

## 2. Textual Patterns

N/A

---

## 3. Structural Patterns

### Pattern 3.1: Shared Country of Citizenship

**Signal:** [Positive] — This pattern is positive because a person dying in a country where they hold citizenship represents a strong, legally recognized, and long-term connection to that place.

**Confidence:** [High] — This is a highly precise signal, as citizenship combined with geographical location provides a strong logical link that is less common for incidental locations.

**Verification Type:** [Deterministic] — This pattern relies on the presence of specific, well-defined edges (`isCitizenOf`, `isLocatedIn`) and a shared entity (the country).

**Verification Query:** Does the Head have an `isCitizenOf` edge to a country entity which is also the target of an `isLocatedIn` edge from the Tail?

**Where to Check:** Check the Head's outgoing `isCitizenOf` edges and the Tail's outgoing `isLocatedIn` edges.

**Accept if:** There exists a country `C` such that `(Head) -[isCitizenOf]-> (C)` and `(Tail) -[isLocatedIn]-> (C)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich`): `Wolfgang Pauli` has an edge `- isCitizenOf -> \`Switzerland\``. `Zürich` has an edge `- isLocatedIn -> \`Switzerland\``. — Hard Negative contrast: `Munich` has an edge `- isLocatedIn -> \`Germany\``, but `Wolfgang Pauli` does not have an `isCitizenOf` edge to `Germany`.

**Rationale:** This pattern identifies a shared national context between the person and the location. While people can die anywhere, dying in a country of citizenship is a very strong indicator of a primary life connection, distinguishing it from places of temporary work or study.

### Pattern 3.2: Location of Long-Term Affiliation

**Signal:** [Positive] — This pattern is positive because a person is highly likely to die in a city where they had a major life presence, such as working at a university or other institution.

**Confidence:** [Medium] — This signal has high coverage, as it correctly identifies a set of plausible locations. However, its precision is medium because a person may have worked in many cities throughout their life, as shown by the sample case where this pattern fires for the correct answer and all hard negatives.

**Verification Type:** [Deterministic] — The pattern checks for a specific 2-hop path through an institutional entity.

**Verification Query:** Does the Head have a `worksAt` or `graduatedFrom` edge to an institution which has an incoming `isLocatedIn_inv` edge from the Tail?

**Where to Check:** Check the Head's outgoing `worksAt` and `graduatedFrom` edges, and the Tail's incoming `isLocatedIn_inv` edges.

**Accept if:** There exists an institution `I` such that `(Head) -[worksAt/graduatedFrom]-> (I)` and `(Tail) <-[isLocatedIn_inv]- (I)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Zürich`): `Wolfgang Pauli` has an edge `- worksAt -> \`ETH Zurich\``. `Zürich` has an incoming edge `- isLocatedIn_inv -> \`ETH Zurich\``. — Hard Negative contrast: This pattern also fires for hard negatives (e.g., for `Hamburg`, `Wolfgang Pauli` `- worksAt -> \`University of Hamburg\``), which is why its confidence is Medium, not High. It identifies plausible candidates rather than pinpointing the single correct one.

**Rationale:** This pattern connects a person to a location via a major life activity (work, education). It's a fundamental heuristic for linking people to places. While not always uniquely discriminative, its absence would be a strong negative signal.

### Pattern 3.3: Same as Birth Location

**Signal:** [Positive] — This pattern is positive because it is common for individuals to live and die in the same city where they were born.

**Confidence:** [Medium] — This is a simple and effective heuristic, but it is not universally applicable as many people move away from their birthplace. Its reliability is therefore medium.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a direct `wasBornIn` edge between the Head and Tail.

**Verification Query:** Does the Head have a `wasBornIn` edge pointing directly to the Tail?

**Where to Check:** Check the Head's outgoing `wasBornIn` edges.

**Accept if:** The edge `(Head) -[wasBornIn]-> (Tail)` exists in the graph.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Hamburg` for a hypothetical query on `Hans Apel`): The `Hamburg` entity dictionary shows both `- wasBornIn_inv -> \`Hans Apel\`` and `- diedIn_inv -> \`Hans Apel\``. This confirms that the `(Hans Apel, wasBornIn, Hamburg)` and `(Hans Apel, diedIn, Hamburg)` relations co-exist. — Hard Negative contrast: For the query `(Wolfgang Pauli, diedIn, ?)`, his birthplace `Vienna` is not among the candidates, so this pattern does not fire for any of them.

**Rationale:** This pattern captures the "hometown" effect. For people who do not move, their place of birth is identical to their place of death. This provides a very direct and simple structural clue when available.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Final Place of Residence

**Signal:** [Positive] — This pattern is positive because, by definition, a person's place of death is most often their final place of residence.

**Confidence:** [High] — When biographical information is available, identifying the final long-term residence is one of the most reliable ways to determine the place of death, barring exceptions like accidents or death while traveling.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge of the Head's biography, was the Tail their primary city of residence during the final years or decades of their life?

**Where to Apply:** Apply this reasoning when structural signals are ambiguous or absent. Examine the Head's biographical information (from their description or external knowledge) to determine their life trajectory and final home.

**Accept if:** The Tail city is known to be the person's main home towards the end of their life.

**Concrete Example:**
- For `[Positive]`: Principle: "A person's place of death is typically their last long-term place of residence." — Correct answer type: For Wolfgang Pauli, biographical sources confirm he returned to Zürich in 1945 and remained based there until his death in 1958. — Hard Negative contrast: Cities like Göttingen, Munich, and Princeton were significant but earlier stages of his career. He was not residing in them at the time of his death.

**Rationale:** This pattern formalizes the common-sense reasoning a human would use. It serves as a powerful fallback or tie-breaker when purely structural graph patterns are insufficient, as seen in the sample case where Pauli had `worksAt` links to institutions in multiple cities. This principle correctly identifies the *final* and most relevant location among several plausible options.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | When Head has `isCitizenOf` and Tail has `isLocatedIn` edges.              |
| 2    | 3.3        | [Positive] | [Medium]   | [Deterministic]   | When the Head has a `wasBornIn` edge.                                      |
| 3    | 3.2        | [Positive] | [Medium]   | [Deterministic]   | To identify plausible candidates based on work/education history.          |
| 4    | 4.1        | [Positive] | [High]     | [Semantic]        | As a tie-breaker or when structural signals are ambiguous or unavailable. |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 (Shared Country of Citizenship)** is ranked first for its high precision. In the sample case, it was the only pattern that uniquely identified the correct answer by combining a legal status (citizenship) with geography, filtering out all other locations of professional activity.
- **Pattern 3.3 (Same as Birth Location)** is ranked second. It is a very simple, direct, and often correct heuristic. While not applicable in the sample query, its deterministic nature makes it highly reliable when it does apply.
- **Pattern 3.2 (Location of Long-Term Affiliation)** is ranked third. It is an essential pattern for generating a set of plausible candidates, but as the sample shows, it often lacks the precision to find the single correct answer among them. It has high recall but lower precision than the patterns above it.
- **Pattern 4.1 (Final Place of Residence)** is ranked last. It represents the most fundamental principle but requires semantic interpretation or external knowledge not always present in the graph structure. It is the ultimate tie-breaker when more deterministic, structural patterns are insufficient.