# Relation Analysis: `isAffiliatedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Head is an organization (e.g., a sports team, league, or club), and the Tail is a person who is or was affiliated with that organization.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Name Disambiguator

**Signal:** [Positive] — The presence of a parenthetical disambiguator matching the Head's sport type is a strong indicator of a correct entity type.

**Confidence:** [High] — This is a very reliable signal when present, as it's an explicit typing convention in the entity naming scheme that strongly correlates with correct answers over hard negatives.

**Verification Type:** [Deterministic] — This pattern checks for a literal substring in the entity's name.

**Verification Query:** Does the Tail's name contain a parenthetical disambiguator (e.g., "(basketball)", "(footballer)") that corresponds to the sport of the Head entity?

**Where to Look:** The Tail entity's name.

**Accept if:** The Tail's name contains a suffix like `(basketball)`, `(footballer)`, or `(ice hockey)` that matches the sport associated with the Head organization.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Paul Grant (basketball)`): "Paul Grant (basketball)" — Hard Negative contrast: The hard negative `Milan Mačvan` for the same query (`Basketball League of Serbia`) does not have a disambiguator in its name.

**Rationale:** This naming convention is used to distinguish between people with the same name but different professions. When the profession in the disambiguator matches the domain of the Head entity (e.g., a basketball player for a basketball league), it provides strong evidence for the affiliation.

### Pattern 2.2: Sport Keyword Match

**Signal:** [Positive] — A shared sport-related keyword between the Head and Tail suggests they belong to the same domain, which is a prerequisite for the affiliation relationship.

**Confidence:** [Medium] — This pattern effectively filters out irrelevant candidates from different sports but often does not distinguish between correct answers and hard negatives, as both are typically from the same sport.

**Verification Type:** [Semantic] — This pattern requires interpreting keywords like "F.C." as "football" or "EHC" as "ice hockey".

**Verification Query:** Does the Head's name or definition contain a sport-related keyword (e.g., "football", "F.C.", "basketball", "B.C.", "ice hockey") that also appears or is implied in the Tail's name or definition?

**Where to Look:** The names and descriptions of both the Head and Tail entities.

**Accept if:** A keyword indicating a specific sport is present in both the Head and Tail's textual representation.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ali Tandoğan`): "Ali Tandoğan is a Turkish professional basketball player..." (Note: description is incorrect, but illustrates the principle. His affiliations are all football clubs). A better example: Head `Aluminium Hormozgan F.C.` is a "football club". Correct tail `Ali Reza Mansourian` is a "former professional footballer". — Hard Negative contrast: A candidate like `Aleks Marić` ("professional basketball player") would not match the "football" keyword, making him an unlikely affiliate for a football club.

**Rationale:** The `isAffiliatedTo` relation in this dataset predominantly links individuals (players, coaches) to organizations (teams, leagues) within the same sport. Matching the sport is a fundamental and necessary condition for the relationship to hold.

---

## 3. Structural Patterns

### Pattern 3.1: `playsFor_inv` Implies `isAffiliatedTo_inv`

**Signal:** [Positive] — The `playsFor` relation is a specific and strong type of affiliation.

**Confidence:** [High] — If a person plays for a team, they are definitionally affiliated with it. This is a highly precise inference rule.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge in the graph.

**Verification Query:** Does an edge `(Head, playsFor_inv, Tail)` exist in the graph?

**Where to Check:** The Head entity's neighbor list in the Entity Dictionary.

**Accept if:** The Head entity has an outgoing `playsFor_inv` edge to the Tail candidate.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Ahmad Momenzadeh`): For the query head `Aluminium Hormozgan F.C.`, its dictionary entry contains `- playsFor_inv -> \`Ahmad Momenzadeh\``. — Hard Negative contrast: The hard negative `Behzad Gholampour` does not have a `playsFor_inv` edge from `Aluminium Hormozgan F.C.`.

**Rationale:** The `playsFor` relationship is a sub-relation of `isAffiliatedTo`. Any player who `playsFor` a club is, by definition, affiliated with that club. This structural evidence is a direct and highly reliable predictor.

### Pattern 3.2: Shared Birth/Team Location

**Signal:** [Positive] — A player being born in the same city as a team is located provides a weak, circumstantial link that slightly increases the probability of an affiliation.

**Confidence:** [Low] — This correlation is weak and often coincidental. Many players are not born where they play, and many natives of a city do not play for the local team. It is only useful as a minor signal when other evidence is absent.

**Verification Type:** [Deterministic] — This pattern checks for a specific 2-hop path involving shared neighbors.

**Verification Query:** Does the Head have an `isLocatedIn` edge to a location entity `Z` which the Tail also has a `wasBornIn` edge to?

**Where to Check:** The neighbor lists of the Head and Tail entities.

**Accept if:** A common entity `Z` is found such that `(Head, isLocatedIn, Z)` and `(Tail, wasBornIn, Z)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Mehmet Yılmaz (footballer born 1988)`): The head `Bursaspor` has the neighbor `- isLocatedIn -> \`Bursa\``. The candidate `Mehmet Yılmaz (footballer born 1988)` has the neighbor `- wasBornIn -> \`Bursa\``. — Hard Negative contrast: The hard negative `Mihai Bălașa` for the same query does not have a `wasBornIn` edge to `Bursa`.

**Rationale:** While not a strong predictor, players sometimes have a higher likelihood of being scouted by or starting their careers with a team in their hometown. This pattern captures this weak geographic correlation.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mismatched Nationality for National Team

**Signal:** [Negative] — This pattern identifies a strong disqualifying condition based on fundamental rules of international sports.

**Confidence:** [High] — A player cannot represent a national team for a country they have no citizenship or eligibility for. This is a very reliable exclusion criterion.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** If the Head entity is a national team (e.g., "Chad national football team"), does the Tail's name, description, or `wasBornIn` location strongly indicate a different, incompatible nationality?

**Where to Apply:** Apply when the Head entity's name contains "national team". Examine the Tail's name (e.g., for prefixes like `fr/`), description, and `wasBornIn` location for nationality clues.

**Accept if:** The Head is a national team of Country X, and the Tail is clearly associated with Country Y (and there's no known dual eligibility).

**Concrete Example:**
- For `[Negative]`: Principle: "National teams are composed of players eligible to represent that specific nation." — Hard Negative type: For the query `(Chad national football team, isAffiliatedTo_inv, ?)`, the hard negative `fr/Dariusz Bayer` is clearly Polish, as indicated by the `fr/` prefix (likely a data error, but points to non-Chadian origin) and his `wasBornIn -> Białystok` edge. This creates a nationality mismatch. — Correct answer contrast: A correct answer like `Azrack Mahamat` is described as a "Chadian politician," confirming his national link to Chad, which overrides his French birthplace for eligibility purposes.

**Rationale:** This pattern leverages the domain-specific rule that national teams have strict eligibility requirements based on nationality. It's a powerful negative filter that textual or simple structural patterns might miss, especially when dealing with players who have international careers.

### Pattern 4.2: Role-Sport Consistency

**Signal:** [Positive] — This pattern serves as a basic sanity check, ensuring the candidate's profession is compatible with the organization's domain.

**Confidence:** [Medium] — This is a good general heuristic for plausibility, especially when entity descriptions are reliable and specific structural links like `playsFor` are missing. Its confidence is medium because it's a broad filter and may not distinguish from well-chosen hard negatives.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Based on general knowledge, is the Tail's profession (e.g., player, coach, manager) a role that would be affiliated with an organization like the Head?

**Where to Apply:** Use the Tail's name and description to infer their professional role and sport. Compare this with the Head's type (e.g., football club, basketball league).

**Accept if:** The Tail is a person whose role is logically part of the Head organization's sport and operations (e.g., a football player for a football club, a coach for a team).

**Concrete Example:**
- For `[Positive]`: Principle: "Individuals are affiliated with sports organizations by holding a relevant role within that sport, such as player or coach." — Correct answer type: `Ali Reza Mansourian` is described as a "former professional footballer and current football coach," making him a plausible affiliate for a football club like `Aluminium Hormozgan F.C.`. — Hard Negative contrast: A person whose reliable description was "renowned facial plastic surgeon" (like `Hamid Azizzadeh`'s incorrect description) would be an extremely unlikely affiliate for a football club, assuming the description was accurate.

**Rationale:** This pattern formalizes the common-sense understanding of what "affiliation" means in a sports context. It's particularly useful for roles other than "player" (like coach, manager) where a `playsFor` edge would not exist, or when the KG data is sparse.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 3.1        | [Positive] | [High]     | [Deterministic]   | Always apply first; a `playsFor_inv` edge is near-definitive proof.        |
| 2    | 4.1        | [Negative] | [High]     | [Semantic]        | Apply early to prune candidates with clear nationality mismatches for national teams. |
| 3    | 2.1        | [Positive] | [High]     | [Deterministic]   | When the Tail's name has a sport-specific parenthetical disambiguator.     |
| 4    | 2.2        | [Positive] | [Medium]   | [Semantic]        | When Head/Tail share sport keywords in names/definitions.                  |
| 5    | 4.2        | [Positive] | [Medium]   | [Semantic]        | As a general plausibility check on the Tail's role vs. the Head's domain.  |
| 6    | 3.2        | [Positive] | [Low]      | [Deterministic]   | As a weak, tie-breaking signal when a player is born in the team's city.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 3.1 is ranked first** because it represents a direct, logical entailment (`playsFor` is a type of `isAffiliatedTo`). It is the most precise and reliable signal available in the graph structure.
- **Pattern 4.1 is ranked second** as it is a high-confidence negative filter. Eliminating impossible candidates early is highly efficient. Its domain-specific logic is very strong.
- **Pattern 2.1 is ranked third** because it relies on a deterministic and explicit textual feature (`(sport)`) that is highly discriminative in the provided samples. It is more precise than a general keyword match.
- **Pattern 2.2 is ranked fourth** as it is a broader, semantic version of 2.1. It has wider coverage but lower precision because hard negatives often belong to the same sport.
- **Pattern 4.2 is ranked fifth** as a general semantic fallback. It ensures role compatibility, which is essential, but it's less precise than the specific structural and textual signals ranked higher.
- **Pattern 3.2 is ranked last** due to its low confidence. The correlation between a player's birthplace and their team affiliation is weak and should only be considered when no other signals are present.