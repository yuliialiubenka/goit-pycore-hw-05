"""
Log analysis module for filtering and counting log records.
"""

from typing import Iterable
from log_parser import LogRecord


def filter_logs_by_level(logs: Iterable[LogRecord], level: str) -> list[LogRecord]:
    """
    Filter log records by logging level.

    Args:
        logs: Iterable of log records.
        level: Logging level to filter by.

    Returns:
        List of records matching the given level.
    """
    level_upper = level.upper()
    return [record for record in logs if record.get("level") == level_upper]


def count_logs_by_level(logs: Iterable[LogRecord]) -> dict[str, int]:
    """
    Count log records by logging level.

    Args:
        logs: Iterable of log records.

    Returns:
        Dictionary mapping level names to counts.
    """
    counts: dict[str, int] = {}

    for record in logs:
        level = record.get("level", "UNKNOWN")
        counts[level] = counts.get(level, 0) + 1

    return counts
