import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

# ═══════════════════════════════════════════════════════════════════════════
# Common Metadata Loading Utilities
# ═══════════════════════════════════════════════════════════════════════════


def load_entity_metadata(
    dataset_name: str, data_dir: Path
) -> tuple[dict[str, str], dict[str, str]]:
    """Load entity names and descriptions for a dataset.

    Args:
        dataset_name: Name of the dataset ("wn18rr", "umls", or "yago3-10")
        data_dir: Path to the dataset directory

    Returns:
        Tuple of (names_dict, descriptions_dict) where:
        - names_dict maps entity_id to human-readable name
        - descriptions_dict maps entity_id to description/definition

    Examples:
        >>> names, descs = load_entity_metadata("wn18rr", Path("data/wn18rr"))
        >>> print(names["06845664"])
        'language'
    """
    names: dict[str, str] = {}
    descriptions: dict[str, str] = {}

    if dataset_name == "wn18rr":
        # Load names and descriptions from single file
        meta_file = data_dir / "wordnet-mlj12-definitions.txt"
        if meta_file.exists():
            with meta_file.open(encoding="utf-8") as f:
                for line in f:
                    parts = line.strip().split("\t")
                    if len(parts) != 3:
                        raise ValueError(
                            f"Expected 3 tab-separated fields in {meta_file}, "
                            f"got {len(parts)}: {line!r}"
                        )
                    # Format: entity_id \t name \t description
                    names[parts[0]] = parts[1]
                    descriptions[parts[0]] = parts[2]

    elif dataset_name == "yago3-10":
        # entity_info.json provides LLM-generated descriptions for all entities.
        info_file = data_dir / "entity_info.json"
        if info_file.exists():
            with info_file.open(encoding="utf-8") as f:
                info = json.load(f)
            for entity_id, entry in info.items():
                names[entity_id] = entry.get("text_label") or entity_id.replace(
                    "_", " "
                )
                desc = entry.get("llm_description")
                if desc:
                    descriptions[entity_id] = desc

    elif dataset_name == "umls":
        # Entity IDs in train/valid/test.txt are the snake_case strings themselves
        # (e.g., "acquired_abnormality"). entities.txt enumerates them, while
        # entity2text.txt provides a human-readable name and entity2textlong.txt
        # provides a longer description. The text files are copied from
        # external_methods/kg-bert/data/umls/.
        entities_file = data_dir / "entities.txt"
        name_file = data_dir / "entity2text.txt"
        desc_file = data_dir / "entity2textlong.txt"
        if entities_file.exists():
            with entities_file.open(encoding="utf-8") as f:
                for line in f:
                    eid = line.rstrip("\n").split("\t", 1)[0]
                    if eid:
                        names[eid] = eid.replace("_", " ")
        if name_file.exists():
            with name_file.open(encoding="utf-8") as f:
                for line in f:
                    parts = line.rstrip("\n").split("\t", 1)
                    if len(parts) == 2 and parts[0]:
                        names[parts[0]] = parts[1]
        if desc_file.exists():
            with desc_file.open(encoding="utf-8") as f:
                for line in f:
                    parts = line.rstrip("\n").split("\t", 1)
                    if len(parts) == 2 and parts[0]:
                        descriptions[parts[0]] = parts[1]

    return names, descriptions


def normalize_relation_name(relation: str) -> str:
    """Normalize relation name for consistent comparison across formats.

    Some external prediction files may encode relation paths with forward
    slashes, while prompt and output filenames use underscores. This function
    normalizes both formats to a common representation by replacing slashes
    with underscores.

    For WN18RR relations (e.g., '_hypernym'), this is a no-op since
    they already use underscores.

    Args:
        relation: Relation name in either slash or underscore format

    Returns:
        Normalized relation name with slashes replaced by underscores

    Examples:
        >>> normalize_relation_name("/film/film/genre")
        '_film_film_genre'
        >>> normalize_relation_name("/film/film/genre_inv")
        '_film_film_genre_inv'
        >>> normalize_relation_name("_hypernym")
        '_hypernym'
    """
    return relation.replace("/", "_")


def load_jsonl(file_path: Path) -> list[dict[str, Any]]:
    """Load JSONL file as list of dicts.

    Args:
        file_path: Path to the JSONL file

    Returns:
        List of dictionaries
    """
    return list(stream_jsonl(file_path))


def stream_jsonl(file_path: Path) -> Iterator[dict[str, Any]]:
    """Stream JSONL file line by line.

    Args:
        file_path: Path to the JSONL file

    Yields:
        Dictionaries
    """
    with file_path.open(encoding="utf-8") as f:
        for line_raw in f:
            line = line_raw.strip()
            if not line:
                continue
            yield json.loads(line)
