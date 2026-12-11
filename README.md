# AuditKGC

Code and induced schemas for the paper

> **Generating Broad-Coverage and Systematically-Auditable Explanations for Knowledge Graph Completion**
> Ryuki Ida and Makoto Miwa. *Findings of EACL 2027*.

AuditKGC attaches explanations to the predictions of an off-the-shelf Knowledge Graph Completion (KGC) model. The LLM is used inference-only, in two stages:

1. **Contrastive Schema Induction.** For each relation, an LLM contrasts ground-truth facts with hard negatives from the backbone and writes a *schema*: a priority-ordered set of patterns, each with a firing condition, condition type, polarity, confidence and evidence type (textual **[T]**, structural **[S]** or general **[G]**).
2. **Pattern-Guided Verification.** A second LLM re-ranks the backbone's top-$M$ candidates and justifies each endorsed candidate by citing pattern IDs from that schema, so explanations can be counted and checked against the graph.

See [`examples/`](examples/README.md) for what the explanations look like.

## Repository layout

| Path | Contents |
|---|---|
| `src/` | Implementation. Prompt templates are in `src/tasks/*/prompts/`. |
| `scripts/` | Data download and the shell entry points for both stages. |
| `prompts/{dataset}/rules/{llm}/s{N}_n{n}_seed42/inference_rules/` | The induced schemas reported in the paper, one Markdown file per relation. |
| `analysis/` | Scripts behind the tables, figures and citation checks in the paper. |
| `external_methods/` | Wrappers that convert backbone outputs into the prediction format used here. |
| `examples/` | A few example explanations from the test runs. |

Benchmark data, backbone predictions and raw LLM outputs are not included; the steps below regenerate them.

## Setup

Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
bash scripts/download_data.sh     # WN18RR, UMLS, YAGO3-10 from upstream; see DATA.md
```

- **Stage 1** calls Gemini 2.5 Pro through the Vertex AI batch API. Copy `.env.example` to `.env`, set your project, and run `gcloud auth application-default login`. Stage 1 can be skipped by using the released schemas.
- **Stage 2** runs open-weight models locally with [vLLM](https://github.com/vllm-project/vllm), which is not in the lock file because its build depends on your CUDA version: `uv pip install vllm==0.18.1` (the version used for the main runs). The paper's runs used Qwen3.6-35B-A3B-FP8 on four 48 GB GPUs.

## Reproducing the paper

The main configurations are:

| Dataset | Backbone | Schema ($N$, $n$) | Re-ranking depth $M$ |
|---|---|---|---|
| WN18RR | SimKGC | `s10_n50_seed42` | 100 |
| UMLS | Knowformer | `s5_n20_seed42` | 10 |
| YAGO3-10 | Knowformer | `s5_n50_seed42` | 100 |

### 0. Entity metadata and PPR scores

```bash
uv run python -m src.setup.precompute_entities --dataset wn18rr   # also umls, yago3-10
```

### 1. Backbone predictions

Train or download the backbone (see [`external_methods/README.md`](external_methods/README.md)) and export its predictions for each split to `outputs/{backbone}_baseline/{dataset}/{split}/{relation}.jsonl`, one line per `(h, r)` query:

```jsonl
{"h": "entity_A", "r": "_hypernym", "kgc_candidates": [...], "correct_ts": ["entity_B", "entity_C"]}
```

### 2. Stage 1: schema induction (optional)

```bash
bash scripts/rule_gen.sh wn18rr   outputs/simkgc_baseline/wn18rr/train      gemini-2.5-pro 10 50
bash scripts/rule_gen.sh umls     outputs/knowformer_baseline/umls/train    gemini-2.5-pro  5 20
bash scripts/rule_gen.sh yago3-10 outputs/knowformer_baseline/yago3-10/train gemini-2.5-pro  5 50
```

Arguments are `<dataset> <train predictions> <LLM> [N] [n] [seed]`. Schemas are written to `prompts/{dataset}/rules/{LLM}/s{N}_n{n}_seed{seed}/inference_rules/`.

### 3. Stage 2: verification and evaluation

Run the validation split first, then the test split:

```bash
R=prompts/wn18rr/rules/gemini-2.5-pro/s10_n50_seed42/inference_rules
for split in valid test; do
  bash scripts/rerank_pipeline.sh wn18rr outputs/simkgc_baseline/wn18rr/$split Qwen/Qwen3.6-35B-A3B-FP8 $R
done
```

On the validation split, `rerank_eval.sh` fits a per-relation cut-off on the re-ranked list (`src.evaluation.tune_truncation_k`), and the test split reuses it. Passing `none` instead of a schema directory runs the schema-free *Generic LLM* ablation. Raw outputs go to `prompts/{dataset}/reranking/...` and metrics to `outputs/.../metrics.json`.

### 4. Analyses

Each module's docstring describes its inputs and how to run it.

| Result in the paper | Modules |
|---|---|
| Explanation coverage and *Wrong* rate | `coverage_wrong_rate`, `analyze_pattern_coverage`; `chatrule_firing_rate` for ChatRule |
| Citation precision (overall and by evidence type) | `verify_deterministic_patterns`, `precision_by_type` |
| Citation adjudicability | `citation_adjudicability` |
| Bootstrap intervals | `perquery_metrics`, then `paired_bootstrap` |
| Shuffled-schema control | `make_shuffled_schema`, then Stage 2, then `shuffled_citation_check` |
| Second backbone | `make_backbone_subset`, then Stage 2 |
| Hyperparameter subset | `src.evaluation.create_valid_subset`, then Stage 2 |
| Precision vs. rank improvement; evidence-type distribution | `count_patterns`, then `plot_rule_freq_vs_precision`, `plot_pattern_dominance` |
| Unexplained correct answers | `extract_unexplained` |
| Confidence labels | `extract_rule_confidence` |
| Schema sizes | `schema_size_stats` |

## Reading a schema

Each file under `inference_rules/` is one relation's schema. Patterns are grouped under `## 2. Textual Patterns` **[T]**, `## 3. Structural Patterns` **[S]** and `## 4. General Knowledge Patterns` **[G]**. The closing `## 5. Pattern Priority Summary` table is the machine-readable view used by the verifiers, and its pattern IDs (`2.1`, `3.2`, …) are the identifiers that Stage-2 explanations cite.

## Citation

```bibtex
@inproceedings{ida-miwa-2027-generating,
  title     = {Generating Broad-Coverage and Systematically-Auditable Explanations for Knowledge Graph Completion},
  author    = {Ida, Ryuki and Miwa, Makoto},
  booktitle = {Findings of the Association for Computational Linguistics: EACL 2027},
  year      = {2027}
}
```

## License

Code and induced schemas: MIT (see [LICENSE](LICENSE)). The benchmarks are not redistributed; they remain under their upstream terms, and third-party text quoted inside the schemas stays under the terms of its source (see [DATA.md](DATA.md)).
