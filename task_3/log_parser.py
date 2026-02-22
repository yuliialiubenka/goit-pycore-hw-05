"""
Log parsing module for reading and parsing log files.
"""

from pathlib import Path
from constants import LOG_LINE_PARTS_COUNT
from decorators import handle_file_errors

LogRecord = dict[str, str]


def parse_log_line(line: str) -> LogRecord:
    """
    Parse a single log line into its components.

    Expected format:
        YYYY-MM-DD HH:MM:SS LEVEL Message...

    Args:
        line: Raw log line.

    Returns:
        Dictionary with keys: date, time, level, message.

    Raises:
        ValueError: If the line does not match the expected format.
    """
    parts = line.strip().split(" ", 3)

    if len(parts) < LOG_LINE_PARTS_COUNT:
        raise ValueError("Invalid log line format")

    date, time, level, message = parts

    if not date or not time or not level:
        raise ValueError("Invalid log line format")

    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


@handle_file_errors
def load_logs(file_path: str) -> list[LogRecord]:
    """
    Load and parse log records from a file.

    Args:
        file_path: Path to the log file (as string).

    Returns:
        List of parsed log records.

    Raises:
        FileNotFoundError: If the file does not exist.
        OSError: If there is an error reading the file.
    """
    path = Path(file_path)
    logs: list[LogRecord] = []

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            try:
                logs.append(parse_log_line(line))
            except ValueError:
                # Skip malformed lines but continue processing
                continue

    return logs
