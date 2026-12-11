"""Measure ChatRule rule firing rates on correct vs. wrong prompt candidates.

A coverage number alone can be inflated by indiscriminate rules: on a dense
graph, "some rule body grounds" holds for almost every candidate. This script
quantifies discriminativeness by comparing the firing rate on correct answers
(the coverage numerator) against the firing rate on the WRONG candidates that
were shown in the same LLM prompts (exact Table 1 protocol).

Usage:
    uv run python -m analysis.chatrule_firing_rate \
        --dataset wn18rr \
        --rules-dir external_methods/ChatRule/repo/FinalRules/wn-18rr \
        --prompt-results-file prompts/wn18rr/reranking/.../test/results.jsonl
"""

import argparse
import json
from pathlib import Path

from external_methods.ChatRule.coverage import (
    INV_PREFIX,
    Adjacency,
    Rule,
    build_adjacency,
    derive_tails,
    load_rules,
)

INV_QUERY_SUFFIX = "_inv"


def invert_atom(atom: str) -> str:
    """inv_X -> X, X -> inv_X."""
    if atom.startswith(INV_PREFIX):
        return atom[len(INV_PREFIX) :]
    return INV_PREFIX + atom


def derived_candidates(
    query_entity: str,
    query_relation: str,
    rules: dict[str, list[Rule]],
    adj: Adjacency,
) -> set[str]:
    """All candidates c for which >=1 rule explains the underlying triple.

    For a base query (e, r), a rule grounds e -> c directly. For an inverse
    query (e, X_inv), the triple is (c, X, e); a body b1..bk grounds c -> e
    iff the reversed-inverted body inv(bk)..inv(b1) grounds e -> c, so one
    batch derivation from e covers all candidates.
    """
    derived: set[str] = set()
    if query_relation.endswith(INV_QUERY_SUFFIX):
        base_rel = query_relation[: -len(INV_QUERY_SUFFIX)]
        for rule in rules.get(base_rel, []):
            transformed = tuple(invert_atom(a) for a in reversed(rule.body))
            derived |= derive_tails(query_entity, transformed, adj)
    else:
        for rule in rules.get(query_relation, []):
            derived |= derive_tails(query_entity, rule.body, adj)
    return derived


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Firing rate of ChatRule rules on correct vs. wrong candidates."
    )
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--rules-dir", type=Path, required=True)
    parser.add_argument("--train-file", type=Path, default=None)
    parser.add_argument("--prompt-results-file", type=Path, required=True)
    args = parser.parse_args()

    train_file = args.train_file or Path(f"data/{args.dataset}/train.txt")
    adj = build_adjacency(train_file)
    rules = load_rules(args.rules_dir)

    correct_fired = correct_total = wrong_fired = wrong_total = 0
    with args.prompt_results_file.open() as f:
        for line in f:
            meta = json.loads(line).get("metadata", {})
            query_entity = str(meta["head"])
            query_relation = str(meta["relation"])
            correct = set(meta.get("correct_ts", []))
            derived = derived_candidates(query_entity, query_relation, rules, adj)
            for candidate in meta.get("candidates", []):
                fired = candidate in derived
                if candidate in correct:
                    correct_total += 1
                    correct_fired += int(fired)
                else:
                    wrong_total += 1
                    wrong_fired += int(fired)

    print(
        f"{args.dataset}: correct-candidate firing {correct_fired}/{correct_total}"
        f" = {correct_fired / correct_total:.4f} | wrong-candidate firing"
        f" {wrong_fired}/{wrong_total} = {wrong_fired / wrong_total:.4f}"
    )


if __name__ == "__main__":
    main()
