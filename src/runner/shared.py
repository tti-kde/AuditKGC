"""Shared utilities for reranking pipelines.

Provides EntityManager, KGCPredictionsManager, and parse_entity_list,
which are used by both save_reranking_results.py and tune_truncation_k.py.
Extracted here to avoid circular imports between those two modules.
"""

import json
import logging
import re
from pathlib import Path
from typing import Any, TextIO

from tqdm import tqdm

from src.core.dataset_config import SUPPORTED_DATASETS
from src.core.models import KGCCandidate, KGCPrediction
from src.core.utils import (
    load_entity_metadata,
    normalize_relation_name,
)

# Project Root for local file paths
_root = Path(__file__).resolve().parents[2]

logger = logging.getLogger(__name__)

LARGE_FILE_SIZE_THRESHOLD_BYTES = 10 * 1024 * 1024  # 10MB


def parse_entity_list(text: str) -> list[str]:
    """Parse entity names from LLM response.

    Expects lines in the format: ``entity_name | Pattern X.Y (±): explanation``

    Lines without a ``|`` separator are skipped (reasoning prose, headers, blank
    lines). Entity names are returned as-is; downstream callers (EntityManager)
    are responsible for validating whether each name maps to a real KG entity.

    Note: YAGO3-10 and UMLS entity names contain spaces (e.g. ``Cruising (film)``,
    ``acquired abnormality``), so the earlier space-based rejection filter is not
    applied here. Prose contamination (e.g. Gemma 4's
    ``I'll provide the most likely ones.__entity | Pattern…``) is handled by
    EntityManager.get_id returning None for unrecognised strings.
    """
    entities: list[str] = []
    for raw_line in text.split("\n"):
        line = raw_line.strip()
        if not line or "|" not in line:
            continue
        # Remove leading list markers (-, *, •, 1., 2., …)
        line = re.sub(r"^[-*•\d\.]+\s+", "", line)
        if not line or "|" not in line:
            continue
        entity_name = line.split("|")[0].strip()
        if entity_name:
            entities.append(entity_name)
    return entities


class EntityManager:
    """Manages entity ID <-> Name mapping.

    Loads entity name-to-ID mappings from dataset-specific files.
    """

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = data_dir
        self.name_to_id: dict[str, str] = {}
        self._load_mapping()

    def _load_mapping(self) -> None:
        """Load mapping based on dataset-specific files."""
        for dataset in SUPPORTED_DATASETS:
            names_dict, _ = load_entity_metadata(dataset, self.data_dir)
            if names_dict:
                logger.info(
                    f"Loaded {dataset} entity mapping ({len(names_dict)} entries)."
                )
                self.name_to_id = {name: eid for eid, name in names_dict.items()}
                return

        logger.warning(f"No valid entity mapping found in {self.data_dir}")

    def get_id(self, name: str) -> str | None:
        """Return entity ID for a given name, or None if not found."""
        return self.name_to_id.get(name)


class KGCPredictionsManager:
    """Manages KGC predictions with lazy loading and indexing to save memory."""

    def __init__(self, kgc_preds_dir: Path) -> None:
        self.kgc_preds_dir = kgc_preds_dir
        self.indices: dict[str, dict[str, int]] = {}
        self.open_files: dict[str, TextIO] = {}

    def _ensure_indexed(self, relation: str) -> None:
        """Build an index of head_id -> file_offset for a given relation."""
        if relation in self.indices:
            return

        safe_rel = normalize_relation_name(relation)
        kgc_file = self.kgc_preds_dir / f"{safe_rel}.jsonl"
        if not kgc_file.exists():
            logger.warning(f"KGC prediction file not found: {kgc_file}")
            self.indices[relation] = {}
            return

        logger.info(f"Indexing {kgc_file}...")
        index: dict[str, int] = {}
        with kgc_file.open("rb") as f:
            offset = 0
            file_size = kgc_file.stat().st_size
            if file_size > LARGE_FILE_SIZE_THRESHOLD_BYTES:
                pbar: Any | None = tqdm(
                    total=file_size,
                    unit="B",
                    unit_scale=True,
                    desc=f"Indexing {relation}",
                )
            else:
                pbar = None

            for line in f:
                line_len = len(line)
                try:
                    data = json.loads(line.decode("utf-8"))
                    head_id = data.get("h") or data.get("head_id", "")
                    if head_id:
                        index[head_id] = offset
                except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as e:
                    logger.debug(f"Failed to parse head_id at offset {offset}: {e}")
                offset += line_len
                if pbar:
                    pbar.update(line_len)
            if pbar:
                pbar.close()

        self.indices[relation] = index
        self.open_files[relation] = kgc_file.open(encoding="utf-8")

    def get_candidates(self, head_id: str, relation: str) -> list[KGCCandidate]:
        """Get candidates for a given head and relation, loading on-demand.

        Returns:
            List of KGC candidates. Empty list if head_id not found or parsing fails.
        """
        self._ensure_indexed(relation)
        offset = self.indices.get(relation, {}).get(head_id)
        if offset is None:
            logger.debug(f"Head {head_id} not found in index for relation {relation}")
            return []

        f = self.open_files[relation]
        f.seek(offset)
        line = f.readline()
        try:
            res = KGCPrediction.model_validate_json(line)
            return list(res.candidates)
        except (json.JSONDecodeError, ValueError) as e:
            logger.error(
                f"Failed to parse KGCPrediction for (head={head_id}, relation={relation}): {e}"
            )
            return []

    def close(self) -> None:
        """Close all open file handles."""
        for f in self.open_files.values():
            f.close()
        self.open_files.clear()

    def __enter__(self) -> "KGCPredictionsManager":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def __del__(self) -> None:
        self.close()
