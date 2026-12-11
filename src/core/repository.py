import logging
from collections.abc import Iterator
from pathlib import Path

import jsonlines

from src.core.models import Entity

# --- Logging ---
# Initializing logger following the project style for data processing utilities.
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


class EntityRepository:
    """
    Repository for managing precomputed Entity data in memory.
    Provides high-speed, O(1) access to Entity objects by loading
    them from a JSONL file into a local dictionary.
    """

    def __init__(self, jsonl_path: str | Path) -> None:
        """
        Initialize and load the repository from a JSONL file.

        Args:
            jsonl_path: The path to the JSONL file containing entity data.
        """
        self._entities: dict[str, Entity] = {}
        self._path = Path(jsonl_path)
        self._load()

    def _load(self) -> None:
        """Load all precomputed Entity objects from the specified JSONL path."""
        if not self._path.exists():
            raise FileNotFoundError(f"Entity data file not found: {self._path}")

        logger.info("Loading precomputed entities from %s...", self._path)

        with jsonlines.open(self._path) as reader:
            for obj in reader:
                # Validate against the Pydantic Entity model
                entity = Entity.model_validate(obj)
                # Store for O(1) retrieval
                self._entities[entity.id] = entity

        logger.info("Successfully loaded %d entities.", len(self._entities))

    def get(self, entity_id: str) -> Entity:
        """Retrieve an Entity by its ID."""
        return self._entities[entity_id]

    def has_entity(self, entity_id: str) -> bool:
        """Return True if the entity exists in the repository, False otherwise."""
        return entity_id in self._entities

    # --- Pythonic Protocols ---

    def __getitem__(self, entity_id: str) -> Entity:
        """Support repository['entity_id']"""
        return self.get(entity_id)

    def __contains__(self, entity_id: object) -> bool:
        """Support 'entity_id in repository'"""
        if not isinstance(entity_id, str):
            return False
        return entity_id in self._entities

    def __len__(self) -> int:
        """Support len(repository)"""
        return len(self._entities)

    def __iter__(self) -> Iterator[str]:
        """Support 'for entity_id in repository'"""
        return iter(self._entities)
