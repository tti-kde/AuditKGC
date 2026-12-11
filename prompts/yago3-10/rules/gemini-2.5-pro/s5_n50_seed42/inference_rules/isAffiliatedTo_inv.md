# Relation Analysis: `isAffiliatedTo_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a person, typically an athlete) is or was affiliated with the Head entity (an organization, typically a sports team).

---

## 2. Textual Patterns

### Pattern 2.1: Tail Description Mentions Head Name

**Signal:** [Positive] — A person's biography explicitly mentioning an organization is a primary and direct statement of affiliation.

**Confidence:** [High] — This is a very strong and direct piece of evidence, essentially confirming the relationship.

**Verification Type:** [Deterministic] — This pattern involves a direct string match, which is not subject to interpretation.

**Verification Query:** Does the Tail's description contain the name of the Head entity?

**Where to Look:** The full text of the Tail entity's description.

**Accept if:** The Tail's description contains a substring that exactly or closely matches the Head's name.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Daniel Lopar`): "Daniel Lopar is a Swiss professional football goalkeeper who currently plays for FC St. Gallen in the Swiss Super League." — Hard Negative contrast: The description for `Muhamed Demiri` (a hard negative for the same query) is "Muhamed Demiri is a professional soccer player who currently plays as a midfielder for FC Basel...", which does not mention the head `FC St. Gallen`.

**Rationale:** This pattern captures cases where the affiliation is explicitly stated in the biographical text of the person. It is one of the most reliable signals available, though its coverage may be limited.

### Pattern 2.2: Shared Namespace Prefix

**Signal:** [Positive] — A shared prefix suggests the entities were sourced from the same context (e.g., a specific language edition of a knowledge base), increasing the likelihood of a recorded relationship.

**Confidence:** [Medium] — While a good heuristic, it's a metadata artifact, not a semantic guarantee of a relationship. It is, however, discriminative when it appears.

**Verification Type:** [Deterministic] — This is a simple string prefix comparison.

**Verification Query:** Do the Head and Tail entity names share a common prefix ending in a slash (e.g., "fr/")?

**Where to Look:** The beginning of the Head and Tail entity names.

**Accept if:** Both the Head and Tail names start with the same pattern of the form `xx/`, where `xx` is a language or source code.

**Concrete Example:**
- For `[Positive]`: Correct answer (`fr/Kris Morlende`): The head is `fr/FC Mulhouse Basket` and the tail is `fr/Kris Morlende`. Both share the "fr/" prefix. — Hard Negative contrast: For the same query, the hard negative `Malick Badiane` does not have the "fr/" prefix, making it less likely.

**Rationale:** In some KGs, prefixes denote the source database or language (e.g., 'fr' for French). A shared prefix between an organization and a person increases the chance they are related within that source's context, especially for entities within the same country.

### Pattern 2.3: Organization as Candidate

**Signal:** [Negative] — This pattern enforces a fundamental type constraint of the relation.

**Confidence:** [High] — The `isAffiliatedTo` relation, in this context, connects a person to an organization. An organization cannot be affiliated with another organization in this same manner.

**Verification Type:** [Semantic] — Identifying an entity as an "organization" requires interpreting keywords in its name or description.

**Verification Query:** Does the Tail entity appear to be an organization rather than a person?

**Where to Look:** The Tail's name and description.

**Accept if:** The Tail's name contains common organizational keywords (e.g., "F.C.", "Club", "Basket", "B.C.", "United") or its description explicitly identifies it as a club, team, or organization.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`FC Zürich` - hypothetical candidate for head `FC St. Gallen`): The name "FC Zürich" contains "FC", and its description would identify it as a football club. — Correct answer contrast: A correct answer like `Daniel Lopar` is a person's name, and his description identifies him as a "goalkeeper", not an organization.

**Rationale:** This pattern acts as a strong filter to eliminate candidates that violate the basic ontological type signature of the relation, which is `(Person, isAffiliatedTo, Organization)`.

---

## 3. Structural Patterns

### Pattern 3.1: Co-occurring `playsFor_inv` Relation

**Signal:** [Positive] — Playing for a team is a specific and very strong form of affiliation.

**Confidence:** [High] — The `playsFor` relation is a semantic subset of `isAffiliatedTo`. If a person plays for a team, they are affiliated with it. The signal is strong even if the ground truth is incomplete, causing it to appear for some hard negatives.

**Verification Type:** [Deterministic] — This is a check for the existence of a specific edge type between the Head and Tail.

**Verification Query:** Does a `playsFor_inv` edge exist from the Head to the Tail?

**Where to Check:** The Head's list of outgoing edges in the graph.

**Accept if:** The graph contains the triple `(Head, playsFor_inv, Tail)`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`Serge Mputu Mbungu`): The dictionary for `Al-Hilal Club (Omdurman)` shows the edge `- playsFor_inv -> \`Serge Mputu Mbungu\``. — Hard Negative contrast: The hard negative `Magid Mohamed` for the same query does not have a `playsFor_inv` edge from the head, making it a less likely candidate.

**Rationale:** This pattern leverages the strong logical implication `playsFor(X,Y) => isAffiliatedTo(X,Y)`. It is the most powerful structural signal for sports-related affiliations, though it may not be present for non-player affiliations (e.g., coaches) or for sports where `playsFor` is not used (e.g., basketball in the samples).

### Pattern 3.2: Shared Geographic / League Affiliation

**Signal:** [Positive] — Athletes often play for multiple teams within the same country or league, so sharing a "sports ecosystem" is a good indicator of a potential link.

**Confidence:** [Medium] — This pattern effectively identifies plausible candidates but is not precise enough to be a sole determinant, as many players in a league won't be affiliated with every team. It is most useful when stronger signals like `playsFor` are absent.

**Verification Type:** [Semantic] — This requires identifying the country or league of multiple organizations and comparing them, which involves interpretation of names and other relations.

**Verification Query:** Is the Tail affiliated with other organizations that are located in the same country or are part of the same league as the Head?

**Where to Check:** The Head's location (from name, prefix, or `isLocatedIn` edge) and the Tail's `isAffiliatedTo` neighbors.

**Accept if:** The Head is associated with a country (e.g., `fr/` prefix, name containing a nationality), and the Tail has `isAffiliatedTo` edges pointing to other organizations known to be from that same country.

**Concrete Example:**
- For `[Positive]`: Correct answer (`J. R. Koch`): The head `fr/FC Mulhouse Basket` is French. The tail `J. R. Koch` has an edge `- isAffiliatedTo -> \`Limoges CSP\``, which is another well-known French basketball team. — Hard Negative contrast: The hard negative `Brett Eppehimer` has affiliations to teams in Greece (`Ilysiakos B.C.`), the UK (`London Towers`), and Italy (`Pallacanestro Messina`), but no clear affiliation with another French team, making the link to a French club less likely.

**Rationale:** This pattern models career trajectories of athletes who often move between clubs in the same national ecosystem. It provides a valuable signal for generating and verifying candidates, especially in cases like basketball where the `playsFor` relation is not used.

---

## 4. General Knowledge Patterns

N/A

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal     | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | ---------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.3        | [Negative] | [High]     | [Semantic]        | Always apply first; this is a hard type constraint.                        |
| 2    | 2.1        | [Positive] | [High]     | [Deterministic]   | When Tail description is available; provides direct, explicit evidence.    |
| 3    | 3.1        | [Positive] | [High]     | [Deterministic]   | The most reliable structural signal, especially for football players.        |
| 4    | 2.2        | [Positive] | [Medium]   | [Deterministic]   | When entities have namespace prefixes; a strong dataset-specific heuristic. |
| 5    | 3.2        | [Positive] | [Medium]   | [Semantic]        | As a fallback, especially for sports where `playsFor` is not used.         |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence.

**Priority rationale:**

- **Pattern 2.3** is ranked first because it enforces a fundamental, high-precision ontological constraint. If a candidate violates the entity type, it should be rejected regardless of other signals.
- **Pattern 2.1** is ranked second as it represents explicit textual confirmation of the relationship, which is extremely reliable.
- **Pattern 3.1** is ranked third. It is also highly reliable as it relies on a sub-relation (`playsFor`), but it is ranked just below explicit textual mention because the ground truth data shows it can sometimes appear for hard negatives (likely due to incomplete `isAffiliatedTo` labels).
- **Pattern 2.2** is a strong but technical signal based on data representation (`fr/` prefix). It is less semantically grounded than the patterns above it.
- **Pattern 3.2** is ranked last as it is the broadest and most heuristic pattern. It is useful for identifying plausible candidates within a sports ecosystem but has lower precision than the more direct signals. It serves as a good fallback when other evidence is unavailable.