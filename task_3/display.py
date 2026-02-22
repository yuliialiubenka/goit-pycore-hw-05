"""
Display module for formatted output of log analysis results.
"""

from typing import Iterable
from colorama import Fore, Style
from constants import LEVEL_COLORS, LOG_LEVELS, TABLE_SEPARATOR, TABLE_HEADER
from log_parser import LogRecord


def display_log_counts(counts: dict[str, int]) -> None:
    """
    Display log counts in a table format with colored output.

    Args:
        counts: Dictionary with log levels and their counts.
    """
    print(f"{Style.BRIGHT}{TABLE_HEADER}{Style.RESET_ALL}")
    print(TABLE_SEPARATOR)

    for level in LOG_LEVELS:
        color = LEVEL_COLORS.get(level, "")
        count = counts.get(level, 0)

        print(f"{color}{level:<16}{Style.RESET_ALL} | {count}")


def display_filtered_logs(logs: Iterable[LogRecord], level: str) -> None:
    """
    Display filtered logs for a given level with colored output.

    Args:
        logs: Iterable of log records.
        level: Logging level to display.
    """
    level_upper = level.upper()
    color = LEVEL_COLORS.get(level_upper, "")

    header = (
        f"\n{Style.BRIGHT}Log details for level "
        f"'{color}{level_upper}{Style.RESET_ALL}"
        f"{Style.BRIGHT}':{Style.RESET_ALL}"
    )

    print(header)

    logs_list = list(logs)

    if not logs_list:
        print(f"{Fore.YELLOW}No records found for this level." f"{Style.RESET_ALL}")
        return

    for record in logs_list:
        date_time = f"{record['date']} {record['time']}"
        message = record["message"]

        print(f"{color}{date_time}{Style.RESET_ALL} - {message}")
