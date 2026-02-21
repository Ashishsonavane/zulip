"""Benchmarks for topic history generation logic from zerver.lib.topic."""

from typing import Any, Dict, List, Tuple

import pytest


def generate_topic_history_from_db_rows(rows: List[Tuple[str, int]]) -> List[Dict[str, Any]]:
    """
    Extracted from zerver.lib.topic to avoid Django import overhead.
    This is a hot path called when loading topic lists for streams.
    """
    canonical_topic_names: Dict[str, Tuple[int, str]] = {}

    rows = sorted(rows, key=lambda tup: tup[1])

    for (topic_name, max_message_id) in rows:
        canonical_name = topic_name.lower()
        canonical_topic_names[canonical_name] = (max_message_id, topic_name)

    history = []
    for canonical_topic, (max_message_id, topic_name) in canonical_topic_names.items():
        history.append(dict(
            name=topic_name,
            max_id=max_message_id),
        )
    return sorted(history, key=lambda x: -x['max_id'])


SMALL_HISTORY = [
    ("Design review", 100),
    ("Bug triage", 95),
    ("Release planning", 90),
]

MEDIUM_HISTORY = [
    (f"Topic {i}", 1000 - i) for i in range(50)
]

LARGE_HISTORY_WITH_DUPLICATES = (
    [(f"Topic {i}", 2000 - i) for i in range(200)]
    + [(f"topic {i}", 1800 - i) for i in range(200)]
    + [(f"TOPIC {i}", 1600 - i) for i in range(200)]
)


@pytest.mark.benchmark
def test_generate_topic_history_small():
    generate_topic_history_from_db_rows(SMALL_HISTORY)


@pytest.mark.benchmark
def test_generate_topic_history_medium():
    generate_topic_history_from_db_rows(MEDIUM_HISTORY)


@pytest.mark.benchmark
def test_generate_topic_history_large_with_duplicates():
    generate_topic_history_from_db_rows(LARGE_HISTORY_WITH_DUPLICATES)
