import json
import random
from collections.abc import Callable
from pathlib import Path
from typing import TypeVar

T = TypeVar("T")


def sample_by_relation(
    items: list[T],
    relation_fn: Callable[[T], str],
    limit: int = 100,
    sample_seed: int = 42,
) -> list[T]:
    """Reservoir-sample up to `limit` items per relation."""
    rng = random.Random(sample_seed)
    counts: dict[str, int] = {}
    samples: dict[str, list[T]] = {}

    for item in items:
        relation = relation_fn(item)
        count = counts.get(relation, 0) + 1
        counts[relation] = count

        records = samples.setdefault(relation, [])
        if len(records) < limit:
            records.append(item)
            continue

        replace_at = rng.randrange(count)
        if replace_at < limit:
            records[replace_at] = item

    sampled = []
    for records in samples.values():
        sampled.extend(records)
    return sampled


class QueryPredictionWriter:
    """Write query-level predictions."""

    def __init__(
        self,
        save_path: Path,
    ) -> None:
        self.save_path = Path(save_path)
        self.files = {}
        self.save_path.mkdir(parents=True, exist_ok=True)

    def write(self, record: dict) -> None:
        relation = record["r"]
        self._get_file(relation).write(json.dumps(record) + "\n")

    def close(self) -> None:
        for writer in self.files.values():
            writer.close()

    def _get_file(self, relation: str):
        filename = f"{relation.replace('/', '_')}.jsonl"
        if filename not in self.files:
            self.files[filename] = (self.save_path / filename).open(
                "w", encoding="utf-8"
            )
        return self.files[filename]
