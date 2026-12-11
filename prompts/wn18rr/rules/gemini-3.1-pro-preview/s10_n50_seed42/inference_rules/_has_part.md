# Relation Analysis: `_has_part`

## 1. Basic Properties

**Core Meaning:** The Head entity physically, geographically, or conceptually contains the Tail entity as a constituent part, member, or subdivision.

---

## 2. Textual Patterns

### Pattern 2.1: Tail Definition Explicitly References Head Entity

**Signal:** [Positive] — A part's definition frequently contextualizes it by explicitly naming the larger whole it belongs to.

**Confidence:** [High] — When a candidate's definition explicitly names the Head entity, it is almost certainly a constituent part of that specific Head.

**Verification Type:** [Deterministic] — Relies on a direct substring match between the Tail's definition and the Head's name or core concept.

**Verification Query:** Does the Tail's definition explicitly contain the Head's name (ignoring suffixes) or a direct synonym of the Head?

**Where to Look:** Tail definition and Head name/definition.

**Accept if:** The Tail's definition contains the exact name of the Head entity (e.g., "lathe", "temporal bone", "Mississippi", "Dodecanese", "Beaufort scale").

**Concrete Example:**
- Correct answer (`__mastoidal_NN_1`): "process of the temporal bone behind the ear at the base of the skull" — Hard Negative contrast: "prominence on the outer surface of the occipital bone" (does not mention the Head entity, temporal bone).

**Rationale:** Dictionary definitions of component parts (like anatomical features, geographical sub-regions, or machine parts) typically define themselves relative to the whole they belong to.

### Pattern 2.2: Head Definition Explicitly References Tail Entity

**Signal:** [Positive] — A whole's definition sometimes enumerates its specific, notable parts.

**Confidence:** [High] — If the Head's definition explicitly lists the Tail by name, the mereological relationship is definitively established.

**Verification Type:** [Deterministic] — Relies on a direct substring match between the Head's definition and the Tail's name.

**Verification Query:** Does the Head's definition explicitly contain the Tail's name (ignoring suffixes) or a verbatim phrase describing the Tail?

**Where to Look:** Head definition and Tail name/definition.

**Accept if:** The Head's definition contains the Tail's name or a highly specific phrase that exactly matches the Tail's definition.

**Concrete Example:**
- Correct answer (`__ii_chronicles_NN_1`): "the Old Testament books of I Chronicles and II Chronicles" — Hard Negative contrast: "an Old Testament book consisting of reflections on the vanity of human life" (the Hard Negative `__ecclesiastes_NN_1` is not mentioned in the Head definition).

**Rationale:** When an entity is composed of a small, fixed number of well-known parts (like specific books in a collection), its definition will often list those parts explicitly.

### Pattern 2.3: Shared Base Name (Lexical Overlap)

**Signal:** [Positive] — Entities that share the exact same base name often represent the whole and its primary constituent part (e.g., a tree and its fruit).

**Confidence:** [High] — In this dataset's naming convention, identical base names with different suffix numbers frequently denote a direct part-whole relationship.

**Verification Type:** [Deterministic] — Relies on exact string matching of the base entity names.

**Verification Query:** Do the Head and Tail entity names share the exact same base word (excluding the `_NN_x` suffix)?

**Where to Look:** Head and Tail entity names.

**Accept if:** The base name of the Head and Tail are identical.

**Concrete Example:**
- Correct answer (`__pawpaw_NN_3`): "pawpaw" — Hard Negative contrast: "soursop" (the Hard Negative `__soursop_NN_2` does not share the base name with the Head `__pawpaw_NN_2`).

**Rationale:** Lexical overlap is a strong indicator of a direct ontological and mereological link, especially in botanical or biological classifications where the plant and its fruit/part share a common name.

### Pattern 2.4: Shared Specific Keyword in Definitions

**Signal:** [Positive] — Parts and wholes often operate in the exact same highly specific functional domain, reflected by shared specialized vocabulary.

**Confidence:** [Medium] — Shared keywords indicate relatedness, but domain knowledge is still required to confirm the relationship is strictly part-whole rather than sibling.

**Verification Type:** [Semantic] — Requires identifying domain-specific keywords rather than exact entity names.

**Verification Query:** Do the Head and Tail definitions share a highly specific, domain-relevant keyword (excluding common words)?

**Where to Look:** Head and Tail definitions.

**Accept if:** Both definitions contain the same specific noun or noun phrase that links their functions or domains.

**Concrete Example:**
- Correct answer (`__sewerage_NN_2`): "a waste pipe that carries away sewage or surface water" (shares the specific keyword "sewage" with the Head definition) — Hard Negative contrast: "a pipe through which liquid is carried away" (does not contain the shared keyword "sewage").

**Rationale:** When direct name references are absent, shared specialized terminology (like "sewage" for a sewer system) strongly links a component to its parent system.

---

## 3. Structural Patterns

N/A — The graph structure for this relation is either too sparse or too similar among candidates (e.g., correct answers and hard negatives often share the exact same `_instance_hypernym` or `_has_part_inv` edges) to provide a reliable, discriminative signal independent of the textual definitions.

---

## 4. General Knowledge Patterns

### Pattern 4.1: Mereological (Part-Whole) Compatibility

**Signal:** [Positive] — Validates that the Tail is a logical component of the Head based on real-world domain rules.

**Confidence:** [High] — Domain knowledge about anatomy, geography, mechanics, or taxonomy can definitively confirm part-whole relationships when textual signals are implicit.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Tail entity a functional, structural, or geographical component that logically constitutes a part of the Head entity according to general domain knowledge?

**Where to Apply:** Entity definitions and general domain knowledge (e.g., geography, mechanics, clothing).

**Accept if:** The Tail is a recognized component, member, or subdivision of the Head.

**Concrete Example:**
- Principle: "A garment ensemble contains specific clothing items designed to be worn together for a specific occasion." — Correct answer type: "A swallowtail is a specific type of full-dress jacket that forms part of a formal daytime morning dress ensemble." — Hard Negative contrast: "A nightcap is worn in bed and is functionally incompatible with formal daytime attire."

**Rationale:** When textual overlap is missing, basic domain knowledge about what objects, regions, or systems are composed of is necessary to identify the correct constituent part.

### Pattern 4.2: Ontological Mismatch (Geographical/Structural Disjointness)

**Signal:** [Negative] — Identifies candidates that belong to a completely different whole or are geographically disjoint from the Head.

**Confidence:** [High] — A part cannot belong to a whole if it is explicitly located in or a component of a mutually exclusive entity.

**Verification Type:** [Semantic] — General Knowledge patterns are always Semantic; domain reasoning requires interpretation beyond literal text matching.

**Verification Query:** Is the Candidate Tail entity geographically, structurally, or functionally disjoint from the Head entity according to general domain knowledge?

**Where to Apply:** Entity definitions and general knowledge.

**Accept if:** The Candidate is explicitly defined as belonging to a different, mutually exclusive parent entity (e.g., a different state, a different machine).

**Concrete Example:**
- Principle: "A geographical feature cannot be a part of a region if it is located entirely within a different, non-overlapping region." — Hard Negative type: "Mobile River flows entirely within Alabama, so it cannot be a geographical part of Mississippi." — Correct answer contrast: "Tombigbee River flows through Mississippi, making it a valid geographical part."

**Rationale:** Hard negatives are often valid parts of *other* entities of the same type. Recognizing that a candidate belongs to a sibling of the Head is a highly reliable way to exclude it.

---

## 5. Pattern Priority Summary

| Rank | Pattern ID | Signal | Confidence | Verification Type | When to Apply |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.3 | [Positive] | [High] | [Deterministic] | Apply first. Exact base name matches are rare but nearly always correct for this relation. |
| 2 | 2.1 | [Positive] | [High] | [Deterministic] | Apply second. A Tail explicitly defining itself as a part of the Head is the most common and reliable signal. |
| 3 | 2.2 | [Positive] | [High] | [Deterministic] | Apply third. A Head explicitly listing the Tail is equally reliable but less common. |
| 4 | 4.2 | [Negative] | [High] | [Semantic] | Apply fourth to filter out candidates that are explicitly defined as belonging to a different, mutually exclusive whole. |
| 5 | 2.4 | [Positive] | [Medium] | [Semantic] | Apply fifth when direct name references are absent but specialized vocabulary links the entities. |
| 6 | 4.1 | [Positive] | [High] | [Semantic] | Apply last as a fallback to confirm mereological compatibility using real-world domain knowledge when textual signals are implicit. |

**Priority rationale:**
- **Pattern 2.3** is ranked first because lexical overlap in base names (e.g., pawpaw tree -> pawpaw fruit) is a deterministic, unambiguous indicator of a part-whole relationship in this dataset.
- **Patterns 2.1 and 2.2** are ranked next because explicit cross-referencing in dictionary definitions is the primary way mereological relationships are documented.
- **Pattern 4.2** is ranked highly as a negative filter because identifying that a candidate belongs to a different parent (e.g., a river in a different state) immediately disqualifies it.
- **Pattern 2.4** provides a semantic textual bridge when exact names aren't used.
- **Pattern 4.1** serves as the ultimate semantic fallback, relying purely on domain knowledge when all observable textual signals are exhausted.