# Example explanations

A few Stage-2 outputs from the main test runs of the paper (verifier: Qwen3.6-35B-A3B; schemas: Gemini 2.5 Pro), shown so that the explanation format can be inspected without running the pipeline. Each line of the model output is one endorsed candidate, in rank order, followed by the schema patterns it cites with their polarity. Pattern IDs refer to the schema file linked under each example. Only the first lines of each output are shown; run the pipeline to obtain the rest.

## wn18rr: (00004475, _hypernym, ?)

- Correct tail(s) (benchmark IDs): `00004258`
- Schema: [`prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules/_hypernym.md`](../prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules/_hypernym.md)
- Head `00004475` is *organism*. The correct hypernym, *living thing*, is ranked first by a textual genus-differentia pattern (2.1).

```text
__living_thing_NN_1 | Pattern 2.1 (+): Head definition explicitly begins with "a living thing", directly matching the Tail's base name and fulfilling the genus-differentia requirement. Pattern 2.4 (+): POS tags align (_NN_ vs _NN_), satisfying the deterministic grammatical constraint for valid hypernym links. Pattern 4.1 (+): Conceptual hierarchy holds, as "living thing" provides the precise, immediate degree of generality for "organism". No negative signals triggered.
```

## yago3-10: (Alfalfa_County,_Oklahoma, isLocatedIn, ?)

- Correct tail(s) (benchmark IDs): `Oklahoma`
- Schema: [`prompts/yago3-10/rules/gemini-2.5-pro/s5_n50_seed42/inference_rules/isLocatedIn.md`](../prompts/yago3-10/rules/gemini-2.5-pro/s5_n50_seed42/inference_rules/isLocatedIn.md)
- The correct container is ranked first by a deterministic name pattern (2.1) that can be checked programmatically.

```text
Oklahoma | Pattern 2.1 (+): Deterministic match; the head entity name "Alfalfa County, Oklahoma" contains the substring ", Oklahoma", which exactly matches the candidate. Pattern 4.1 (+): Geographic hierarchy consistency confirms that an administrative county bearing a state name is contained within that state.
United States | Pattern 4.1 (+): Geographic hierarchy consistency supports this candidate as a valid higher-level geopolitical container for an Oklahoma county. Lacks direct textual or structural evidence compared to the immediate state-level match.
```

## umls: (organism_function, isa_inv, ?)

- Correct tail(s) (benchmark IDs): `mental_process`
- Schema: [`prompts/umls/rules/gemini-2.5-pro/s5_n20_seed42/inference_rules/isa_inv.md`](../prompts/umls/rules/gemini-2.5-pro/s5_n20_seed42/inference_rules/isa_inv.md)
- A query disambiguation failure (paper, Section 6.2 and Appendix "Diagnostic Examples"): the correct tail `mental process` and the higher-ranked incorrect tails cite the same structural pattern.

```text
physiologic function | Pattern 4.1 (+): General knowledge classifies physiological functions as core organism-level activities responsible for maintaining life and homeostasis. Pattern 3.3 (+): Exhibits high structural similarity (Jaccard 0.870) and serves as a central node in the local hierarchy; definition explicitly references "functions and mechanisms which work within a [organism]", providing strong textual confirmation.
genetic function | Pattern 3.3 (+): Contains an outgoing `isa` edge to `physiologic function`, establishing a valid hierarchical link deeper within the functional tree. Pattern 4.1 (+): Represents a specific biological tier that contributes to organism-level regulation, supporting plausibility despite operating at a sub-organism scale.
organ or tissue function | Pattern 3.3 (+): Shares an `isa -> physiologic function` structural link. Pattern 4.1 (+): Functional operations at the organ and tissue level are direct physiological contributors to whole-organism activity, aligning well with the head concept.
mental process | Pattern 3.3 (+): Linked to `physiologic function` via `isa` edge. Pattern 4.1 (+): Cognitive and behavioral actions are widely recognized in domain classifications as organism-level functional outputs, warranting borderline inclusion.
```
