"""Tests for external_methods/ChatRule/coverage.py (synthetic data only)."""

from pathlib import Path

from external_methods.ChatRule.coverage import (
    Rule,
    build_adjacency,
    derive_tails,
    load_rules,
    naive_explains,
    parse_rule_line,
    rule_explains,
)


class TestParseRuleLine:
    def test_parses_head_body_and_scores(self) -> None:
        line = (
            "1996.0\t0.0596\t0.9895\t0.9935\t"
            "_hypernym <-- _member_meronym, inv__member_meronym, _hypernym"
        )
        rule = parse_rule_line(line)
        assert rule is not None
        assert rule.head == "_hypernym"
        assert rule.body == ("_member_meronym", "inv__member_meronym", "_hypernym")
        assert rule.scores == (1996.0, 0.0596, 0.9895, 0.9935)

    def test_single_atom_body(self) -> None:
        rule = parse_rule_line("1.0\t0.1\t0.2\t0.3\t_also_see <-- inv__also_see")
        assert rule is not None
        assert rule.body == ("inv__also_see",)

    def test_returns_none_for_blank_or_malformed(self) -> None:
        assert parse_rule_line("") is None
        assert parse_rule_line("   \n") is None
        assert parse_rule_line("no arrow here") is None


class TestLoadRules:
    def test_loads_per_relation_files(self, tmp_path: Path) -> None:
        (tmp_path / "_hypernym.txt").write_text(
            "1.0\t0.1\t0.2\t0.3\t_hypernym <-- _member_meronym, _hypernym\n"
            "\n"
            "2.0\t0.2\t0.3\t0.4\t_hypernym <-- inv__also_see\n"
        )
        (tmp_path / "_also_see.txt").write_text(
            "3.0\t0.3\t0.4\t0.5\t_also_see <-- _also_see, _also_see\n"
        )
        rules = load_rules(tmp_path)
        assert set(rules.keys()) == {"_hypernym", "_also_see"}
        assert len(rules["_hypernym"]) == 2
        assert rules["_also_see"][0] == Rule(
            head="_also_see",
            body=("_also_see", "_also_see"),
            scores=(3.0, 0.3, 0.4, 0.5),
        )


def _write_train(tmp_path: Path) -> Path:
    """Synthetic graph: A -_r1-> B -_r2-> C,  A -_r1-> D."""
    train = tmp_path / "train.txt"
    train.write_text("A\t_r1\tB\nB\t_r2\tC\nA\t_r1\tD\n")
    return train


class TestGrounding:
    def test_adjacency_includes_inverse_relations(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        assert adj["_r1"]["A"] == {"B", "D"}
        assert adj["inv__r1"]["B"] == {"A"}
        assert adj["inv__r2"]["C"] == {"B"}

    def test_derive_tails_follows_chain(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        assert derive_tails("A", ("_r1", "_r2"), adj) == {"C"}
        assert derive_tails("A", ("_r1",), adj) == {"B", "D"}
        assert derive_tails("A", ("_r2",), adj) == set()
        assert derive_tails("A", ("_unknown_rel",), adj) == set()

    def test_rule_explains_and_naive_agree(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        rules = [
            Rule(head="_t", body=("_r1", "_r2"), scores=(1.0,)),
            Rule(head="_t", body=("inv__r1",), scores=(1.0,)),
        ]
        cases = [("A", "C"), ("A", "D"), ("B", "A"), ("C", "A"), ("A", "B")]
        for h, t in cases:
            assert rule_explains(h, t, rules, adj) == naive_explains(h, t, rules, adj)
        assert rule_explains("A", "C", rules, adj) is True  # via _r1,_r2
        assert rule_explains("B", "A", rules, adj) is True  # via inv__r1
        assert rule_explains("A", "B", rules, adj) is False  # no rule lands on B


import json  # noqa: E402

from external_methods.ChatRule.coverage import (  # noqa: E402
    CoverageCounter,
    canonical_pair,
    check_relation_names,
    compute_coverage,
)


class TestCanonicalPair:
    def test_base_relation_query(self) -> None:
        assert canonical_pair("e1", "_hypernym", "e2") == ("e1", "_hypernym", "e2")

    def test_inverse_relation_query_maps_to_base_triple(self) -> None:
        assert canonical_pair("e1", "_hypernym_inv", "e2") == ("e2", "_hypernym", "e1")


class TestCheckRelationNames:
    def test_raises_on_unknown_relation(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        bad = {"_r1": [Rule(head="_r1", body=("_typo_rel",), scores=(1.0,))]}
        try:
            check_relation_names(bad, adj)
        except ValueError as e:
            assert "_typo_rel" in str(e)
        else:
            raise AssertionError("expected ValueError")

    def test_passes_on_known_relations(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        ok = {"_r1": [Rule(head="_r1", body=("inv__r2", "_r1"), scores=(1.0,))]}
        check_relation_names(ok, adj)  # must not raise


class TestComputeCoverage:
    def test_end_to_end_on_synthetic_data(self, tmp_path: Path) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        # Rule: _r2 <-- inv__r1, _r1, _r2  grounds B->A->{B,D}->... only via B: B->A->B->C
        rules = {
            "_r2": [Rule(head="_r2", body=("inv__r1", "_r1", "_r2"), scores=(1.0,))]
        }
        preds = tmp_path / "preds"
        preds.mkdir()
        # Query (B, _r2, ?): correct C. Candidates ranked [C, A] -> C in top-1.
        (preds / "_r2.jsonl").write_text(
            json.dumps(
                {
                    "h": "B",
                    "r": "_r2",
                    "kgc_candidates": [
                        {"entity_id": "C", "score": 0.9},
                        {"entity_id": "A", "score": 0.1},
                    ],
                    "correct_ts": ["C"],
                }
            )
            + "\n"
        )
        # Inverse query (C, _r2_inv, ?): correct B -> base triple (B, _r2, C), explained.
        # Candidates ranked [A, B] -> with top_m=1, B is NOT in top-M.
        (preds / "_r2_inv.jsonl").write_text(
            json.dumps(
                {
                    "h": "C",
                    "r": "_r2_inv",
                    "kgc_candidates": [
                        {"entity_id": "A", "score": 0.9},
                        {"entity_id": "B", "score": 0.1},
                    ],
                    "correct_ts": ["B"],
                }
            )
            + "\n"
        )
        per_rel = compute_coverage(preds, rules, adj, top_m=1, known={})
        assert per_rel["_r2"] == CoverageCounter(
            explained_all=1, total_all=1, explained_topm=1, total_topm=1
        )
        # inverse query: explained overall, but excluded from top-M denominator
        assert per_rel["_r2_inv"] == CoverageCounter(
            explained_all=1, total_all=1, explained_topm=0, total_topm=0
        )


from external_methods.ChatRule.coverage import (  # noqa: E402
    build_any_adjacency,
    oracle_reachable,
)


class TestOracleBound:
    def test_reachability_within_hops(self, tmp_path: Path) -> None:
        # Chain A -> B -> C (via _r1, _r2); D isolated from C's side.
        merged = build_any_adjacency(build_adjacency(_write_train(tmp_path)))
        assert oracle_reachable("A", "C", merged, max_hops=2) is True
        assert oracle_reachable("A", "C", merged, max_hops=1) is False
        # Inverse edges are included: C can reach A within 2 hops.
        assert oracle_reachable("C", "A", merged, max_hops=2) is True
        assert oracle_reachable("A", "Z_unknown", merged, max_hops=3) is False


from external_methods.ChatRule.coverage import (  # noqa: E402
    PredictionRecord,
    build_known_tails,
    filtered_top_correct,
)


class TestFilteredTopM:
    def test_known_tails_from_splits_both_directions(self, tmp_path: Path) -> None:
        known = build_known_tails([_write_train(tmp_path)])
        assert known[("A", "_r1")] == {"B", "D"}
        assert known[("B", "_r1_inv")] == {"A"}

    def test_known_answers_do_not_consume_slots(self) -> None:
        record: PredictionRecord = {
            "h": "A",
            "r": "_r1",
            "kgc_candidates": [
                {"entity_id": "K1", "score": 0.9},  # known from train: no slot
                {"entity_id": "X", "score": 0.8},  # wrong: consumes slot 0
                {"entity_id": "C", "score": 0.7},  # correct: filtered rank 1
            ],
            "correct_ts": ["C"],
        }
        known = {("A", "_r1"): {"K1"}}
        assert filtered_top_correct(record, known, top_m=2) == {"C"}
        # Without the known map, K1 consumes a slot and C falls to rank 2.
        assert filtered_top_correct(record, {}, top_m=2) == set()

    def test_other_correct_answers_do_not_consume_slots(self) -> None:
        record: PredictionRecord = {
            "h": "A",
            "r": "_r1",
            "kgc_candidates": [
                {"entity_id": "C1", "score": 0.9},
                {"entity_id": "C2", "score": 0.8},
            ],
            "correct_ts": ["C1", "C2"],
        }
        assert filtered_top_correct(record, {}, top_m=1) == {"C1", "C2"}


from external_methods.ChatRule.coverage import (  # noqa: E402
    compute_pair_coverage,
    load_prompt_pairs,
)


class TestPromptDenominator:
    def test_load_prompt_pairs_keeps_only_in_prompt_positives(
        self, tmp_path: Path
    ) -> None:
        results = tmp_path / "results.jsonl"
        results.write_text(
            json.dumps(
                {
                    "llm_response": "...",
                    "metadata": {
                        "head": "A",
                        "relation": "_r2",
                        "candidates": ["C", "X"],
                        "correct_ts": ["C", "Z_not_in_prompt"],
                    },
                }
            )
            + "\n"
        )
        assert load_prompt_pairs(results) == [("A", "_r2", "C")]

    def test_compute_pair_coverage_counts_all_pairs_in_denominator(
        self, tmp_path: Path
    ) -> None:
        adj = build_adjacency(_write_train(tmp_path))
        rules = {
            "_r2": [Rule(head="_r2", body=("inv__r1", "_r1", "_r2"), scores=(1.0,))]
        }
        pairs = [("B", "_r2", "C"), ("C", "_r2_inv", "B"), ("A", "_r2", "D")]
        per_rel = compute_pair_coverage(pairs, rules, adj)
        assert per_rel["_r2"] == CoverageCounter(
            explained_all=1, total_all=2, explained_topm=1, total_topm=2
        )
        assert per_rel["_r2_inv"] == CoverageCounter(
            explained_all=1, total_all=1, explained_topm=1, total_topm=1
        )
