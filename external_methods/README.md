# Baselines

This directory holds only the wrappers that convert each baseline's output into the unified query-level prediction format AuditKGC consumes:

```jsonl
{"h": "entity_A", "r": "_hypernym", "kgc_candidates": [...], "correct_ts": ["entity_B", "entity_C"]}
```

The upstream implementations are **not** redistributed here. Clone each at the commit we used and place it under `{method}/repo/`:

| Method | Upstream | Pinned commit | Used for |
|---|---|---|---|
| SimKGC | <https://github.com/intfloat/SimKGC> | `97cc43e488f19ca5b0f6fbf60ffefd2ee56c0693` | WN18RR backbone |
| Knowformer | <https://github.com/jnanliu/KnowFormer> | `4dba61b25faf288267d31ba347c573354973476f` | UMLS and YAGO3-10 backbone |
| ChatRule | <https://github.com/RManLuo/ChatRule> | `02d45348819d2323ee1ed62314da6bdf460491ad` | Rule-based comparison, and the published rules used for the explanation-coverage measurement |

```bash
git clone https://github.com/intfloat/SimKGC.git SimKGC/repo
git -C SimKGC/repo checkout 97cc43e488f19ca5b0f6fbf60ffefd2ee56c0693
# likewise for KnowFormer and ChatRule
```

Then run the wrapper for the method, which writes to `outputs/{model}_baseline/{dataset}/{split}/{relation}.jsonl`:

```bash
uv run python -m external_methods.SimKGC.run_prediction --help
```

Do not edit anything under a `repo/` directory: those trees are upstream code kept in their original state, and the project's linters and formatters are configured to skip them. Only the wrappers at `external_methods/{method}/*.py` are maintained here.
