import json
from pathlib import Path

import pytest

from src.core.models import Entity, NeighborInfo
from src.core.repository import EntityRepository


def mask_ppr(entity: Entity) -> Entity:
    """Sets all neighbor ppr_scores to -1.0 for stable structural comparison."""
    masked_neighbors = [
        n.model_copy(update={"ppr_score": -1.0}) for n in entity.neighbors
    ]
    return entity.model_copy(update={"neighbors": masked_neighbors})


def test_repository_basic_operations(tmp_path: Path) -> None:
    """Test basic dictionary-like access and presence checks using temporary data."""
    test_file = tmp_path / "basic.jsonl"
    entity_data = {
        "id": "e1",
        "name": "Entity 1",
        "description": "Test Desc",
        "num_edges": 0,
        "neighbors": [],
    }
    with test_file.open("w", encoding="utf-8") as f:
        f.write(json.dumps(entity_data) + "\n")

    repo = EntityRepository(test_file)
    assert len(repo) == 1
    assert "e1" in repo
    assert repo["e1"].id == "e1"


def test_repository_wn18rr_admiralty_structural_loading() -> None:
    """
    WN18RR: Load from actual output file and verify structural completeness of 'Admiralty'.
    """
    real_file = Path("outputs/wn18rr/entities.jsonl")
    if not real_file.exists():
        pytest.skip(f"Real data file not found: {real_file}")

    repo = EntityRepository(real_file)
    loaded = repo["08349548"]

    expected = Entity(
        id="08349548",
        name="__admiralty_NN_1",
        description="the department in charge of the navy (as in Great Britain)",
        num_edges=2,
        out_degree_by_relation={"_hypernym": 1, "_member_of_domain_region_inv": 1},
        neighbors=[
            NeighborInfo(
                target_id="08119821",
                target_name="__government_department_NN_1",
                relation="_hypernym",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="08860123",
                target_name="__united_kingdom_of_great_britain_and_northern_ireland_NN_1",
                relation="_member_of_domain_region_inv",
                ppr_score=-1.0,
            ),
        ],
    )

    assert mask_ppr(loaded) == expected


def test_repository_fb15k237_schleswig_structural_loading() -> None:
    """
    FB15K237: Load from actual output file and verify structural completeness of 'Schleswig-Holstein'.
    """
    real_file = Path("outputs/fb15k237/entities.jsonl")
    if not real_file.exists():
        pytest.skip(f"Real data file not found: {real_file}")

    repo = EntityRepository(real_file)
    loaded = repo["/m/06rf7"]

    # Full structure matching production output exactly
    expected = Entity(
        id="/m/06rf7",
        name="Schleswig-Holstein",
        description=(
            "Schleswig-Holstein is the northernmost of the sixteen states of Germany, "
            "comprising most of the historical duchy of Holstein and the southern part of the former Duchy of Schleswig. "
            "Its capital city is Kiel; other notable cities are Lübeck, Flensburg and Neumünster.\\n"
            "The former English name was Sleswick-Holsatia, the Danish name is Slesvig-Holsten, "
            "the Low German name is Sleswig-Holsteen, and the North Frisian name is Slaswik-Holstiinj. "
            "Historically, the name can also refer to a larger region, containing both present-day "
            "Schleswig-Holstein and the former South Jutland County in Denmark."
        ),
        num_edges=14,
        out_degree_by_relation={
            "_location_location_adjoin_s._location_adjoining_relationship_adjoins": 3,
            "_location_location_adjoin_s._location_adjoining_relationship_adjoins_inv": 3,
            "_base_aareas_schema_administrative_area_administrative_parent": 1,
            "_location_administrative_division_first_level_division_of": 1,
            "_location_administrative_division_country": 1,
            "_location_location_contains_inv": 1,
            "_location_location_contains": 2,
            "_base_aareas_schema_administrative_area_capital": 1,
            "_base_aareas_schema_administrative_area_administrative_parent_inv": 1,
        },
        neighbors=[
            NeighborInfo(
                target_id="/m/0g7pm",
                target_name="Kiel",
                relation="_location_location_contains",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0g7pm",
                target_name="Kiel",
                relation="_base_aareas_schema_administrative_area_capital",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0g7pm",
                target_name="Kiel",
                relation="_base_aareas_schema_administrative_area_administrative_parent_inv",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_base_aareas_schema_administrative_area_administrative_parent",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_location_administrative_division_first_level_division_of",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_location_administrative_division_country",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/0345h",
                target_name="Germany",
                relation="_location_location_contains_inv",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/02p72j",
                target_name="University_of_Kiel",
                relation="_location_location_contains",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/09hzw",
                target_name="Mecklenburg-Vorpommern",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/09hzw",
                target_name="Mecklenburg-Vorpommern",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins_inv",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/04p0c",
                target_name="Lower_Saxony",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/04p0c",
                target_name="Lower_Saxony",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins_inv",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/03hrz",
                target_name="Hamburg",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins",
                ppr_score=-1.0,
            ),
            NeighborInfo(
                target_id="/m/03hrz",
                target_name="Hamburg",
                relation="_location_location_adjoin_s._location_adjoining_relationship_adjoins_inv",
                ppr_score=-1.0,
            ),
        ],
    )

    assert mask_ppr(loaded) == expected


def test_repository_iteration(tmp_path: Path) -> None:
    """Test standard Python iteration/keys over the repository."""
    test_file = tmp_path / "iteration.jsonl"
    entities = [
        {"id": "e1", "name": "E1", "num_edges": 0, "neighbors": []},
        {"id": "e2", "name": "E2", "num_edges": 0, "neighbors": []},
    ]
    with test_file.open("w", encoding="utf-8") as f:
        for ent in entities:
            f.write(json.dumps(ent) + "\n")

    repo = EntityRepository(test_file)
    assert sorted(repo) == ["e1", "e2"]


def test_repository_missing_file() -> None:
    """Should raise FileNotFoundError for missing paths."""
    with pytest.raises(FileNotFoundError):
        EntityRepository("non_existent_file.jsonl")
