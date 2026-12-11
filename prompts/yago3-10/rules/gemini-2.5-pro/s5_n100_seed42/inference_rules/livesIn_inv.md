# Relation Analysis: `livesIn_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (typically a person) resides in the Head entity (a geographical location).

---

## 2. Textual Patterns

### Pattern 2.1: Tail is a Person

**Signal:** [Positive] — The relation `livesIn` describes the residence of a person; organizations or concepts are typically `locatedIn` a place.

**Confidence:** [High] — This is a fundamental ontological type constraint for this relation.

**Verification Type:** [Semantic] — Determining if an entity is a person requires interpreting its description or associated properties (like `hasGender`).

**Verification Query:** "Is the Tail entity a person?"

**Where to Look:** The Tail's description and its graph neighbors.

**Accept if:** The Tail's description identifies it as a person (e.g., "politician," "author," "scientist") or it has properties like `hasGender`, `wasBornIn`, or `diedIn`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Justin Trudeau`): "Justin Trudeau is the Prime Minister of Canada, a politician..." — Hard Negative contrast: `Bell Canada` is a hard negative for the query `(Quebec, livesIn_inv, ?)`. Its description is "Bell Canada is a telecommunications company..." and it lacks person-specific properties like `hasGender`.

**Rationale:** This pattern effectively filters out non-person candidates, such as organizations, which are common hard negatives because they share `isLocatedIn` relationships with the same locations.

---

## 3. Structural Patterns

### Pattern 3.1: Tail Died in Head Location

**Signal:** [Negative] — A person cannot be currently living in a location where they have already died.

**Confidence:** [High] — This is a logically certain exclusion based on the temporal semantics of "lives in" (present) versus "died in" (past, final).

**Verification Type:** [Deterministic] — This pattern checks for the explicit existence of a `diedIn` edge.

**Verification Query:** "Does the Tail have a `diedIn` edge pointing to the Head?"

**Where to Check:** The Tail's outgoing edges.

**Accept if:** An edge `(Tail, diedIn, Head)` exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Vladimir Fock`): For the query `(Saint Petersburg, livesIn_inv, ?)`, the candidate `Vladimir Fock` has the edge `- diedIn -> \`Saint Petersburg\``.
- Correct answer contrast: The correct answer for the same query, `Grigori Perelman`, is still alive and has no `diedIn` edge.

**Rationale:** This pattern provides a definitive disqualifier for any candidate, leveraging the mutual exclusivity of living and being deceased at a location. It is highly effective at pruning hard negatives in historical datasets.

### Pattern 3.2: Lives in a Sub-location of the Head

**Signal:** [Positive] — If a person lives in a specific location (e.g., a city), they also live in the broader region (e.g., state, country) that contains it.

**Confidence:** [High] — This pattern is based on the reliable transitive property of geographical containment.

**Verification Type:** [Semantic] — This requires finding a 2-hop path through the graph.

**Verification Query:** "Does the Tail have a `livesIn` edge to a location which itself has an `isLocatedIn` edge to the Head?"

**Where to Check:** 2-hop paths starting from the Tail entity.

**Accept if:** A path of the form `Tail --livesIn--> Location_B --isLocatedIn--> Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Justin Trudeau`): For the query `(Quebec, livesIn_inv, ?)`, `Justin Trudeau` has the edge `- livesIn -> \`Montreal\``. The entity `Montreal` is located in `Quebec`, as shown by the head's neighbor `- isLocatedIn_inv -> \`Montreal\``.
- Hard Negative contrast: For the same query, `Marie Malavoy` does not have any `livesIn` edges in her provided neighbor list, so this pattern does not fire for her.

**Rationale:** This pattern is a powerful positive signal that leverages existing, more specific residence information in the graph to infer residence in a broader area.

### Pattern 3.3: Politician of Head Location or its Jurisdiction

**Signal:** [Positive] — Politicians and government leaders typically reside in the jurisdiction they represent or govern.

**Confidence:** [High] — This is a very strong heuristic for entities identified as politicians.

**Verification Type:** [Semantic] — This may require a 2-hop path to connect a politician to their place of residence via their jurisdiction.

**Verification Query:** "Does the Tail have an `isPoliticianOf` or `isLeaderOf` edge pointing to the Head, or to a location that contains the Head or is the capital of the Head?"

**Where to Check:** The Tail's outgoing edges for `isPoliticianOf` or `isLeaderOf`.

**Accept if:** A path `Tail --(isPoliticianOf|isLeaderOf)--> X` exists, where `X` is the Head, or `Head --isLocatedIn--> X`, or `Head --hasCapital_inv--> X`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Bob Ehrlich`): For the query `(Annapolis, Maryland, livesIn_inv, ?)`, `Bob Ehrlich` has the edge `- isPoliticianOf -> \`Maryland\``. The head `Annapolis, Maryland` is the capital of Maryland, evidenced by its edge `- hasCapital_inv -> \`Maryland\``.
- Hard Negative contrast: For the query `(Annapolis, Maryland, livesIn_inv, ?)`, the hard negative `James M. Cain` is an author, not a politician, and lacks any `isPoliticianOf` or `isLeaderOf` edges.

**Rationale:** This pattern connects a person's political career to their likely place of residence, providing a strong signal that is distinct from academic or other professional connections.

### Pattern 3.4: Works At or Graduated From Institution in Head Location

**Signal:** [Positive] — People often live in the city where their university or primary workplace is located.

**Confidence:** [Medium] — This is a strong indicator, especially for `worksAt`. The `graduatedFrom` signal is weaker as people may move after graduation, but it still provides positive evidence.

**Verification Type:** [Semantic] — This requires finding a 2-hop path through the graph.

**Verification Query:** "Does the Tail have a `worksAt` or `graduatedFrom` edge to an institution which has an `isLocatedIn` edge to the Head?"

**Where to Check:** 2-hop paths starting from the Tail entity.

**Accept if:** A path of the form `Tail --(worksAt|graduatedFrom)--> Institution --isLocatedIn--> Head` exists.

**Concrete Example:**
- For `[Positive]`: Correct answer (`James Watt`): For the query `(Glasgow, livesIn_inv, ?)`, `James Watt` has the edge `- worksAt -> \`University of Glasgow\``. The head `Glasgow` has the neighbor `- isLocatedIn_inv -> \`University of Glasgow\``, confirming the institution is in the city.
- Hard Negative contrast: For the same query, `Alex Salmond` graduated from `University of St Andrews`, which is not located in Glasgow. This pattern does not fire, helping to distinguish him from correct answers who work or studied in Glasgow.

**Rationale:** This pattern captures a very common reason for a person's residence, linking their professional or academic life to a specific geography.

### Pattern 3.5: Tail is a Leader/Politician of the Head Country

**Signal:** [Negative] — When the Head is a country, a person who is a national leader of that country may have the more specific `isLeaderOf` relation instead of the general `livesIn` relation in the graph.

**Confidence:** [Medium] — This pattern appears to be a dataset-specific curation choice to avoid redundant facts, but it is effective at filtering very strong hard negatives.

**Verification Type:** [Deterministic] — This checks for a direct edge between the Tail and Head.

**Verification Query:** "Does the Tail have an `isLeaderOf` or `isPoliticianOf` edge pointing to the Head?"

**Where to Check:** The Tail's outgoing edges.

**Accept if:** An edge `(Tail, isLeaderOf, Head)` or `(Tail, isPoliticianOf, Head)` exists.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Salman bin Abdulaziz Al Saud`): For the query `(Saudi Arabia, livesIn_inv, ?)`, the head `Saudi Arabia` has the edge `- isLeaderOf_inv -> \`Salman bin Abdulaziz Al Saud\``, which means the edge `(Salman bin Abdulaziz Al Saud, isLeaderOf, Saudi Arabia)` exists.
- Correct answer contrast: The correct answer for this query, `Zine El Abidine Ben Ali`, was a politician of `Tunisia`, not `Saudi Arabia`, so this negative pattern does not fire for him.

**Rationale:** This pattern captures a modeling convention where a highly specific relationship (e.g., head of state) supersedes a more general one (e.g., resident). It is particularly useful for distinguishing national leaders from other residents of a country.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Residence due to Political Exile

**Signal:** [Positive] — A former political leader may live in a country that granted them asylum, a fact that may not be captured by other structural or textual signals in the graph.

**Confidence:** [Low] — This applies to rare but important cases and requires external world knowledge that is often missing from the knowledge graph.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge, is the Tail a former political figure known to be living in exile in the Head country?"

**Where to Apply:** Check the Tail's description for clues of being a high-profile politician (e.g., "President," "King"). Use general knowledge to determine if they are known to have taken up residence in the Head country after leaving power.

**Accept if:** The Tail is a known political exile who resided in the Head location.

**Concrete Example:**
- For `[Positive]`: Principle: "Deposed political leaders often seek and are granted asylum in allied nations." — Correct answer type: `Zine El Abidine Ben Ali` was the President of Tunisia who fled to and lived in `Saudi Arabia` after the 2011 Tunisian revolution. This explains the `(Saudi Arabia, livesIn_inv, Zine El Abidine Ben Ali)` fact. — Hard Negative contrast: The other candidates for the `Saudi Arabia` query, such as `Salman bin Abdulaziz Al Saud`, are native Saudi royalty and leaders, not exiles.

**Rationale:** This pattern provides a crucial fallback to explain relationships caused by major real-world events (like revolutions or coups) that are not easily represented by standard KG relations like `worksAt` or `isPoliticianOf`. It is essential for handling outliers.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Negative] | [High]     | [Deterministic]   | Always apply first; definitively disqualifies deceased candidates.         |
| 2    | 2.1        | [Positive] | [High]     | [Semantic]        | Always apply; filters out non-person candidates like organizations.        |
| 3    | 3.2        | [Positive] | [High]     | [Semantic]        | Core positive signal; applies when residence in a sub-location is known.   |
| 4    | 3.3        | [Positive] | [High]     | [Semantic]        | Strong signal for politicians; links their jurisdiction to residence.      |
| 5    | 3.4        | [Positive] | [Medium]   | [Semantic]        | Common signal linking work/education to residence.                         |
| 6    | 3.5        | [Negative] | [Medium]   | [Deterministic]   | Nuanced exclusion for national leaders, likely due to data modeling choices. |
| 7    | 4.1        | [Positive] | [Low]      | [Semantic]        | Fallback for special cases (e.g., exile) when other signals are absent.    |

**Application order:** Apply patterns top-down. The initial high-precision negative and type-checking patterns (3.1, 2.1) should be used to filter the candidate pool immediately. Following that, the high-confidence positive structural patterns (3.2, 3.3, 3.4) should be used to identify strong candidates. The more nuanced negative pattern (3.5) helps resolve ambiguity among strong candidates. The general knowledge pattern (4.1) serves as a final check to explain cases that have no other structural or textual evidence.

**Priority rationale:**

- **Rank 1 (Pattern 3.1):** `DiedIn` is a logical, high-precision exclusion that should always be checked first.
- **Rank 2 (Pattern 2.1):** `Is Person` is a fundamental type constraint for `livesIn` and is a highly reliable filter.
- **Rank 3 (Pattern 3.2):** `Lives in Sub-location` is based on the transitive logic of geography, making it a very reliable positive signal.
- **Rank 4 (Pattern 3.3):** `Politician of Location` is a high-precision signal for a specific but common entity type in KGs.
- **Rank 5 (Pattern 3.4):** `Works/Studied in Location` is a strong, common-sense heuristic, though slightly less certain than the ones above it.
- **Rank 6 (Pattern 3.5):** `Leader of Head` is a negative pattern based on a likely curation artifact. It is ranked lower because it's less generalizable than logical exclusions but is useful for specific hard negatives.
- **Rank 7 (Pattern 4.1):** `Political Exile` is ranked last as it is a low-coverage, low-confidence pattern that relies on external knowledge, making it a fallback for otherwise inexplicable cases.