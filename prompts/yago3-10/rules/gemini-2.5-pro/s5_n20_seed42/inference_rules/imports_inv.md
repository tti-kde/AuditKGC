# Relation Analysis: `imports_inv`

## 1. Basic Properties

**Core Meaning:** The Tail entity (a country) imports the Head entity (a product or commodity).

---

## 2. Textual Patterns

### Pattern 2.1: Head is a WordNet Concept

**Signal:** [Positive] — This pattern validates that the Head entity is a commodity or product concept, which is the correct type for the `imports` relation's object.

**Confidence:** [High] — In all sample cases, the Head entity is a concept from WordNet, indicated by the `wordnet` prefix. This appears to be a strict typing rule for this relation.

**Verification Type:** [Deterministic] — This is a simple, unambiguous prefix check on the entity name.

**Verification Query:** "Does the Head entity's name start with the prefix 'wordnet '?"

**Where to Look:** The Head entity's name.

**Accept if:** The Head entity's name begins with the string "wordnet ".

**Concrete Example:**
- For `[Positive]`: Correct answer (`Norway`): The query head is "`wordnet metallic element 114625458`", which starts with "wordnet ". This condition holds for all queries shown. — Hard Negative contrast: This is a precondition for the query itself, so it holds for hard negatives as well. It serves to validate the query's domain, not to discriminate between candidates.

**Rationale:** This pattern enforces a fundamental type constraint on the Head entity. The `imports_inv` relation connects a country to a commodity, and in this knowledge graph, commodities are represented as WordNet concepts. This ensures the query is semantically well-formed.

---

## 3. Structural Patterns

### Pattern 3.1: Candidate is a Known Exporter of the Commodity

**Signal:** [Negative] — A country that is a known exporter of a given commodity category is less likely to be a net importer of that same category, making it a less probable answer.

**Confidence:** [Medium] — This signal is highly effective for some commodities (e.g., consumer goods) but less so for others (e.g., raw materials that can be imported and then re-exported after processing). Its reliability is context-dependent.

**Verification Type:** [Deterministic] — This pattern checks for the existence of a specific edge between the candidate and the head.

**Verification Query:** "Does the Tail candidate have an `exports_inv` edge pointing to the Head entity?"

**Where to Check:** The neighbor list of the Head entity (for `exports_inv` edges) or the Tail candidate.

**Accept if:** An `(Head, exports_inv, Tail)` triple exists in the graph.

**Concrete Example:**
- For `[Negative]`: Hard Negative (`Dominican Republic` for query on `wordnet consumer goods 103093574`): The `wordnet consumer goods 103093574` entity has the edge `- exports_inv -> Dominican Republic`. — Correct answer contrast: For the same query, none of the correct answers, such as `Laos`, have an `exports_inv` edge from the Head entity.

**Rationale:** This pattern identifies countries that are known suppliers of a commodity. While complex trade dynamics exist (importing for re-export), being a listed exporter is a strong negative signal in many cases, especially for finished goods. It effectively prunes candidates that are net exporters.

### Pattern 3.2: Candidate Trades with an Exporter of the Commodity

**Signal:** [Positive] — A country is more likely to import a commodity if it has established trade relations (`dealsWith`) with a country known to export that commodity.

**Confidence:** [Low] — This is a weak heuristic. Many countries trade with major exporters, so this signal is not highly discriminative and can fire for hard negatives. However, it provides a plausible structural link where other signals are absent.

**Verification Type:** [Deterministic] — This pattern involves checking for a specific two-hop path in the graph.

**Verification Query:** "Does the Tail candidate have a `dealsWith` or `dealsWith_inv` edge to any entity which, in turn, has an `exports_inv` edge to the Head entity?"

**Where to Check:** The neighbor lists of the Tail candidate and the Head entity.

**Accept if:** The Tail has a neighbor `Z` via `dealsWith` or `dealsWith_inv`, and the Head has a neighbor `Z` via `exports_inv`.

**Concrete Example:**
- For `[Positive]`: Correct answer (`El Salvador` for `wordnet petroleum 114980579`): `- dealsWith -> Colombia`. The entity `wordnet petroleum 114980579` has an `exports_inv` neighbor `Colombia`. — Hard Negative contrast: `Honduras` has a `dealsWith` edge to `El Salvador`, but `El Salvador` is not a known exporter of petroleum, so this specific path does not fire. (Note: This pattern is low-confidence as other hard negatives, like `Nicaragua`, may also have this feature).

**Rationale:** This pattern models a fundamental aspect of international trade: imports often flow along existing trade partnership routes. It attempts to find a plausible supply chain path from a known exporter to the candidate importer.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Developed Economy Resource Needs

**Signal:** [Positive] — Industrialized or developed economies often have high consumption rates of raw materials and finished goods which outstrip their domestic production, making them likely importers.

**Confidence:** [Medium] — This is a strong principle in economics, but it requires interpreting an entity's economic status from its description or general knowledge. It's a useful heuristic when structural signals are sparse.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** "Based on general knowledge and the entity's description, is the Tail candidate a developed or industrialized nation, and is the Head a raw material or major commodity?"

**Where to Apply:** The Tail's description and name, looking for indicators of economic development (e.g., "strong economy," "financial center," membership in economic blocs like the EU), especially when the Head is a primary resource (e.g., "petroleum," "metallic element," "fuel").

**Accept if:** The Tail is generally considered a developed or major industrial economy, and the Head is a raw material or primary commodity.

**Concrete Example:**
- For `[Positive]`: Principle: "Industrialized economies require large inputs of raw materials, which they often must import." — Correct answer type: For the query on `wordnet metallic element 114625458`, correct answers like `Germany` ("strong economy") and `Luxembourg` ("global financial center") are highly industrialized and thus very likely to import basic industrial inputs. — Hard Negative contrast: For the same query, `Armenia` is a developing nation with a smaller industrial base. While it may import some metallic elements, it is a less certain high-volume importer compared to a major industrial power like Germany, making it a weaker candidate.

**Rationale:** This pattern uses real-world economic principles as a proxy for import demand. When graph structure is uninformative, a country's economic status is a powerful indicator of its likely import behavior for essential commodities.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal   | Confidence | Verification Type | When to Apply                                                              |
| ---- | ---------- | -------- | ---------- | ----------------- | -------------------------------------------------------------------------- |
| 1    | 2.1        | Positive | High       | Deterministic     | As a mandatory precondition: the Head must be a commodity concept.         |
| 2    | 3.1        | Negative | Medium     | Deterministic     | To disqualify candidates that are known exporters of the specific commodity. |
| 3    | 3.2        | Positive | Low        | Deterministic     | As a weak positive signal when a candidate trades with a known exporter.   |
| 4    | 4.1        | Positive | Medium     | Semantic          | As a fallback heuristic when structural signals are sparse or ambiguous.   |

**Application order:** Apply patterns top-down. When a higher-ranked pattern yields a clear signal, lower-ranked patterns serve as confirmation only. When patterns conflict, the higher-ranked pattern takes precedence. General Knowledge patterns (Section 4) should typically appear at the bottom of the priority table — they serve as fallback when KG-observable signals (Sections 2 and 3) are absent or ambiguous, not as primary discriminators.

**Priority rationale:**

- **Pattern 2.1** is ranked first as it is a deterministic, high-confidence check that validates the fundamental types of the entities involved in the relation. It is a gate condition for any further analysis.
- **Pattern 3.1** is ranked second because it is a high-precision negative signal. When it fires, it provides strong evidence to disqualify a candidate, making it very effective for pruning the search space, even if its coverage is not universal.
- **Pattern 3.2** is ranked third. It is a positive structural pattern, which is preferred over general knowledge, but it is ranked below the negative pattern due to its lower confidence and potential to be noisy. It serves as a plausible hint when stronger signals are absent.
- **Pattern 4.1** is ranked last because it relies on semantic interpretation and general knowledge, making it the least precise and most subjective pattern. It is intended as a fallback to provide guidance when more concrete textual or structural evidence is unavailable.