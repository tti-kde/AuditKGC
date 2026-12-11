"""Tests for parse_entity_list and parse_thinking in runner utilities."""

from src.runner.run_local_llm import parse_thinking
from src.runner.shared import parse_entity_list


class TestParseEntityList:
    def test_valid_entity_lines_accepted(self) -> None:
        text = (
            "__sweat_off_VB_1 | Pattern 2.3 (+): shared root.\n"
            "__run_VB_1 | Pattern 2.1 (+): POS match.\n"
        )
        assert parse_entity_list(text) == ["__sweat_off_VB_1", "__run_VB_1"]

    def test_reasoning_lines_without_pipe_skipped(self) -> None:
        text = "thought\nHead entity: foo\nNeighbors: bar\nGoal: Rank candidates."
        assert parse_entity_list(text) == []

    def test_prose_embedded_entity_passed_through(self) -> None:
        # Gemma 4 outputs the first entity embedded in a prose sentence.
        # parse_entity_list no longer filters by spaces — the full string
        # "I'll provide…__sweat_off_VB_1" is returned, but EntityManager.get_id
        # returns None for it so it is safely ignored by callers.
        text = "I'll provide the most likely ones as requested.__sweat_off_VB_1 | Pattern 2.3 (+): ..."
        result = parse_entity_list(text)
        # The contaminated string IS returned; callers discard it via EntityManager
        assert len(result) == 1
        assert "__sweat_off_VB_1" not in result  # whole contaminated name, not bare id

    def test_list_markers_stripped(self) -> None:
        text = "1. __sweat_off_VB_1 | Pattern 2.3 (+): verb phrase\n"
        assert parse_entity_list(text) == ["__sweat_off_VB_1"]

    def test_bullet_markers_stripped(self) -> None:
        text = "- __run_VB_1 | Pattern 2.1 (+): POS match.\n"
        assert parse_entity_list(text) == ["__run_VB_1"]

    def test_empty_input(self) -> None:
        assert parse_entity_list("") == []

    def test_fb15k237_entity_accepted(self) -> None:
        # FB15k-237 entities use /m/xxxxx format — no spaces, valid
        text = "/m/07s9rl0 | Pattern 3.1 (+): inverse edge present.\n"
        assert parse_entity_list(text) == ["/m/07s9rl0"]

    def test_gemma_full_response_simulation(self) -> None:
        reasoning = "\n".join(
            [
                "thought",
                "*   Head entity: `__sweat_VB_1`",
                "*   Relation: `_also_see`",
                "*   Goal: Rank candidate tails.",
                "**Pattern 2.4 (Negative): Candidate is Head.**",
                "Check if any candidate has `_hypernym -> __sweat_VB_1`.",
                "    1. `__sweat_off_VB_1` (Root + Def + POS)",
                "    2. `__transpire_VB_5` (Def + POS)",
                "I'll provide the most likely ones as requested.__sweat_off_VB_1 | Pattern 2.3 (+): shared root.",
            ]
        )
        valid = "\n".join(
            [
                "__transpire_VB_5 | Pattern 2.1 (+): POS match.",
                "__desiccate_VB_2 | Pattern 2.1 (+): POS match.",
                "__exsiccate_VB_1 | Pattern 2.1 (+): POS match.",
            ]
        )
        text = reasoning + "\n" + valid
        result = parse_entity_list(text)
        # The prose-embedded string is returned (EntityManager filters it downstream)
        # The 3 clean entity lines are also accepted
        assert "__transpire_VB_5" in result
        assert "__desiccate_VB_2" in result
        assert "__exsiccate_VB_1" in result
        # The bare WN18RR id is NOT in the list (it is embedded in a longer prose string)
        assert "__sweat_off_VB_1" not in result

    def test_yago_entity_with_spaces_accepted(self) -> None:
        # YAGO3-10 entity names contain spaces; they must pass through so that
        # EntityManager can resolve them (e.g. "Cruising (film)" -> "Cruising_(film)")
        text = (
            "Cruising (film) | Pattern 2.1 (+): explicit film suffix.\n"
            "Ali (film) | Pattern 2.1 (+): film suffix present.\n"
        )
        result = parse_entity_list(text)
        assert result == ["Cruising (film)", "Ali (film)"]

    def test_umls_entity_with_spaces_accepted(self) -> None:
        # UMLS entity names contain spaces (e.g. "acquired abnormality")
        text = "acquired_abnormality | Pattern 3.1 (+): structural match.\n"
        result = parse_entity_list(text)
        assert result == ["acquired_abnormality"]


class TestParseThinking:
    def test_qwen_standard_form(self) -> None:
        text = "<think>some reasoning</think>the answer"
        thinking, response = parse_thinking(text)
        assert thinking == "some reasoning"
        assert response == "the answer"

    def test_qwen_vllm_form(self) -> None:
        text = "some reasoning</think>the answer"
        thinking, response = parse_thinking(text)
        assert thinking == "some reasoning"
        assert response == "the answer"

    def test_no_tags(self) -> None:
        thinking, response = parse_thinking("plain response")
        assert thinking is None
        assert response == "plain response"

    def test_empty_think_block_returns_none(self) -> None:
        text = "<think></think>the answer"
        thinking, response = parse_thinking(text)
        assert thinking is None
        assert response == "the answer"

    def test_gemma4_form(self) -> None:
        text = "<|channel>thought\nsome reasoning here\n<channel|>\n__entity_NN_1 | Pattern 2.1 (+): match."
        thinking, response = parse_thinking(text)
        assert thinking == "some reasoning here"
        assert response == "__entity_NN_1 | Pattern 2.1 (+): match."

    def test_gemma4_empty_thinking(self) -> None:
        text = "<|channel>thought\n<channel|>\n__entity_NN_1 | Pattern 2.1 (+): match."
        thinking, response = parse_thinking(text)
        assert thinking is None
        assert response == "__entity_NN_1 | Pattern 2.1 (+): match."

    def test_gemma4_multiline_response(self) -> None:
        text = (
            "<|channel>thought\n"
            "Line 1 of reasoning.\nLine 2 of reasoning.\n"
            "<channel|>\n"
            "__entity_A | Pattern 3.1 (+): ok.\n"
            "__entity_B | Pattern 2.1 (+): ok.\n"
        )
        thinking, response = parse_thinking(text)
        assert thinking == "Line 1 of reasoning.\nLine 2 of reasoning."
        assert "__entity_A" in response
        assert "__entity_B" in response
