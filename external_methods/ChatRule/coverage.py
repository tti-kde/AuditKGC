"""Measure explanation coverage of ChatRule's published rules on our standard split.

Protocol (matches AuditKGC Table 1): a correct answer is "explained" iff at
least one published rule's body grounds as a relation path from the triple's
head to its tail in the training graph. Reported in two variants:
  (a) over all test correct answers, and
  (b) over correct answers within the backbone's top-M candidates (Table 1).

Usage:
    uv run python -m external_methods.ChatRule.coverage
    uv run python -m external_methods.ChatRule.coverage --use-oracle-chains
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict

INV_PREFIX = "inv_"

# adjacency[relation][head_entity] -> set of tail entities
Adjacency = dict[str, dict[str, set[str]]]


class PredictionRecord(TypedDict):
    """One query-level line of a baseline prediction JSONL file."""

    h: str
    r: str
    kgc_candidates: list[dict[str, str | float]]
    correct_ts: list[str]


@dataclass(frozen=True)
class Rule:
    """One ChatRule chain rule: head <-- body[0], body[1], ..."""

    head: str
    body: tuple[str, ...]
    scores: tuple[float, ...]


def parse_rule_line(line: str) -> Rule | None:
    """Parse one line of a FinalRules file; return None for blank/malformed lines."""
    stripped = line.strip()
    if not stripped or " <-- " not in stripped:
        return None
    head_part, body_part = stripped.split(" <-- ", 1)
    fields = head_part.split("\t")
    head = fields[-1]
    scores = tuple(float(s) for s in fields[:-1])
    body = tuple(atom.strip() for atom in body_part.split(",") if atom.strip())
    if not body:
        return None
    return Rule(head=head, body=body, scores=scores)


def load_rules(rules_dir: Path) -> dict[str, list[Rule]]:
    """Load all per-relation rule files, keyed by rule head relation."""
    if not rules_dir.is_dir():
        raise FileNotFoundError(
            f"Rules directory not found: {rules_dir}\n"
            f"Initialize the ChatRule submodule first:\n"
            f"  git submodule update --init external_methods/ChatRule/repo"
        )
    rules: dict[str, list[Rule]] = defaultdict(list)
    for path in sorted(rules_dir.glob("*.txt")):
        with path.open() as f:
            for line in f:
                rule = parse_rule_line(line)
                if rule is not None:
                    rules[rule.head].append(rule)
    return dict(rules)


def build_adjacency(train_path: Path) -> Adjacency:
    """Build per-relation adjacency from a tab-separated (h, r, t) triple file.

    For every relation X, also builds the reverse relation `inv_X`, so rule
    body atoms like `inv__hypernym` resolve directly.
    """
    if not train_path.is_file():
        raise FileNotFoundError(
            f"Training file not found: {train_path}\n"
            f"Expected the standard WN18RR split at data/wn18rr/train.txt"
        )
    adj: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    with train_path.open() as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 3:
                continue
            h, r, t = parts
            adj[r][h].add(t)
            adj[INV_PREFIX + r][t].add(h)
    return {r: dict(heads) for r, heads in adj.items()}


def derive_tails(head_entity: str, body: tuple[str, ...], adj: Adjacency) -> set[str]:
    """Entities reachable from head_entity by following the body relation chain."""
    frontier = {head_entity}
    for atom in body:
        step = adj.get(atom)
        if step is None:
            return set()
        next_frontier: set[str] = set()
        for entity in frontier:
            next_frontier |= step.get(entity, set())
        if not next_frontier:
            return set()
        frontier = next_frontier
    return frontier


def rule_explains(
    head_entity: str, tail_entity: str, rules: list[Rule], adj: Adjacency
) -> bool:
    """True iff at least one rule body grounds as a path head -> tail."""
    return any(
        tail_entity in derive_tails(head_entity, rule.body, adj) for rule in rules
    )


def naive_explains(
    head_entity: str, tail_entity: str, rules: list[Rule], adj: Adjacency
) -> bool:
    """Independent DFS implementation of rule_explains, for cross-checking."""

    def walk(entity: str, body: tuple[str, ...]) -> bool:
        if not body:
            return entity == tail_entity
        step = adj.get(body[0], {})
        return any(walk(nxt, body[1:]) for nxt in step.get(entity, set()))

    return any(walk(head_entity, rule.body) for rule in rules)


INV_QUERY_SUFFIX = "_inv"


@dataclass
class CoverageCounter:
    """Coverage counts for one group of queries."""

    explained_all: int = 0
    total_all: int = 0
    explained_topm: int = 0
    total_topm: int = 0

    def add(self, explained: bool, in_top_m: bool) -> None:
        self.total_all += 1
        self.explained_all += int(explained)
        if in_top_m:
            self.total_topm += 1
            self.explained_topm += int(explained)


def canonical_pair(
    query_entity: str, relation: str, correct: str
) -> tuple[str, str, str]:
    """Map a (query entity, query relation, correct answer) to the KG triple.

    For an inverse query (e, X_inv) with correct answer c, the underlying
    triple is (c, X, e); a rule with head X must ground a path c -> e.
    """
    if relation.endswith(INV_QUERY_SUFFIX):
        return correct, relation[: -len(INV_QUERY_SUFFIX)], query_entity
    return query_entity, relation, correct


KnownTails = dict[tuple[str, str], set[str]]


def build_known_tails(triple_files: list[Path]) -> KnownTails:
    """Known correct tails per (query entity, query relation), both directions.

    Used to reproduce the filtered setting of the reranking prompts: known
    answers from train/valid do not consume top-M slots.
    """
    known: KnownTails = defaultdict(set)
    for path in triple_files:
        if not path.is_file():
            raise FileNotFoundError(
                f"Triple file not found: {path}\n"
                f"Expected the standard split files, e.g. data/wn18rr/valid.txt"
            )
        with path.open() as f:
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) != 3:
                    continue
                h, r, t = parts
                known[(h, r)].add(t)
                known[(t, r + INV_QUERY_SUFFIX)].add(h)
    return dict(known)


def filtered_top_correct(
    record: PredictionRecord,
    known: KnownTails,
    top_m: int,
) -> set[str]:
    """Correct answers of this query that fall within the FILTERED top-M.

    Matches the reranking prompt construction (and hence Table 1's
    denominator): candidates that are known answers (train/valid) or other
    correct answers of the same query do not consume ranking slots.
    """
    query_entity = str(record["h"])
    relation = str(record["r"])
    correct_set = {str(t) for t in record["correct_ts"]}
    known_set = known.get((query_entity, relation), set())
    in_top: set[str] = set()
    rank = 0
    for cand in record["kgc_candidates"]:
        entity_id = str(cand["entity_id"])
        if entity_id in correct_set:
            in_top.add(entity_id)
            continue
        if entity_id not in known_set:
            rank += 1
        if rank >= top_m:
            break
    return in_top


def load_prompt_pairs(results_file: Path) -> list[tuple[str, str, str]]:
    """Load (query_entity, query_relation, correct) pairs actually in the LLM prompt.

    Reads a reranking results.jsonl whose per-line metadata records the exact
    candidate list shown to the LLM. Restricting the denominator to correct
    answers within that list reproduces Table 1's Samples column exactly.
    """
    if not results_file.is_file():
        raise FileNotFoundError(
            f"Reranking results file not found: {results_file}\n"
            f"Expected e.g. prompts/{{dataset}}/reranking/.../test/results.jsonl"
        )
    pairs: list[tuple[str, str, str]] = []
    with results_file.open() as f:
        for line in f:
            meta = json.loads(line).get("metadata", {})
            candidates = set(meta.get("candidates", []))
            for correct in set(meta.get("correct_ts", [])):
                if correct in candidates:
                    pairs.append((str(meta["head"]), str(meta["relation"]), correct))
    return pairs


def compute_pair_coverage(
    pairs: list[tuple[str, str, str]],
    rules: dict[str, list[Rule]],
    adj: Adjacency,
) -> dict[str, CoverageCounter]:
    """ChatRule coverage over prompt-denominator pairs, per query relation."""
    per_relation: dict[str, CoverageCounter] = {}
    for query_entity, query_relation, correct in pairs:
        counter = per_relation.setdefault(query_relation, CoverageCounter())
        head, base_rel, tail = canonical_pair(query_entity, query_relation, correct)
        explained = rule_explains(head, tail, rules.get(base_rel, []), adj)
        counter.add(explained, in_top_m=True)
    return per_relation


def compute_pair_oracle(
    pairs: list[tuple[str, str, str]],
    merged: dict[str, set[str]],
    max_hops: int,
) -> dict[str, CoverageCounter]:
    """Oracle chain-rule coverage over prompt-denominator pairs."""
    per_relation: dict[str, CoverageCounter] = {}
    for query_entity, query_relation, correct in pairs:
        counter = per_relation.setdefault(query_relation, CoverageCounter())
        head, _, tail = canonical_pair(query_entity, query_relation, correct)
        explained = oracle_reachable(head, tail, merged, max_hops)
        counter.add(explained, in_top_m=True)
    return per_relation


def check_relation_names(rules: dict[str, list[Rule]], adj: Adjacency) -> None:
    """Fail loudly if any rule head/body relation is absent from the graph."""
    known = set(adj.keys())
    unmatched: set[str] = set()
    for head, rule_list in rules.items():
        if head not in known:
            unmatched.add(head)
        for rule in rule_list:
            unmatched.update(atom for atom in rule.body if atom not in known)
    if unmatched:
        raise ValueError(
            f"Rule relations not found in the training graph: {sorted(unmatched)}\n"
            f"Known relations: {sorted(r for r in known if not r.startswith(INV_PREFIX))}\n"
            f"Check relation-name normalization between FinalRules and train.txt."
        )


def compute_coverage(
    preds_dir: Path,
    rules: dict[str, list[Rule]],
    adj: Adjacency,
    top_m: int,
    known: KnownTails,
) -> dict[str, CoverageCounter]:
    """Coverage per query relation over query-level prediction files."""
    if not preds_dir.is_dir():
        raise FileNotFoundError(
            f"Predictions directory not found: {preds_dir}\n"
            f"Expected query-level baseline predictions, e.g. "
            f"outputs/simkgc_baseline/wn18rr/test/"
        )
    per_relation: dict[str, CoverageCounter] = {}
    for path in sorted(preds_dir.glob("*.jsonl")):
        counter = per_relation.setdefault(path.stem, CoverageCounter())
        with path.open() as f:
            for line in f:
                record = json.loads(line)
                top_ids = filtered_top_correct(record, known, top_m)
                for correct in record["correct_ts"]:
                    head, base_rel, tail = canonical_pair(
                        record["h"], record["r"], correct
                    )
                    explained = rule_explains(head, tail, rules.get(base_rel, []), adj)
                    counter.add(explained, in_top_m=correct in top_ids)
    return per_relation


def _summarize(per_relation: dict[str, CoverageCounter]) -> dict[str, float | int]:
    explained_all = sum(c.explained_all for c in per_relation.values())
    total_all = sum(c.total_all for c in per_relation.values())
    explained_topm = sum(c.explained_topm for c in per_relation.values())
    total_topm = sum(c.total_topm for c in per_relation.values())
    return {
        "explained_all": explained_all,
        "total_all": total_all,
        "coverage_all": explained_all / total_all if total_all else 0.0,
        "explained_topm": explained_topm,
        "total_topm": total_topm,
        "coverage_topm": explained_topm / total_topm if total_topm else 0.0,
    }


def build_any_adjacency(adj: Adjacency) -> dict[str, set[str]]:
    """Merge all relations (incl. inverses) into a single edge map."""
    merged: dict[str, set[str]] = defaultdict(set)
    for step in adj.values():
        for entity, tails in step.items():
            merged[entity] |= tails
    return dict(merged)


def oracle_reachable(
    head_entity: str,
    tail_entity: str,
    merged: dict[str, set[str]],
    max_hops: int,
) -> bool:
    """True iff tail is reachable from head within max_hops relation steps.

    Upper-bounds any chain rule of body length <= max_hops, for ANY rule set.
    """
    frontier = {head_entity}
    visited = {head_entity}
    for _ in range(max_hops):
        next_frontier: set[str] = set()
        for entity in frontier:
            next_frontier |= merged.get(entity, set())
        if tail_entity in next_frontier:
            return True
        next_frontier -= visited
        if not next_frontier:
            return False
        visited |= next_frontier
        frontier = next_frontier
    return False


def compute_oracle_coverage(
    preds_dir: Path,
    merged: dict[str, set[str]],
    max_hops: int,
    top_m: int,
    known: KnownTails,
) -> dict[str, CoverageCounter]:
    """Oracle chain-rule coverage per query relation (rule-set independent)."""
    if not preds_dir.is_dir():
        raise FileNotFoundError(
            f"Predictions directory not found: {preds_dir}\n"
            f"Expected query-level baseline predictions, e.g. "
            f"outputs/simkgc_baseline/wn18rr/test/"
        )
    per_relation: dict[str, CoverageCounter] = {}
    for path in sorted(preds_dir.glob("*.jsonl")):
        counter = per_relation.setdefault(path.stem, CoverageCounter())
        with path.open() as f:
            for line in f:
                record = json.loads(line)
                top_ids = filtered_top_correct(record, known, top_m)
                for correct in record["correct_ts"]:
                    head, _, tail = canonical_pair(record["h"], record["r"], correct)
                    explained = oracle_reachable(head, tail, merged, max_hops)
                    counter.add(explained, in_top_m=correct in top_ids)
    return per_relation


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Measure ChatRule explanation coverage under AuditKGC's protocol."
    )
    parser.add_argument(
        "--rules-dir",
        type=Path,
        default=Path("external_methods/ChatRule/repo/FinalRules/wn-18rr"),
    )
    parser.add_argument(
        "--train-file", type=Path, default=Path("data/wn18rr/train.txt")
    )
    parser.add_argument(
        "--valid-file",
        type=Path,
        default=Path("data/wn18rr/valid.txt"),
        help="Used with --train-file to reproduce the filtered top-M setting.",
    )
    parser.add_argument(
        "--preds-dir",
        type=Path,
        default=Path("outputs/simkgc_baseline/wn18rr/test"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/chatrule_coverage/wn18rr/coverage.json"),
    )
    parser.add_argument("--top-m", type=int, default=100)
    parser.add_argument(
        "--use-oracle-chains",
        action="store_true",
        help="Measure the upper bound of ANY chain-rule method instead of ChatRule.",
    )
    parser.add_argument("--max-hops", type=int, default=3)
    parser.add_argument(
        "--prompt-results-file",
        type=Path,
        default=None,
        help=(
            "Reranking results.jsonl with prompt metadata. When given, the "
            "denominator is the set of correct answers actually shown in the "
            "LLM prompt (reproduces Table 1's Samples exactly); --preds-dir, "
            "--valid-file and --top-m are ignored."
        ),
    )
    args = parser.parse_args()

    adj = build_adjacency(args.train_file)
    n_rules = -1
    rules: dict[str, list[Rule]] = {}
    if not args.use_oracle_chains:
        rules = load_rules(args.rules_dir)
        check_relation_names(rules, adj)
        n_rules = sum(len(v) for v in rules.values())

    if args.prompt_results_file is not None:
        pairs = load_prompt_pairs(args.prompt_results_file)
        if args.use_oracle_chains:
            per_relation = compute_pair_oracle(
                pairs, build_any_adjacency(adj), args.max_hops
            )
            mode = f"oracle_chains_le_{args.max_hops}_prompt_denominator"
        else:
            per_relation = compute_pair_coverage(pairs, rules, adj)
            mode = "chatrule_prompt_denominator"
    elif args.use_oracle_chains:
        known = build_known_tails([args.train_file, args.valid_file])
        per_relation = compute_oracle_coverage(
            args.preds_dir, build_any_adjacency(adj), args.max_hops, args.top_m, known
        )
        mode = f"oracle_chains_le_{args.max_hops}"
    else:
        known = build_known_tails([args.train_file, args.valid_file])
        per_relation = compute_coverage(args.preds_dir, rules, adj, args.top_m, known)
        mode = "chatrule"

    summary = _summarize(per_relation)
    result: dict[str, object] = {
        "mode": mode,
        "top_m": args.top_m,
        "n_rules": n_rules,
        **summary,
        "per_relation": {
            rel: vars(counter) for rel, counter in sorted(per_relation.items())
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w") as f:
        json.dump(result, f, indent=2)
    print(
        json.dumps({k: v for k, v in result.items() if k != "per_relation"}, indent=2)
    )
    print(f"Full results written to {args.output}")


if __name__ == "__main__":
    main()
